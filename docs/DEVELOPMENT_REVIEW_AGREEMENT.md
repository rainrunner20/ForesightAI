# Development review agreement — submitted worksheets

Status: preliminary audit of eight submitted Google Sheets, 144 response rows per reviewer. All 144 review IDs and displayed task/turn/context/answer fields matched across the two copies within each notebook. On December 3, 2026, the project coordinator reported that both reviewers confirmed they manually graded the responses independently and did not use AI to generate their scores. This is reviewer self-report relayed by the coordinator, not independent authentication. Archive-level comparison completed; adjudication remains pending. No raw responses, reviewer names, or private links are reproduced here.

| Notebook | Dimension | Exact agreements / jointly rated | Unweighted Cohen's kappa |
| --- | --- | ---: | ---: |
| 05 | Evidence support | 44/48 | 0.778 |
| 05 | Verdict–reason consistency | 45/48 | 0.797 |
| 07 | Evidence support | 42/48 | 0.792 |
| 07 | Verdict–reason consistency | 45/48 | 0.878 |
| 09 | Plausibility | 24/24 | 1.000 |
| 09 | Coverage | 24/24 | 1.000 |
| 09 | Unsupported assertions | 15/24 | 0.385 |
| 10 | Evidence support | 23/24 | 0.906 |
| 10 | Appropriate uncertainty | 20/24 | 0.639 |
| 10 | Revision | 7/7 | Undefined (all paired scores are 2) |

Descriptive pooled exact agreement = 289/319 = 90.6%; 30 mismatched field ratings. This mixes rubric dimensions and dependent observations; report per-dimension statistics rather than treating pooled ratings as independent trials. No pooled kappa. Both reviewers left 17 revision fields blank, including 16 early turns and one final turn; the latter was verified against the original conversation as HOLD-to-correct and correctly excluded. Blank fields are excluded, not zero. All other score fields are populated and within 0–2. Written notes are nonempty on 114/144 and 129/144 rows respectively; blanks are not equivalent to zero ratings.

The largest disagreement concerns unsupported assertions in Notebook09 (nine one-point discrepancies). The packet's rubric uses 0 = many material unsupported claims, 1 = some, 2 = none. Confirm both reviewers used this direction, then discuss discrepant IDs privately. Preserve the original ratings and store consensus separately. Do not change the original agreement statistic after discussion.

Next: preserve the original scores and the coordinator's reported confirmation; discuss discrepant ratings using the original archived responses; report limitations and adjudication separately. These ratings concern development, not held-out evaluation.

## Archive-level audit and teaching findings

All four original ZIPs passed CRC checks. All 144 review IDs align within notebooks with archived review keys. Both spreadsheet copies have identical conversion differences: 16 context fields in 05, 28 fields in 07, and one answer in 09. All are whitespace/JSON indentation changes except one 07 justification with a redundant location phrase added; use the original archived text. No substantial change of meaning was observed. Notebook10 revision applicability was verified against original turns (seven earlier wrong commitments corrected, one HOLD-to-correct, 16 early turns). All 30 disputed field ratings differ by one point. Preserve original scores; no AI adjudication is passed off as independent human judgment.

| Development sample | Auto-correct count | Both evidence scores 2 among correct | At least one evidence score below 2 among correct |
| --- | ---: | ---: | ---: |
|05|36|36|0|
|07|22|20|2|
|10|17|16|1|

Notebook09: in the selected 12 generation responses, six lexical reference hits, 11 valid outputs, and only two responses with both plausibility scores 2. In the selected 12 ranking responses, one reference top-1, 12 valid outputs, and one with both plausibility scores 2. Do not equate lexical hit or JSON validity with sound reasoning. Notebook10: both uncertainty scores 2 on 8/8 initial, 1/8 middle, and 8/8 final turns. Human review exposed a correct final conclusion with a flawed inference. These are selected development responses, not held-out generalization results.

A detailed private audit with discrepant review IDs is in the authorized Human Evaluation folder. Clarify unsupported-assertion severity and whether acknowledging uncertainty while committing warrants partial credit; preserve both original ratings. If no adjudication is completed, present original ratings and limitations instead of invented consensus.
