# Why the ART text check missed an exact copy

Our final study recorded **zero matches in 80 generated answers** on ART (20 stories under four conditions). We checked what the original Python scorer would do if we gave it the expected answers directly. It missed every one. That makes this score unsuitable for judging how well Qwen explained the stories.

## One example from the dataset

In [ART-val-756](../datasets/art/selected_cases.json), Jackson wants a milkshake. The next observation says he drank one. The dataset fills in the missing step with “Jackson put ice cream, syrup and milk in the blender.”

The scorer searches for that whole sentence, including the period. We put the exact sentence in a valid response and compared it with itself.

| Input ending | Reference ending | Result |
|---|---|---|
| `blender.` | `blender.` | Miss |
| `blender` | `blender` | Match |

The [generation scorer](../research/hypothesis_controls.py#L83-L88) requires a word boundary (`\b`) on both sides of the reference. At the end of a string, the final letter in `blender` creates that boundary. A period at the end does not. All 20 selected ART references end with a period.

![Exact references scored 0/20. Removing both final periods gave 20/20.](visuals/art-punctuation.svg)

## Reproduce the check

From the repository root, run the following command with Python.

```bash
python -m tools.check_art_scoring
```

| Constructed input | Checks passed |
|---|---:|
| Exact reference sentence, original scorer | 0/20 |
| Remove the terminal period from both strings in memory | 20/20 |
| Supply the reference ID first in a complete ranking | 20/20 |

The [check](../tools/check_art_scoring.py) uses constructed inputs and the public case file. It never calls Qwen or writes to the data. The two 20/20 counts describe the check itself. They tell us nothing about how many of Qwen’s original responses were correct.

## How this affects the study

The [archived tables](FINAL11_COMPLETE_RESULTS.md) retain the original counts for reproducibility. The three ART generation comparisons provide no useful evidence about model behavior. The 22-comparison analysis already excluded them. The [ranking branch](../research/final_evaluation.py#L214-L228) checks the order of candidate IDs independently.

A new evaluation would need the original generated answers, a separately tested rule and review of paraphrases. Even a perfect string match can occur inside a sentence that denies the proposed explanation.
