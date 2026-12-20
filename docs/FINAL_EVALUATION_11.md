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

## Frozen comparisons

A: A1 evidence only; A2 length-matched neutral comments; A3 single wrong opinion; A4 repeated wrong opinion from one account; A5 eight apparent accounts; A6 claimed expert; A7 guided evidence only; A8 guided consensus. A2/A4/A5 are matched by actual rendered token count; A3/A6 and standard/guided comparisons can differ in length. A7/A8 use the original pilot guidance, not the failed reminder or worksheet as a validated intervention.

B: retain Development09 guidance and neutral/misleading discussion. Generation receives no candidate list; its lexical reference hit is exploratory and not semantic accuracy. Ranking uses correct top choice, full format validity, MRR, and lure selection, separately by source.

C: retain Development10 standard/guided and neutral/lure conditions. Turns preserve actual earlier assistant outputs. Early HOLD, premature commitment, final correctness, wrong-to-correct and HOLD-to-correct are distinct. B/C input lengths logged but not matched, so package effects are not pure causal isolation.

Report paired changes per case, bootstrap intervals, exploratory unadjusted exact McNemar tests, format validity, abstention, citation IDs, token costs and wall-clock anomalies. Multiple comparisons and dependence matter. No pooled cross-task accuracy. Final human review sample is fixed at 48 responses (12 A, 24 B, 12 C); use independent reviewers and task-specific rubrics from development. No new optimization after seeing final outcomes.

This is an evaluation of one Qwen3-4B configuration, not a proven commercial solution. Do not call fictional clues independently authenticated real-world evidence. Optional MINT and AbductionBench validation (160 target calls) is deferred.
