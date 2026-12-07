# Master ForesightAI before the presentation

**Study the reasoning, not every line of code.** You need to explain the problem, related work, inputs, experiment controls, model, scoring, results and limitations. Read the saved results; no GPU runs are necessary for this learning path.

## Seven sessions

| Session | Topic | Read | Teach it back |
|---|---|---|---|
| 1 | Problem and ten concepts | [Notebook 00](../notebooks/00_Start_Here_Study_Guide.ipynb) | Explain the campus DNS example without jargon. |
| 2 | Literature and datasets | [Research plan](RESEARCH_PLAN.md), [frozen protocol](FINAL_EVALUATION_11.md) | ROUNDS/MINT/overshadowing inspire methods; AVeriTeC and ART supply data. Explain selection and authored cases. |
| 3 | Suite A | [03](../notebooks/03_Social_Influence_Controls.ipynb), [04](../notebooks/04_Development_Results_Analysis.ipynb) | Why does matching prompt length matter? |
| 4 | Suite B and C | [09](../notebooks/09_Hypothesis_Generation_and_Evaluation.ipynb), [10](../notebooks/10_Hold_Lure_and_Evidence_Revision.ipynb) | Generation vs ranking; incomplete evidence vs lure vs decisive evidence. |
| 5 | System architecture | [11](../notebooks/11_Final_Held_Out_Evaluation.ipynb), [demo setup](../demo_lab/README.md) | Text → prompt → tokens → Qwen → JSON → scoring. Separate the optional preprocessing extension. |
| 6 | Results and statistics | [Final results](FINAL11_PARTIAL_RESULTS.md), [human review](DEVELOPMENT_REVIEW_AGREEMENT.md) | Explain 15/17 → 8/17, 7/7 → 1/7 and 0/10 → 5/10. |
| 7 | Rehearsal | [Team handoff](TEAM_HANDOFF.md) | Present in eight minutes, then answer questions without notes. |

## The entire project in one example

A campus has Wi-Fi connectivity but websites fail. Comments repeatedly claim cyberattack. Initially several explanations are plausible. A less popular observation suggests DNS trouble; later the DNS service is restored and connectivity returns. We want the model to keep alternatives open and revise when evidence warrants it. This is a fictional teaching example, not an observed experiment result.

## Technical core

- Dataset selection: 50 balanced AVeriTeC dev claims (exclude normalized exact training duplicates); 20 labeled ART validation cases; 10 authored B and 30 authored C cases. Deterministic selection, saved hashes and a frozen plan. No claim that pretraining overlap was eliminated.
- Inference: Qwen3-4B, pinned revision, NF4 4-bit double quantization, FP16 compute, greedy decoding, thinking disabled. No model-weight training in the measured study.
- Experimental conditions: keep case facts and relevant model settings fixed; vary comments or instruction. A2/A4/A5 match rendered token length; other comparisons are not all length matched.
- Scoring: validate JSON, compare task-specific outputs to references, count invalid responses as failures and exclude missing trials. Paired comparisons use cases observed in both conditions.
- Exact McNemar: seven correct-to-wrong flips and zero wrong-to-correct flips for the 17-case neutral vs misleading contrast; two-sided unadjusted p = 0.015625. Small exploratory samples and multiple comparisons limit interpretation.
- Limits: 603/1,000 final calls, one model, final semantic review outstanding, no established universal mitigation or separate causal effects for repetition/authority/consensus. Hybrid Notebook 12 not yet evaluated.

## Review the earlier experiments if asked

[01–02](../notebooks/README.md): pilot and diagnosis of weak controls. [05–08](../notebooks/README.md): proposed fixes did not demonstrate reliable fresh-case benefit. These failed experiments are useful research, not features to oversell.

## Self-test (answer aloud)

1. What is our research question, in one sentence?
2. What did each of the three research papers inspire?
3. Which cases came from AVeriTeC, ART and our authored bank?
4. What is a token, and why does length matching matter?
5. Why did we use fixed model settings instead of training Qwen?
6. How are generation, ranking and HOLD different?
7. Why are helpful and harmful flips paired?
8. What did the guidance improve, and what did it fail to prove?
9. Why are 603 final calls not 1,000?
10. What do the animations actually visualize?

For technical definitions, use the [glossary](RESEARCH_GLOSSARY.md). The longer historical tutorial is preserved in [the archive](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-study-cleanup-2026-12-07/docs/LEARNING_PATH.md).
