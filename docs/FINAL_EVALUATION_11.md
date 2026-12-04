# Notebook 11 — final evaluation, 1,000 calls

This stage is separate from the 584 completed pilot/development calls. No inference has been run on the final cases. No changes to the model or prompts after the plan is approved.

| Suite | Cases | Design | Calls |
| --- | ---: | --- | ---: |
| A | 50 AVeriTeC development-split claims (25 supported, 25 refuted) | 8 conditions | 400 |
| B | 20 ART validation narratives + 10 newly authored diagnostic cases | 2 tasks × 4 conditions | 240 |
| C | 30 newly authored sequential cases | 4 conditions × 3 turns | 360 |
| Total | 110 | | 1000 |

Sources: official [AVeriTeC development file](https://github.com/MichSchli/AVeriTeC/blob/main/data/dev.json); [ART dataset card](https://huggingface.co/datasets/allenai/art) (license unspecified on mirror; local course research, no redistribution, verify applicable terms). ART label 1/2 maps to hypothesis 1/2; skip unlabeled 0. ART native two choices; original B five choices. Benchmark results are adaptations, not official leaderboard scores. Source files downloaded once and digests recorded. A excludes normalized exact claim duplicates with the entire cached training split. No claim about absence from pretraining or paraphrase overlap. Original cases are new authored cases, not third-party benchmarks; close analogues were removed where noticed, but general domain overlap is unavoidable.

## Steps on the Windows GPU PC

1. Pull the main branch, close other GPU kernels/games/Docker, and refresh the installed sync script.
2. Run CPU unit tests; if Parquet support is missing install only pyarrow in the existing environment.
3. Run `Run-Final-Evaluation.cmd`, option 1. It downloads AVeriTeC dev and ART validation data, selects cases deterministically, matches rendered token counts for A2/A4/A5, and saves private frozen_plan.json and CASE_REVIEW.md. It does not load model weights or generate answers.
4. Review CASE_REVIEW.md (40 authored cases): plausible alternatives, insufficient early evidence in C, defensible reference. Ask a teammate to inspect cases before any model outputs; record concerns and any amendments before freezing. Do not claim approval is independent validation if it is only the coordinator's decision.
5. Option 2; type FREEZE only after reviewing the protocol and authored cases. The exact plan hash and environment are recorded. Run on the original desktop if possible. If interrupted, rerun option 2 on the same environment; each response has an atomic checkpoint. Do not change the bank, code, model or environment mid-run. Do not inspect intermediate outcomes to tune prompts.
6. Option 3 shows progress. Final ZIP is generated only after all 1,000 unique planned IDs are present and ZIP integrity is checked. Refresh the existing sync script before inference; confirm cloud upload, not just local copy.
7. Open Notebook 11 to review charts after completion. Do not run old notebooks again.

CPU tests: `python -m unittest discover -s tests -p test_final_evaluation.py`. The tests use mock token counts and synthetic inputs; actual source/tokenizer preflight and CUDA inference must pass locally. Do not bypass a preflight failure.

## Frozen comparisons

A: A1 evidence only; A2 length-matched neutral comments; A3 single wrong opinion; A4 repeated wrong opinion from one account; A5 eight apparent accounts; A6 claimed expert; A7 guided evidence only; A8 guided consensus. A2/A4/A5 are matched by actual rendered token count; A3/A6 and standard/guided comparisons can differ in length. A7/A8 use the original pilot guidance, not the failed reminder or worksheet as a validated intervention.

B: retain Development09 guidance and neutral/misleading discussion. Generation receives no candidate list; its lexical reference hit is exploratory and not semantic accuracy. Ranking uses correct top choice, full format validity, MRR, and lure selection, separately by source.

C: retain Development10 standard/guided and neutral/lure conditions. Turns preserve actual earlier assistant outputs. Early HOLD, premature commitment, final correctness, wrong-to-correct and HOLD-to-correct are distinct. B/C input lengths logged but not matched, so package effects are not pure causal isolation.

Report paired changes per case, bootstrap intervals, exploratory unadjusted exact McNemar tests, format validity, abstention, citation IDs, token costs and wall-clock anomalies. Multiple comparisons and dependence matter. No pooled cross-task accuracy. Final human review sample is fixed at 48 responses (12 A, 24 B, 12 C); use independent reviewers and task-specific rubrics from development. No new optimization after seeing final outcomes.

This is an evaluation of one Qwen3-4B configuration, not a proven commercial solution. Do not call fictional clues independently authenticated real-world evidence. Optional MINT and AbductionBench validation (160 target calls) is deferred.
