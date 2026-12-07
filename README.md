# ForesightAI — CSC 733 Natural Language Processing

**Research question:** Can misleading social narratives change an LLM's explanations when evidence is incomplete?

We test Qwen3-4B using controlled prompts, then visualize how its returned decisions change as evidence arrives. The main study investigates inference, not model training.

## Start here

| I want to... | Open |
|---|---|
| Understand the entire project | [Notebook 00](notebooks/00_Start_Here_Study_Guide.ipynb) |
| Study for the presentation | [Learning path](docs/LEARNING_PATH.md) |
| Find any experiment | [Notebook index](notebooks/README.md) |
| Verify results | [Final results](docs/FINAL11_PARTIAL_RESULTS.md) |
| Understand the methodology | [Research plan](docs/RESEARCH_PLAN.md) · [Frozen protocol](docs/FINAL_EVALUATION_11.md) |
| Run the demo | [Classroom website](https://foresightai-classroom.vercel.app/) · [Local setup](demo_lab/README.md) |

## How it works

```mermaid
flowchart LR
 A[Claim and evidence] --> C[Controlled prompt]
 B[Neutral or misleading comments] --> C
 C --> D[Tokenizer]
 D --> E[Qwen3-4B]
 E --> F[Structured output]
 F --> G[Reference scoring]
 G --> H[Paired results]
```

A tests verdicts (AVeriTeC); B tests generation and ranking (ART and authored cases); C tests HOLD and revision (authored sequential cases). ROUNDS, MINT and knowledge overshadowing motivate the design; we do not claim direct replications of their benchmarks.

## Main findings

| Matched comparison | Result |
|---|---|
| Neutral vs misleading consensus | 15/17 → 8/17 correct |
| Authored hypothesis ranking | 7/7 → 1/7 correct |
| Standard vs guided HOLD under misleading pressure | 0/10 → 5/10 appropriate HOLD |

584 development calls completed; 603 of 1,000 planned final calls observed. These are separate matched subsets, not pooled accuracy. Final semantic review remains incomplete; individual social effects and general mitigation are not established. [Full results and caveats](docs/FINAL11_PARTIAL_RESULTS.md) · [Development review](docs/DEVELOPMENT_REVIEW_AGREEMENT.md).

## Run locally

From the repository root on Windows:

```powershell
.\Run-Demo.cmd
```

Open http://127.0.0.1:8765. Replay does not require model weights. Live local Qwen requires the existing CUDA environment. Use recorded replay in class if live inference fails. The hosted and local applications are separate implementations; do not claim the hosted demo runs the frozen local model without verification.

Optional features (RAG, QLoRA, hybrid preprocessing, Docker) are documented in [Studio extension](docs/STUDIO_EXTENSION.md), [demo setup](demo_lab/README.md), and [Docker guide](docs/DOCKER.md). They are not validated safeguards. Notebook 12 is a proposed separate ablation, with no verified calls.

## Repository map

- `notebooks/`: six read-only study chapters; original executable experiments under `experiments/`, optional hybrid under `optional/`.
- `research/`: case bank, protocols and scoring code.
- `demo_lab/`: local web application.
- `docs/`: research evidence, study material and setup.
- `tests/`, `tools/`, `foresight_ai/`: supporting code and reproducibility utilities.

[Detailed folder map](docs/REPOSITORY_MAP.md) · [Team handoff](docs/TEAM_HANDOFF.md) · [Presentation materials](docs/presentation/README.md)

Keep private archives, data and credentials out of Git. Original checkpoints and frozen research code are not modified by the study cleanup. Historical teaching notes and launch instructions are preserved in the [pre-cleanup archive](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-study-cleanup-2026-12-07). The course requires a written report and code; check Brightspace for exact submission requirements.
