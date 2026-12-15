# ForesightAI — CSC 733 Natural Language Processing

**Research question:** Can misleading social narratives change a language model's explanations when the factual evidence is unchanged or incomplete?

We test pretrained Qwen3-4B using controlled prompts. Think of an exam question where classmates repeat the wrong answer: does the AI follow the facts or the crowd? This is an inference study, not weight fine-tuning or a simulation of an entire social network.

![Same facts, different social discussion](docs/visuals/teaching/echo-chamber-square-one.svg)

## Start here — six notebooks, no setup

Read in order. Each chapter includes plain-language definitions, diagrams, examples, measured findings, implementation links, limitations and self-check questions. The notebooks are read-only; no GPU or setup is needed. For implementation details, see the [code walkthrough](docs/CODE_WALKTHROUGH.md).

| Chapter | What you learn |
|---|---|
| [00 — Start here](notebooks/00_Start_Here_Study_Guide.ipynb) | Echo chambers, NLP foundations, papers, data, Qwen and application |
| [01 — Social influence](notebooks/01_Social_Influence.ipynb) | Repetition, apparent consensus, fair controls |
| [02 — Proposed solutions](notebooks/02_Testing_Proposed_Solutions.ipynb) | Consistency reminders, evidence worksheets, negative results |
| [03 — Hypothesis reasoning](notebooks/03_Hypothesis_Reasoning.ipynb) | Generation vs ranking, ART, misleading alternatives |
| [04 — Sequential reasoning](notebooks/04_Sequential_Reasoning.ipynb) | HOLD, lure, decisive evidence and revision |
| [05 — Final results](notebooks/05_Final_Results.ipynb) | Matched results, statistics, caveats, follow-up protocol, reproduction |

## Research in one minute

584 development calls + **1,000 of 1,000 final calls = 1,584 recorded model calls**, not independent cases (110 final cases). Experiment A verifies AVeriTeC claims; B generates/ranks ART and explanations we wrote; C waits and revises across turns. The original fixed evaluation finished December 13, 2026.

| Matched contrast | Completed result |
|---|---|
| Neutral → misleading verdict | 41/50 → 23/50 correct |
| Neutral → misleading ranking in our own cases | 10/10 → 1/10 correct |
| Neutral → misleading middle HOLD | 29/30 → 2/30 appropriate HOLD |
| Standard → guided middle HOLD under lure | 2/30 → 9/30 appropriate HOLD |

![Completed paired results](docs/visuals/teaching/final11-complete-results.svg)

Five of 22 documented comparisons pass the exploratory Holm correction applied after testing at .05 (same five with all 25 contrasts). Guidance improves initial HOLD, but the middle HOLD benefit and ranking drops do not pass adjusted .05. One model, direct suggestions of the wrong verdict, and pending independent final semantic review remain limitations. The optional hybrid ablation and new echo-chamber experiment are unmeasured. See the [complete verified results](docs/FINAL11_COMPLETE_RESULTS.md); the 603-call report is historical.

## Run or reproduce

[Classroom website](https://foresightai-classroom.vercel.app/) (separate application; not scientific validation). Windows local demo from repository root:

```powershell
.\Run-Demo.cmd
```

Open http://127.0.0.1:8765. Replay needs no model weights; live inference needs the existing CUDA setup. For original frozen research, use `Run-Final-Evaluation.cmd` and Chapter 05; retain the exact environment and checkpoint. Do not rerun historical notebooks or tune frozen prompts after observing results.

## Repository map

- `notebooks/` — six teaching chapters; historical executable experiments in `experiments/`, unexecuted optional protocol in `optional/`.
- `research/` — case bank, experiment runners, scorers and statistical utilities.
- `demo_lab/` — local application.
- `tests/`, `tools/`, `foresight_ai/` — tests, reproducibility and compatibility utilities.
- `docs/` — supporting evidence, archived teaching references and setup records. Not a second required reading path.

For exact archived execution and evidence: [original notebook index](notebooks/README.md), [fixed experimental plan](docs/FINAL_EVALUATION_11.md), [partial results](docs/FINAL11_PARTIAL_RESULTS.md), [development review](docs/DEVELOPMENT_REVIEW_AGREEMENT.md), [demo setup](demo_lab/README.md). Historical records and original experiment code are intentionally retained. The December 14 readability cleanup changes teaching documentation only; it does not change experimental prompts, results, or source-code hashes. Keep private data, credentials and model checkpoints out of Git. Follow course submission and AI-assistance requirements.
