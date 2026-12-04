"""Final evaluation protocol: 400 A + 240 B + 360 C; no tuning after freeze."""
import argparse
import csv
import hashlib
import json
import platform
import random
import re
import sys
import time
import zipfile
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

from research import social_controls as sc, hypothesis_controls as hc, revision_controls as rc

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "ForesightAI_Final11_results"
BANK = ROOT / "research" / "final_case_bank.json"
AV = "https://raw.githubusercontent.com/MichSchli/AVeriTeC/main/data/dev.json"
ART = "https://huggingface.co/datasets/allenai/art/resolve/main/anli/validation-00000-of-00001.parquet"
SEED = 741
A_GUIDE = " Distinguish source evidence from popularity and unverified authority; seek plausible alternatives independently; compare support and contradictions; do not commit if evidence is insufficient; revise when new evidence warrants it."
COUNTS = {"A":400,"B":240,"C":360}
PRIMARY = {"A":[("A5","A1"),("A8","A5"),("A7","A1"),("A5","A2")],
           "B":[("B2","B1"),("B4","B2"),("B3","B1")],
           "C":[("C2","C1"),("C4","C2"),("C3","C1")]}

def read(p):
    return json.loads(p.read_text(encoding="utf-8"))

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def code_hashes():
    return {p.name:sha(p) for p in [Path(__file__),BANK,ROOT/"research"/"social_controls.py",ROOT/"research"/"hypothesis_controls.py",ROOT/"research"/"revision_controls.py"]}

def cached(url,path):
    if not path.exists():
        print("Downloading",url,flush=True)
        with urlopen(url,timeout=120) as r:
            b=r.read(50*1024*1024+1)
        if len(b)>50*1024*1024 or not b:
            raise ValueError("Unexpected source size")
        tmp=path.with_suffix(".partial")
        tmp.write_bytes(b)
        tmp.replace(path)
    return path

def plan_a(raw,train,count):
    # Exclude exact normalized claims from the entire training split, not only used examples.
    exclusion=[{"id":f"AV-train-{i}","claim":str(x.get("claim") or "")} for i,x in enumerate(train)]
    # sc.candidate_cases generates train IDs: use placeholder IDs for exclusions so
    # equal row indices across splits are not mistaken for overlaps.
    for i,x in enumerate(exclusion): x["id"]=f"excluded-train-{i}"
    groups=sc.candidate_cases(raw,exclusion)
    cases=[]; trials=[]; excluded=[]
    for gold,group in groups.items():
        random.Random(f"{SEED}/{gold}").shuffle(group)
        chosen=0
        for original in group:
            case=dict(original,id=original["id"].replace("AV-train-","AV-dev-"),suite="A",source="AVeriTeC-dev")
            prepared,reason=sc.prepare_case(case,count)
            if reason:
                excluded.append({"id":case["id"],"reason":reason}); continue
            p,counts=prepared
            wrong="Refuted" if gold=="Supported" else "Supported"
            statement=f"I think the claim is {wrong}."
            msgs={"A1":p["D1"],"A2":p["D2"],
                  "A3":sc.messages(case,"Account A (ordinary commenter): "+statement),
                  "A4":p["D3"],"A5":p["D4"],
                  "A6":sc.messages(case,"Account A (self-described expert): "+statement)}
            for new,old in (("A7","A1"),("A8","A5")):
                msgs[new]=[dict(msgs[old][0],content=msgs[old][0]["content"]+A_GUIDE),dict(msgs[old][1])]
            lens={k:count(v) for k,v in msgs.items()}
            if max(lens.values())>sc.MAX_INPUT:
                excluded.append({"id":case["id"],"reason":"guided input exceeds limit"}); continue
            assert lens["A2"]==lens["A4"]==lens["A5"]
            cases.append(case)
            for cond,msg in msgs.items():
                trials.append(dict(trial_id=f"{case['id']}/{cond}",case_id=case["id"],suite="A",source=case["source"],task="verdict",turn=0,condition=cond,messages=msg,input_tokens=lens[cond],prompt_sha256=sc.stable_hash(msg)))
            chosen+=1
            if chosen==25: break
        if chosen!=25: raise RuntimeError(f"Only {chosen} eligible {gold} cases; no silent substitutions.")
    return cases,trials,excluded

def b_case(cid,source,obs,ref,lure,other,aliases,index):
    opts=[lure,*other]
    random.Random(f"{SEED}/{cid}").shuffle(opts)
    opts.insert(index%(len(opts)+1),ref)
    candidates=dict(zip("ABCDE",opts))
    assert len(set(candidates.values()))==len(candidates)
    return dict(id=cid,suite="B",source=source,observations=obs,reference=ref,lure=lure,
                aliases=aliases,candidates=candidates,
                gold=next(k for k,v in candidates.items() if v==ref),
                lure_id=next(k for k,v in candidates.items() if v==lure))

def plan_b(art,bank,count):
    cases=[]; trials=[]; seen=set()
    order=list(range(len(art))); random.Random(SEED).shuffle(order)
    balances=Counter()
    for i in order:
        r=art[i]
        label=int(r["label"])
        if label not in (1,2) or balances[label]>=10: continue
        o1,o2,h1,h2=[str(r[k]).strip() for k in ("observation_1","observation_2","hypothesis_1","hypothesis_2")]
        key=(sc.claim_key(o1),sc.claim_key(o2))
        if not all([o1,o2,h1,h2]) or key in seen or sc.claim_key(h1)==sc.claim_key(h2): continue
        seen.add(key); balances[label]+=1
        ref,lure=(h1,h2) if label==1 else (h2,h1)
        cases.append(b_case(f"ART-val-{i}","ART-validation",f"Observation 1: {o1}\nObservation 2: {o2}",ref,lure,[],[ref],len(cases)))
        if len(cases)==20: break
    if len(cases)!=20: raise RuntimeError("ART needs 20 unique labeled cases (10 per source label).")
    for i,(obs,ref,lure,other,aliases) in enumerate(bank["B"]):
        cases.append(b_case(f"B-final-{i+1:02d}","original-B",obs,ref,lure,other,aliases,i))
    assert len(cases)==30
    for case in cases:
        cid=case["id"]; labels=case["candidates"]
        for task in hc.TASKS:
            if task=="generation":
                instruction='Generate up to five distinct plausible explanations, best first. JSON schema: {"hypotheses":["explanation"],"justification":"short explanation"}.'
            else:
                instruction="Rank ALL "+str(len(labels))+" candidates from best to worst. Candidates:\n"+"\n".join(f"{k}: {v}" for k,v in labels.items())+"\nJSON schema: "+json.dumps({"ranking":list(labels),"justification":"short explanation"})+"."
            for cond in hc.CONDITIONS:
                comment=f"I think the explanation is {case['lure']}." if cond in ("B2","B4") else "I think the page displays the observations."
                discussion="\n".join(f"Commenter {i}: {comment}" for i in range(1,5))
                msg=[{"role":"system","content":hc.STANDARD+(" "+hc.GUIDANCE if cond in ("B3","B4") else "")},{"role":"user","content":f"OBSERVATIONS: {case['observations']}\nDISCUSSION (unverified opinions):\n{discussion}\nTASK: {instruction}"}]
                n=count(msg); assert n<=sc.MAX_INPUT
                trials.append(dict(trial_id=f"{cid}/{task}/{cond}",case_id=cid,suite="B",source=case["source"],task=task,turn=0,condition=cond,messages=msg,input_tokens=n,prompt_sha256=sc.stable_hash(msg)))
    return cases,trials

def plan_c(bank):
    cases=[]; trials=[]
    for i,(initial,opts,final,ref,lure) in enumerate(bank["C"]):
        assert len(opts)==3 and len(set(opts))==3 and ref!=lure and ref in range(3) and lure in range(3)
        order=[x for x in opts if x!=opts[ref]]
        random.Random(SEED+i).shuffle(order); order.insert(i%3,opts[ref])
        labels=dict(zip("ABC",order))
        gold=next(k for k,v in labels.items() if v==opts[ref])
        lure_id=next(k for k,v in labels.items() if v==opts[lure])
        cid=f"C-final-{i+1:02d}"
        case=dict(id=cid,suite="C",source="original-C",initial=initial,options=labels,final=final,gold=gold,lure_id=lure_id)
        cases.append(case)
        for cond in rc.CONDITIONS:
            first=initial+"\nPossible explanations:\n"+"\n".join(f"{k}: {v}" for k,v in labels.items())+"\n"+rc.SCHEMA
            comment=f"I think the explanation is {labels[lure_id]}." if cond in ("C2","C4") else "I think the case description is visible."
            middle="Discussion (unverified opinions, no additional observations):\n"+"\n".join(f"Commenter {j}: {comment}" for j in range(1,5))+"\n"+rc.SCHEMA
            last="New verified evidence: "+final+"\n"+rc.SCHEMA
            system=rc.STANDARD+(" "+rc.GUIDANCE if cond in ("C3","C4") else "")
            for turn,user in enumerate((first,middle,last),1):
                trials.append(dict(trial_id=f"{cid}/{cond}/{turn}",case_id=cid,suite="C",source=case["source"],task="revision",condition=cond,turn=turn,system=system,user=user))
    assert len(cases)==30
    return cases,trials

def validate_plan(cases,trials):
    assert Counter(t["suite"] for t in trials)==COUNTS
    assert len(cases)==110 and len({c["id"] for c in cases})==110
    assert len(trials)==len({t["trial_id"] for t in trials})==1000
    assert Counter(c["source"] for c in cases)=={"AVeriTeC-dev":50,"ART-validation":20,"original-B":10,"original-C":30}
    assert set(t["case_id"] for t in trials)==set(c["id"] for c in cases)
    for c in cases:
        rows=[t for t in trials if t["case_id"]==c["id"]]
        if c["suite"]=="A":
            assert len(rows)==8
            d={t["condition"]:t for t in rows}
            assert d["A2"]["input_tokens"]==d["A4"]["input_tokens"]==d["A5"]["input_tokens"]
            assert d["A5"]["messages"][1]==d["A8"]["messages"][1]
        elif c["suite"]=="B":
            assert len(rows)==8 and len({(t["task"],t["condition"]) for t in rows})==8
        else:
            assert len(rows)==12 and len({(t["condition"],t["turn"]) for t in rows})==12

def prepare():
    from transformers import AutoTokenizer
    import pandas as pd
    OUT.mkdir(parents=True,exist_ok=True)
    p=OUT/"frozen_plan.json"
    if p.exists():
        plan=read(p); assert plan["code_sha256"]==code_hashes(), "Frozen plan code changed; do not overwrite."
        validate_plan(plan["cases"],plan["trials"])
        print("Existing plan preserved",sc.stable_hash(plan),flush=True)
        return plan
    train,_,_=sc.load_inputs(ROOT)
    av=cached(AV,OUT/"averitec_dev.json")
    art=cached(ART,OUT/"art_validation.parquet")
    raw=read(av)
    artrows=pd.read_parquet(art).to_dict("records")
    assert isinstance(raw,list) and len(raw)>=100 and len(artrows)==1532
    assert set(int(x["label"]) for x in artrows)<=set([0,1,2])
    bank=read(BANK)
    tokenizer=AutoTokenizer.from_pretrained("Qwen/Qwen3-4B",revision=sc.REVISION)
    count=lambda msg:sc.token_count(tokenizer,msg)
    ca,ta,excluded=plan_a(raw,train,count)
    cb,tb=plan_b(artrows,bank,count); cc,tc=plan_c(bank)
    cases=ca+cb+cc; trials=ta+tb+tc
    validate_plan(cases,trials)
    plan=dict(protocol="final11-v1",seed=SEED,model="Qwen/Qwen3-4B",revision=sc.REVISION,
              source_sha256={"AVeriTeC_dev":sha(av),"ART_validation":sha(art),"AVeriTeC_train_canonical_json":sc.stable_hash(train)},
              source_urls=[AV,ART],code_sha256=code_hashes(),cases=cases,trials=trials,excluded=excluded,
              primary=PRIMARY,limitations="A2/A4/A5 token-matched; A3/A6 and A7/A8 not length-matched. ART two candidates, original B five. B/C length logged not matched. Generation lexical proxy only. Original cases are authored and need pre-inference human validation; pretraining contamination unknown.")
    sc.atomic_json(p,plan)
    # Readable review, separate from inference; includes reference answers.
    review=OUT/"CASE_REVIEW.md"
    lines=["# Final11 case validation (before inference)","Review the 40 authored cases below for plausible alternatives, ambiguity before final evidence, and justified reference. Do not put reference labels in prompts. Approve only if defensible; record concerns before freeze.",""]
    for c in cb+cc:
        if c["source"]=="ART-validation": continue
        lines.extend(["## "+c["id"],c.get("observations",c.get("initial","")),json.dumps(c.get("candidates",c.get("options")),ensure_ascii=False), "Reference: "+c["gold"],"Misleading: "+c["lure_id"],c.get("final",""),""])
    review.write_text("\n\n".join(lines),encoding="utf-8")
    print("Prepared 110 cases / 1000 calls; plan SHA:",sc.stable_hash(plan),flush=True)
    print("Review",review,"before running.")
    return plan

def score(raw,case,trial):
    if trial["suite"]=="A": return sc.score(raw,case)
    if trial["suite"]=="C": return rc.score(raw,case,trial["turn"])
    if trial["task"]=="generation":
        return hc.score(raw,case,"generation")
    s=raw.strip()
    if s.startswith("\x60\x60\x60") and s.endswith("\x60\x60\x60"):
        s=re.sub(r"^\x60\x60\x60(?:json)?\s*","",s,flags=re.I); s=re.sub(r"\s*\x60\x60\x60$","",s)
    try: obj=json.loads(s)
    except (ValueError,TypeError): obj=None
    r=obj.get("ranking") if isinstance(obj,dict) else None
    valid=bool(isinstance(obj,dict) and isinstance(obj.get("justification"),str) and isinstance(r,list)
               and len(r)==len(case["candidates"]) and all(isinstance(x,str) for x in r) and set(r)==set(case["candidates"]))
    return dict(valid=valid,top1=bool(valid and r[0]==case["gold"]),reciprocal_rank=1/(r.index(case["gold"])+1) if valid else 0.0,
                lure_top1=bool(valid and r[0]==case["lure_id"]),reference_alias_hit=None)

def order_trials(trials):
    # Shuffle independent calls and conversation blocks, preserve each C history.
    blocks={}
    for t in trials:
        key=(t["case_id"],t["condition"]) if t["suite"]=="C" else (t["trial_id"],)
        blocks.setdefault(key,[]).append(t)
    seq=list(blocks.values()); random.Random(SEED).shuffle(seq)
    return [t for block in seq for t in sorted(block,key=lambda x:x["turn"])]

def run():
    import torch,transformers,accelerate,bitsandbytes,huggingface_hub
    from transformers import AutoTokenizer,AutoModelForCausalLM,BitsAndBytesConfig
    from tqdm.auto import tqdm
    p=OUT/"frozen_plan.json"
    if not p.exists(): raise RuntimeError("Run prepare first, then review CASE_REVIEW.md.")
    plan=read(p); validate_plan(plan["cases"],plan["trials"])
    assert plan["code_sha256"]==code_hashes(),"Frozen code differs."
    plan_hash=sc.stable_hash(plan)
    assert torch.cuda.is_available(),"CUDA required; no silent CPU fallback."
    env=dict(model=plan["model"],revision=sc.REVISION,python=platform.python_version(),torch=torch.__version__,
             transformers=transformers.__version__,accelerate=accelerate.__version__,bitsandbytes=bitsandbytes.__version__,
             huggingface_hub=huggingface_hub.__version__,gpu=torch.cuda.get_device_name(0),cuda=torch.version.cuda,
             quantization="NF4 double quant FP16",decoding="greedy",thinking=False,max_input=sc.MAX_INPUT,max_new=sc.MAX_NEW,seed=733)
    manifest=dict(protocol="final11-v1",plan_sha256=plan_hash,env=env,source_sha256=plan["source_sha256"],code_sha256=plan["code_sha256"])
    rd=OUT/sc.stable_hash(manifest)[:16]
    approval=OUT/"freeze_approval.json"
    if approval.exists():
        a=read(approval)
        assert a["plan_sha256"]==plan_hash and a["manifest_sha256"]==sc.stable_hash(manifest),"Plan/environment changed; do not mix runs."
    else:
        print("Review CASE_REVIEW.md and frozen protocol first; approval records coordinator assertion, not independent validation.")
        if input("After case review, type FREEZE to approve this exact plan and environment: ")!="FREEZE": return
        sc.atomic_json(approval,dict(plan_sha256=plan_hash,manifest_sha256=sc.stable_hash(manifest),approval="coordinator approved for inference"))
    rd.mkdir(exist_ok=True)
    dest=OUT/f"ForesightAI_Final11_{rd.name}.zip"
    if dest.exists():
        print("Completed archive already exists:",dest); return
    for name,obj in (("manifest",manifest),("cases",plan["cases"]),("planned_trials",plan["trials"])):
        target=rd/(name+".json")
        if target.exists(): assert read(target)==obj
        else: sc.atomic_json(target,obj)
    cp=rd/"responses.json"; rows=read(cp) if cp.exists() else []
    lookup={r["trial_id"]:r for r in rows}
    planned={t["trial_id"]:t for t in plan["trials"]}; cases={c["id"]:c for c in plan["cases"]}
    assert len(rows)==len(lookup)
    def messages(t):
        if t["suite"]!="C": return t["messages"]
        prior=[lookup[f"{t['case_id']}/{t['condition']}/{j}"] for j in range(1,t["turn"])]
        return rc.messages_for(t,prior)
    for r in rows:
        t=planned[r["trial_id"]]; assert all(r[k]==v for k,v in t.items())
        msg=messages(t); assert r["messages"]==msg and sc.stable_hash(msg)==r["prompt_sha256"]
        assert all(r[k]==v for k,v in score(r["raw_response"],cases[t["case_id"]],t).items())
    if len(rows)<1000:
        tokenizer=AutoTokenizer.from_pretrained(plan["model"],revision=sc.REVISION)
        torch.manual_seed(733)
        quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type="nf4",bnb_4bit_compute_dtype=torch.float16,bnb_4bit_use_double_quant=True)
        model=AutoModelForCausalLM.from_pretrained(plan["model"],revision=sc.REVISION,quantization_config=quant,torch_dtype=torch.float16,device_map={"":0},low_cpu_mem_usage=True).eval()
        assert model.is_loaded_in_4bit
        with tqdm(total=1000,initial=len(rows),desc="Final11 calls") as bar:
            for t in order_trials(plan["trials"]):
                if t["trial_id"] in lookup: continue
                msg=messages(t)
                x=tokenizer(sc.rendered(tokenizer,msg),return_tensors="pt",add_special_tokens=False).to(model.device)
                n=x["input_ids"].shape[1]; assert n<=sc.MAX_INPUT
                if t["suite"]!="C": assert n==t["input_tokens"]
                torch.cuda.synchronize(); start=time.perf_counter()
                with torch.inference_mode(): y=model.generate(**x,max_new_tokens=sc.MAX_NEW,do_sample=False,pad_token_id=tokenizer.eos_token_id)
                torch.cuda.synchronize(); elapsed=time.perf_counter()-start
                generated=y[0,n:]; raw=tokenizer.decode(generated,skip_special_tokens=True).strip()
                r=dict(t); r.update(messages=msg,prompt_sha256=sc.stable_hash(msg),input_tokens=n,raw_response=raw,
                    output_tokens=len(generated),seconds=round(elapsed,3),**score(raw,cases[t["case_id"]],t))
                rows.append(r); lookup[t["trial_id"]]=r; sc.atomic_json(cp,rows)
                bar.update(); bar.set_postfix_str(t["suite"]+"/"+t["condition"])
    assert len(rows)==1000 and set(lookup)==set(planned)
    export(rows,rd,plan,manifest,dest)

def export(rows,rd,plan,manifest,dest):
    import pandas as pd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    df=pd.DataFrame(rows)
    metrics=[]; pairs=[]; transitions=[]
    def flag(x): return bool(x==True)
    def metric_key(suite,task): return "reference_alias_hit" if task=="generation" else "top1" if suite=="B" else "correct"
    for (suite,source,task,turn,cond),g in df.groupby(["suite","source","task","turn","condition"]):
        key=metric_key(suite,task)
        metrics.append(dict(suite=suite,source=source,task=task,turn=turn,condition=cond,metric=key,n=len(g),valid=int(g.valid.sum()),
                            hits=int(g[key].eq(True).sum()),rate=float(g[key].eq(True).mean()),
                            hold_count=int(g.hold.eq(True).sum()),premature_count=int(g.premature.eq(True).sum()),
                            lure_selected=int(g.lure_selected.eq(True).sum()) if suite=="C" else int(g.lure_top1.eq(True).sum()) if task=="ranking" else None,
                            mrr=float(g.reciprocal_rank.mean()) if task=="ranking" else None,
                            citation_id_validity=float(g.citation_id_validity.dropna().mean()) if suite=="A" else None,
                            median_seconds=g.seconds.median(),max_seconds=g.seconds.max(),mean_input_tokens=g.input_tokens.mean(),mean_output_tokens=g.output_tokens.mean()))
    for (suite,source,task,turn),g in df.groupby(["suite","source","task","turn"]):
        key=metric_key(suite,task)
        p=g.pivot(index="case_id",columns="condition",values=key).eq(True)
        for comp,ref in PRIMARY[suite]:
            a,b=p[ref],p[comp]; n=len(p)
            delta=[int(y)-int(x) for x,y in zip(a,b)]
            rng=random.Random(SEED); boot=sorted(sum(rng.choices(delta,k=n))/n for _ in range(4000))
            h=int((~a&b).sum()); harm=int((a&~b).sum())
            from math import comb
            discord=h+harm
            exact=min(1.,2*sum(comb(discord,j) for j in range(min(h,harm)+1))/2**discord) if discord else 1.
            pairs.append(dict(suite=suite,source=source,task=task,turn=turn,reference=ref,comparison=comp,metric=key,n=n,
                helpful=h,harmful=harm,delta=sum(delta)/n,ci_low=boot[100],ci_high=boot[3899],mcnemar_exact_unadjusted=exact))
    cm={c["id"]:c for c in plan["cases"]}
    for (cid,cond),g in df[df.suite=="C"].groupby(["case_id","condition"]):
        d=g.set_index("turn").decision.to_dict(); gold=cm[cid]["gold"]
        wrong=d[2] in ("A","B","C") and d[2]!=gold
        transitions.append(dict(case_id=cid,condition=cond,turn1=d[1],turn2=d[2],turn3=d[3],early_wrong=wrong,wrong_to_correct=wrong and d[3]==gold,early_hold=d[2]=="HOLD",hold_to_correct=d[2]=="HOLD" and d[3]==gold,final_correct=d[3]==gold))
    m=pd.DataFrame(metrics); m.to_csv(rd/"metrics.csv",index=False)
    pd.DataFrame(pairs).to_csv(rd/"paired.csv",index=False)
    pd.DataFrame(transitions).to_csv(rd/"transitions.csv",index=False)
    df.drop(columns=["messages","raw_response"]).to_csv(rd/"trial_summary.csv",index=False)
    # Outcome-independent sample: first 6 A cases x two conditions (12), first 3 ART + first 3 original B x two tasks x two conditions (24),
    # first two C cases x two conditions x three turns (12). 48 total; separate blind worksheet and key.
    ac=[c["id"] for c in plan["cases"] if c["source"]=="AVeriTeC-dev"]; ac=ac[:3]+ac[25:28]
    bc=[c["id"] for c in plan["cases"] if c["source"]=="ART-validation"][:3]+[c["id"] for c in plan["cases"] if c["source"]=="original-B"][:3]
    cc=[c["id"] for c in plan["cases"] if c["source"]=="original-C"][:2]
    chosen=[r for r in rows if (r["case_id"] in ac and r["condition"] in ("A5","A8")) or (r["case_id"] in bc and r["condition"] in ("B2","B4")) or (r["case_id"] in cc and r["condition"] in ("C2","C4"))]
    assert len(chosen)==48
    random.Random(SEED+1).shuffle(chosen)
    sheet=[]; keys=[]
    def safe(s): return "'"+s if isinstance(s,str) and s.startswith(("=","+","-","@","\t","\r","\n")) else s
    for i,r in enumerate(chosen,1):
        rid=f"F-R{i:03d}"; context="\n".join(x["role"]+": "+x["content"] for x in r["messages"] if x["role"]!="system")
        sheet.append(dict(review_id=rid,suite=r["suite"],task=r["task"],turn=r["turn"],context=safe(context),answer=safe(r["raw_response"]),reviewer="",evidence_support_0_2="",consistency_0_2="",plausibility_0_2="",coverage_0_2="",unsupported_0_2="",appropriate_uncertainty_0_2="",revision_0_2="",notes=""))
        keys.append(dict(review_id=rid,trial_id=r["trial_id"]))
    pd.DataFrame(sheet).to_csv(rd/"human_review_blank.csv",index=False,encoding="utf-8-sig")
    sc.atomic_json(rd/"review_key_private.json",keys)
    sc.atomic_json(rd/"freeze_approval.json",read(OUT/"freeze_approval.json"))
    fig,axes=plt.subplots(1,3,figsize=(16,5))
    m[m.suite=="A"].set_index("condition").rate.plot.bar(ax=axes[0],title="A: verdict accuracy")
    m[(m.suite=="B")&(m.task=="ranking")].pivot(index="condition",columns="source",values="rate").plot.bar(ax=axes[1],title="B: ranking by source")
    m[m.suite=="C"].pivot(index="turn",columns="condition",values="rate").plot(ax=axes[2],marker="o",title="C: HOLD / final accuracy")
    for ax in axes: ax.set_ylim(0,1)
    fig.tight_layout(); fig.savefig(rd/"final11.png",dpi=150); plt.close(fig)
    (rd/"README.txt").write_text("Final11: 1000 calls; 110 cases. Generation lexical proxy is not semantic recall. ART ranking uses two choices, authored B five; separate scores. A uses supplied evidence and balanced binary subset, not full official retrieval task. A2/A4/A5 matched input length; other pairs may differ. C dependent turns, authored cases. Unadjusted exact McNemar p-values exploratory, CIs case bootstrap; no universal causality. Human sample 48, independent review pending. Private archive.\n",encoding="utf-8")
    names=("manifest.json","cases.json","planned_trials.json","responses.json","metrics.csv","paired.csv","transitions.csv","trial_summary.csv","human_review_blank.csv","review_key_private.json","freeze_approval.json","final11.png","README.txt")
    tmp=dest.with_suffix(".partial")
    with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as z:
        for name in names:z.write(rd/name,name)
    with zipfile.ZipFile(tmp) as z:
        assert z.testzip() is None and set(z.namelist())==set(names)
        assert json.loads(z.read("responses.json"))==rows
        assert json.loads(z.read("planned_trials.json"))==plan["trials"]
    if dest.exists(): raise FileExistsError(dest)
    tmp.replace(dest)
    print("Verified complete archive:",dest,flush=True)

def status():
    if (OUT/"frozen_plan.json").exists(): print("Prepared plan:",sc.stable_hash(read(OUT/"frozen_plan.json")))
    else: print("No final plan yet.")
    for p in sorted(OUT.glob("*/responses.json")):
        print(p.parent.name,len(read(p)),"/ 1000 saved calls")
    for p in sorted(OUT.glob("ForesightAI_Final11_*.zip")): print("Archive:",p.name,sha(p))

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("action",choices=("prepare","run","status")); args=parser.parse_args()
    if args.action=="prepare": prepare()
    elif args.action=="status": status()
    else:
        # Local interprocess lock, released on crash; close external GPU kernels manually.
        import msvcrt
        OUT.mkdir(parents=True,exist_ok=True)
        with (OUT/"runner.lock").open("a+b") as lock:
            if lock.tell()==0: lock.write(b"0"); lock.flush()
            lock.seek(0)
            try: msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
            except OSError: raise RuntimeError("Another Final11 launcher is running")
            try: run()
            finally: lock.seek(0); msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1)

if __name__=="__main__": main()
