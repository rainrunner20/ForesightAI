"""Exercise the archived scorer with known answers, without loading the model."""

import json
from pathlib import Path
from research.final_evaluation import score


def check(cases):
    counts = dict(cases=0, verbatim_hits=0, stripped_hits=0, correct_rankings=0)
    for case in cases:
        reference = case["reference"]
        if case["aliases"] != [reference] or not reference.endswith("."):
            raise ValueError(f"Unexpected ART reference format in {case['id']}")
        counts["cases"] += 1
        for key, text in (("verbatim_hits", reference), ("stripped_hits", reference[:-1])):
            # In the second check only, remove the period on both sides of the match.
            trial_case = case if key == "verbatim_hits" else {**case, "aliases": [text]}
            raw = json.dumps({"hypotheses": [text], "justification": "Reference check"})
            result = score(raw, trial_case, {"suite": "B", "task": "generation"})
            if not result["valid"]:
                raise ValueError(f"Invalid test response for {case['id']}")
            counts[key] += int(result["reference_alias_hit"])

        order = [case["gold"], case["lure_id"]]
        raw = json.dumps({"ranking": order, "justification": "Reference check"})
        ranking = score(raw, case, {"suite": "B", "task": "ranking"})
        counts["correct_rankings"] += int(ranking["top1"])
    return counts


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "datasets/art/selected_cases.json"
    print(json.dumps(check(json.loads(path.read_text(encoding="utf-8"))), indent=2))
