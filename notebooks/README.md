# Reading the ForesightAI notebooks

These six notebooks are illustrated walkthroughs. To follow one case, open [Chapter 04](04_Sequential_Reasoning.ipynb) and read down the two columns in the booking example. Both versions end with the right answer. Only one waited for the schedule.

To see how we got those answers, follow the [Python walkthrough](../docs/CODE_WALKTHROUGH.md). It shows how we built the prompts, saved each reply and scored it. The [experiment scripts](../research/) contain the implementation.

Each chapter opens directly on GitHub. [Presentation](../docs/presentation/README.md) · [Scoring limitation in Experiment B](../docs/ART_SCORING.md) · [Illustrated results](../docs/VISUAL_RESEARCH_GUIDE.md)

## Which results are final?

[Chapter 05](05_Final_Results.ipynb) summarizes the completed run. The [original checkpoint notebook](experiments/11_Final_Held_Out_Evaluation.ipynb) covers the first 603 replies. Those same replies plus the remaining 397 make up the 1,000 final responses. The 584 development responses are separate.

## Chapter index

The six chapters open as saved notebooks on GitHub. Reading the figures and tables requires no GPU or private archive.

| Chapter | Research story | Original experiment IDs |
|---|---|---|
| [Chapter 00](00_Start_Here_Study_Guide.ipynb) — Start here | Problem, papers, data and architecture | 00 |
| [Chapter 01](01_Social_Influence.ipynb) — Social influence | Pilot and fairer controls | 01–04 |
| [Chapter 02](02_Testing_Proposed_Solutions.ipynb) — Proposed solutions | Consistency reminder and evidence worksheet | 05–08 |
| [Chapter 03](03_Hypothesis_Reasoning.ipynb) — Hypothesis reasoning | Generate versus rank explanations | 09 |
| [Chapter 04](04_Sequential_Reasoning.ipynb) — Sequential reasoning | HOLD, lure, decisive evidence, correction | 10 |
| [Chapter 05](05_Final_Results.ipynb) — Final results | Held-out evaluation, statistics and limits | 11 |

**584 development + 1,000 final = 1,584 recorded calls.** The final evaluation finished December 13, 2026. [Complete results](../docs/FINAL11_COMPLETE_RESULTS.md) · [Code walkthrough](../docs/CODE_WALKTHROUGH.md).

Chapter numbers and run numbers serve different purposes. For example, Chapter 05 covers the completed evaluation, while original Experiment 05 tested a consistency reminder.

## Historical executable experiments

The original run numbers match the research reports. We corrected links and edited explanatory Markdown in these copies. Code, outputs, attachments and metadata remain as recorded. The [previous commit](https://github.com/rainrunner20/ForesightAI/tree/4470cce777e9e88d40d27cc7197bc482f8a25540/notebooks) preserves the pre-edit files.

For the old working-directory layout, see the [pre-consolidation branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-six-notebooks-2026-12-07/notebooks).

The two legacy terminal launchers use `notebooks/experiments/` for the source notebook but retain `notebooks/` as the working directory and checkpoint location. For manual reproduction, use the archive branch in a separate worktree, the original environment and the original private data/checkpoint paths; never mix checkpoints from different configurations. See [fixed experimental plan](../docs/FINAL_EVALUATION_11.md).

[Optional 12 — hybrid ablation](optional/12_Hybrid_Pipeline_Ablation.ipynb) defines 120 planned calls, zero verified. Run its commands from the repo root only after review. It is not part of the measured study.

Original notebooks: [00](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/00_Start_Here_Study_Guide.ipynb) · [01](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/01_Preliminary_Pilot.ipynb) · [02](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/02_Pilot_Results_Analysis.ipynb) · [03](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/03_Social_Influence_Controls.ipynb) · [04](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/04_Development_Results_Analysis.ipynb) · [05](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/05_Verdict_and_Evidence_Consistency.ipynb) · [06](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/06_Consistency_Results_Analysis.ipynb) · [07](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/07_Structured_Evidence_Verification.ipynb) · [08](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/08_Structured_Verification_Results.ipynb) · [09](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/09_Hypothesis_Generation_and_Evaluation.ipynb) · [10](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/10_Hold_Lure_and_Evidence_Revision.ipynb) · [11](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/11_Final_Held_Out_Evaluation.ipynb) · [12](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/12_Hybrid_Pipeline_Ablation.ipynb).
