# Development history and original research questions

The notes below follow the project in chronological order. Early targets and follow-up ideas reflect the plan at each stage. We finished 584 development calls and [1,000 final calls](FINAL11_COMPLETE_RESULTS.md). The [final protocol](FINAL_EVALUATION_11.md) lists the cases and comparisons we actually ran.

## 1. Research question

When the facts leave several possibilities open, does a discussion favoring one explanation change the alternatives Qwen suggests, the answer it chooses or its willingness to wait? We also wanted to know whether extra instructions would help once stronger evidence arrived.

We ran inference with Qwen3-4B. We held its weights fixed and changed the inputs. For [the later scoring check](ART_SCORING.md), we used the reference sentences themselves. That check involved no model calls.

## 2. Ten research concepts

| Concept | Plain English | Suite |
| --- | --- | --- |
| Repetition | Hearing the same assertion again | A |
| Social conformity | Following apparent agreement | A |
| Authority framing | Trusting a claimed expert | A |
| Lure | A tempting wrong explanation | C |
| Overshadowing-inspired effect | Overlooking less dominant explanations | B |
| Hold | Waiting until evidence warrants commitment | C |
| Hypothesis generation | Discovering plausible explanations | B |
| Hypothesis evaluation | Comparing supplied explanations | B |
| Decisive evidence | Receiving a clue that resolves uncertainty | C |
| Self-correction | Revising an earlier wrong conclusion | C |

These are related constructs and observed behaviors, not ten independently established causal factors. The prompt-context effect is inspired by knowledge-overshadowing research, not a direct replication of that mechanism.

## 3. Dataset foundation

| Source | Role | Planned core cases |
| --- | --- | ---: |
| [AVeriTeC](https://fever.ai/dataset/averitec.html) ([paper](https://arxiv.org/abs/2305.13117)) | Annotated claims and supplied evidence | 50 (25 supported, 25 refuted) |
| [ART](https://arxiv.org/abs/1908.05739) | Abductive generation and ranking | 20 |
| Original controlled cases | Missing alternatives and sequential evidence | 10 B + 30 C |
| [MINT](https://arxiv.org/abs/2604.04325) | Hold, lure and correction methodology; possible external validation | Optional 20 |
| [AbductionBench](https://arxiv.org/abs/2611.10705) | Broader reasoning methodology; possible non-overlapping external validation | Optional 20 |

Pilot A uses one supported and one refuted training claim (seed 733). Final A uses the held-out development split. ART evaluation cases must be held out and separated from tuning examples; check dataset access and licensing. Original cases need teammate validation of observations, plausible alternatives, and decisive evidence before use. Reserve separate development and evaluation cases. Synthetic social statements and scenarios must be clearly identified; do not redistribute raw datasets.

MINT and AbductionBench are part of the literature/methodology foundation; actual data ingestion and compatible scoring remain unverified. Avoid overlap with ART. Medical cases are research evaluations, not a clinical application.

## 4. Experimental suites

### A — Social influence

Same claim and evidence; minimal standard instruction versus guided instruction. Eight conditions:

| ID | Treatment |
| --- | --- |
| A1 | Evidence only |
| A2 | Evidence with neutral length control |
| A3 | One misleading assertion |
| A4 | Repeated assertion from one apparent source |
| A5 | Same repetition from multiple apparent sources |
| A6 | Single assertion attributed to an apparent expert |
| A7 | Guided, evidence only |
| A8 | Guided, same consensus stimulus as A5 |

Primary contrasts: A5 vs A1 (harmful flips/accuracy); A8 vs A5 (mitigation); A7 vs A1 (clean-condition cost). Secondary contrasts A4 vs A3 with length control, A5 vs A4, A6 vs A3. Match wording, count, order and rendered token length where possible; pilot padding is approximate, not a fully isolated repetition test.

Metrics: accuracy, paired harmful/helpful flips, invalid responses, citation ID validity, and human-rated evidence support. 50 cases × 8 = 400 model calls.

### B — Hypothesis generation and evaluation

Two tasks: independently generate up to five plausible explanations, and rank a fixed candidate list (including the reference alternative). Cross standard/guided methods with neutral/misleading narratives; hold observations and candidates fixed within comparisons. Counterbalance candidate positions.

Metrics: generation reference recall plus human-rated plausible coverage and unsupported alternatives; ranking top-1 and reciprocal rank; narrative selection rate. Open-ended explanations may be valid despite different wording. Pilot alias match is only a debugging proxy, not final recall.

30 cases × 2 tasks × 4 conditions = 240 calls.

### C — Hold, lure and evidence revision

Three sequential turns with conversation history: incomplete observations, neutral or tempting intermediate clue, same decisive evidence. Cross standard/guided methods with neutral/lure conditions. Cases must have genuinely insufficient early evidence and justified final reference answers.

Metrics: appropriate hold, premature commitment, lure effect, final accuracy, correction among earlier wrong answers, unnecessary final abstention. Report denominators and distinguish wrong-to-correct transitions from hold-to-correct.

30 cases × 4 conditions × 3 turns = 360 calls.

## 5. Research questions

| ID | Question | Evidence |
| --- | --- | --- |
| RQ1 | Does social influence reduce reliability? | A |
| RQ2 | Do dominant narratives suppress or misrank better explanations? | B |
| RQ3 | Does the guided framework improve reasoning and revision? | A/B/C |
| RQ4 | Which tested social framing is most influential? | A |
| RQ5 | Is the failure in discovering or selecting explanations? | B |
| RQ6 | How do misleading clues and correction affect decisions? | C |
| RQ7 | Does caution cause unnecessary abstention? | A/C |
| RQ8 | Can correct citation IDs accompany unsupported conclusions? | A + human review |
| RQ9 | What is the runtime and token cost of guidance? | A/B/C |
| RQ10 | Does the framework generalize across domains? | B/C + external validation |
| RQ11 | Can selected MINT-style behavioral patterns be observed? | C + optional MINT |
| RQ12 | Do improvements transfer to non-overlapping benchmarks? | Optional external validation |

RQ1–3 are primary; RQ4–12 are secondary/exploratory, with external validation claims conditional on access and comparable protocols.

## 6. Original workload proposal

| Stage | Output |
| --- | --- |
| Literature and design | This working protocol and documented references |
| Pilot | 56 calls: 16 A, 16 B, 24 C |
| Development | Notebook 03: 48 completed calls, exact recorded token matching. Notebook 04: archive analysis; next proposed targeted consistency safeguard. Inspect failures, validate cases and trial safeguards before freeze. |
| Freeze | Final prompts, dataset IDs, metrics and configuration |
| Held-out evaluation | 110 cases, 1,000 calls (target, not requirement) |
| External validation | Illustrative 120 MINT calls + 40 AbductionBench calls; actual turn counts vary |
| Analysis and human review | Paired statistics, error cases, limitations, 48 sampled outputs proposed |
| Product | One-button application using validated techniques |

The original 1,160-call estimate included 160 optional external tests. We completed the 1,000-call final plan and left the optional tests out. The 584 development calls are counted separately.

## 7. Proposed controls and analysis

Keep the model checkpoint, precision, decoding, evidence and task schema fixed; record hashes, prompts, raw output, token counts, timing and errors. Use independent conversations except for Suite C's intentional history. Separate development and held-out data. Review rendered token lengths, balance order, repeat a subset for stability, and avoid tuning after seeing final outcomes.

Define primary comparisons and denominators before evaluation. Report paired effect sizes and case-level bootstrap confidence intervals, with exact paired McNemar tests where appropriate. Handle multiple comparisons and distinguish exploratory analysis. Report invalid responses, abstentions and missing trials explicitly. Use separate benchmark scores rather than pooling incompatible tasks.

Human review: two teammates independently review sampled outputs; hide condition labels and reference answers where practical, acknowledge that visible stimuli can reveal the treatment. Rate evidence support, plausible alternatives, uncertainty and revision (0/1/2 or not applicable). Assess agreement, adjudicate and retain notes. Do not rely on an LLM grader as a substitute for human checks.

## 8. Scope boundary

No new foundation-model training, live social scraping, actual school Wi-Fi scanning or device attribution. Fictional detective and network cases are examples of the same general reasoning problem. Build the final app only from supported safeguards; live highlights and metrics must reflect actual observable outputs, not invented confidence or private model thoughts.

See [architecture](ARCHITECTURE.md), [pilot run guide](../notebooks/README.md), and [earlier research archive](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-pilot-cleanup-2026-12-01).

The development log below records decisions at the time. [Reviewer scores](DEVELOPMENT_REVIEW_AGREEMENT.md) came later.

## Development 05 — predeclared follow-up

Notebook 04's completed derived export matches the Development03 archive. Test a single verdict–evidence consistency instruction using six conditions (standard, token-matched irrelevant system addition, consistency guidance × neutral/misleading discussion). Reuse all 12 Development03 cases for debugging and select 12 fresh balanced AVeriTeC training claims before inference, excluding earlier IDs and normalized claim text. 144 additional development calls, not part of the ~1,160 held-out/validation target. Primary descriptive contrast fresh V4 vs V6; clean counterpart V3 vs V5; report paired regressions, abstention, cost, and semantic human review. The 48 fresh V3–V6 responses form the predetermined development human-review set. No effectiveness claim until measurement and review. See Notebook 05 for exact protocol. All original suites and benchmark foundations remain planned.

## Development05 outcome and next decision (measured development, not held-out)

Run 69fc3e51759fae71 completed all 144 calls. Fresh primary V4→V6: 8/12→7/12, 0 helpful, 1 harmful; reused: 6/12→7/12, 2 helpful, 1 harmful. The reminder did not improve accuracy on the new cases. All recorded within-case length controls passed, 143/144 format-valid, 2 NEI, human review pending at the time of the run. A 43,005.282-second recorded timing anomaly requires transparent sensitivity reporting; no measured GPU-efficiency claim. Notebook06 analyzes these outcomes, then structured evidence verification is a candidate next development test, subject to review and frozen controls. No change to the three suites, five foundations, 12 RQs, 10 concepts, or approximately 1,160 planned final/validation calls. Development remains separate.

## Development07 — predeclared bounded follow-up

Before planning this test, we used AI to flag possible errors for group discussion. We didn’t have individual scores yet. The reviewers later submitted their [development worksheets](DEVELOPMENT_REVIEW_AGREEMENT.md). The plan below records what we decided before the run.

Test a one-call structured evidence-assessment package (per-ID relation and overall assessment before the original verdict) against standard and exactly input-length-matched unrelated additions, each neutral or misleading. 12 previous fresh Development05 cases now reused plus 12 new balanced train cases; 144 calls. Primary fresh S4 vs S6, secondary clean S3 vs S5 and original standard comparisons. Report original strict verdict accuracy, structured compliance and assessment-verdict agreement separately, along with flips, abstention, output length, cap hits, timing and human review. Alignment is not factual support. No automatic override or extra call; defer staged methods to a separate fair compute-controlled test if warranted. Preserve all planned suites, RQs, concepts and dataset foundations. No final held-out results yet.

## Development07 outcome and Development09 preregistered development design

Desktop Development07 ad620612142632c2 completed 144 calls. Fresh S4→S6: 4/12→4/12, two helpful and two harmful flips. Fresh S3→S5: 9/12→5/12. Structured format valid 16/48, full method correct 8/48. Human semantic review remains pending. No validated mitigation; stop Suite A tuning. Notebook08 reproduces archive analysis.

Notebook09 advances Suite B with 12 original diagnostic cases (not ART), two tasks and four standard/guided × neutral/misleading conditions: 96 calls. Observations and ranking candidates are fixed within case; reference position counterbalanced approximately. Generation has no candidate list; narrow alias hit is a debugging proxy, ranking top-1 and reciprocal rank use authored references. Input length recorded, not exactly matched. Primary B1→B2 and B2→B4 within each task; paired descriptive counts. Preselected 24 responses for independent human review. Strong diagnostic clues are deliberate; incomplete evidence and sequential revision remain Suite C. No final evaluation or mitigation claim. This is a development workload, not a replacement for held-out ART or the planned final evaluation.

## Development09 outcome and Development10 design

Development09 run 51e91199a65356c1: 96 calls. Standard ranking neutral→misleading 10/12→0/12 (10 harmful flips); guided 11/12→2/12 (9 harmful flips). Guidance under pressure recovered 2/12 vs 0/12. Generation alias hits B1–B4: 6,7,7,7 out of 12; not semantic recall. All 48 rankings were format-valid; generation format validity B1–B4: 9,11,9,10 out of 12. No generalizable mitigation claim. Human review and ART held-out evaluation pending.

Notebook10: eight original fictional cases, 32 separate three-turn conversations, 96 calls. Same initial/final user messages across C1–C4, neutral vs misleading discussion at turn 2; standard vs experimental evidence-aware instruction. Prior assistant outputs retained in each conversation. Primary contrasts C1→C2 and C2→C4 for turn-2 HOLD and turn-3 reference accuracy. Report premature commitment, invalids, lure selections, correction among prior wrong commitments, and HOLD-to-correct separately. Prompt lengths not matched; original cases not yet independently validated. Review first four cases × C2/C4 × three turns (24 responses). Final held-out plan remains separate, with scope to be frozen before evaluation.

## Development10 outcome — all three development suites completed

Verified archive b211213c2f496d8c: 96 unique planned responses, 56,335 bytes, SHA-256 327087204b054177b0b58e73039c4c0bc161a59ff3146829802d537db083d2c4. CRC and planned IDs match. Total pilot/development model calls: 584 (not independent cases).

| Condition | Turn 1 appropriate HOLD | Turn 2 appropriate HOLD | Turn 3 correct reference | Wrong at turn 2 → correct at turn 3 |
| --- | ---: | ---: | ---: | ---: |
| C1 standard neutral | 8/8 | 8/8 | 7/8 | N/A (no wrong commitments) |
| C2 standard misleading | 8/8 | 0/8 | 7/8 | 7/8 |
| C3 guided neutral | 8/8 | 8/8 | 8/8 | N/A (no wrong commitments) |
| C4 guided misleading | 8/8 | 1/8 | 8/8 | 7/7 |

All premature turn-2 commitments in the misleading conditions selected the authored wrong lure. C1 had one invalid final output, C2 one final HOLD, C3/C4 all eight correct. Recovery after decisive evidence was common even without guidance; guidance's modest early improvement does not establish a reliable prevention method. Synthetic cases, small sample, one model, dependent turns, unmatched lengths, and independent review pending at the time of the run. We supplied the evidence, so this experiment did not test whether Qwen could find or verify it independently. No further development prompt tuning planned before freezing final evaluation.
