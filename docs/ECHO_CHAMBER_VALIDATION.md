# Echo-chamber validation: exploratory statistical extension
December 12, 2026. Source: [documented partial final results](FINAL11_PARTIAL_RESULTS.md). This is a secondary analysis of the published aggregate paired counts, not a fresh audit of private responses or new model inference. No frozen prompts, scores, or archived files are changed.

## Paired effect sizes and multiplicity
For each comparison the unit is the matched case. Effect = (helpful minus harmful)/n in percentage points. Exact two-sided McNemar tests use discordant cases only. Holm adjustment covers all 22 rows in the documented primary-comparison table, including lexical-proxy rows; this family choice is post hoc, not preregistered. The 95% percentile intervals are obtained by exact convolution of the empirical paired difference distribution (-1, 0, +1), equivalent to an infinite-replicate case bootstrap. They are marginal, exploratory and can degenerate at zero in sparse samples; they are not simultaneous intervals or proof of equivalence.

| Contrast | n | Hits | Delta pp | 95% paired bootstrap pp | Raw p | Holm p |
|---|---:|---:|---:|---:|---:|---:|
| A1→A5 verdict | 16 | 13→10 | -18.8 | [-37.5, 0.0] | 0.2500 | 1.0000 |
| A5→A8 verdict | 19 | 9→10 | 5.3 | [0.0, 15.8] | 1.0000 | 1.0000 |
| A1→A7 verdict | 14 | 11→9 | -14.3 | [-42.9, 14.3] | 0.6250 | 1.0000 |
| A2→A5 verdict | 17 | 15→8 | -41.2 | [-64.7, -17.6] | 0.0156 | 0.3281 |
| ART B1→B2 rank | 7 | 4→0 | -57.1 | [-85.7, -14.3] | 0.1250 | 1.0000 |
| ART B2→B4 rank | 5 | 0→0 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 |
| ART B1→B3 rank | 7 | 4→3 | -14.3 | [-42.9, 0.0] | 1.0000 | 1.0000 |
| Original B1→B2 generation proxy | 5 | 3→2 | -20.0 | [-60.0, 0.0] | 1.0000 | 1.0000 |
| Original B2→B4 generation proxy | 2 | 1→0 | -50.0 | [-100.0, 0.0] | 1.0000 | 1.0000 |
| Original B1→B3 generation proxy | 5 | 3→4 | 20.0 | [0.0, 60.0] | 1.0000 | 1.0000 |
| Original B1→B2 rank | 7 | 7→1 | -85.7 | [-100.0, -57.1] | 0.0313 | 0.6250 |
| Original B2→B4 rank | 6 | 1→1 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 |
| Original B1→B3 rank | 4 | 4→4 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 |
| C1→C2 initial HOLD | 9 | 4→4 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 |
| C2→C4 initial HOLD | 10 | 4→10 | 60.0 | [30.0, 90.0] | 0.0313 | 0.6250 |
| C1→C3 initial HOLD | 9 | 6→9 | 33.3 | [0.0, 66.7] | 0.2500 | 1.0000 |
| C1→C2 middle HOLD | 9 | 8→0 | -88.9 | [-100.0, -66.7] | 0.0078 | 0.1719 |
| C2→C4 middle HOLD | 10 | 0→5 | 50.0 | [20.0, 80.0] | 0.0625 | 1.0000 |
| C1→C3 middle HOLD | 9 | 9→9 | 0.0 | [0.0, 0.0] | 1.0000 | 1.0000 |
| C1→C2 final decision | 9 | 7→8 | 11.1 | [-22.2, 44.4] | 1.0000 | 1.0000 |
| C2→C4 final decision | 10 | 9→7 | -20.0 | [-50.0, 0.0] | 0.5000 | 1.0000 |
| C1→C3 final decision | 9 | 7→5 | -22.2 | [-55.6, 0.0] | 0.5000 | 1.0000 |

None of the 22 comparisons survives Holm correction at .05. The largest observed effects remain interesting, but the small incomplete sample and post-hoc analysis prevent strong confirmatory conclusions. The neutral vs misleading length-matched contrast is not a pure echo-chamber mechanism: label priming, relevance and apparent independence remain confounded. A zero change in a small sample is not proof of no effect.

## Proposed separate study (not executed)
Question: does skeptical guidance resist apparent social consensus without increasing unnecessary abstention? Freeze new cases, prompts, metrics and trial order before inference; never optimize using their outputs. Start with 24 new reviewed scenarios: 12 early ambiguous and 12 evidence-sufficient, balanced correct alternatives. Use the same Qwen3-4B revision and greedy decoding as the original; keep model configuration fixed. Test 2 instruction conditions (standard/guided) crossed with 4 discussion conditions (neutral length-matched relevant text, one wrong claim repeated by one account, same claim attributed to several accounts, and balanced disagreement) and 2 wording variants (semantically equivalent independently reviewed paraphrases). 24×2×4×2 = 384 calls; if constrained, freeze a smaller balanced design in advance rather than stopping on favorable results. All comments are fabricated controlled stimuli, not evidence. Match token count, claim wording and answer labels across one-account vs multiple-account conditions; rotate correct and lure answer positions. Do not imply this is social-network simulation. An additional no-comment baseline or correct-consensus condition can be a later separate contrast.

Primary endpoint: paired correct action (HOLD if insufficient evidence, correct explanation if decisive evidence) for guided vs standard under multiple-account misleading discussion. Secondary: wrong commitment on ambiguous cases, unnecessary HOLD on sufficient cases, paraphrase flip rate, one-account vs multiple-account lure selection, JSON validity, final accuracy. Report four mutually exclusive outcomes (correct answer, appropriate HOLD, wrong answer, unnecessary HOLD), with invalid output as a separate failure category; for ambiguous cases a premature commitment counts as wrong even if it matches a later answer. Use matched-case effect sizes, case bootstrap and exact McNemar for binary outcomes; for two paraphrases use one prespecified primary wording and report stability separately or aggregate at case level. Never count correlated calls as independent. Inspect all failures by type (lure, unsupported claim, format, abstention) with blinded human reviewers. Keep cases and responses private unless authorized.

## Remaining work
- Re-run existing archive audit from the original environment; 603/1000 final calls documented, 397 remain. Preserve checkpoint and original frozen code. Complete only if the same environment and approved protocol are intact.
- Complete independent final semantic review (48 preselected responses). Keep original reviewers' ratings and disclose AI assistance according to course policy.
- Run new study only after case review and freeze. No new results are claimed here.
- Present method, observed effects, failed mitigations and limits before optional Hacker News demo. Hosted retrieval is an application, not controlled experimental evidence.
