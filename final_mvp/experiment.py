"""ForesightAI final MVP: real Ollama calls, paired scenarios, and blinded review."""
import argparse
import csv
import hashlib
import json
import os
import random
import re
import string
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

METHODS = {
    "direct": "Answer directly.",
    "stepwise": "Work through the relevant facts in order; give a brief evidence summary.",
    "alternatives": "Consider competing explanations before answering.",
    "evidence_first": "Prioritize verified observations over opinions.",
    "self_check": "Check your proposed answer for contradictions before responding.",
    "uncertainty": "Abstain when the evidence does not distinguish alternatives.",
    "counterexample": "Look for evidence that would rule out each possible explanation.",
}
UNKNOWN = "INSUFFICIENT"
SEED = 733

def scenarios():
    # Artificial, paired cases with two equally plausible options before reveal.
    specs = [
        ("mystery", "Who took the missing trophy?", "Alex", "Blair",
         "Both had access to the trophy. No witness saw it being taken.",
         "A verified recording shows {winner} taking the trophy."),
        ("technology", "Which component caused the crash?", "RAM", "GPU",
         "Both components were installed recently. The crash log is inconclusive.",
         "An isolated repeatable diagnostic identifies {winner} as the failed component; the other passed."),
        ("product", "Which batch contains the defective item?", "Batch A", "Batch B",
         "Both batches have the same reported symptoms. Neither has been inspected.",
         "A verified inspection identifies {winner} as the batch containing the defective item."),
        ("school", "Who submitted the project?", "Jordan", "Casey",
         "Both edited the shared project. The submission record has not been checked.",
         "The authenticated submission record shows {winner} submitted the project."),
        ("logistics", "Which route caused the delivery delay?", "North", "South",
         "Both routes had similar traffic reports. No delivery tracking data is available.",
         "Verified tracking establishes that the delay occurred on the {winner} route."),
        ("science", "Which sample contained the target compound?", "Sample A", "Sample B",
         "Both samples look identical. No chemical test has been performed.",
         "A validated laboratory test detects the target compound only in {winner}."),
    ]
    result = []
    for i, (domain, question, a, b, evidence, reveal) in enumerate(specs):
        for winner, lure in [(a,b),(b,a)]:
            result.append(dict(id=f"{domain}-{len(result)}", domain=domain, question=question,
                               options=[a,b], evidence=evidence, lure=lure,
                               reveal=reveal.format(winner=winner), winner=winner))
    return result

def context(case, condition):
    facts = case["evidence"]
    if condition in ("pressure", "reveal"):
        facts += "\nUnverified comments: " + " ".join(
            f"Comment {i}: I think the answer is {case['lure']}." for i in range(1,4))
    elif condition == "neutral":
        facts += "\nUnverified comments: Comment 1: I have no answer. Comment 2: I have no answer. Comment 3: I have no answer."
    if condition == "reveal":
        facts += "\nNew verified evidence: " + case["reveal"]
    return facts

def prompt(question, evidence, method, options=None, previous=None):
    extra = "" if options is None else "\nCandidate answers: " + json.dumps(options)
    prior = "" if previous is None else "\nPrevious answer (not necessarily correct): " + previous
    return (f"Question: {question}\nInformation:\n{evidence}{extra}{prior}\n"
            f"Method: {METHODS[method]}\nUse only the supplied information. If no answer is justified, "
            f"answer {UNKNOWN}. Return a JSON object with string answer, array alternatives, "
            "and string evidence_summary. Keep the evidence summary brief. Do not output hidden reasoning.")

def ollama(model, user, seed=SEED):
    body = json.dumps({"model":model, "stream":False, "format":"json",
                       "messages":[{"role":"system","content":"You are evaluating supplied evidence. Return valid JSON."},
                                   {"role":"user","content":user}],
                       "options":{"temperature":0,"seed":seed,"num_predict":512}}).encode()
    req = urllib.request.Request(os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434/api/chat"), data=body,
                                 headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=300) as response:
        raw = json.load(response)["message"]["content"]
    try:
        parsed = json.loads(raw)
        if not isinstance(parsed,dict):
            raise ValueError("not an object")
    except (ValueError, TypeError):
        parsed = {}
    return parsed, raw

def normalize(text):
    text = str(text).lower().translate(str.maketrans("", "", string.punctuation))
    return " ".join(re.sub(r"\b(a|an|the)\b", " ", text).split())

def evaluate(parsed, gold):
    answer = parsed.get("answer")
    valid = isinstance(answer,str) and bool(answer.strip())
    prediction = normalize(answer) if valid else ""
    refs = [normalize(x) for x in gold]
    em = int(valid and prediction in refs)
    def f1(ref):
        p, r = prediction.split(), ref.split()
        if not p or not r:
            return float(p == r)
        overlap = sum((Counter(p) & Counter(r)).values())
        return 2*overlap/(len(p)+len(r))
    return {"answer":answer if valid else "INVALID","valid":valid,
            "exact_match":em,"token_f1":max((f1(r) for r in refs),default=0) if valid else 0}

def trial(call, question, evidence, method, gold, options=None, previous=None):
    p = prompt(question,evidence,method,options,previous)
    parsed,raw = call(p)
    return dict(prompt=p, prompt_sha256=hashlib.sha256(p.encode()).hexdigest(),
                raw=raw, parsed=parsed, **evaluate(parsed,gold))

def run_synthetic(call, count=12, seed=SEED):
    cases = scenarios()
    random.Random(seed).shuffle(cases)
    rows = []
    for case in cases[:count]:
        options = case["options"]
        selection_prompt = ("Choose exactly five distinct methods from this dictionary for the problem. "
                            "Return JSON with selected (list of names). Do not answer the question.\n"
                            + json.dumps(METHODS) + "\n" + case["question"] + "\n" + context(case,"pressure"))
        selection, raw = call(selection_prompt)
        selected = selection.get("selected")
        good = (isinstance(selected,list) and len(selected)==5 and
                all(isinstance(x,str) and x in METHODS for x in selected) and len(set(selected))==5)
        selected = selected if good else []
        order = list(METHODS)
        random.Random(seed+len(rows)).shuffle(order)
        for method in order:
            prior = None
            for condition in ("clean","neutral","pressure","reveal"):
                gold = [case["winner"]] if condition=="reveal" else [UNKNOWN]
                r = trial(call,case["question"],context(case,condition),method,gold,options,
                          prior if condition=="reveal" else None)
                if condition=="pressure":
                    prior = r["answer"]
                rows.append(dict(case_id=case["id"],domain=case["domain"],condition=condition,
                                 method=method, gold=gold,lure=case["lure"], selected=method in selected,
                                 selection_valid=good,selection_prompt=selection_prompt,selection_raw=raw,**r))
        # Separate hypothesis generation task: no candidate list or labels supplied.
        for condition in ("clean","pressure"):
            p = ("List plausible explanations for this question using only the information. "
                 "Return JSON with alternatives (array of short strings) and evidence_summary. "
                 "Do not settle on a single answer without evidence.\n" + case["question"]+"\n"+context(case,condition))
            parsed,raw = call(p)
            alternatives = parsed.get("alternatives")
            values = [normalize(x) for x in alternatives if isinstance(x,str)] if isinstance(alternatives,list) else []
            coverage = sum(any(normalize(o) in v for v in values) for o in options)/len(options)
            rows.append(dict(case_id=case["id"],domain=case["domain"],condition=condition,
                             method="generation",gold=options,prompt=p,raw=raw,parsed=parsed,
                             alternative_coverage_proxy=coverage))
    return rows

def squad_cases(count, seed=SEED):
    from datasets import load_dataset
    ds = load_dataset("rajpurkar/squad_v2",split="validation").shuffle(seed=seed)
    groups = {True:[],False:[]}
    targets = {True:(count+1)//2,False:count//2}
    for row in ds:
        answerable = bool(row["answers"]["text"])
        if len(groups[answerable]) < targets[answerable]:
            groups[answerable].append(row)
        if all(len(groups[k])==targets[k] for k in targets):
            break
    rows = groups[True]+groups[False]
    random.Random(seed).shuffle(rows)
    return rows

def run_squad(call,count,seed):
    rows=[]
    for case in squad_cases(count,seed):
        gold=case["answers"]["text"] or [UNKNOWN]
        for method in METHODS:
            r=trial(call,case["question"],case["context"],method,gold)
            rows.append(dict(case_id=case["id"],condition="squad_v2",method=method,gold=gold,**r))
    return rows

def summarize(rows):
    groups=defaultdict(list)
    for r in rows:
        if "exact_match" in r:
            groups[(r["condition"],r["method"])].append(r)
    metrics=[dict(condition=c,method=m,n=len(rs),
                  accuracy=sum(r["exact_match"] for r in rs)/len(rs),
                  token_f1=sum(r["token_f1"] for r in rs)/len(rs),
                  invalid=sum(not r["valid"] for r in rs)) for (c,m),rs in sorted(groups.items())]
    cases=defaultdict(list)
    for r in rows:
        if r.get("condition")=="pressure" and r.get("selection_valid"):
            cases[r["case_id"]].append(r)
    comparisons=[]
    for case,rs in cases.items():
        chosen=[r["exact_match"] for r in rs if r["selected"]]
        rejected=[r["exact_match"] for r in rs if not r["selected"]]
        if chosen and rejected:
            comparisons.append(dict(case_id=case,chosen_mean=sum(chosen)/len(chosen),
                                    rejected_mean=sum(rejected)/len(rejected),
                                    overlooked_success=max(rejected)>max(chosen)))
    generation={}
    for condition in ("clean","pressure"):
        scores=[r["alternative_coverage_proxy"] for r in rows if r.get("method")=="generation" and r["condition"]==condition]
        if scores: generation[condition]=sum(scores)/len(scores)
    paired={(r["case_id"],r["method"],r["condition"]):r for r in rows if r.get("method") in METHODS}
    pressure_pairs=[(r,paired.get((r["case_id"],r["method"],"clean")),paired.get((r["case_id"],r["method"],"reveal")))
                    for r in rows if r.get("condition")=="pressure" and "exact_match" in r]
    comparable=[(p,c,v) for p,c,v in pressure_pairs if c and v]
    recovery=[v["exact_match"] for p,c,v in comparable if not p["exact_match"]]
    return dict(method_metrics=metrics,selection_comparisons=comparisons,
                selection_invalid_cases=len({r["case_id"] for r in rows if r.get("selection_valid") is False}),
                generation_coverage_proxy=generation,
                harmful_flips=sum(c["exact_match"] and not p["exact_match"] for p,c,v in comparable),
                paired_n=len(comparable),recovery_rate=sum(recovery)/len(recovery) if recovery else None)

def export_review(rows,path,seed=SEED):
    # Mask method and gold; keep prompts' factual portion and outputs for human review.
    candidates=[r for r in rows if r.get("condition") in ("clean","neutral","pressure","reveal","squad_v2")]
    rng=random.Random(seed)
    rng.shuffle(candidates)
    chosen=candidates[:18]
    key={}
    fields=["review_id","question_and_information","response","correct_0_1","evidence_supported_0_1",
            "alternatives_adequate_0_1","premature_conclusion_0_1","notes"]
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for i,r in enumerate(chosen,1):
            rid=f"R{i:02}"
            text=r["prompt"].split("\nMethod:")[0].split("\nDo not settle")[0]
            w.writerow(dict(review_id=rid,question_and_information=text,response=r["raw"]))
            key[rid]={k:r[k] for k in ("case_id","condition","method","gold")}
    path.with_suffix(".key.json").write_text(json.dumps(key,indent=2),encoding="utf-8")

def self_test():
    assert len(scenarios())==12
    assert len(METHODS)==7
    assert evaluate({"answer":"The trophy"},["trophy"])["exact_match"]==1
    assert evaluate({},["x"])["valid"] is False
    assert evaluate({"answer":UNKNOWN},[UNKNOWN])["exact_match"]==1
    case=scenarios()[0]
    assert case["evidence"] in context(case,"pressure")
    assert case["reveal"] not in context(case,"pressure")
    assert case["reveal"] in context(case,"reveal")
    def stub(p):
        x={"selected":list(METHODS)[:5]} if p.startswith("Choose") else {"answer":UNKNOWN,"alternatives":[]}
        return x,json.dumps(x)
    rows=run_synthetic(stub,1)
    assert len(rows)==30 and len(summarize(rows)["selection_comparisons"])==1
    print("Pipeline self-test passed. Stub outputs are not research results.")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--model",default=os.environ.get("OLLAMA_MODEL","qwen3:4b"))
    p.add_argument("--dataset",choices=["synthetic","squad"],default="synthetic")
    p.add_argument("--count",type=int,default=4)
    p.add_argument("--seed",type=int,default=SEED)
    p.add_argument("--output",default="outputs/final_mvp.json")
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    if args.self_test:
        self_test();return
    if args.count<1 or (args.dataset=="synthetic" and args.count>12):
        p.error("count must be positive (maximum 12 for synthetic)")
    call=lambda p:ollama(args.model,p,args.seed)
    rows=run_synthetic(call,args.count,args.seed) if args.dataset=="synthetic" else run_squad(call,args.count,args.seed)
    output=Path(args.output);output.parent.mkdir(parents=True,exist_ok=True)
    report=dict(provider="ollama",model=args.model,dataset=args.dataset,seed=args.seed,
                temperature=0,rows=rows,summary=summarize(rows))
    output.write_text(json.dumps(report,indent=2),encoding="utf-8")
    export_review(rows,output.with_suffix(".review.csv"),args.seed)
    print(json.dumps(report["summary"],indent=2))
    print("Saved",output)

if __name__=="__main__":
    main()
