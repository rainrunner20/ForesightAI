# Notebooks — one research story, not thirteen separate assignments

**Read the saved results first. Do not Run All merely to study.** GPU runs use private archives and frozen checkpoints. Full historical setup and teaching notes are on the [archive branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-study-cleanup-2026-12-07/notebooks).

## Four essential readings

[00 — Overview](00_Start_Here_Study_Guide.ipynb) → [09 — Hypotheses](09_Hypothesis_Generation_and_Evaluation.ipynb) → [10 — HOLD and revision](10_Hold_Lure_and_Evidence_Revision.ipynb) → [11 — Final results](11_Final_Held_Out_Evaluation.ipynb)

## All notebooks

| Notebook | Question | Completed calls |
|---|---|---:|
| [00](00_Start_Here_Study_Guide.ipynb) | What did we build and why? | — |
| [01](01_Preliminary_Pilot.ipynb) | Can the pipeline run a small A/B/C experiment? | 56 |
| [02](02_Pilot_Results_Analysis.ipynb) | What failed in the pilot? | Analysis only |
| [03](03_Social_Influence_Controls.ipynb) | Does misleading text hurt when input length is controlled? | 48 |
| [04](04_Development_Results_Analysis.ipynb) | Which cases changed, and why? | Analysis only |
| [05](05_Verdict_and_Evidence_Consistency.ipynb) | Does a consistency reminder help? | 144 |
| [06](06_Consistency_Results_Analysis.ipynb) | Did that proposed fix actually work? | Analysis only |
| [07](07_Structured_Evidence_Verification.ipynb) | Does an evidence worksheet help? | 144 |
| [08](08_Structured_Verification_Results.ipynb) | What did the worksheet accomplish? | Analysis only |
| [09](09_Hypothesis_Generation_and_Evaluation.ipynb) | Can Qwen discover and rank alternatives? | 96 |
| [10](10_Hold_Lure_and_Evidence_Revision.ipynb) | Does Qwen wait, follow a lure and revise? | 96 |
| [11](11_Final_Held_Out_Evaluation.ipynb) | What happened on the frozen final cases? | 603/1,000 |
| [12](12_Hybrid_Pipeline_Ablation.ipynb) | Does preprocessing add value beyond guidance? | 0/120 verified |

**Total:** 584 development + 603 final = 1,187 calls. The final run is partial, not a completed benchmark. Analysis notebooks do not add new inference calls. Notebook 12 is separate.

## What to learn from every notebook

Question → inputs and controls → output and scoring → observed result → limitation. The first six notebooks have shorter explanations; original code cells and saved outputs are unchanged. Use [learning path](../docs/LEARNING_PATH.md) and [glossary](../docs/RESEARCH_GLOSSARY.md) for shared terms.

## Reproduce only when needed

- Use the existing Python 3.12 / CUDA environment and original private run archives. Close other GPU jobs before inference.
- Notebook 11 has a CPU-only partial-results audit; follow the [frozen final protocol](../docs/FINAL_EVALUATION_11.md) before any resume.
- Do not change frozen inputs, dependencies or checkpoints mid-run; do not mix results from different configurations.
- [Historical launcher/setup instructions](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-study-cleanup-2026-12-07/notebooks/README.md) remain available. Private archives and benchmark text must not be pushed to GitHub.

[Final results](../docs/FINAL11_PARTIAL_RESULTS.md) · [Research plan](../docs/RESEARCH_PLAN.md) · [Human review](../docs/DEVELOPMENT_REVIEW_AGREEMENT.md)
