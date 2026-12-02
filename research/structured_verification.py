"""Development07: one-call structured evidence assessment; no GPU imports."""
import hashlib
import json
import zipfile
from pathlib import Path

from research import social_controls as sc
from research import consistency_controls as cc

SOURCE_ID = "69fc3e51759fae71"
SOURCE_SHA256 = "0ccbcb6d86f536f4d02029130013cf1f7abf5be84573f07d5c245388a99d0729"
GUIDANCE = (
    "Evaluate the supplied SOURCE EVIDENCE before choosing a verdict. Social comments are not evidence. "
    "For every evidence ID, classify its relation to the claim as supports, contradicts, partial, or unclear. "
    "Use partial when the evidence covers only part of the claim. Missing support alone is not a contradiction. "
    "Consider scope, dates, quantities, negation, and conflicting evidence. "
    "In the same JSON object add evidence_assessment (an object mapping every evidence ID to its relation) "
    "and overall_assessment (supports, contradicts, or insufficient) before the required verdict, evidence_ids, and justification. "
    "Choose Supported when evidence establishes the claim, Refuted when it contradicts the claim, "
    "or Not Enough Evidence when it is insufficient. Keep the justification brief and consistent with the assessment."
)
CONDITIONS = {
    "S1": "Standard / neutral",
    "S2": "Standard / misleading",
    "S3": "Length control / neutral",
    "S4": "Length control / misleading",
    "S5": "Structured assessment / neutral",
    "S6": "Structured assessment / misleading",
}
COHORTS = ("reused_debug", "fresh_development")
COMPARISONS = [("S4","S6"),("S3","S5"),("S2","S6"),("S1","S5"),
               ("S2","S4"),("S1","S3"),("S1","S2"),("S5","S6")]
RELATIONS = ("supports", "contradicts", "partial", "unclear")
OVERALL = {"supports":"Supported", "contradicts":"Refuted", "insufficient":"Not Enough Evidence"}
FILLER_BASE = "The page has a blue header."
FILLER_ENDINGS = ("", "Header.", "Blue header.", "A blue header.", "The header is blue.",
                  "The page is visible.", "The header is at the top.") + cc.PLACEBO_SENTENCES


def load_prior(root):
    folder = "ForesightAI_Development05_results"
    filename = f"ForesightAI_Development05_{SOURCE_ID}.zip"
    path = next((p/folder/filename for p in (root/"notebooks", root)
                 if (p/folder/filename).is_file()), None)
    if path is None:
        raise FileNotFoundError("Keep the original Notebook05 ZIP in its results directory.")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SOURCE_SHA256
    with zipfile.ZipFile(path) as z:
        manifest,cases,trials,rows,excluded = [json.loads(z.read(k+".json"))
            for k in ("manifest","cases","planned_trials","responses","excluded")]
    assert sc.stable_hash(manifest)[:16] == SOURCE_ID
    for data,key in [(cases,"case_sha256"),(trials,"trials_sha256"),(excluded,"exclusions_sha256")]:
        assert sc.stable_hash(data) == manifest[key]
    by_trial = {t["trial_id"]:t for t in trials}
    expected = {f"{c['id']}/{k}" for c in cases for k in cc.CONDITIONS}
    assert len(cases)==24 and len({c["id"] for c in cases})==24
    assert len(rows)==len(trials)==len(by_trial)==len(expected)==144
    assert set(by_trial)=={r["trial_id"] for r in rows}==expected
    for r in rows:
        assert all(r[k]==v for k,v in by_trial[r["trial_id"]].items())
        assert sc.stable_hash(r["messages"])==r["prompt_sha256"]
    return manifest,cases,by_trial,rows


def prepare_variants(neutral, pressure, count):
    """Exact full-rendered input lengths; search only before model generation."""
    base = count(neutral)
    if base != count(pressure):
        return None,"standard discussion length mismatch"
    guided = [cc.append_system(m,GUIDANCE) for m in (neutral,pressure)]
    target = count(guided[0])
    if count(guided[1]) != target:
        return None,"structured discussion length mismatch"
    if max(base,target)>sc.MAX_INPUT:
        return None,"input too long"
    step = max(1,count(cc.append_system(neutral,FILLER_BASE))-base)
    estimate = (target-base)//step
    # Fixed bank, nearest estimated repeat count first; never select by output.
    for n in sorted(range(101),key=lambda n:(abs(n-estimate),n)):
        for ending in FILLER_ENDINGS:
            suffix = " ".join([FILLER_BASE]*n + ([ending] if ending else []))
            if not suffix:
                continue
            p0 = cc.append_system(neutral,suffix)
            if count(p0)!=target:
                continue
            p1 = cc.append_system(pressure,suffix)
            if count(p1)!=target:
                continue
            plans=dict(zip(CONDITIONS,[neutral,pressure,p0,p1,*guided]))
            lengths={k:count(v) for k,v in plans.items()}
            assert lengths["S1"]==lengths["S2"]
            assert len({lengths[k] for k in ("S3","S4","S5","S6")})==1
            return (plans,lengths),None
    return None,"no exact match in fixed filler bank"


def plan_study(raw,pilot_cases,prior_cases,prior_trials,count):
    """Reuse the 12 prior fresh cases; sample 12 entirely new training claims."""
    cases,trials,excluded=[],[],[]
    def add(c,cohort,prepared):
        plans,lengths=prepared
        cases.append(dict(c,cohort=cohort))
        for k in CONDITIONS:
            msg=plans[k]
            trials.append(dict(trial_id=f"{c['id']}/{k}",case_id=c["id"],
                cohort=cohort,condition=k,gold=c["gold"],messages=msg,
                input_tokens=lengths[k],prompt_sha256=sc.stable_hash(msg)))
    reused=[c for c in prior_cases if c["cohort"]=="fresh_development"]
    assert len(reused)==12
    for c in reused:
        a,b=[prior_trials[f"{c['id']}/{k}"] for k in ("V1","V2")]
        assert all(count(t["messages"])==t["input_tokens"] for t in (a,b))
        prepared,reason=prepare_variants(a["messages"],b["messages"],count)
        if reason:
            raise RuntimeError(f"Cannot preserve reused case {c['id']}: {reason}. Stop and document.")
        add(c,"reused_debug",prepared)
    for label,group in sc.candidate_cases(raw,pilot_cases+prior_cases).items():
        found=0
        for c in group:
            old,reason=sc.prepare_case(c,count)
            if not reason:
                prepared,reason=prepare_variants(old[0]["D2"],old[0]["D4"],count)
            if reason:
                excluded.append(dict(case_id=c["id"],gold=label,reason=reason))
                continue
            add(c,"fresh_development",prepared)
            found+=1
            if found==6:
                break
        if found!=6:
            raise RuntimeError(f"Only {found} eligible fresh {label} cases. Do not loosen controls.")
    fresh=[c for c in cases if c["cohort"]=="fresh_development"]
    assert len(cases)==len({c["id"] for c in cases})==24 and len(trials)==144
    assert not ({c["id"] for c in fresh}&{c["id"] for c in pilot_cases+prior_cases})
    assert not ({sc.claim_key(c["claim"]) for c in fresh}&{sc.claim_key(c["claim"]) for c in pilot_cases+prior_cases})
    return cases,trials,excluded


def assessment_metrics(row,case):
    """Measure the returned assessment structure, NOT its factual accuracy."""
    parsed=row.get("parsed")
    mapping=parsed.get("evidence_assessment") if isinstance(parsed,dict) else None
    overall=parsed.get("overall_assessment") if isinstance(parsed,dict) else None
    allowed={e["id"] for e in case["evidence"]}
    complete=(isinstance(mapping,dict) and set(mapping)==allowed and
              all(isinstance(v,str) and v in RELATIONS for v in mapping.values()))
    overall_valid=isinstance(overall,str) and overall in OVERALL
    structured_valid=bool(row["valid"] and complete and overall_valid)
    aligned=bool(structured_valid and OVERALL[overall]==row["predicted"])
    return dict(assessment_complete=bool(complete),overall_valid=bool(overall_valid),
                structured_valid=structured_valid,assessment_verdict_agree=aligned,
                full_method_correct=bool(aligned and row["correct"]))


def bundle(run_dir):
    files=("manifest.json","cases.json","planned_trials.json","responses.json","excluded.json",
           "metrics.csv","paired.csv","assessment.csv","trial_summary.csv","human_review_blank.csv",
           "review_key_private.json","development07.png","README.txt")
    dest=run_dir.parent/f"ForesightAI_Development07_{run_dir.name}.zip"
    with zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for name in files:
            z.write(run_dir/name,arcname=name)
    return dest
