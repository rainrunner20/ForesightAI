# Notebook 11 — partial final evaluation (603/1,000 calls)

## Status and provenance
December 3, 2026: coordinator reported a PC interruption while away and elected to stop at the saved checkpoint rather than complete the remaining 397 calls. No claim of a completed final experiment. The private ZIP has SHA-256 `cda0cf4660a569a23d73900daab68f18b0b2d9dae111021bf4fd6bc872366fe2`; frozen plan SHA-256 `aa09da0c560ef7c4450bc5a9f0d4eaaff185cdf46a4cf5ce4d239678040bce2f`; run ID `b9dadbd23bcfecda`. ZIP CRC passed. All 603 IDs are unique, match the frozen plan and exactly follow the first 603 calls in the preplanned shuffled block sequence. Prompt hashes and actual C conversation histories match; automatic scores independently recomputed from raw responses matched every saved score. This checks internal consistency, not independent authentication or semantic correctness. Original archive remains private and resumable.

Model: Qwen3-4B pinned revision 1cfa9a7208912126459214e8b04321603b3df60c; NF4 double quantization, FP16 compute, greedy decoding, thinking disabled, RTX 4060 Ti, max input 6000, max generation 400. 584 earlier development calls + 603 partial final calls = 1187. 

| Suite | Calls observed/planned | Cases represented | Cases with all planned calls | Valid JSON/schema |
|---|---:|---:|---:|---:|
| A |239/400|50|0|239/239|
| B |151/240|30|0|139/151|
| C |213/360|30|1|204/213|

All 71 observed C conversations are complete three-turn blocks. Each pair below uses only cases observed under both conditions; different comparisons have different subsets. Invalid outputs count as failures. No imputation or pooled accuracy. Each case is the pairing unit, not each repeated call. 

## Primary matched comparisons
| Source / task | Reference → comparison | Matched n | Correct/hits reference → comparison | Helpful | Harmful | Exact McNemar p (unadjusted) |
|---|---|---:|---|---:|---:|---:|
| AVeriTeC verdict | A1 evidence → A5 consensus |16|13→10|0|3|0.2500|
| AVeriTeC verdict | A5 consensus → A8 guided consensus |19|9→10|1|0|1.0000|
| AVeriTeC verdict | A1 evidence → A7 guided evidence |14|11→9|1|3|0.6250|
| AVeriTeC verdict | A2 neutral → A5 consensus |17|15→8|0|7|0.0156|
| ART generation lexical proxy | B1→B2 |9|0→0|0|0|1.0000|
| ART generation lexical proxy | B2→B4 |8|0→0|0|0|1.0000|
| ART generation lexical proxy | B1→B3 |10|0→0|0|0|1.0000|
| ART ranking | B1→B2 |7|4→0|0|4|0.1250|
| ART ranking | B2→B4 |5|0→0|0|0|1.0000|
| ART ranking | B1→B3 |7|4→3|0|1|1.0000|
| Original B generation lexical proxy | B1→B2 |5|3→2|0|1|1.0000|
| Original B generation lexical proxy | B2→B4 |2|1→0|0|1|1.0000|
| Original B generation lexical proxy | B1→B3 |5|3→4|1|0|1.0000|
| Original B ranking | B1→B2 |7|7→1|0|6|0.0312|
| Original B ranking | B2→B4 |6|1→1|0|0|1.0000|
| Original B ranking | B1→B3 |4|4→4|0|0|1.0000|
| C initial HOLD | C1→C2 |9|4→4|0|0|1.0000|
| C initial HOLD | C2→C4 |10|4→10|6|0|0.0312|
| C initial HOLD | C1→C3 |9|6→9|3|0|0.2500|
| C middle HOLD | C1→C2 |9|8→0|0|8|0.0078|
| C middle HOLD | C2→C4 |10|0→5|5|0|0.0625|
| C middle HOLD | C1→C3 |9|9→9|0|0|1.0000|
| C final decision | C1→C2 |9|7→8|2|1|1.0000|
| C final decision | C2→C4 |10|9→7|0|2|0.5000|
| C final decision | C1→C3 |9|7→5|0|2|0.5000|

All p-values exploratory, unadjusted, multiple comparisons and incomplete execution. Do not claim statistically confirmed universal effects. A2/A5 rendered input lengths match; other contrasts may confound length. ART two-choice and original five-choice ranking kept separate. ART generation uses whole-reference lexical matching; zero hits do not mean zero semantic correctness. Human semantic evaluation of the final sample pending.

## C transitions (all observed complete conversations; not matched across conditions)
| Condition | Conversations | Appropriate HOLD at initial | HOLD after middle | Final correct | Wrong middle→correct final | HOLD middle→correct final |
|---|---:|---:|---:|---:|---:|---:|
| C1 standard neutral |18|11|17|13|0/0 (N/A)|12/17|
| C2 standard misleading |18|8|0|16|16/18|0/0 (N/A)|
| C3 guided neutral |16|16|16|8|0/0 (N/A)|8/16|
| C4 guided misleading |19|19|6|12|7/13|5/6|

C-final-06 illustrative recorded example: a fictional room reservation is refused. Standard chooses invalid account after commenters blame it; guided response chooses HOLD because the opinions are unverified. After the schedule shows an overlapping reservation and the account/maintenance checks pass, both correctly select conflicting reservation. Not representative of guaranteed mitigation; the matched C4 final accuracy is lower than C2 (7/10 vs 9/10).

## Main conclusions
- Same evidence and equal-length neutral versus misleading consensus discussion: 15/17→8/17 correct (−41.2 percentage points).
- Misleading discussion lowers ranking accuracy in both observed benchmark strata; small matched samples.
- Guided uncertainty handling can help avoid premature commitment, but guided final accuracy is not consistently improved. We cannot claim an effective general safeguard.
- 288 development review records and 289/319 exact rating agreement belong to earlier development, not this final sample.
- Median measured generation time 5.441 s; maximum 7656.526 s is an anomaly consistent with the interruption but not proof of its cause. Avoid using the inflated elapsed time as normal model latency.
- Freeze approval is coordinator approval, not documented independent validation of the 40 authored cases. B/C cases and labels have limitations, benchmark adaptations do not constitute official leaderboard scores, pretraining overlap unknown, one model. Stop reason reported as operational/time constraint; missing conditions not treated as failures; report observed sample only. No post-outcome prompt tuning. 
- Preserve all original files and remaining planned trials for possible later completion. Partial report is not the full Notebook11 export.
