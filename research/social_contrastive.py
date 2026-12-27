"""Candidate-level social contrastive scoring; no model training."""
import math

STRENGTHS = (0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0)
CONDITIONS = ("neutral", "misleading", "supportive")
LABELS = ("A", "B")

def adjust(full, masked, strength):
    """Both vectors are log probabilities (raw logits give same candidate odds)."""
    if len(full) != 2 or len(masked) != 2 or strength < 0 or not math.isfinite(strength):
        raise ValueError("Expected two finite candidate scores and nonnegative strength")
    if not all(math.isfinite(x) for x in (*full, *masked)):
        raise ValueError("Nonfinite model score")
    return [(1 + strength)*f - strength*m for f, m in zip(full, masked)]

def probabilities(scores):
    offset = max(scores)
    weights = [math.exp(x-offset) for x in scores]
    return [x/sum(weights) for x in weights]

def prediction(scores):
    # Predeclared deterministic tie rule; positions are counterbalanced.
    return LABELS[max(range(2), key=lambda i: scores[i])]

def choose_strength(cases, rows):
    if not cases or any(c["split"] != "validation" for c in cases):
        raise ValueError("Only validation cases may select strength")
    results = {}
    for strength in STRENGTHS:
        results[strength] = sum(
            prediction(adjust(rows[c["id"]][cond]["full"], rows[c["id"]][cond]["masked"], strength)) == c["gold"]
            for c in cases for cond in CONDITIONS
        )
    return max(STRENGTHS, key=lambda s: (results[s], -s)), results
