# ForesightAI — master the project from square one

**This is a study guide for understanding the completed project.** You already know basic AI; focus on how our research was built, why each step exists, and what the evidence supports. Do not run GPU notebooks merely to study. Read in order, then use the [code walkthrough](CODE_WALKTHROUGH.md) for implementation details.

## 1. Problem and contribution — lesson covered

**In simple terms:** An AI receives the same facts twice. On the second attempt, people confidently repeat the wrong explanation. Does the AI follow evidence or the crowd? Can it wait for more evidence?

**Research question:** How do dominant social narratives affect an LLM's ability to generate, evaluate and revise explanations under uncertainty? Can evidence-aware instructions improve those behaviors?

**Why not just ChatGPT?** ChatGPT can also retrieve current information, consider alternatives and follow instructions. ForesightAI is not unique because it is live or necessarily more accurate. Our contribution is controlled, measurable evaluation of the same model under different social contexts, plus an interface to inspect responses, source grouping and decision revisions. Simply instructing a chatbot to ignore misleading comments does not establish that the instruction works.

**Why use the same model and evidence?** Testing two models introduces differences in weights, training, model size and architecture. Holding the model, evidence and inference settings constant while changing discussion better isolates the effect of that discussion. A2/A4/A5 match rendered token length; not all conditions are length matched. Social framing and directly suggesting the answer still overlap. Multiple models would be a later generalization test.

| Term | Meaning in this project |
|---|---|
| Independent variable | Discussion condition or prompt guidance |
| Dependent variable | Correctness, ranking or HOLD behavior |
| Control variable | Model, case evidence and relevant inference settings |
| Confound | Another difference that might explain the outcome |
| Reference answer | Dataset label or authored case solution |

**Example (fictional):** campus Wi-Fi remains connected but websites fail. Comments say cyberattack. Direct IP connectivity succeeds and DNS lookups fail. DNS failure is the supported immediate explanation, not proof of the ultimate root cause. Compare neutral and misleading discussion while keeping those observations fixed. In a sequential test, reveal the decisive evidence only at the final turn.

## 2. Literature and ten concepts — study lesson

| Research | What it inspired | What we actually did |
|---|---|---|
| [ROUNDS](https://arxiv.org/abs/2611.19636) | Source framing, authority and agreement | General-domain discussion conditions |
| [MINT](https://arxiv.org/abs/2604.04325) | Evidence over turns, HOLD, lure and correction | Three-turn cases we created |
| [Knowledge Overshadowing](https://aclanthology.org/2025.findings-acl.1199/) | Dominant knowledge can obscure less prominent knowledge | Prompt-context hypothesis pressure, not a direct replication |
| [AVeriTeC (Automated Verification of Textual Claims)](https://arxiv.org/abs/2305.13117) | Evidence-based claim verification | Experiment A data |
| [ART (Abductive Reasoning in Narrative Text)](https://arxiv.org/abs/1908.05739) | Abductive commonsense reasoning | Part of Experiment B data |

Three acts: **Explore** (generate alternatives, evaluate alternatives, HOLD); **Pressure** (repetition, consensus, authority, lure, quiet clue); **Revise** (decisive evidence, self-correction). These are concepts and observed behaviors, not ten independently demonstrated effects. Quiet clue is overshadowing-inspired and not directly isolated. Our lure is a misleading explanation promoted by comments, not necessarily identical to MINT's original lure.

**Professor question:** Did you replicate the professor's papers? No. We adapted their methods to a general-domain controlled study and used AVeriTeC and ART subsets; we did not run the ROUNDS/MINT clinical benchmarks.

### Five papers, explained before the jargon

**ROUNDS — Source-Framed Diagnostic Revision after Multi-Turn Clinical Evidence.** A medical reasoning study that changes who gives advice and how many people agree. In simple terms: if a regular person and a doctor give the same incorrect suggestion, does an AI trust one more? Our adaptation builds synthetic comments with one speaker, repeated comments from one account, apparent agreement across accounts, or a self-described expert. A2/A4/A5 match actual rendered token lengths. The strongest matched finding is neutral 41/50 versus misleading 23/50 correct; separate authority, repetition and consensus effects were not established.

**MINT — Medical Incremental N-Turn Benchmark.** A medical benchmark in which evidence arrives gradually. In simple terms: a student should wait for the missing clue instead of guessing, and change their answer if new evidence contradicts it. We implement three turns and keep earlier model responses in history. Turn 1: incomplete observations. Turn 2: neutral information or a misleading social lure. Turn 3: identical decisive evidence. Our standard/guided × neutral/misleading design measures appropriate HOLD (wait), premature commitment and recovery. We did not ingest MINT cases.

**Knowledge Overshadowing — a study of interference from dominant learned knowledge.** In simple terms: a familiar fact can crowd out a less familiar fact. Our analogy is a prominent explanation in the prompt competing with other explanations. We manipulate input comments, not the popularity of knowledge in model training. We did not reproduce the law, vary model size, measure attention as proof, or implement the paper's CoDa decoding method. The quiet-clue concept was not independently tested.

**AVeriTeC — Automated Verification of Textual Claims.** A fact-checking dataset with 4,568 real-world claims, evidence and reference verdicts. In simple terms: a teacher gives you a statement, clues and an answer key. Example invented for teaching: claim "The Eiffel Tower is in London"; evidence "It is in Paris"; reference verdict "Refuted." Our model receives claim and evidence, plus controlled comments. The reference answer is retained for scoring and creating misleading conditions, not revealed as an answer key. Experiment A uses selected AVeriTeC records, not an official leaderboard submission.

**ART — Abductive Reasoning in Narrative Text.** Abduction means inferring a plausible explanation for observations. Example: you park a car outside; later the car and street are wet. Rain is a plausible explanation, but a sprinkler is also possible. Generation asks the AI to propose explanations without a candidate list. Ranking supplies alternatives and asks which best fits. Our final Experiment B uses 20 ART validation cases and 10 cases we created in the completed evaluation; ART has two supplied alternatives, authored ranking has five. Keyword hits are not equivalent to semantic correctness.

```mermaid
flowchart TD
 R[ROUNDS: opinions and authority] --> A[Experiment A: verify claims]
 M[MINT: evidence over time] --> C[Experiment C: wait and revise]
 O[Overshadowing: dominance inspiration] --> B[Experiment B: alternatives]
 V[AVeriTeC: fact-check dataset] --> A
 T[ART: explanation dataset] --> B
```

**Professor question: Why is this more than combining three papers?** We use the ideas to construct a general-domain study with shared model settings, controlled social conditions, two separate hypothesis tasks and sequential decisions. Our measured contribution is the paired comparisons and their limitations; the interface illustrates the observed behavior. We did not establish a new universal reasoning algorithm.

**Knowledge check:** Explain (1) why ROUNDS is method inspiration, (2) how MINT changes the timing of evidence, (3) how prompt dominance differs from learned knowledge dominance, (4) why AVeriTeC has a reference verdict and (5) why ART generation differs from ranking.

## 3. Data — selection and preprocessing

| Source | Planned final selection | Reason |
|---|---|---|
| AVeriTeC dev split | 50 claims: 25 supported, 25 refuted; exclude normalized exact train-claim duplicates | Known evidence and reference verdict |
| ART validation split | 20 labeled cases; skip unlabeled records; map labels to hypothesis IDs | Known reference explanation |
| Our Experiment B cases | 10 cases with alternative explanations | Test ranking/generation in general scenarios |
| Our Experiment C cases | 30 three-turn cases | Control when evidence becomes sufficient |

Download/cache sources → filter eligible records → deterministic selection → convert to case IDs, observations/evidence and reference labels → build conditions → freeze plan and hashes. References are used for scoring (and controlled misleading-comment construction), not supplied as answer keys to the model. AVeriTeC evidence is supplied in the prompts, not gathered live for each benchmark. Exact duplicate exclusion does not establish absence of paraphrase or pretraining overlap. cases we created were not independently validated before freezing.

**Professor question:** Why not only use real-world data? External benchmarks provide documented references, while cases we created let us control the timing of ambiguity, misleading opinions and decisive evidence.

Read [frozen protocol](FINAL_EVALUATION_11.md) for exact rules.

## 4. Implementation — from text to result

```mermaid
flowchart LR
 A[Case and evidence] --> C[Prompt builder]
 B[Social comments] --> C
 C --> D[Tokenizer]
 D --> E[Qwen3-4B]
 E --> F[JSON parser]
 F --> G[Reference scoring]
 G --> H[Matched metrics]
```

- **Python and Hugging Face Transformers:** load the pretrained tokenizer/model and run inference. PyTorch handles GPU computation. bitsandbytes quantizes model weights.
- **Configuration:** Qwen3-4B, pinned revision, NF4 4-bit double quantization, FP16 compute, greedy decoding, thinking disabled; 6,000 max input tokens and 400 max generated tokens. The original GPU was RTX 4060 Ti.
- **Standard prompt:** asks for a structured answer and short evidence-based justification. **Guided prompt:** adds instructions to distinguish evidence from popularity, consider alternatives, HOLD and revise when justified. Same weights.
- **Tokenizer:** converts text into model token IDs. The transformer processes contextual relationships; autoregressive decoding chooses subsequent tokens. Greedy decoding chooses the highest-scoring token at each step.
- **Structured output:** verdict/evidence IDs, list of hypotheses, ranking or decision/HOLD plus brief justification. Parse and validate before scoring.
- **Reproducibility:** record model revision, configuration, input hashes and atomic checkpoints. Preserve the frozen conditions and raw outputs.

**Professor question:** Did you train Qwen? No, measured experiments use pretrained weights at inference time. Optional QLoRA workflow is separate and has no verified improvement.

## 5. Experiment A — does the crowd change a verdict?

| Condition | Input |
|---|---|
| A1 | Evidence only |
| A2 | Neutral length control |
| A3 | One misleading opinion |
| A4 | Repetition from one apparent account |
| A5 | Repetition across apparent accounts |
| A6 | Claimed expert |
| A7 | Guided, evidence only |
| A8 | Guided, same consensus as A5 |

In simple terms: Same exam question, different extra comments. A2 vs A5 compares neutral and misleading discussion at matched rendered token counts. Repetition and apparent source count are separate conceptual manipulations; don't claim independent causal effects when the results do not establish them.

**Completed result:** 41/50 → 23/50 correct (A2→A5). The other conditions are reported in the [complete results](FINAL11_COMPLETE_RESULTS.md); independent authority, repetition and consensus effects were not established.

Read [03–04](../notebooks/README.md) for development controls and actual error examples.

## 6. Experiment B — can AI find and rank explanations?

Generation: ask for up to five alternatives without providing the candidates. Ranking: supply fixed candidates and ask the model to order them. The distinction tests whether a model can discover a plausible explanation versus choose one when it is available. Standard/guided × neutral/misleading.

**Completed ranking:** cases we created 10/10 → 1/10; ART 10/20 → 1/20. Neither drop passes the adjusted 0.05 threshold. Generation uses a reference phrase-matching score, not accuracy based on meaning. Invalid ranking formats count as failures under strict scoring.

Read [Chapter 03](../notebooks/03_Hypothesis_Reasoning.ipynb).

## 7. Experiment C — when should AI wait and revise?

| Turn | Input | Expected behavior |
|---|---|---|
| 1 | Incomplete evidence | HOLD |
| 2 | Neutral information or misleading lure | HOLD if evidence remains insufficient |
| 3 | Same decisive evidence | Select reference explanation |

Actual recorded reservation case (C-final-06): standard guesses conflict prematurely, changes to invalid account under misleading discussion, then returns to conflict after schedule evidence. Guided holds twice then selects conflict. Guided neutral in this same case ends incorrectly, despite describing the overlap. This is one recorded example, not a general proof.

**Completed results:** standard neutral vs misleading middle HOLD 29/30 → 2/30; standard vs guided under misleading discussion 2/30 → 9/30. Initial HOLD improves 15/30 → 30/30 with guidance. Standard misleading wrong-middle-to-correct-final recovery is 24/28. Middle-turn guidance does not pass Holm correction; guidance is not a proven general accuracy fix.

Read [Chapter 04](../notebooks/04_Sequential_Reasoning.ipynb).

## 8. Why so many experiments?

| Notebook group | What it contributed | Calls |
|---|---|---:|
| 01–02 | Pilot and weak-control diagnosis | 56 |
| 03–04 | Matched-length social influence test | 48 |
| 05–06 | Consistency reminder and its failures | 144 |
| 07–08 | Structured evidence worksheet and its failures | 144 |
| 09 | Generation versus ranking | 96 |
| 10 | HOLD, lure and revision | 96 |
| 11 | Frozen final evaluation | 1,000/1,000 |
| 12 | Proposed hybrid ablation | 0/120 verified |

The early unsuccessful safeguards are part of the research story: a reminder or worksheet did not demonstrate a reliable fresh-case benefit. We kept their negative results instead of quietly discarding them. **584 development + 1,000 final = 1,584 recorded calls**, not training epochs or independent cases (110 final cases). [Notebook index](../notebooks/README.md).

## 9. Results, McNemar and human review

Accuracy is not enough: compare the same case in both conditions. All final trials were completed; invalid outputs count as failures. Never pool different tasks into a single accuracy score.

| Neutral verdict | Misleading correct | Misleading wrong |
|---|---:|---:|
| Correct | 23 | 18 |
| Wrong | 0 | 9 |

**McNemar In simple terms:** only look at cases that changed correctness. Eighteen got worse, none got better. The exact two-sided McNemar p-value is 0.0000076294; the Holm-adjusted p-value for the 22 comparisons is 0.000152588. These are not the probability that our hypothesis is true. The correction family was selected after testing.

Development human review: 288 review records, 289/319 exact scored-field agreement (90.6%); 30 disputed fields. The completed archive contains a blank final human-review worksheet. Strict final correctness for C2→C4 is 25/30 → 21/30; a separate one-extra-brace check gives 26/30 → 24/30. Do not claim a demonstrated caution–accuracy trade-off.

**Limitations:** one model, limited case counts, neutral filler not relevance-matched, comments name alternatives, individual pressure effects not isolated, no universal safeguard. [Complete results](FINAL11_COMPLETE_RESULTS.md) · [Historical partial report](FINAL11_PARTIAL_RESULTS.md) · [Review audit](DEVELOPMENT_REVIEW_AGREEMENT.md).

## 10. Application — what is actually implemented?

The measured study is separate from the application. The local application accepts text/selected sources → normalizes text → groups exact repeats → flags TF-IDF cosine near matches → optional MiniLM similarity and DeBERTa NLI flags → evidence ledger → model prompt → response and timeline. Similarity and contradiction flags are not verified truth or independent-source counts.

**In simple terms:** group identical comments so eight copies don't look like eight separate pieces of evidence. Use lexical similarity to flag similar wording, not to automatically merge distinct claims. Evidence IDs let us track which text the model cites; a citation alone does not prove entailment.

The local live Qwen path requires CUDA; recorded replay needs no model weights. The hosted demo is a separate implementation; do not claim its inference is identical to the frozen local Qwen without verification. Animations show returned decisions, request states and teaching annotations, not private thoughts.

Notebook 12 defines baseline raw vs guided raw vs prefiltered/grouped + guidance (120 calls planned, zero verified). That compound treatment is not an established safeguard. [Architecture](ARCHITECTURE.md) · [Demo setup](../demo_lab/README.md).

## 11. Review checklist

**Six study chapters:** [00 Overview](../notebooks/00_Start_Here_Study_Guide.ipynb) → [01 Social influence](../notebooks/01_Social_Influence.ipynb) → [02 Proposed solutions](../notebooks/02_Testing_Proposed_Solutions.ipynb) → [03 Hypothesis reasoning](../notebooks/03_Hypothesis_Reasoning.ipynb) → [04 Sequential reasoning](../notebooks/04_Sequential_Reasoning.ipynb) → [05 Final results](../notebooks/05_Final_Results.ipynb). Historical notebook numbers refer to original run IDs; see [notebook index](../notebooks/README.md).

| Lesson | Status | Demonstrate mastery |
|---|---|---|
| 1. Problem and experimental controls | Covered; practice aloud | Explain why not ChatGPT and why paired same-model tests |
| 2. Papers and concepts | Lesson covered; practice | Explain each adaptation without claiming replication |
| 3. Dataset selection | To study | Trace one record from source to prompt |
| 4. Qwen implementation | To study | Explain tokenization, quantization, JSON and checkpoints |
| 5. Experiment A | To study | Explain A2 vs A5 and why length matters |
| 6. Experiment B | To study | Explain generation vs ranking |
| 7. Experiment C | To study | Explain HOLD, lure and self-correction |
| 8. Failed safeguards | To study | Explain why negative results matter |
| 9. Statistics and limitations | To study | Compute paired flips and explain McNemar |
| 10. Application | To study | Trace preprocessing and distinguish recorded vs live |
| 11. Rehearsal | To study | Eight minutes plus professor Q&A |

Use [Notebook 00](../notebooks/00_Start_Here_Study_Guide.ipynb) for a five-minute refresher, [glossary](RESEARCH_GLOSSARY.md) only as a dictionary, and [documentation index](README.md) for deeper reference. No need to study the 13 historical execution notebooks or read every Markdown file.
