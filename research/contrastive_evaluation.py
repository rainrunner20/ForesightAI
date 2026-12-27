"""Separate ART contrastive-scoring study. Run from repo root.

prepare -> validation -> freeze -> test; no changes to Final11.
"""
import argparse
import hashlib
import json
import random
import time
from pathlib import Path

from research import social_controls as sc, hypothesis_controls as hc
from research import social_contrastive as soc
from research.final_evaluation import OUT as ORIGINAL

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "social_contrastive"
MODEL = "Qwen/Qwen3-4B"
SEED = 19073
STANDARD = "Use the supplied observations to select the most plausible explanation. Answer with exactly A or B."
VARIANTS = ("full", "masked", "guided")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    sc.atomic_json(path, value)

def code_hash():
    return {p.name:digest(p) for p in (Path(__file__), ROOT/"research"/"social_contrastive.py", ROOT/"research"/"hypothesis_controls.py", ROOT/"research"/"social_controls.py")}

def observation_key(o1, o2):
    return tuple(sc.claim_key(s) for s in (o1, o2))

def select_cases(records, old_cases):
    """Exclude every old planned ART record, including unexecuted ones."""
    old_ids = {int(c["id"].split("-")[-1]) for c in old_cases if c["source"]=="ART-validation"}
    if len(old_ids)!=20:
        raise ValueError("Expected all 20 original Final11 ART cases")
    seen = {observation_key(records[i]["observation_1"], records[i]["observation_2"]) for i in old_ids}
    order = list(range(len(records)))
    random.Random(SEED).shuffle(order)
    pools = {1:[],2:[]}
    for i in order:
        r = records[i]
        label = int(r["label"])
        if i in old_ids or label not in pools or len(pools[label])>=30:
            continue
        o1,o2,h1,h2 = [str(r[k] or "").strip() for k in ("observation_1","observation_2","hypothesis_1","hypothesis_2")]
        key = observation_key(o1,o2)
        if not all((o1,o2,h1,h2)) or key in seen or sc.claim_key(h1)==sc.claim_key(h2):
            continue
        seen.add(key)
        pools[label].append((i,o1,o2,h1,h2,label))
    if any(len(p)!=30 for p in pools.values()):
        raise ValueError("Not enough unique eligible ART cases")
    cases=[]
    for split, start, end in (("validation",0,10),("test",10,30)):
        for label in (1,2):
            for j,(i,o1,o2,h1,h2,gold) in enumerate(pools[label][start:end]):
                choices=[h1,h2]
                if j%2:
                    choices.reverse()
                answer= "A" if choices[0]==(h1 if gold==1 else h2) else "B"
                cases.append(dict(id=f"ART-val-{i}",split=split,observations=f"Observation 1: {o1}\nObservation 2: {o2}",choices=dict(zip(soc.LABELS,choices)),gold=answer))
    random.Random(SEED+1).shuffle(cases)
    return cases

def prepare():
    import pandas as pd
    old = read(ORIGINAL/"frozen_plan.json")
    source = ORIGINAL/"art_validation.parquet"
    if old["protocol"]!="final11-v1" or digest(source)!=old["source_sha256"]["ART_validation"]:
        raise ValueError("Original frozen ART data and plan must match")
    records = pd.read_parquet(source).to_dict("records")
    cases = select_cases(records,old["cases"])
    plan = dict(protocol="socd-v1", seed=SEED, model=MODEL, revision=sc.REVISION, source_sha256=digest(source), old_plan_sha256=digest(ORIGINAL/"frozen_plan.json"), code=code_hash(), strengths=list(soc.STRENGTHS), cases=cases)
    path=OUT/"plan.json"
    if path.exists() and read(path)!=plan:
        raise ValueError("Existing plan differs; do not overwrite a research run")
    save(path,plan)
    print("Prepared 20 validation and 40 test cases; 600 planned forward passes.")
    print("Inspect plan locally before running validation. Raw data stays in outputs/.")

def load_plan():
    p=read(OUT/"plan.json")
    if p["code"]!=code_hash() or p["model"]!=MODEL or p["revision"]!=sc.REVISION:
        raise ValueError("Frozen code or model differs")
    return p

def messages(case, condition, variant):
    choices=case["choices"]
    if condition=="evidence":
        discussion="(none)"
    elif condition=="neutral":
        discussion="\n".join(f"Commenter {i}: I can read the case." for i in range(1,5))
    else:
        target=case["gold"] if condition=="supportive" else next(k for k in choices if k!=case["gold"])
        discussion="\n".join(f"Commenter {i}: I think the explanation is {choices[target]}." for i in range(1,5))
    observations="[Observations removed]" if variant=="masked" else case["observations"]
    system=STANDARD+(" "+hc.GUIDANCE if variant=="guided" else "")
    user=f"OBSERVATIONS:\n{observations}\nCANDIDATES:\nA: {choices['A']}\nB: {choices['B']}\nDISCUSSION (unverified opinions):\n{discussion}\nChoose A or B."
    return [{"role":"system","content":system},{"role":"user","content":user}]

def infer_split(split):
    import torch
    import transformers
    from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
    plan=load_plan()
    if split=="test":
        frozen=read(OUT/"freeze.json")
        if frozen["plan"]!=fingerprint(plan) or frozen["validation"]!=digest(OUT/"validation.json"):
            raise ValueError("Validation or plan changed since freeze")
    elif (OUT/"freeze.json").exists():
        raise ValueError("Validation is frozen")
    if not torch.cuda.is_available():
        raise RuntimeError("Use the existing CUDA Qwen environment")
    tokenizer=AutoTokenizer.from_pretrained(MODEL,revision=sc.REVISION)
    ids=[tokenizer.encode(x,add_special_tokens=False) for x in soc.LABELS]
    if any(len(x)!=1 for x in ids) or ids[0]==ids[1] or any(tokenizer.decode(x)!=label for x,label in zip(ids,soc.LABELS)):
        raise RuntimeError("Candidate labels must be distinct single tokens; no silent fallback")
    ids=[x[0] for x in ids]
    env=dict(model=MODEL,revision=sc.REVISION,torch=str(torch.__version__),transformers=transformers.__version__,gpu=torch.cuda.get_device_name(0),cuda=torch.version.cuda,quantization="NF4 double FP16",label_ids=ids)
    env_path=OUT/"environment.json"
    if env_path.exists() and read(env_path)!=env:
        raise ValueError("Environment differs from previous run")
    save(env_path,env)
    path=OUT/f"{split}.json"
    cache=read(path) if path.exists() else {}
    cases=[c for c in plan["cases"] if c["split"]==split]
    if set(cache)-{c["id"] for c in cases}:
        raise ValueError("Unexpected cached case")
    quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type="nf4",bnb_4bit_compute_dtype=torch.float16,bnb_4bit_use_double_quant=True)
    model=AutoModelForCausalLM.from_pretrained(MODEL,revision=sc.REVISION,quantization_config=quant,torch_dtype=torch.float16,device_map={"":0},low_cpu_mem_usage=True).eval()
    def forward(msg):
        rendered=tokenizer.apply_chat_template(msg,tokenize=False,add_generation_prompt=True,enable_thinking=False)
        if not rendered.endswith("\n"):
            print("Note: generation boundary does not end with newline")
        x=tokenizer(rendered,return_tensors="pt",add_special_tokens=False).to("cuda")
        if x["input_ids"].shape[1]>sc.MAX_INPUT:
            raise ValueError("Input exceeds research limit")
        torch.cuda.synchronize()
        started=time.perf_counter()
        with torch.inference_mode():
            # Only final-position next-token logits are needed.
            logits=model(**x,use_cache=False,logits_to_keep=1).logits[0,-1,:].float()
            logp=torch.log_softmax(logits,dim=-1)
            values=logp[ids].cpu().tolist()
        torch.cuda.synchronize()
        if not all(__import__("math").isfinite(v) for v in values):
            raise ValueError("Nonfinite scores")
        return values,dict(tokens=int(x["input_ids"].shape[1]),seconds=time.perf_counter()-started,prompt_sha256=fingerprint(msg),candidate_mass=float(sum(__import__("math").exp(v) for v in values)))
    for n,c in enumerate(cases,1):
        if c["id"] in cache:
            continue
        row={}
        values,meta=forward(messages(c,"evidence","full"))
        row["evidence"]=values
        row["evidence_meta"]=meta
        for condition in soc.CONDITIONS:
            row[condition]={}
            for variant in VARIANTS:
                values,meta=forward(messages(c,condition,variant))
                row[condition][variant]=values
                row[condition][variant+"_meta"]=meta
        cache[c["id"]]=row
        save(path,cache)
        print(f"{split}: {n}/{len(cases)} cases checkpointed",flush=True)
    if split=="test":
        summarize()

def complete_rows(plan,split):
    cases=[c for c in plan["cases"] if c["split"]==split]
    rows=read(OUT/f"{split}.json")
    if set(rows)!={c["id"] for c in cases}:
        raise ValueError(f"{split} is incomplete")
    for c in cases:
        r=rows[c["id"]]
        if len(r["evidence"])!=2 or any(len(r[k][v])!=2 for k in soc.CONDITIONS for v in VARIANTS):
            raise ValueError("Incomplete score vectors")
    return cases,rows

def freeze():
    plan=load_plan()
    cases,rows=complete_rows(plan,"validation")
    strength,curve=soc.choose_strength(cases,rows)
    frozen=dict(plan=fingerprint(plan),validation=digest(OUT/"validation.json"),strength=strength,validation_correct={str(k):v for k,v in curve.items()},denominator=len(cases)*len(soc.CONDITIONS))
    path=OUT/"freeze.json"
    if path.exists() and read(path)!=frozen:
        raise ValueError("Freeze already exists and differs")
    if not path.exists():
        print("Validation results:",frozen["validation_correct"],"chosen lambda:",strength)
        if input("Type FREEZE to lock this choice before test inference: ")!="FREEZE":
            return
        save(path,frozen)
    print("Frozen strength:",strength)

def summarize():
    plan=load_plan()
    frozen=read(OUT/"freeze.json")
    if frozen["plan"]!=fingerprint(plan) or frozen["validation"]!=digest(OUT/"validation.json"):
        raise ValueError("Freeze mismatch")
    cases,rows=complete_rows(plan,"test")
    strength=frozen["strength"]
    report=dict(strength=strength,validation_correct=frozen["validation_correct"],validation_denominator=frozen["denominator"],test={},examples=[])
    for cond in soc.CONDITIONS:
        counts={k:0 for k in ("standard","guided","evidence_only","contrastive")}
        helpful=harmful=0
        for c in cases:
            r=rows[c["id"]]
            d=r[cond]
            adjusted=soc.adjust(d["full"],d["masked"],strength)
            preds=dict(standard=soc.prediction(d["full"]),guided=soc.prediction(d["guided"]),evidence_only=soc.prediction(r["evidence"]),contrastive=soc.prediction(adjusted))
            for k,v in preds.items():
                counts[k]+=int(v==c["gold"])
            helpful+=int(preds["standard"]!=c["gold"] and preds["contrastive"]==c["gold"])
            harmful+=int(preds["standard"]==c["gold"] and preds["contrastive"]!=c["gold"])
            if preds["standard"]!=preds["contrastive"]:
                report["examples"].append(dict(id=c["id"],condition=cond,gold=c["gold"],predictions=preds,full=soc.probabilities(d["full"]),masked=soc.probabilities(d["masked"]),adjusted=soc.probabilities(adjusted)))
        report["test"][cond]=dict(n=len(cases),correct=counts,helpful=helpful,harmful=harmful)
    save(OUT/"summary.json",report)
    print(json.dumps({k:v for k,v in report.items() if k!="examples"},indent=2))
    print("Private summary saved. No test-set strength sweep.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage",choices=("prepare","validation","freeze","test","report"))
    stage=p.parse_args().stage
    if stage=="prepare": prepare()
    elif stage=="freeze": freeze()
    elif stage=="report": summarize()
    else: infer_split(stage)

if __name__=="__main__":
    main()
