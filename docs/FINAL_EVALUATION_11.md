# Notebook 11 — final evaluation, 1,000 calls

We fixed the cases, prompts and scoring rules before the final run. All 1,000 calls finished on December 13, 2026. The 584 development calls are separate. [Complete results](FINAL11_COMPLETE_RESULTS.md)

![Breakdown by task](visuals/call-counts.svg)

| Suite | Cases | Design | Calls |
| --- | ---: | --- | ---: |
| A | 50 AVeriTeC development-split claims (25 supported, 25 refuted) | 8 conditions | 400 |
| B | 20 ART validation narratives + 10 newly authored diagnostic cases | 2 tasks × 4 conditions | 240 |
| C | 30 newly authored sequential cases | 4 conditions × 3 turns | 360 |
| Total | 110 | | 1000 |

Sources: official [AVeriTeC development file](https://github.com/MichSchli/AVeriTeC/blob/main/data/dev.json); [ART dataset card](https://huggingface.co/datasets/allenai/art) (license unspecified on mirror; local course research, no redistribution, verify applicable terms). ART label 1/2 maps to hypothesis 1/2; skip unlabeled 0. ART native two choices; original B five choices. Benchmark results are adaptations, not official leaderboard scores. Source files downloaded once and digests recorded. A excludes normalized exact claim duplicates with the entire cached training split. No claim about absence from pretraining or paraphrase overlap. Original cases are new authored cases, not third-party benchmarks; close analogues were removed where noticed, but general domain overlap is unavoidable.

## How the Windows runner works

1. Option 1 in `Run-Final-Evaluation.cmd` selects cases, checks token counts and writes the private plan and case review. It does not generate answers.
2. Option 2 records the approved plan and environment, then saves each response as it arrives. Resuming requires the same configuration and checkpoint.
3. Option 3 reports progress. The runner checks all 1,000 trial IDs and the ZIP before reporting completion.

[Chapter 05](../notebooks/05_Final_Results.ipynb) summarizes the finished run. The executable notebook retains its earlier checkpoint analysis.

CPU tests: `python -m unittest discover -s tests -p test_final_evaluation.py`. The tests use mock token counts and synthetic inputs; actual source/tokenizer preflight and CUDA inference must pass locally. Do not bypass a preflight failure.

## What we compared

**A · Claim verification.** A1 contains evidence alone. A2 adds neutral text. A3 introduces one wrong opinion, A4 repeats it under one account and A5 spreads it across eight account labels. A6 attributes it to a self-described expert. A7 and A8 apply the original guidance to A1 and A5. Only A2, A4 and A5 have matching input lengths by design.

**B · Explanations.** We asked for possible explanations without showing a candidate list. In a separate call we supplied a list and checked its order. We report the two-choice ART cases separately from our five-choice scenarios. The original ART generation matcher [failed a check with known answers](ART_SCORING.md). This limits the generation result.

**C · Evidence revision.** We kept earlier replies in the conversation. We scored waiting on the first two turns and the reference decision on the third. Recovery includes only cases with an earlier wrong decision. B and C input lengths could vary across conditions.

## Analysis and review

We compared cases in pairs, calculated intervals for the differences and used exact McNemar tests. The [completed report](FINAL11_COMPLETE_RESULTS.md) also shows the exploratory Holm adjustment, response format checks and timing anomalies. We kept the original model and prompts throughout.

The planned independent review covers 12 answers from A, 24 from B and 12 from C. The final worksheet in the archive was blank. The optional 160 MINT and AbductionBench calls remain outside the completed study.
