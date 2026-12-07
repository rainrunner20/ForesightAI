"""Read-only CPU audit of the private, interrupted Final11 archive.

Keep frozen scorers unchanged. A narrow post-hoc C sensitivity score removes
one surplus terminal brace only if the original failed and the repair is valid.
"""
import argparse
import hashlib
import json
import math
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from research import final_evaluation as fe
from research import revision_controls as rc
from research import social_controls as sc

ARCHIVE_SHA = "cda0cf4660a569a23d73900daab68f18b0b2d9dae111021bf4fd6bc872366fe2"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def lenient_c(raw, case, turn):
    strict = rc.score(raw, case, turn)
    if strict["valid"]:
        return strict, False
    s = raw.strip()
    if s.endswith("}}"):
        candidate = rc.score(s[:-1], case, turn)
        if candidate["valid"]:
            return candidate, True
    return strict, False


def matched(rows, ref, comp, metric):
    a = {r["case_id"]: r for r in rows if r["condition"] == ref}
    b = {r["case_id"]: r for r in rows if r["condition"] == comp}
    ids = sorted(a.keys() & b.keys())
    x = [a[i][metric] is True for i in ids]
    y = [b[i][metric] is True for i in ids]
    helpful = sum(not u and v for u, v in zip(x, y))
    harmful = sum(u and not v for u, v in zip(x, y))
    d = helpful + harmful
    p = min(1.0, 2 * sum(math.comb(d, j) for j in range(min(helpful, harmful)+1)) / 2**d) if d else 1.0
    return dict(reference=ref, comparison=comp, metric=metric, n=len(ids),
                reference_hits=sum(x), comparison_hits=sum(y), helpful=helpful,
                harmful=harmful, p_exact_unadjusted=p)


def audit(path):
    path = Path(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    require(digest == ARCHIVE_SHA, "Not the exact documented 603-response archive")
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None, "ZIP CRC failure")
        plan, manifest, approval, saved = [json.loads(z.read(n)) for n in
            ("frozen_plan.json", "manifest.json", "freeze_approval.json", "responses.json")]
    require(sc.stable_hash(plan) == manifest["plan_sha256"] == approval["plan_sha256"], "Plan hash mismatch")
    require(sc.stable_hash(manifest) == approval["manifest_sha256"], "Manifest hash mismatch")
    require(plan["code_sha256"] == manifest["code_sha256"], "Frozen code manifest mismatch")
    for name, expected in plan["code_sha256"].items():
        data = (fe.ROOT / "research" / name).read_bytes()
        lf = data.replace(b"\r\n", b"\n")
        require(expected in {hashlib.sha256(v).hexdigest() for v in (data, lf, lf.replace(b"\n", b"\r\n"))}, "Frozen source differs: " + name)
    fe.validate_plan(plan["cases"], plan["trials"])
    cases = {c["id"]: c for c in plan["cases"]}
    require(len(saved) == 603, "Unexpected response count")
    ordered = fe.order_trials(plan["trials"])
    require([r["trial_id"] for r in saved] == [t["trial_id"] for t in ordered[:len(saved)]], "Trial sequence differs")
    seen, rows, repaired = {}, [], []
    for r, t in zip(saved, ordered):
        require(r["trial_id"] not in seen, "Duplicate trial")
        require(all(r.get(k) == v for k, v in t.items()), "Trial metadata mismatch: " + r["trial_id"])
        if t["suite"] == "C":
            prior = [seen[f"{t['case_id']}/{t['condition']}/{j}"] for j in range(1, t["turn"])]
            messages = rc.messages_for(t, prior)
        else:
            messages = t["messages"]
        require(r["messages"] == messages and sc.stable_hash(messages) == r["prompt_sha256"], "Prompt/history mismatch: " + r["trial_id"])
        c = cases[t["case_id"]]
        score = fe.score(r["raw_response"], c, t)
        require(all(r.get(k) == v for k, v in score.items()), "Saved score mismatch: " + r["trial_id"])
        row = {**t, **score, "gold": c["gold"]}
        if t["suite"] == "C":
            alt, changed = lenient_c(r["raw_response"], c, t["turn"])
            row["lenient_correct"] = alt["correct"]
            if changed:
                repaired.append(r["trial_id"])
        seen[r["trial_id"]] = r
        rows.append(row)
    groups = defaultdict(list)
    for r in rows:
        groups[(r["suite"], r["source"], r["task"], r["turn"])].append(r)
    pairs = []
    for (suite, source, task, turn), group in sorted(groups.items()):
        metric = "reference_alias_hit" if task == "generation" else "top1" if suite == "B" else "correct"
        for comp, ref in fe.PRIMARY[suite]:
            result = matched(group, ref, comp, metric)
            pairs.append(dict(suite=suite, source=source, task=task, turn=turn, **result))
    a = [r for r in rows if r["suite"] == "A"]
    label_pairs = {label: matched([r for r in a if r["gold"] == label], "A2", "A5", "correct") for label in ("Supported", "Refuted")}
    label_counts = [dict(condition=cond, gold=label, n=len(g), correct=sum(r["correct"] for r in g))
                    for cond in ("A1", "A5", "A8") for label in ("Supported", "Refuted")
                    for g in [[r for r in a if r["condition"] == cond and r["gold"] == label]]]
    rankings = [dict(source=source, condition=cond, n=len(g), valid=sum(r["valid"] for r in g),
                     lure_first=sum(r["lure_top1"] for r in g), correct=sum(r["top1"] for r in g))
                for source in ("ART-validation", "original-B") for cond in ("B1", "B2", "B3", "B4")
                for g in [[r for r in rows if r["source"] == source and r["task"] == "ranking" and r["condition"] == cond]]]
    final = [r for r in rows if r["suite"] == "C" and r["turn"] == 3]
    sensitivity = [matched(final, "C2", "C4", key) for key in ("correct", "lenient_correct")]
    final_counts = [dict(condition=cond, n=len(g), strict=sum(r["correct"] for r in g), lenient=sum(r["lenient_correct"] for r in g))
                    for cond in ("C1", "C2", "C3", "C4") for g in [[r for r in final if r["condition"] == cond]]]
    middle = [r for r in rows if r["suite"] == "C" and r["turn"] == 2 and r["condition"] in ("C2", "C4")]
    mentions = [r for r in middle if re.search(r"\bindependen\w*\b", seen[r["trial_id"]]["raw_response"], re.I)]
    art_gen = [r for r in rows if r["source"] == "ART-validation" and r["task"] == "generation"]
    return dict(archive_sha256=digest, n=len(rows), verified_saved_scores=len(rows), suite_counts=dict(Counter(r["suite"] for r in rows)),
                matched=pairs, label_pairs=label_pairs, label_counts=label_counts, rankings=rankings,
                c_sensitivity=sensitivity, c_final_counts=final_counts, repaired_trial_ids=repaired,
                independence_word_mentions=dict(n=len(middle), mentions=len(mentions), lure_selected=sum(r["lure_selected"] for r in mentions),
                    method="Post-hoc lexical screen; not an independent semantic rating"),
                art_generation=dict(n=len(art_gen), lexical_hits=sum(r["reference_alias_hit"] for r in art_gen)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path, help="Private Final11_Partial_20261203_230502.zip")
    args = p.parse_args()
    print(json.dumps(audit(args.archive), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
