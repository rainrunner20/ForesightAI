# ForesightAI — how the experiment code works

For one reservation we had four conversations and 12 responses. Each time Qwen answered, the runner saved the case ID, condition and turn. We could then follow a single conversation or compare the same turn across conditions. The excerpts below simplify the original code.

The completed study used Qwen/Qwen3-4B with fixed pretrained weights, 4-bit NF4 quantization, FP16 computation and greedy decoding. The 110 final cases produced 1,000 model calls; the same case is tested under several conditions. No fine-tuning took place in the measured study.

## Experiment A — Does Qwen follow the facts or the comments?

[Social controls](../research/social_controls.py#L102-L125) and [final case planning](../research/final_evaluation.py#L51).

```python
# Keep the claim and evidence fixed. Change the discussion.
# Deliberately suggest the opposite of the answer key.
wrong = "Refuted" if case["gold"] == "Supported" else "Supported"
```

The prompt separates the claim, source evidence and social discussion. The eight final conditions vary the discussion and/or instructions. The answer key is used for scoring and to construct the misleading suggestion, not supplied as a correct verdict in the prompt. The comments are prepared for the experiment, not scraped live.

[Scoring](../research/social_controls.py#L174): the automatic verdict metric is binary. A valid response with the reference verdict counts as correct; that does not establish that every claim in its explanation is supported.

## Experiment B — Can Qwen generate and rank explanations?

[Hypothesis controls](../research/hypothesis_controls.py#L70-L91) and [final scorer](../research/final_evaluation.py#L214-L228).

```python
# Match a reference phrase in the generated hypotheses.
# A match is not proof that the explanation is correct in meaning.
re.search(r"\b" + re.escape(a.casefold()) + r"\b", x.casefold())

# Reward a correct reference candidate placed closer to the top.
1 / (r.index(case["gold"]) + 1)
```

The first expression is an excerpt from the generation scorer: a reference alias is compared with a generated hypothesis, ignoring capitalization. For example, "broken switch" may match "The broken switch caused the outage." It might also match "A broken switch was ruled out." A paraphrase might be missed. The score is a keyword-matching measure, not a human judgment of plausibility.

There is also a punctuation issue. The ART references end with a period. Python’s `\b` requires a transition between a word character and a non-word character (or a string edge next to a word character). A period at the end of the string fails this check. We tested all 20 exact references and got zero matches. [Reproduce the check](ART_SCORING.md).

In ranking, the correct candidate ID is compared with the model's ordered list. Rank 1 scores 1, rank 2 scores 0.5, and rank 5 scores 0.2. MRR averages these reciprocal ranks. Invalid rankings receive zero. ART provides two candidates in the final study; the cases we created provide five. Keep those results separate.

## Experiment C — Can Qwen wait and revise its answer?

[Development conversation builder](../research/revision_controls.py#L34-L45), [final conversation builder](../research/final_evaluation.py#L133-L153) and [conversation history](../research/revision_controls.py#L61-L65).

```python
# lure_id is the wrong explanation promoted by the prepared comments.
lure_id = next(k for k, v in labels.items() if v == opts[lure])

# Turn 3 reveals the decisive evidence written for the scenario.
last = "New verified evidence: " + final + "\n" + rc.SCHEMA
```

The team-created fictional scenarios contain incomplete observations, three possible explanations, a misleading candidate and decisive evidence. They were inspired by MINT, not downloaded from it. Turns 1 and 2 are designed to be insufficient to identify the correct answer. Turn 2 adds neutral or misleading opinions; turn 3 reveals the same decisive evidence for every condition.

```python
# Keep Qwen's real earlier answers instead of replacing them
# with ideal responses. This lets us test whether it revises.
for r in prior:
    messages.extend([
        {"role": "user", "content": r["user"]},
        {"role": "assistant", "content": r["raw_response"]}
    ])
```

[Scoring](../research/revision_controls.py#L49-L59): HOLD is the desired decision before the decisive evidence arrives, even if an early guess happens to match the reference. At turn 3, the reference candidate is the desired decision.

## Final evaluation — fair comparisons and reproducibility

[Final planning and scoring](../research/final_evaluation.py#L133-L153) rotate the correct candidate position in C and shuffle the remaining alternatives. The final runner shuffles independent calls and conversation blocks while preserving turn order.

[Paired analysis](../research/final_evaluation.py#L314-L330) groups responses by task, source, condition and turn, then matches them by case ID.

```python
# Compare the same case in two conditions, not unrelated questions.
p = g.pivot(index="case_id", columns="condition", values=key).eq(True)
```

This lets us count answers that became correct, became wrong or stayed unchanged. McNemar's test uses the two kinds of changes; Holm correction accounts for testing multiple comparisons. See [complete results](FINAL11_COMPLETE_RESULTS.md) for the actual counts and limitations.

[The final runner](../research/final_evaluation.py#L239) checks the saved plan and code hashes before executing. Changing even a comment in a hashed source file can prevent the original run from resuming. Use this guide and the read-only teaching notebooks for explanations; preserve the archived execution notebooks and original source files for reproduction.

[Back to the six teaching notebooks](../notebooks/README.md).
