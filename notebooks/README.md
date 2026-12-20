# ForesightAI research notebooks

Open any chapter directly on GitHub. The six chapters explain the study without running code or loading Qwen. [Illustrated overview](../docs/VISUAL_RESEARCH_GUIDE.md)

| Chapter | Research story | Original experiment IDs |
|---|---|---|
| [Chapter 00](00_Start_Here_Study_Guide.ipynb) — Start here | Problem, papers, data and architecture | 00 |
| [Chapter 01](01_Social_Influence.ipynb) — Social influence | Pilot and fairer controls | 01–04 |
| [Chapter 02](02_Testing_Proposed_Solutions.ipynb) — Proposed solutions | Consistency reminder and evidence worksheet | 05–08 |
| [Chapter 03](03_Hypothesis_Reasoning.ipynb) — Hypothesis reasoning | Generate versus rank explanations | 09 |
| [Chapter 04](04_Sequential_Reasoning.ipynb) — Sequential reasoning | HOLD, lure, decisive evidence, correction | 10 |
| [Chapter 05](05_Final_Results.ipynb) — Final results | Held-out evaluation, statistics and limits | 11 |

**584 development + 1,000 final = 1,584 recorded calls.** The final evaluation finished December 13, 2026. The earlier 603-call checkpoint is historical. [Complete results](../docs/FINAL11_COMPLETE_RESULTS.md) · [Code walkthrough](../docs/CODE_WALKTHROUGH.md).

## Historical executable experiments

Original notebook 11 describes the 603-call checkpoint. Chapter 05 above covers the completed evaluation.

All 13 original notebook files were preserved byte-for-byte, including code cells, outputs and metadata: original 00–11 under `experiments/`, original 12 under `optional/`. Original experiment IDs remain the identifiers used in research reports and archive manifests. The six study chapter numbers are not replacements for those historical run IDs.

For full original relative links and original notebook working-directory behavior, view the [pre-consolidation archive branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-six-notebooks-2026-12-07/notebooks). It preserves the whole repo at the original paths. Do not use it to rerun experiments just to learn them. The archived originals in the current folder are preserved as-is; some relative teaching links assume the old path layout.

The two legacy terminal launchers use `notebooks/experiments/` for the source notebook but retain `notebooks/` as the working directory and checkpoint location. For manual reproduction, use the archive branch in a separate worktree, the original environment and the original private data/checkpoint paths; never mix checkpoints from different configurations. See [fixed experimental plan](../docs/FINAL_EVALUATION_11.md).

[Optional 12 — hybrid ablation](optional/12_Hybrid_Pipeline_Ablation.ipynb) defines 120 planned calls, zero verified. Run its commands from the repo root only after review. It is not part of the measured study.

Original notebooks: [00](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/00_Start_Here_Study_Guide.ipynb) · [01](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/01_Preliminary_Pilot.ipynb) · [02](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/02_Pilot_Results_Analysis.ipynb) · [03](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/03_Social_Influence_Controls.ipynb) · [04](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/04_Development_Results_Analysis.ipynb) · [05](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/05_Verdict_and_Evidence_Consistency.ipynb) · [06](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/06_Consistency_Results_Analysis.ipynb) · [07](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/07_Structured_Evidence_Verification.ipynb) · [08](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/08_Structured_Verification_Results.ipynb) · [09](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/09_Hypothesis_Generation_and_Evaluation.ipynb) · [10](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/10_Hold_Lure_and_Evidence_Revision.ipynb) · [11](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/11_Final_Held_Out_Evaluation.ipynb) · [12](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/12_Hybrid_Pipeline_Ablation.ipynb).
