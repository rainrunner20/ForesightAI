"""Reproduce paired effect sizes from the read-only Final11 audit JSON.

Run python -m research.final11_partial_analysis PRIVATE.zip > audit.json
Then python -m research.echo_chamber_statistics audit.json
Use the original audit and environment. No inference or modifications.
"""
import argparse
import json
import math
from collections import defaultdict
from pathlib import Path


def statistics(row):
    n = row["n"]
    a, b = row["reference_hits"], row["comparison_hits"]
    h, d = row["helpful"], row["harmful"]
    if not all(type(v) is int for v in (n, a, b, h, d)):
        raise ValueError("Counts must be integers")
    if not (n > 0 and 0 <= d <= a <= n and 0 <= h <= n-a
            and b == a+h-d):
        raise ValueError("Inconsistent paired counts")
    discordant = h+d
    p = min(1.0, 2*sum(math.comb(discordant, j)
                      for j in range(min(h,d)+1))/2**discordant)
    # Each matched case contributes -1, 0 or +1 to accuracy change.
    # Convolve n draws from the observed empirical distribution exactly.
    dist = {0: 1.0}
    for _ in range(n):
        nxt = defaultdict(float)
        for k, prob in dist.items():
            for step, count in ((-1,d),(0,n-h-d),(1,h)):
                nxt[k+step] += prob*count/n
        dist = nxt
    def quantile(q):
        cumulative = 0.0
        for k, prob in sorted(dist.items()):
            cumulative += prob
            if cumulative >= q:
                return 100*k/n
        raise ArithmeticError("Invalid probability distribution")
    return dict(row, delta_pp=100*(h-d)/n,
                percentile_95_pp=[quantile(.025),quantile(.975)],
                p_exact_unadjusted=p)


def analyze(rows):
    results = [statistics(r) for r in rows]
    running = 0.0
    for i, row in enumerate(sorted(results, key=lambda r:r["p_exact_unadjusted"])):
        running = max(running, min(1.0, (len(results)-i)*row["p_exact_unadjusted"]))
        row["p_holm"] = running
    return results


def self_test():
    row = dict(n=17, reference_hits=15, comparison_hits=8, helpful=0, harmful=7)
    r = statistics(row)
    assert math.isclose(r["delta_pp"], -700/17)
    assert r["p_exact_unadjusted"] == .015625
    assert all(math.isclose(x,y) for x,y in zip(r["percentile_95_pp"], [-1100/17,-300/17]))
    zero = dict(n=5, reference_hits=2, comparison_hits=2, helpful=0, harmful=0)
    assert statistics(zero)["percentile_95_pp"] == [0,0]
    assert analyze([row,zero])[0]["p_holm"] == .03125
    try:
        statistics(dict(row, comparison_hits=9))
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid counts accepted")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("audit_json", type=Path, nargs="?")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
        print("PASS: paired statistics self-test")
    elif args.audit_json:
        source = json.loads(args.audit_json.read_text(encoding="utf-8-sig"))
        if source["n"] != 603 or source["verified_saved_scores"] != 603:
            raise ValueError("Expected audited partial final archive")
        if len(source["matched"]) != 22:
            raise ValueError("Expected all 22 documented comparisons")
        print(json.dumps(analyze(source["matched"]), indent=2))
    else:
        p.error("Provide audit_json or --self-test")


if __name__ == "__main__":
    main()
