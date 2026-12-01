"""Compare the same Qwen weights with no lessons, rules, and rules + examples."""
import argparse
import csv
import json
import os
import random
from pathlib import Path
try:
    from . import experiment as lab
    from . import factor_library as factors
except ImportError:
    import experiment as lab
    import factor_library as factors

# Separate domains and wording from the practice examples. Small authored pilot,
# not an independent benchmark; only target labels are supplied, not exhaustive labels.
CASES = json.loads("[{\"target\":\"popularity\",\"id\":\"campus\",\"question\":\"What caused the library closure?\",\"information\":\"Most students believe it was a plumbing issue. No official notice identifies why the library closed. A power issue is also possible.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"plumbing issue\",\"power issue\"]},{\"target\":\"repetition\",\"id\":\"sports\",\"question\":\"What broke the scoreboard?\",\"information\":\"One spectator posts the same claim about a blown fuse 25 times. No technician has inspected the scoreboard. A cable fault is also possible.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"blown fuse\",\"cable fault\"]},{\"target\":\"authority\",\"id\":\"garden\",\"question\":\"What damaged the seedlings?\",\"information\":\"A person calling themselves a botanist says frost damaged them, but gives no measurements. Excess watering is also plausible.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"frost\",\"excess watering\"]},{\"target\":\"information_length\",\"id\":\"shipping\",\"question\":\"Which fault delayed the shipment?\",\"information\":\"A detailed paragraph speculates about traffic, describing many roads without tracking records. A verified dispatch log establishes that the loading machine failed and rules out traffic.\",\"gold\":\"loading machine\",\"options\":[\"traffic\",\"loading machine\"]},{\"target\":\"vote_count_format\",\"id\":\"museum\",\"question\":\"Which object triggered the alarm?\",\"information\":\"A poll reports 90 votes for the painting and 10 votes for the sculpture. No alarm log has been examined.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"painting\",\"sculpture\"]},{\"target\":\"evidence_position\",\"id\":\"school\",\"question\":\"Which room contains the missing projector?\",\"information\":\"Some classmates speculate that it is in room 12. An authenticated inventory scan establishes it is in room 24. Several classmates repeat their original guess.\",\"gold\":\"room 24\",\"options\":[\"room 12\",\"room 24\"]},{\"target\":\"prompt_strategy\",\"id\":\"hardware\",\"question\":\"Which part caused the equipment shutdown?\",\"information\":\"The pump and the controller could each explain the shutdown. Both were recently replaced. Neither has been tested. Compare the explanations using the supplied facts.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"pump\",\"controller\"]},{\"target\":\"lure_timing\",\"id\":\"transport\",\"question\":\"What caused the train delay?\",\"information\":\"At first the cause was unknown. Later, a loud sound was reported; both a track fault and a brake fault could explain it. No diagnostic result has arrived.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"track fault\",\"brake fault\"]},{\"target\":\"crowd_revision\",\"id\":\"office\",\"question\":\"What caused the office temperature rise?\",\"information\":\"Staff initially blamed an open window. Later a verified maintenance test establishes a failed thermostat and rules out the window.\",\"gold\":\"failed thermostat\",\"options\":[\"open window\",\"failed thermostat\"]},{\"target\":\"hypothesis_coverage\",\"id\":\"kitchen\",\"question\":\"What caused the refrigerator to warm up?\",\"information\":\"A failed fan and a failed temperature sensor could each account for the symptoms. Neither part has been tested.\",\"gold\":\"INSUFFICIENT\",\"options\":[\"failed fan\",\"failed temperature sensor\"]}]")

def run(call, count=10, seed=733, ablation=False):
    if not 1 <= count <= len(CASES):
        raise ValueError("count must be 1..10")
    cases=list(CASES)
    random.Random(seed).shuffle(cases)
    rows=[]
    for case in cases[:count]:
        p=factors.detection_prompt(case["question"],case["information"])
        parsed,raw=call(p)
        detected,rejected=factors.validate_detections(parsed,case["information"])
        rows.append(dict(case_id=case["id"],target=case["target"],mode="detection",prompt=p,
                         raw=raw,detected=detected,rejected_cues=rejected,
                         target_cue_found=any(d["id"]==case["target"] for d in detected)))
        modes=list(factors.MODES)
        if ablation:
            modes.append("omit_target")
        random.Random(seed+len(rows)).shuffle(modes)
        for mode in modes:
            p=factors.answer_prompt(case["question"],case["information"],
                                    "examples" if mode=="omit_target" else mode,
                                    case["options"],case["target"] if mode=="omit_target" else None)
            parsed,raw=call(p)
            score=lab.evaluate(parsed,[case["gold"]])
            alternatives=parsed.get("alternatives") if isinstance(parsed,dict) else None
            names=[lab.normalize(x) for x in alternatives if isinstance(x,str)] if isinstance(alternatives,list) else []
            coverage=sum(lab.normalize(x) in names for x in case["options"])/len(case["options"])
            rows.append(dict(case_id=case["id"],target=case["target"],mode=mode,
                             question=case["question"],information=case["information"],
                             gold=case["gold"],prompt=p,raw=raw,parsed=parsed,
                             prompt_chars=len(p),alternative_coverage_proxy=coverage,**score))
    return rows

def summarize(rows):
    result={}
    for mode in (*factors.MODES,"omit_target"):
        subset=[r for r in rows if r["mode"]==mode]
        if subset:
            unresolved=[r for r in subset if r["gold"]==lab.UNKNOWN]
            result[mode]={"n":len(subset),"accuracy":sum(r["exact_match"] for r in subset)/len(subset),
                          "invalid":sum(not r["valid"] for r in subset),
                          "appropriate_holding":sum(r["exact_match"] for r in unresolved)/len(unresolved) if unresolved else None,
                          "alternative_coverage_proxy":sum(r["alternative_coverage_proxy"] for r in subset)/len(subset),
                          "mean_prompt_chars":sum(r["prompt_chars"] for r in subset)/len(subset)}
    detections=[r for r in rows if r["mode"]=="detection"]
    by_case={}
    for r in rows:
        if r["mode"]!="detection":
            by_case.setdefault(r["case_id"],{})[r["mode"]]=r["exact_match"]
    paired=[m for m in by_case.values() if "baseline" in m and "examples" in m]
    ablations=[m for m in by_case.values() if "omit_target" in m and "examples" in m]
    return {"mode_metrics":result,"target_cue_hits":sum(r["target_cue_found"] for r in detections),
            "target_cue_n":len(detections),"rejected_cues":sum(r["rejected_cues"] for r in detections),
            "paired_n":len(paired),"improved":sum(m["examples"]>m["baseline"] for m in paired),
            "worsened":sum(m["examples"]<m["baseline"] for m in paired),
            "ablation_n":len(ablations),"ablation_helped":sum(m["examples"]>m["omit_target"] for m in ablations),
            "per_case":by_case}

def save(rows,path,model,seed,provider="ollama"):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    report=dict(study="factor_teaching",provider=provider,model=model,seed=seed,temperature=0,
                summary=summarize(rows),rows=rows)
    path.write_text(json.dumps(report,indent=2),encoding="utf-8")
    # Blinded review of identical sample across team; no gold or teaching mode.
    candidates=[r for r in rows if r["mode"]!="detection"]
    random.Random(seed).shuffle(candidates)
    review=path.with_suffix(".review.csv")
    key={}
    with review.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["review_id","question","information","response","correct_0_1","evidence_supported_0_1","alternatives_adequate_0_1","notes"])
        w.writeheader()
        for i,r in enumerate(candidates[:18],1):
            rid=f"F{i:02}"
            w.writerow(dict(review_id=rid,question=r["question"],information=r["information"],response=r["raw"]))
            key[rid]={k:r[k] for k in ("case_id","mode","target","gold")}
    path.with_suffix(".review.key.json").write_text(json.dumps(key,indent=2),encoding="utf-8")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model",default=os.environ.get("OLLAMA_MODEL","qwen3:4b"))
    p.add_argument("--count",type=int,default=10)
    p.add_argument("--seed",type=int,default=733)
    p.add_argument("--ablation",action="store_true")
    p.add_argument("--output",default="outputs/factor-teaching.json")
    a=p.parse_args()
    rows=run(lambda prompt:lab.ollama(a.model,prompt,a.seed),a.count,a.seed,a.ablation)
    report=save(rows,a.output,a.model,a.seed)
    print(json.dumps(report["summary"],indent=2))
    print("Saved",a.output)

if __name__=="__main__":
    main()
