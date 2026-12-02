"""Development 05: test a single consistency instruction against a length-matched control."""
import hashlib
import json
import zipfile
from pathlib import Path

from research import social_controls as sc

SOURCE_ID = "ff321568bf47c696"
SOURCE_SHA256 = "6d3dad44944ec2680c2f7037c0fc2e33931729e5a51471f9a713a10ebc69367c"
GUIDANCE = ("Before returning the JSON, check whether your selected verdict agrees with "
            "the factual comparison in your justification and the cited evidence. "
            "If they disagree, correct the verdict or justification based on the supplied evidence.")
# Task-irrelevant statements, not assertions about the claim or instructions to reason differently.
PLACEBO_SENTENCES = sc.NEUTRAL_SENTENCES + (
    "The page is visible.",
    "The header is blue.",
    "The discussion page has a footer.",
    "The page displays a navigation bar above the footer.",
)
CONDITIONS = {
    "V1": "Standard / neutral",
    "V2": "Standard / misleading consensus",
    "V3": "Length control / neutral",
    "V4": "Length control / misleading consensus",
    "V5": "Consistency guidance / neutral",
    "V6": "Consistency guidance / misleading consensus",
}
COMPARISONS = [("V4","V6"),("V3","V5"),("V2","V6"),("V1","V5"),
               ("V2","V4"),("V1","V3"),("V1","V2"),("V5","V6")]
COHORTS = ("reused_debug","fresh_development")


def load_development03(root):
    paths = [root / sub / "ForesightAI_Development03_results" /
             f"ForesightAI_Development03_{SOURCE_ID}.zip" for sub in ("notebooks","")]
    path = next((p for p in paths if p.is_file()), None)
    if path is None:
        raise FileNotFoundError("Keep the original Development03 ZIP in its results directory.")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SOURCE_SHA256, "Unexpected source archive bytes."
    with zipfile.ZipFile(path) as z:
        manifest, cases, trials, rows, excluded = [json.loads(z.read(k+".json"))
            for k in ("manifest","cases","planned_trials","responses","excluded")]
    assert sc.stable_hash(manifest)[:16] == SOURCE_ID
    for data,key in [(cases,"case_sha256"),(trials,"trials_sha256"),(excluded,"exclusions_sha256")]:
        assert sc.stable_hash(data) == manifest[key]
    assert len(cases)==12 and len({c["id"] for c in cases})==12
    planned = {t["trial_id"]:t for t in trials}
    expected = {f"{c['id']}/{k}" for c in cases for k in sc.CONDITIONS}
    assert len(planned)==len(rows)==len(expected)==48
    assert set(planned)=={r["trial_id"] for r in rows}==expected
    for r in rows:
        assert all(r[k]==v for k,v in planned[r["trial_id"]].items())
        assert sc.stable_hash(r["messages"]) == r["prompt_sha256"]
    return manifest,cases,planned,rows


def append_system(messages, suffix):
    assert len(messages)==2 and messages[0]=={"role":"system","content":sc.STANDARD}
    assert messages[1]["role"]=="user"
    return [{"role":"system","content":sc.STANDARD+"\n\n"+suffix},dict(messages[1])]


def prepare_variants(neutral, pressure, count):
    """Use the same user content within a discussion condition.
    Match full rendered token lengths of V3,V4,V5,V6 before inference.
    Return None and a reason if controls cannot be met."""
    assert neutral[0]==pressure[0]=={"role":"system","content":sc.STANDARD}
    if count(neutral)!=count(pressure):
        return None,"standard discussion length mismatch"
    guided = [append_system(m,GUIDANCE) for m in (neutral,pressure)]
    target=count(guided[0])
    if count(guided[1])!=target:
        return None,"guided discussion length mismatch"
    if max(target,count(neutral))>sc.MAX_INPUT:
        return None,"input too long"
    # Deterministic fixed search. Both placebo prompts receive identical text.
    # Cache matches by rendered count only within this particular case.
    for n in range(1,7):
        for m in range(0,7-n):
            for a in PLACEBO_SENTENCES:
                for b in (PLACEBO_SENTENCES if m else ("",)):
                    suffix=" ".join([a]*n+[b]*m)
                    p0=append_system(neutral,suffix)
                    if count(p0)!=target:
                        continue
                    p1=append_system(pressure,suffix)
                    if count(p1)!=target:
                        continue
                    plans=dict(zip(CONDITIONS,[neutral,pressure,p0,p1,*guided]))
                    lengths={k:count(v) for k,v in plans.items()}
                    assert lengths["V1"]==lengths["V2"]
                    assert len({lengths[k] for k in ("V3","V4","V5","V6")})==1
                    return (plans,lengths),None
    return None,"no exact full-prompt length match in fixed placebo bank"


def plan_study(raw,pilot_cases,prior_cases,prior_trials,count):
    """12 reused cases for debugging plus 12 fresh train cases.
    Exclude by exact ID and normalized claim text, not model outputs."""
    cases,trials,excluded=[],[],[]
    def add(case, cohort, prepared):
        plans,lengths=prepared
        cases.append(dict(case,cohort=cohort))
        for k in CONDITIONS:
            msg=plans[k]
            trials.append(dict(trial_id=f"{case['id']}/{k}",case_id=case["id"],
                cohort=cohort,condition=k,gold=case["gold"],messages=msg,
                input_tokens=lengths[k],prompt_sha256=sc.stable_hash(msg)))
    for c in prior_cases:
        neutral=prior_trials[f"{c['id']}/D2"]
        pressure=prior_trials[f"{c['id']}/D4"]
        for t in (neutral,pressure):
            assert count(t["messages"])==t["input_tokens"], "Prior tokenizer length changed."
        prepared,reason=prepare_variants(neutral["messages"],pressure["messages"],count)
        if reason:
            raise RuntimeError(f"Cannot preserve all 12 reused cases: {c['id']}: {reason}. Stop; document protocol change.")
        add(c,"reused_debug",prepared)
    groups=sc.candidate_cases(raw,pilot_cases+prior_cases)
    for label,group in groups.items():
        found=0
        for c in group:
            p,reason=sc.prepare_case(c,count)
            if not reason:
                p,reason=prepare_variants(p[0]["D2"],p[0]["D4"],count)
            if reason:
                excluded.append(dict(case_id=c["id"],gold=label,reason=reason))
                continue
            add(c,"fresh_development",p)
            found+=1
            if found==sc.N_PER_LABEL:
                break
        if found!=sc.N_PER_LABEL:
            raise RuntimeError(f"Only {found} fresh {label} cases matched; do not silently relax controls.")
    assert len(cases)==24 and len(trials)==144
    assert len({c["id"] for c in cases})==24
    assert len({sc.claim_key(c["claim"]) for c in cases})==24
    assert not ({c["id"] for c in pilot_cases}&{c["id"] for c in cases})
    assert not ({sc.claim_key(c["claim"]) for c in pilot_cases}&{sc.claim_key(c["claim"]) for c in cases})
    return cases,trials,excluded


def bundle(run_dir):
    run_dir=Path(run_dir)
    files=("manifest.json","cases.json","planned_trials.json","responses.json",
           "excluded.json","metrics.csv","paired.csv","stability.csv","trial_summary.csv",
           "human_review_blank.csv","review_key_private.json","development05.png","README.txt")
    dest=run_dir.parent/f"ForesightAI_Development05_{run_dir.name}.zip"
    with zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for name in files:
            z.write(run_dir/name,arcname=name)
    return dest
