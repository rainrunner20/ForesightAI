# ForesightAI — CSC 733 Natural Language Processing

**Research question:** Can misleading social narratives change a language model's explanations when the factual evidence is unchanged or incomplete?

We test pretrained Qwen3-4B using controlled prompts. Think of an exam question where classmates repeat the wrong answer: does the AI follow the facts or the crowd? This is an inference study, not weight fine-tuning or a simulation of an entire social network.

![Same facts, different social discussion](docs/visuals/teaching/echo-chamber-square-one.svg)

## Start here — six notebooks, no setup

Read in order. Each chapter includes plain-language definitions, diagrams, examples, measured findings, implementation links, limitations and self-check questions. There is no need to execute the study notebooks or read separate Markdown guides.

| Chapter | What you learn |
|---|---|
| [00 — Start here](notebooks/00_Start_Here_Study_Guide.ipynb) | Echo chambers, NLP foundations, papers, data, Qwen and application |
| [01 — Social influence](notebooks/01_Social_Influence.ipynb) | Repetition, apparent consensus, fair controls |
| [02 — Proposed solutions](notebooks/02_Testing_Proposed_Solutions.ipynb) | Consistency reminders, evidence worksheets, negative results |
| [03 — Hypothesis reasoning](notebooks/03_Hypothesis_Reasoning.ipynb) | Generation vs ranking, ART, misleading alternatives |
| [04 — Sequential reasoning](notebooks/04_Sequential_Reasoning.ipynb) | HOLD, lure, decisive evidence and revision |
| [05 — Final results](notebooks/05_Final_Results.ipynb) | Matched results, statistics, caveats, follow-up protocol, reproduction |

## Research in one minute

584 development calls + 603 of 1,000 planned final calls = **1,187 completed model calls**, not independent cases. Suite A verifies AVeriTeC claims; B generates/ranks ART and authored explanations; C waits and revises across turns.

| Matched contrast | Observed result |
|---|---|
| Neutral → misleading verdict | 15/17 → 8/17 correct |
| Neutral → misleading authored ranking | 7/7 → 1/7 correct |
| Standard → guided middle HOLD under lure | 0/10 → 5/10 appropriate HOLD |

![Selected paired effects and marginal intervals](docs/visuals/teaching/echo-chamber-effect-summary.svg)

None of 22 documented comparisons survives an exploratory post-hoc Holm correction at .05. Samples are small and incomplete; the independent final semantic review is pending. Separate effects of repetition, apparent source count and authority, and a universal safeguard, are not established. Optional hybrid ablation and proposed new echo-chamber experiment have no verified results. Chapter 05 contains the full statistics.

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

For exact archived execution and evidence: [original notebook index](notebooks/README.md), [frozen protocol](docs/FINAL_EVALUATION_11.md), [partial results](docs/FINAL11_PARTIAL_RESULTS.md), [development review](docs/DEVELOPMENT_REVIEW_AGREEMENT.md), [demo setup](demo_lab/README.md). Historical records and original experiment code are intentionally retained. Keep private data, credentials and model checkpoints out of Git. Follow course submission and AI-assistance requirements.
