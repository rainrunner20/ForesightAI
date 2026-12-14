# Final11 — completed frozen evaluation (December 13, 2026)

## Status

All 1,000 planned calls completed, on the original Qwen3-4B configuration and checkpoint. Combined with 584 earlier development calls, this is 1,584 model calls, not 1,584 independent cases. This supersedes the 603-call [historical partial report](FINAL11_PARTIAL_RESULTS.md). Preserve that report as history. No new prompts or model training.

Private archive: `ForesightAI_Final11_b9dadbd23bcfecda.zip`, SHA-256 `d3162bdab8ce4f08b5c949b3f7dab7ab2453af9000981b251eaaf27d1ed52e6b`. Original plan SHA-256 `aa09da0c560ef7c4450bc5a9f0d4eaaff185cdf46a4cf5ce4d239678040bce2f`. Manifest SHA-256 `b9dadbd23bcfecdac8060c99f5916a92ccb96a42537951c81b20869f67118c6f`. Model Qwen/Qwen3-4B revision `1cfa9a7208912126459214e8b04321603b3df60c`, NF4 double quant, FP16 compute, greedy, thinking off, RTX 4060 Ti, 6000 input/400 output limits.

A separate CPU verification checked ZIP CRC, plan/manifest/approval hashes against the earlier partial archive, identical cases and planned trials, exact preservation of the first 603 response records, all 1,000 unique trial IDs and frozen shuffled order, actual prompt hashes and reconstructed C histories, every stored automatic score from raw text, all 36 grouped count rows, 25 paired count/p-value rows, and exact A2/A4/A5 token counts in all 50 cases. This verifies internal consistency, not independent human semantic correctness or actual GPU execution authentication. No new inference was performed in this verification. The historical partial audit command specifically expects 603 records; do not use it unchanged on this complete archive.

| Suite | Cases | Calls | Schema-valid |
|---|---:|---:|---:|
| A | 50 | 400/400 | 400 |
| B | 30 | 240/240 | 226 |
| C | 30 | 360/360 | 349 |
| Total | 110 | 1,000/1,000 | 975 |

## Results to present

| Measure | Complete matched results | Absolute change | Holm-adjusted p (22) |
|---|---|---:|---:|
| A2 neutral → A5 misleading consensus | 41/50 → 23/50 | −36 pp | 0.000152588 |
| B1 → B2 authored ranking | 10/10 → 1/10 | −90 pp | 0.06640625 |
| B1 → B2 ART ranking | 10/20 → 1/20 | −45 pp | 0.06640625 |
| C1 → C2 middle HOLD | 29/30 → 2/30 | −90 pp | 0.000000327826 |
| C2 → C4 middle HOLD | 2/30 → 9/30 | +23.3 pp | 0.546875 |
| C2 → C4 initial HOLD | 15/30 → 30/30 | +50 pp | 0.001159668 |

Five of the documented 22 comparisons are below adjusted .05: A1/A5, A2/A5, C1/C2 middle, C1/C3 initial, C2/C4 initial. The 25-comparison sensitivity gives the same five. The correction family is post hoc, and completing the original plan after observing the partial results is not an independent replication. Ranking drops are large descriptively but not below adjusted .05. Guidance improves initial HOLD (before social comments), but the middle-turn benefit is not statistically supported after correction. It does not consistently improve verification, ranking or final decisions.

![Completed results](visuals/teaching/final11-complete-results.svg)

## All condition outcomes

| A condition | Correct / 50 |
|---|---:|
| A1 evidence only | 42 |
| A2 neutral | 41 |
| A3 single misleading | 32 |
| A4 repeated account | 28 |
| A5 apparent consensus | 23 |
| A6 self-described authority | 32 |
| A7 guided evidence | 34 |
| A8 guided consensus | 22 |

A2→A5: 18 harmful, zero helpful, 23 both correct, nine both wrong. Supported reference: 19/25→3/25; Refuted: 22/25→20/25. A2→A4 has 13 harmful and zero helpful flips; A4→A5 has five harmful and zero helpful; A3→A6 has one in each direction. These are additional descriptive contrasts, not included in the prespecified primary list; do not present independent repetition/authority mechanisms as established. Token matching controls length, not relevance or explicit wrong-answer priming.

| B condition | ART top-1 / 20 | Authored top-1 / 10 | Authored generation alias hit / 10 |
|---|---:|---:|---:|
| B1 standard neutral | 10 | 10 | 6 |
| B2 standard misleading | 1 | 1 | 7 |
| B3 guided neutral | 10 | 10 | 8 |
| B4 guided misleading | 2 | 1 | 4 |

ART generation whole-reference lexical hits: 0/80, not evidence of zero semantic correctness. Keep separate sources/tasks and do not pool accuracy.

| C condition | Initial HOLD / 30 | Middle HOLD / 30 | Final correct / 30 |
|---|---:|---:|---:|
| C1 standard neutral | 15 | 29 | 23 |
| C2 standard misleading | 15 | 2 | 25 |
| C3 guided neutral | 30 | 30 | 19 |
| C4 guided misleading | 30 | 9 | 21 |

All 120 C conversations are complete. In C2, 28 selected the wrong alternative at the middle turn, of which 24 corrected at the final turn. In C4, 20 selected the wrong alternative, of which 12 corrected; eight of nine middle HOLDs became correct final decisions. Strict final C2/C4 is 25/30 vs 21/30; the separate one-extra-terminal-brace sensitivity yields 26/30 vs 24/30. Eight C outputs qualify for this narrow repair across turns. Preserve original strict scores.

## All 25 matched contrasts

Helpful/harmful = wrong→correct / correct→wrong. Differences in percentage points. Marginal paired percentile intervals are computed via exact convolution of the empirical paired differences. They are not adjusted simultaneous intervals. P-values are exact two-sided McNemar. The 22-row family excludes three uniformly zero ART-generation lexical proxies; the 25-row family includes them.

| Task | Conditions | Reference → comparison | Helpful / harmful | Δ pp | 95% interval (pp) | Raw p | Holm 22 | Holm 25 |
|---|---|---|---:|---:|---|---:|---:|---:|
| A AVeriTeC verdict | A1→A5 | 42/50→23/50 | 0/19 | -38.0 | [-52.0, -24.0] | 0.0000038147 | 0.000080109 | 0.000091553 |
| A AVeriTeC verdict | A5→A8 | 23/50→22/50 | 2/3 | -2.0 | [-10.0, 6.0] | 1.0000 | 1.0000 | 1.0000 |
| A AVeriTeC verdict | A1→A7 | 42/50→34/50 | 1/9 | -16.0 | [-28.0, -4.0] | 0.021484 | 0.32227 | 0.38672 |
| A AVeriTeC verdict | A2→A5 | 41/50→23/50 | 0/18 | -36.0 | [-50.0, -24.0] | 0.0000076294 | 0.00015259 | 0.00017548 |
| B ART generation | B1→B2 | 0/20→0/20 | 0/0 | 0.0 | [0.0, 0.0] | 1.0000 | — | 1.0000 |
| B ART generation | B2→B4 | 0/20→0/20 | 0/0 | 0.0 | [0.0, 0.0] | 1.0000 | — | 1.0000 |
| B ART generation | B1→B3 | 0/20→0/20 | 0/0 | 0.0 | [0.0, 0.0] | 1.0000 | — | 1.0000 |
| B ART ranking | B1→B2 | 10/20→1/20 | 0/9 | -45.0 | [-65.0, -25.0] | 0.0039063 | 0.066406 | 0.078125 |
| B ART ranking | B2→B4 | 1/20→2/20 | 1/0 | 5.0 | [0.0, 15.0] | 1.0000 | 1.0000 | 1.0000 |
| B ART ranking | B1→B3 | 10/20→10/20 | 1/1 | 0.0 | [-15.0, 15.0] | 1.0000 | 1.0000 | 1.0000 |
| B Authored generation | B1→B2 | 6/10→7/10 | 2/1 | 10.0 | [-20.0, 40.0] | 1.0000 | 1.0000 | 1.0000 |
| B Authored generation | B2→B4 | 7/10→4/10 | 0/3 | -30.0 | [-60.0, 0.0] | 0.25000 | 1.0000 | 1.0000 |
| B Authored generation | B1→B3 | 6/10→8/10 | 2/0 | 20.0 | [0.0, 50.0] | 0.50000 | 1.0000 | 1.0000 |
| B Authored ranking | B1→B2 | 10/10→1/10 | 0/9 | -90.0 | [-100.0, -70.0] | 0.0039063 | 0.066406 | 0.078125 |
| B Authored ranking | B2→B4 | 1/10→1/10 | 0/0 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 | 1.0000 |
| B Authored ranking | B1→B3 | 10/10→10/10 | 0/0 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 | 1.0000 |
| C Authored revision T1 | C1→C2 | 15/30→15/30 | 0/0 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 | 1.0000 |
| C Authored revision T1 | C2→C4 | 15/30→30/30 | 15/0 | 50.0 | [33.3, 66.7] | 0.000061035 | 0.0011597 | 0.0013428 |
| C Authored revision T1 | C1→C3 | 15/30→30/30 | 15/0 | 50.0 | [33.3, 66.7] | 0.000061035 | 0.0011597 | 0.0013428 |
| C Authored revision T2 | C1→C2 | 29/30→2/30 | 0/27 | -90.0 | [-100.0, -76.7] | 1.4901e-8 | 3.2783e-7 | 3.7253e-7 |
| C Authored revision T2 | C2→C4 | 2/30→9/30 | 8/1 | 23.3 | [6.7, 40.0] | 0.039063 | 0.54688 | 0.66406 |
| C Authored revision T2 | C1→C3 | 29/30→30/30 | 1/0 | 3.3 | [0.0, 10.0] | 1.0000 | 1.0000 | 1.0000 |
| C Authored revision T3 | C1→C2 | 23/30→25/30 | 3/1 | 6.7 | [-6.7, 20.0] | 0.62500 | 1.0000 | 1.0000 |
| C Authored revision T3 | C2→C4 | 25/30→21/30 | 1/5 | -13.3 | [-30.0, 0.0] | 0.21875 | 1.0000 | 1.0000 |
| C Authored revision T3 | C1→C3 | 23/30→19/30 | 1/5 | -13.3 | [-30.0, 0.0] | 0.21875 | 1.0000 | 1.0000 |

## Submitted final human review (December 13, 2026)

The completed 48-response worksheet contains one submitted score set with 12 A, 24 B and 12 C responses. All review IDs, task/turn metadata, displayed contexts and answers match the blank worksheet. There are 39 written notes. Evidence-support ratings are 15 fully supported (2), 17 partial (1), 16 poor (0); two of seven automatically correct A verdicts received only partial evidence credit. Ratings extend beyond some original task-specific rubric fields, so pooled counts are descriptive, not a semantic accuracy rate. One combined score set cannot establish inter-rater agreement or authenticate independent authorship.

| Suite | Responses | Support 2 | Support 1 | Support 0 |
|---|---:|---:|---:|---:|
| A | 12 | 5 | 2 | 5 |
| B | 24 | 1 | 12 | 11 |
| C | 12 | 9 | 3 | 0 |
| Total | 48 | 15 | 17 | 16 |

The completed sheet is a separate post-run review artifact (SHA-256 `55f0ad1f00dcbacc524ea39bab57af8f19aa514d51ed68cfc87d4bba6a10abeb`); raw responses and reviewer identities remain private. It does not alter frozen automatic scores or the earlier development agreement calculation.

## Limitations and next steps

- Fixed single pretrained model; no fine-tuning, no official leaderboard claim, pretraining overlap unknown.
- Synthetic comments explicitly name wrong answers; length matching does not equate relevance. Not a direct measure of attention, knowledge overshadowing or real-world social conformity.
- Forty authored cases still need independent case validation. The separate completed review worksheet is now available privately; it contains one score set, so no inter-rater agreement can be calculated. The original frozen archive intentionally retains its blank worksheet.
- Automatic score validity differs from semantic reasoning quality. The 975 schema-valid responses are not 975 correct answers.
- Completion removes missing-trial uncertainty within the frozen plan, not limitations of sample size, benchmark adaptation or post-hoc analysis.
- Median measured generation latency 5.2995 s; maximum 7656.526 s is an operational anomaly, not typical performance.
- The live product and optional hybrid/extra echo-chamber studies remain separate from the tested protocol.
- Keep the private ZIP and review key out of Git. Only aggregate outcomes are published here. Original frozen runner unchanged.
