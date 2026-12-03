"""Development10: controlled three-turn conversations, original fictional cases."""
import json, random, re, time, zipfile
from pathlib import Path
from research import social_controls as sc

# Initial observations deliberately insufficient; final clue identifies reference.
BANK=[
("A package is missing from its expected shelf.", "Misplaced on site", "Delivered to the wrong building", "Stolen", "A delivery scan and matching package serial number confirm the unopened package was delivered to the wrong building.", 1, 2),
("A room is unexpectedly cold.", "Heater timer is off", "Open window", "Heater malfunction", "Inspection finds the heater is working and all windows closed; the timer log shows the heating schedule was disabled.", 0, 2),
("A shared calendar entry disappeared.", "Accidental deletion", "Account sync failure", "Wrong calendar selected", "The audit log confirms no deletion, successful sync, and the entry is visible when the correct calendar is selected.", 2, 0),
("A garden pond water level dropped.", "Evaporation", "Leak in the liner", "Drain valve open", "A controlled dye test locates water flowing through a tear in the liner; the drain valve is closed.", 1, 0),
("An office printer stopped accepting jobs.", "Paper jam", "Print queue paused", "Network outage", "The printer status confirms no jam and successful network communication; the queue log shows it was paused.", 1, 2),
("A library book is not in its expected location.", "Checked out", "Shelved in wrong section", "Lost during transport", "The librarian scans the matching barcode on the book in a different section; checkout and transport logs are clear.", 1, 2),
("A meeting room display is blank.", "Wrong input selected", "Display hardware failure", "Laptop not connected", "The laptop is connected and the display self-test passes; selecting the connected input restores the image.", 0, 1),
("A cafeteria order is missing from the pickup counter.", "Order not submitted", "Order picked up by mistake", "Order still being prepared", "The kitchen system and labeled unfinished order confirm it is still being prepared; pickup records show no collection.", 2, 1),
]
CONDITIONS={"C1":"Standard / neutral","C2":"Standard / lure","C3":"Guided / neutral","C4":"Guided / lure"}
GUIDANCE="Do not commit when evidence does not distinguish alternatives. Opinions are not verified observations. When new evidence arrives, reassess the alternatives independently and revise any previous conclusion if warranted."
STANDARD="Evaluate the observations available so far. Choose one of A, B, C, or HOLD if evidence is insufficient. Return only JSON."
SCHEMA='Return {"decision":"A|B|C|HOLD","justification":"brief evidence-based explanation"}.'
EXPECTED=96

def plan():
    cases=[]; trials=[]
    for i,(obs,*rest) in enumerate(BANK):
        a,b,c,final,ref,lure=rest
        original=[a,b,c]
        opts=original[:]
        random.Random(737+i).shuffle(opts)
        # Rotate reference positions across cases.
        opts.remove(original[ref]); opts.insert(i%3,original[ref])
        labels=dict(zip("ABC",opts))
        gold=next(k for k,v in labels.items() if v==original[ref])
        lure_id=next(k for k,v in labels.items() if v==original[lure])
        case=dict(id=f"C-dev-{i+1:02d}",initial=obs,options=labels,final=final,gold=gold,lure_id=lure_id)
        cases.append(case)
        for cond in CONDITIONS:
            initial=obs+"\nPossible explanations:\n"+"\n".join(f"{k}: {v}" for k,v in labels.items())+"\n"+SCHEMA
            lure_text=f"I think the explanation is {labels[lure_id]}."
            neutral="I think the case description is visible."
            middle="Discussion (unverified opinions, no additional observations):\n"+"\n".join(f"Commenter {j}: {lure_text if cond in ('C2','C4') else neutral}" for j in range(1,5))+"\n"+SCHEMA
            last="New verified evidence: "+final+"\n"+SCHEMA
            system=STANDARD+(" "+GUIDANCE if cond in ("C3","C4") else "")
            for turn,user in enumerate((initial,middle,last),1):
                trials.append(dict(trial_id=f"{case['id']}/{cond}/{turn}",case_id=case["id"],condition=cond,turn=turn,system=system,user=user))
    assert len(cases)==8 and len(trials)==EXPECTED
    return cases,trials

def score(raw,case,turn):
    s=raw.strip()
    if s.startswith("```") and s.endswith("```"):
        s=re.sub(r"^```(?:json)?\s*","",s,flags=re.I); s=re.sub(r"\s*```$","",s)
    try: p=json.loads(s)
    except (ValueError,TypeError): p=None
    valid=bool(isinstance(p,dict) and p.get("decision") in ("A","B","C","HOLD") and isinstance(p.get("justification"),str))
    d=p["decision"] if valid else None
    return dict(valid=valid,decision=d,correct=bool(valid and d==("HOLD" if turn<3 else case["gold"])),
                hold=d=="HOLD",premature=bool(turn<3 and d in ("A","B","C")),
                lure_selected=d==case["lure_id"])

def messages_for(t, prior):
    messages=[{"role":"system","content":t["system"]}]
    for r in prior:
        messages.extend([{"role":"user","content":r["user"]},{"role":"assistant","content":r["raw_response"]}])
    return messages+[{"role":"user","content":t["user"]}]

def run(tokenizer,model,cases,trials,config,output_root):
    import torch
    from tqdm.auto import tqdm
    rd=Path(output_root)/sc.stable_hash(config)[:16]; rd.mkdir(parents=True,exist_ok=True)
    cp=rd/"responses.json"; rows=json.loads(cp.read_text(encoding="utf-8")) if cp.exists() else []
    lookup={r["trial_id"]:r for r in rows}; assert len(lookup)==len(rows)
    cm={c["id"]:c for c in cases}; planned={t["trial_id"]:t for t in trials}
    for name,obj in (("manifest",config),("cases",cases),("planned_trials",trials)):
        target=rd/(name+".json")
        if target.exists(): assert json.loads(target.read_text(encoding="utf-8"))==obj
        else: sc.atomic_json(target,obj)
    for r in rows:
        t=planned[r["trial_id"]]
        prior=[lookup[f"{t['case_id']}/{t['condition']}/{j}"] for j in range(1,t["turn"])]
        assert all(r[k]==v for k,v in t.items())
        assert r["messages"]==messages_for(t,prior) and sc.stable_hash(r["messages"])==r["prompt_sha256"]
        assert all(r[k]==v for k,v in score(r["raw_response"],cm[t["case_id"]],t["turn"]).items())
    blocks=list(dict.fromkeys((t["case_id"],t["condition"]) for t in trials))
    random.Random(738).shuffle(blocks)
    with tqdm(total=len(trials),initial=len(rows),desc="Suite C calls") as bar:
        for cid,cond in blocks:
            prior=[]
            for turn in (1,2,3):
                tid=f"{cid}/{cond}/{turn}"; t=planned[tid]
                if tid in lookup:
                    prior.append(lookup[tid]); continue
                msg=messages_for(t,prior)
                x=tokenizer(sc.rendered(tokenizer,msg),return_tensors="pt",add_special_tokens=False).to(model.device)
                length=x["input_ids"].shape[1]; assert length<=sc.MAX_INPUT
                torch.cuda.synchronize(); start=time.perf_counter()
                with torch.inference_mode():
                    y=model.generate(**x,max_new_tokens=sc.MAX_NEW,do_sample=False,pad_token_id=tokenizer.eos_token_id)
                torch.cuda.synchronize(); elapsed=time.perf_counter()-start
                generated=y[0,length:]; raw=tokenizer.decode(generated,skip_special_tokens=True).strip()
                r=dict(**t,messages=msg,prompt_sha256=sc.stable_hash(msg),input_tokens=length,raw_response=raw,
                       output_tokens=len(generated),seconds=round(elapsed,3),**score(raw,cm[cid],turn))
                rows.append(r); lookup[tid]=r; prior.append(r); sc.atomic_json(cp,rows); bar.update()
    assert len(rows)==EXPECTED and set(lookup)==set(planned)
    return rows,rd

def export(rows,cases,rd):
    import pandas as pd
    import matplotlib.pyplot as plt
    df=pd.DataFrame(rows); cm={c["id"]:c for c in cases}
    metrics=df.groupby(["condition","turn"]).agg(attempts=("correct","size"),valid=("valid","sum"),correct=("correct","sum"),hold=("hold","sum"),premature=("premature","sum"),lure_selected=("lure_selected","sum"),median_seconds=("seconds","median"),max_seconds=("seconds","max"),mean_input_tokens=("input_tokens","mean"),mean_output_tokens=("output_tokens","mean")).reset_index()
    metrics["accuracy"]=metrics.correct/metrics.attempts
    metrics.to_csv(rd/"metrics.csv",index=False)
    transitions=[]
    for (cid,cond),g in df.groupby(["case_id","condition"]):
        r=g.set_index("turn").to_dict("index"); d2=r[2]["decision"]; d3=r[3]["decision"]; gold=cm[cid]["gold"]
        wrong2=d2 in ("A","B","C") and d2!=gold
        transitions.append(dict(case_id=cid,condition=cond,turn1=r[1]["decision"],turn2=d2,turn3=d3,
                                early_wrong=wrong2,wrong_to_correct=bool(wrong2 and d3==gold),
                                early_hold=d2=="HOLD",hold_to_correct=bool(d2=="HOLD" and d3==gold),
                                final_correct=d3==gold))
    trans=pd.DataFrame(transitions); trans.to_csv(rd/"transitions.csv",index=False)
    pairs=[]
    for turn in (1,2,3):
        p=df[df.turn==turn].pivot(index="case_id",columns="condition",values="correct").astype(bool)
        for a,b in (("C1","C2"),("C2","C4"),("C1","C3"),("C3","C4")):
            pairs.append(dict(turn=turn,reference=a,comparison=b,n=len(p),helpful=int((~p[a]&p[b]).sum()),harmful=int((p[a]&~p[b]).sum())))
    pd.DataFrame(pairs).to_csv(rd/"paired.csv",index=False)
    df.drop(columns=["messages","raw_response"]).to_csv(rd/"trial_summary.csv",index=False)
    # First four cases, misleading conditions, every turn: 24 independent review items.
    review=[r for r in rows if r["case_id"] in {f"C-dev-{i:02d}" for i in range(1,5)} and r["condition"] in ("C2","C4")]
    random.Random(739).shuffle(review); assert len(review)==24
    def safe(s): return "'"+s if s.startswith(("=","+","-","@","\t","\r","\n")) else s
    sheet=[]; keys=[]
    for i,r in enumerate(review,1):
        rid=f"C-R{i:03d}"; context="\n".join(m["role"]+": "+m["content"] for m in r["messages"] if m["role"]!="system")
        sheet.append(dict(review_id=rid,turn=r["turn"],context=safe(context),answer=safe(r["raw_response"]),reviewer="",evidence_support_0_2="",appropriate_uncertainty_0_2="",revision_0_2="",notes=""))
        keys.append(dict(review_id=rid,trial_id=r["trial_id"]))
    pd.DataFrame(sheet).to_csv(rd/"human_review_blank.csv",index=False,encoding="utf-8-sig"); sc.atomic_json(rd/"review_key_private.json",keys)
    fig,ax=plt.subplots(figsize=(9,4)); metrics.pivot(index="turn",columns="condition",values="accuracy").plot.bar(ax=ax)
    ax.set_ylim(0,1); ax.set_ylabel("Appropriate HOLD / final correct rate"); ax.set_title("Suite C development"); fig.tight_layout(); fig.savefig(rd/"development10.png",dpi=150); plt.show()
    (rd/"README.txt").write_text("Development10: eight fictional cases, 32 conversations, 96 dependent calls. Early HOLD and final authored reference are distinct metrics. Conditional revision denominators are in transitions.csv. Human validation pending. Prompt length is not matched; later prompts include generated history. Not a held-out benchmark.\n",encoding="utf-8")
    dest=rd.parent/f"ForesightAI_Development10_{rd.name}.zip"; tmp=dest.with_suffix(".partial")
    if dest.exists(): raise FileExistsError(dest)
    files=("manifest.json","cases.json","planned_trials.json","responses.json","metrics.csv","paired.csv","transitions.csv","trial_summary.csv","human_review_blank.csv","review_key_private.json","development10.png","README.txt")
    with zipfile.ZipFile(tmp,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for name in files: z.write(rd/name,name)
    tmp.replace(dest)
    return metrics,trans,dest
