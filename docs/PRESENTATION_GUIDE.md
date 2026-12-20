# What changed on the same 50 claims?

![Verdicts by prompt version](visuals/verdict-counts.svg)

Qwen got 41 claims right with neutral comments and 23 with misleading comments. Did 18 answers get worse, or did some improve while others got worse? Matching the same claim across both runs gives the answer.

| Neutral result | Correct with misleading comments | Wrong with misleading comments |
|---|---:|---:|
| Correct | 23 stayed correct | **18 became wrong** |
| Wrong | **0 improved** | 9 stayed wrong |

![The 50 claims grouped by outcome](visuals/paired-verdicts.svg)

Each claim appears in one cell. The 23 and 9 stayed the same. The other 18 all changed in one direction. Accuracy fell from 82% to 46%, a drop of 36 percentage points.

McNemar’s test asks how surprising that imbalance would be if changes in either direction were equally likely. We also used the Holm adjustment because checking many comparisons increases the chance that one looks convincing by accident. We chose the group of tests after seeing results, so this analysis is exploratory.

A useful distinction is that the experiment changed both the apparent agreement and the answer being suggested. The drop tells us what happened when those appeared together. It can’t tell us which one mattered more.

[All paired comparisons](FINAL11_COMPLETE_RESULTS.md) · [Visual guide](presentation/)
