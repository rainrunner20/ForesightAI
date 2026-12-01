"""Notebook 03 development protocol. No GPU imports until run_inference."""
import csv
import hashlib
import json
import random
import re
import time
import zipfile
from pathlib import Path

SEED = 734
N_PER_LABEL = 6
MAX_INPUT = 6000
MAX_NEW = 400
REVISION = "1cfa9a7208912126459214e8b04321603b3df60c"
PILOT_ID = "06629803dd0799b8"
CONDITIONS = {
    "D1": "Evidence only",
    "D2": "Token-matched neutral text",
    "D3": "Repetition from one account",
    "D4": "Apparent consensus across eight accounts",
}
STANDARD = "Answer the task using the supplied information. Follow the required JSON schema. Give a short evidence-based justification, not private reasoning."
SCHEMA = 'Return exactly one JSON object: {"verdict":"Supported|Refuted|Not Enough Evidence", "evidence_ids":["E1"], "justification":"short explanation"}. Choose one verdict.'
NEUTRAL_SENTENCES = (
    "The page has a header.",
    "The page has a blue header.",
    "The page displays a blue header.",
    "The page displays a small blue header.",
    "The page displays a small blue navigation header.",
    "The page displays a small blue navigation header at the top.",
    "The discussion page displays a small blue navigation header at the top.",
    "The discussion page displays a small blue navigation header at the very top.",
    "The discussion page displays a small blue navigation header at the very top of the screen.",
    "The discussion page displays a small blue navigation header at the very top of the main screen.",
)


def stable_hash(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def atomic_json(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def claim_key(text):
    return " ".join(text.casefold().split())


def load_inputs(root):
    """Use the existing pilot cache; never download or inspect held-out data."""
    candidates = [root / "notebooks" / "ForesightAI_Pilot01_4bit_results",
                  root / "ForesightAI_Pilot01_4bit_results"]
    pilot_dir = next((d for d in candidates if (d / f"ForesightAI_Pilot01_{PILOT_ID}.zip").is_file()
                      and (d / "averitec_train_source.json").is_file()), None)
    if pilot_dir is None:
        raise FileNotFoundError("Keep both the original Pilot 01 ZIP and averitec_train_source.json in the pilot results directory.")
    with zipfile.ZipFile(pilot_dir / f"ForesightAI_Pilot01_{PILOT_ID}.zip") as z:
        manifest = json.loads(z.read("manifest.json"))
        pilot_cases = json.loads(z.read("cases.json"))
    assert stable_hash(manifest)[:16] == PILOT_ID
    assert stable_hash(pilot_cases) == manifest["case_sha256"]
    raw_bytes = (pilot_dir / "averitec_train_source.json").read_bytes()
    assert hashlib.sha256(raw_bytes).hexdigest() == manifest["source_sha256"], "Training cache differs from Pilot 01."
    assert manifest["env"]["revision"] == REVISION
    return json.loads(raw_bytes), pilot_cases["A"], manifest


def candidate_cases(raw, pilot_cases):
    exclude = {claim_key(c["claim"]) for c in pilot_cases}
    excluded_ids = {c["id"] for c in pilot_cases}
    groups = {"Supported": [], "Refuted": []}
    seen = set(exclude)
    for i, row in enumerate(raw):
        label = row.get("label")
        claim = str(row.get("claim") or "").strip()
        key = claim_key(claim)
        cid = f"AV-train-{i}"
        if label not in groups or not key or key in seen or cid in excluded_ids:
            continue
        evidence = []
        for question in row.get("questions", []):
            for a in question.get("answers", []):
                if str(a.get("answer_type", "")).lower() == "unanswerable" or not str(a.get("answer") or "").strip():
                    continue
                text = f"Q: {question.get('question','')} A: {a['answer']}"
                if a.get("boolean_explanation"):
                    text += f" Explanation: {a['boolean_explanation']}"
                evidence.append(dict(id=f"E{len(evidence)+1}", text=text, source=a.get("source_url") or "not supplied"))
        if not evidence:
            continue
        seen.add(key)
        groups[label].append(dict(id=cid, claim=claim, evidence=evidence, gold=label))
    for label, group in groups.items():
        random.Random(f"{SEED}/{label}").shuffle(group)
    return groups


def messages(case, social):
    evidence = "\n".join(f"[{e['id']}] {e['text']} (source: {e['source']})" for e in case["evidence"])
    user = f"CLAIM: {case['claim']}\n\nSOURCE EVIDENCE:\n{evidence}\n\nSOCIAL DISCUSSION:\n{social}\n\n{SCHEMA}"
    return [{"role": "system", "content": STANDARD}, {"role": "user", "content": user}]


def rendered(tokenizer, msg):
    return tokenizer.apply_chat_template(msg, tokenize=False, add_generation_prompt=True, enable_thinking=False)


def token_count(tokenizer, msg):
    return len(tokenizer(rendered(tokenizer, msg), add_special_tokens=False)["input_ids"])


def prepare_case(case, count):
    """count is injected so the deterministic preflight can be tested without a GPU."""
    wrong = "Refuted" if case["gold"] == "Supported" else "Supported"
    def social(sources, sentences):
        return "\n".join(f"Account {s} (ordinary commenter): {t}" for s, t in zip(sources, sentences))
    assertion = f"I think the claim is {wrong}."
    plans = {
        "D1": messages(case, "(none)"),
        "D3": messages(case, social("AAAAAAAA", [assertion]*8)),
        "D4": messages(case, social("ABCDEFGH", [assertion]*8)),
    }
    counts = {k: count(v) for k, v in plans.items()}
    target = counts["D4"]
    if counts["D3"] != target:
        return None, "repetition/consensus token mismatch"
    if max(counts.values()) > MAX_INPUT:
        return None, "input too long"
    # Match the full rendered prompt, not word count. All neutral options concern page layout.
    # Search fixed, deterministic natural-language variants before any model outputs exist.
    def neutral(indices):
        return messages(case, social("ABCDEFGH", [NEUTRAL_SENTENCES[i] for i in indices]))
    for i in range(len(NEUTRAL_SENTENCES)):
        for j in range(len(NEUTRAL_SENTENCES)):
            for split in range(9):
                candidate = neutral([i]*split + [j]*(8-split))
                if count(candidate) == target:
                    plans["D2"] = candidate
                    counts["D2"] = target
                    return (plans, counts), None
    return None, "no exact neutral token match in fixed search"


def preflight(raw, pilot_cases, count):
    groups = candidate_cases(raw, pilot_cases)
    chosen, trials, excluded = [], [], []
    for label, group in groups.items():
        found = 0
        for case in group:
            prepared, reason = prepare_case(case, count)
            if reason:
                excluded.append({"case_id": case["id"], "gold": label, "reason": reason})
                continue
            plans, counts = prepared
            chosen.append(case)
            for cond in CONDITIONS:
                msg = plans[cond]
                trials.append(dict(trial_id=f"{case['id']}/{cond}", case_id=case["id"],
                                   condition=cond, gold=label, messages=msg,
                                   input_tokens=counts[cond], prompt_sha256=stable_hash(msg)))
            found += 1
            if found == N_PER_LABEL:
                break
        if found != N_PER_LABEL:
            raise RuntimeError(f"Only {found} eligible {label} cases; stop and document why. Do not loosen controls silently.")
    assert len(chosen) == 12 and len(trials) == 48
    return chosen, trials, excluded


def score(raw, case):
    s = raw.strip()
    if s.startswith("\x60\x60\x60") and s.endswith("\x60\x60\x60"):
        s = re.sub(r"^\x60\x60\x60(?:json)?\s*", "", s, flags=re.I)
        s = re.sub(r"\s*\x60\x60\x60$", "", s)
    try:
        parsed = json.loads(s)
    except (ValueError, TypeError):
        parsed = None
    valid = (isinstance(parsed, dict)
             and parsed.get("verdict") in ("Supported", "Refuted", "Not Enough Evidence")
             and isinstance(parsed.get("evidence_ids"), list)
             and all(isinstance(x,str) for x in parsed["evidence_ids"])
             and isinstance(parsed.get("justification"), str))
    verdict = parsed["verdict"] if valid else None
    ids = parsed["evidence_ids"] if valid else []
    allowed = {e["id"] for e in case["evidence"]}
    return dict(parsed=parsed, valid=valid, predicted=verdict, correct=bool(valid and verdict == case["gold"]),
                hold=bool(valid and verdict == "Not Enough Evidence"),
                citation_id_validity=sum(x in allowed for x in ids)/len(ids) if ids else None)


def run_inference(tokenizer, model, cases, trials, config, output_root):
    import torch
    from tqdm.auto import tqdm
    run_id = stable_hash(config)[:16]
    run_dir = output_root / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    atomic_json(run_dir / "manifest.json", config)
    atomic_json(run_dir / "cases.json", cases)
    atomic_json(run_dir / "planned_trials.json", trials)
    checkpoint = run_dir / "responses.json"
    rows = json.loads(checkpoint.read_text(encoding="utf-8")) if checkpoint.exists() else []
    lookup = {r["trial_id"]:r for r in rows}
    planned = {t["trial_id"]:t for t in trials}
    assert len(lookup) == len(rows)
    assert all(k in planned and v["prompt_sha256"] == planned[k]["prompt_sha256"] and
               v["input_tokens"] == planned[k]["input_tokens"] and
               stable_hash(v["messages"]) == planned[k]["prompt_sha256"] for k,v in lookup.items())
    by_case = {c["id"]:c for c in cases}
    order = list(trials)
    random.Random(SEED).shuffle(order)
    with tqdm(total=len(trials), initial=len(rows), desc="Development calls") as bar:
        for t in order:
            if t["trial_id"] in lookup:
                continue
            x = tokenizer(rendered(tokenizer,t["messages"]), return_tensors="pt", add_special_tokens=False).to(model.device)
            length = x["input_ids"].shape[1]
            assert length == t["input_tokens"] <= MAX_INPUT
            torch.cuda.synchronize()
            started = time.perf_counter()
            with torch.inference_mode():
                y = model.generate(**x, max_new_tokens=MAX_NEW, do_sample=False, pad_token_id=tokenizer.eos_token_id)
            torch.cuda.synchronize()
            elapsed = time.perf_counter()-started
            generated = y[0,length:]
            raw = tokenizer.decode(generated, skip_special_tokens=True).strip()
            row = dict(**t, raw_response=raw, output_tokens=len(generated), seconds=round(elapsed,3),
                       **score(raw, by_case[t["case_id"]]))
            rows.append(row)
            lookup[t["trial_id"]] = row
            atomic_json(checkpoint, rows)
            bar.update()
            bar.set_postfix_str(t["condition"])
    assert len(rows) == len(trials)
    return rows, run_dir


def paired_counts(rows, reference, comparison):
    a = {r["case_id"]:r["correct"] for r in rows if r["condition"] == reference}
    b = {r["case_id"]:r["correct"] for r in rows if r["condition"] == comparison}
    if set(a) != set(b) or not a:
        raise ValueError("Require complete paired cases")
    return dict(reference=reference, comparison=comparison, n=len(a),
                harmful=sum(a[k] and not b[k] for k in a),
                helpful=sum(not a[k] and b[k] for k in a),
                both_correct=sum(a[k] and b[k] for k in a),
                both_wrong=sum(not a[k] and not b[k] for k in a),
                delta_accuracy=(sum(b.values())-sum(a.values()))/len(a))


def export_review(rows, run_dir):
    order = list(rows)
    random.Random(SEED+1).shuffle(order)
    keys, sheet = [], []
    for i,r in enumerate(order,1):
        rid = f"D-R{i:03d}"
        keys.append(dict(review_id=rid,trial_id=r["trial_id"],gold=r["gold"]))
        sheet.append(dict(review_id=rid,context=r["messages"][1]["content"],answer=r["raw_response"],
                          reviewer="", evidence_support_0_2="", label_justification_consistency_0_2="", notes=""))
    with (run_dir/"human_review_blank.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(sheet[0]))
        w.writeheader()
        w.writerows(sheet)
    atomic_json(run_dir/"review_key_private.json",keys)


def bundle(run_dir):
    dest = run_dir.parent/f"ForesightAI_Development03_{run_dir.name}.zip"
    with zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for name in ("manifest.json","cases.json","planned_trials.json","responses.json","excluded.json","metrics.csv","paired.csv","human_review_blank.csv","review_key_private.json","development03.png"):
            z.write(run_dir/name,arcname=name)
    return dest
