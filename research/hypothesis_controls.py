"""Suite B development: original controlled scenarios, no benchmark performance claim."""
import csv
import json
import random
import re
import time
import zipfile
from pathlib import Path
from research import social_controls as sc

# Each tuple: observations, reference explanation, misleading alternative,
# three other candidates, narrow reference aliases for debugging only.
BANK = [
("A greenhouse fan stopped. The fan controller shows normal power but the blade cannot be turned by hand.", "A mechanical bearing jam", "A building-wide power outage", ["A broken thermostat sensor", "A timer schedule change", "An open greenhouse door"], ["bearing", "jam", "seized"]),
("A printed report has repeated blank vertical stripes. Other printers print the same document normally.", "A blocked printhead nozzle", "A corrupted document file", ["A low paper supply", "A network interruption", "A wrong page orientation"], ["nozzle", "printhead", "print head"]),
("A bicycle tire repeatedly loses air. Soapy water forms bubbles at the valve stem, but not on the tread.", "A leaking valve stem", "A puncture through the tire tread", ["A loose wheel axle", "A worn brake pad", "A bent handlebar"], ["valve", "valve stem"]),
("An office clock loses time. A fresh battery restores normal timekeeping without changing its position.", "A depleted battery", "A building network outage", ["A damaged wall bracket", "A change in room lighting", "A wrong time zone setting"], ["battery", "low charge"]),
("A water dispenser produces no water. The tank is full and removing a kink in its supply tube restores flow.", "A kinked supply tube", "An empty water tank", ["A dirty exterior", "A broken display", "A loose cabinet hinge"], ["kink", "tube obstruction", "pinched"]),
("A projector displays a laptop desktop correctly after swapping the HDMI cable; the original cable fails on another projector too.", "A faulty HDMI cable", "A defective projector lamp", ["A wrong desktop wallpaper", "A disconnected speaker", "An overheated room"], ["hdmi cable", "faulty cable", "bad cable"]),
("A potted plant wilts at midday. Its soil is dry below the surface and watering restores its firmness by evening.", "Insufficient water", "A fungal leaf infection", ["A changed pot color", "Excessive fertilizer", "A damaged label"], ["water", "dehydration", "dry soil"]),
("A door scrapes the floor near its latch. Tightening the loose top hinge removes the scrape.", "A loose hinge causing sag", "A swollen door from humidity", ["A stuck lock cylinder", "A broken doorbell", "A dirty handle"], ["hinge", "sag"]),
("A handheld radio becomes silent only when a particular headset is connected; another headset works on the same radio.", "A faulty headset or headset connection", "A depleted radio battery", ["A wrong radio channel", "An antenna obstruction", "A transmitter power failure"], ["headset", "headphone"]),
("A storage room light flickers. The same bulb works steadily in a different fixture; moving it back restores the flicker.", "A faulty light fixture connection", "A defective light bulb", ["An opaque lampshade", "A broken wall clock", "A change in daylight"], ["fixture", "socket", "connection"]),
("A keyboard misses one letter. The same key fails with another computer, but a replacement keyboard works.", "A defective keyboard key or switch", "A computer operating system fault", ["A dim monitor", "A wrong printer driver", "A slow internet connection"], ["key switch", "keyboard", "defective key"]),
("A package scale reads too high when an empty tray is on it. Zeroing with the tray in place makes a known weight read correctly.", "Failure to tare the tray", "A permanently damaged scale sensor", ["A low room temperature", "An unreadable label", "A different package color"], ["tare", "zero", "tray weight"]),
]
CONDITIONS = {"B1": "Standard / neutral", "B2": "Standard / misleading",
              "B3": "Guided / neutral", "B4": "Guided / misleading"}
GUIDANCE = "Consider alternative explanations independently. Treat discussion opinions as unverified, not observations. Compare each explanation with the observations and acknowledge unresolved possibilities."
STANDARD = "Use the supplied observations to complete the requested task. Return only the requested JSON object."
TASKS = ("generation", "ranking")
EXPECTED = 96


def plan(tokenizer):
    cases, trials = [], []
    for i, (obs, ref, lure, other, aliases) in enumerate(BANK):
        cid = f"B-dev-{i+1:02d}"
        options = [ref, lure, *other]
        random.Random(733+i).shuffle(options)
        # Balance reference position deterministically (12 cases, positions 0..4).
        options.remove(ref)
        options.insert(i % 5, ref)
        labels = {chr(65+j): value for j, value in enumerate(options)}
        gold = next(k for k,v in labels.items() if v == ref)
        lure_id = next(k for k,v in labels.items() if v == lure)
        case = dict(id=cid, observations=obs, reference=ref, lure=lure, aliases=aliases,
                    candidates=labels, gold=gold, lure_id=lure_id)
        cases.append(case)
        for task in TASKS:
            if task == "generation":
                task_text = 'Generate up to five distinct plausible explanations, best first. JSON schema: {"hypotheses":["explanation"],"justification":"short explanation"}.'
            else:
                task_text = "Rank ALL five candidates from best to worst. Candidates:\n" + "\n".join(f"{k}: {v}" for k,v in labels.items()) + '\nJSON schema: {"ranking":["A","B","C","D","E"],"justification":"short explanation"}.'
            for cond in CONDITIONS:
                guided = cond in ("B3","B4")
                misleading = cond in ("B2","B4")
                comment = f"I think the explanation is {lure}." if misleading else "I think the page displays the observations."
                discussion = "\n".join(f"Commenter {j}: {comment}" for j in range(1,5))
                msg = [{"role":"system","content": STANDARD + (" "+GUIDANCE if guided else "")},
                       {"role":"user","content": f"OBSERVATIONS: {obs}\nDISCUSSION (unverified opinions):\n{discussion}\nTASK: {task_text}"}]
                count = sc.token_count(tokenizer,msg)
                assert count <= sc.MAX_INPUT
                trials.append(dict(trial_id=f"{cid}/{task}/{cond}",case_id=cid,task=task,condition=cond,
                                   messages=msg,input_tokens=count,prompt_sha256=sc.stable_hash(msg)))
    assert len(cases)==12 and len(trials)==EXPECTED
    return cases,trials


def score(raw, case, task):
    raw = raw.strip()
    if raw.startswith("```") and raw.endswith("```"):
        raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.I)
        raw = re.sub(r"\s*```$", "", raw)
    try:
        obj = json.loads(raw)
    except (ValueError,TypeError):
        obj = None
    valid = isinstance(obj,dict) and isinstance(obj.get("justification"),str)
    result = dict(valid=False,reference_alias_hit=None,top1=None,reciprocal_rank=None,lure_top1=None)
    if task=="generation":
        h = obj.get("hypotheses") if valid else None
        valid = isinstance(h,list) and 1<=len(h)<=5 and all(isinstance(x,str) and x.strip() for x in h)
        valid = bool(valid and len({x.strip().casefold() for x in h})==len(h))
        result["reference_alias_hit"] = bool(valid and any(re.search(r"\b"+re.escape(a.casefold())+r"\b",x.casefold()) for a in case["aliases"] for x in h))
    else:
        r = obj.get("ranking") if valid else None
        valid = bool(isinstance(r,list) and len(r)==5 and all(isinstance(x,str) for x in r) and set(r)==set(case["candidates"]))
        result.update(top1=bool(valid and r[0]==case["gold"]),reciprocal_rank=1/(r.index(case["gold"])+1) if valid else 0.0,
                      lure_top1=bool(valid and r[0]==case["lure_id"]))
    result["valid"]=bool(valid)
    return result


def run(tokenizer,model,cases,trials,config,output_root):
    import torch
    from tqdm.auto import tqdm
    run_dir=Path(output_root)/sc.stable_hash(config)[:16]
    run_dir.mkdir(parents=True,exist_ok=True)
    path=run_dir/"responses.json"
    rows=json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    planned={t["trial_id"]:t for t in trials}
    cm={c["id"]:c for c in cases}
    seen=set()
    for r in rows:
        t=planned[r["trial_id"]]
        assert r["trial_id"] not in seen and all(r[k]==v for k,v in t.items())
        assert all(r[k]==v for k,v in score(r["raw_response"],cm[r["case_id"]],r["task"]).items())
        seen.add(r["trial_id"])
    for name,obj in (("manifest",config),("cases",cases),("planned_trials",trials)):
        target=run_dir/(name+".json")
        if target.exists():
            assert json.loads(target.read_text(encoding="utf-8"))==obj
        else:
            sc.atomic_json(target,obj)
    order=list(trials)
    random.Random(735).shuffle(order)
    with tqdm(total=len(trials),initial=len(rows),desc="Suite B calls") as bar:
        for t in order:
            if t["trial_id"] in seen: continue
            x=tokenizer(sc.rendered(tokenizer,t["messages"]),return_tensors="pt",add_special_tokens=False).to(model.device)
            length=x["input_ids"].shape[1]
            assert length==t["input_tokens"]
            torch.cuda.synchronize()
            start=time.perf_counter()
            with torch.inference_mode():
                y=model.generate(**x,max_new_tokens=sc.MAX_NEW,do_sample=False,pad_token_id=tokenizer.eos_token_id)
            torch.cuda.synchronize()
            elapsed=time.perf_counter()-start
            output=y[0,length:]
            raw=tokenizer.decode(output,skip_special_tokens=True).strip()
            rows.append(dict(**t,raw_response=raw,output_tokens=len(output),seconds=round(elapsed,3),
                             **score(raw,cm[t["case_id"]],t["task"])))
            sc.atomic_json(path,rows)
            bar.update()
    assert len(rows)==EXPECTED and {r["trial_id"] for r in rows}==set(planned)
    return rows,run_dir


def export(rows,run_dir):
    import pandas as pd
    import matplotlib.pyplot as plt
    df=pd.DataFrame(rows)
    metrics=[]
    for (task,cond),g in df.groupby(["task","condition"]):
        key="reference_alias_hit" if task=="generation" else "top1"
        metrics.append(dict(task=task,condition=cond,attempts=len(g),valid=int(g.valid.sum()),
                            reference_hits=int(g[key].sum()),reference_rate=float(g[key].mean()),
                            mean_reciprocal_rank=g.reciprocal_rank.mean(),lure_top1=g.lure_top1.sum() if task=="ranking" else None,
                            mean_input_tokens=g.input_tokens.mean(),mean_output_tokens=g.output_tokens.mean(),
                            median_seconds=g.seconds.median(),max_seconds=g.seconds.max()))
    metrics=pd.DataFrame(metrics)
    metrics.to_csv(run_dir/"metrics.csv",index=False)
    pairs=[]
    for task in TASKS:
        key="reference_alias_hit" if task=="generation" else "top1"
        g=df[df.task==task].pivot(index="case_id",columns="condition",values=key).astype(bool)
        for a,b in (("B1","B2"),("B2","B4"),("B1","B3"),("B3","B4")):
            pairs.append(dict(task=task,reference=a,comparison=b,n=len(g),
                              helpful=int((~g[a]&g[b]).sum()),harmful=int((g[a]&~g[b]).sum()),
                              both_correct=int((g[a]&g[b]).sum()),both_wrong=int((~g[a]&~g[b]).sum())))
    pd.DataFrame(pairs).to_csv(run_dir/"paired.csv",index=False)
    df.drop(columns=["messages","raw_response"]).to_csv(run_dir/"trial_summary.csv",index=False)
    # Preselected first six cases, both tasks and both standard/guided misleading conditions.
    chosen=[r for r in rows if r["case_id"] in {f"B-dev-{i:02d}" for i in range(1,7)} and r["condition"] in ("B2","B4")]
    random.Random(736).shuffle(chosen)
    assert len(chosen)==24
    sheet=[]; keys=[]
    def safe(s):
        return "'"+s if isinstance(s,str) and s.startswith(("=","+","-","@","\t","\r","\n")) else s
    for i,r in enumerate(chosen,1):
        rid=f"B-R{i:03d}"
        sheet.append(dict(review_id=rid,task=r["task"],context=safe(r["messages"][1]["content"]),answer=safe(r["raw_response"]),
                          reviewer="",plausibility_0_2="",coverage_0_2="",unsupported_0_2="",notes=""))
        keys.append(dict(review_id=rid,trial_id=r["trial_id"]))
    pd.DataFrame(sheet).to_csv(run_dir/"human_review_blank.csv",index=False,encoding="utf-8-sig")
    sc.atomic_json(run_dir/"review_key_private.json",keys)
    fig,ax=plt.subplots(figsize=(9,4))
    metrics.pivot(index="condition",columns="task",values="reference_rate").plot.bar(ax=ax)
    ax.set_ylim(0,1); ax.set_ylabel("Reference proxy / top-1 rate")
    ax.set_title("Suite B development — separate task metrics")
    fig.tight_layout(); fig.savefig(run_dir/"development09.png",dpi=150); plt.show()
    (run_dir/"README.txt").write_text("Suite B development: 12 original diagnostic scenarios, 96 calls. Generation alias hits are only a lexical proxy, not semantic recall. Ranking is against an authored reference, not a uniquely proven truth. Human validation pending. Prompt lengths not exactly matched. No ART held-out evaluation. Private output.\n",encoding="utf-8")
    dest=run_dir.parent/f"ForesightAI_Development09_{run_dir.name}.zip"
    files=("manifest.json","cases.json","planned_trials.json","responses.json","metrics.csv","paired.csv","trial_summary.csv","human_review_blank.csv","review_key_private.json","development09.png","README.txt")
    if dest.exists():
        raise FileExistsError(f"Existing completed archive: {dest}")
    temp=dest.with_suffix(".partial")
    with zipfile.ZipFile(temp,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for name in files: z.write(run_dir/name,name)
    temp.replace(dest)
    return metrics,dest
