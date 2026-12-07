# ForesightAI — CSC 733 NLP

**Can dominant social narratives cause a language model to commit to the wrong explanation when evidence is incomplete?**

## Product experience

Start with **Journey → Classroom challenge** for the recorded reservation experiment and live CPU information scanner. The Research tab in Studio provides the three-act scorecard. Live search and neural/model-training extensions are optional and unevaluated. [Setup and limits](demo_lab/README.md).

## Start here

- [Team start guide](docs/TEAM_HANDOFF.md) — study, present, and launch.
- [Investigation Studio](demo_lab/README.md) — animated investigation, live Qwen, optional document and internet retrieval.
- [Docker quick start](docs/DOCKER.md) — optional reproducible replay and NVIDIA GPU runtime.
- [Experimental QLoRA and RAG extension](docs/STUDIO_EXTENSION.md) — local training workflow, actual source excerpts, separate evaluation.
- [Verified partial final results](docs/FINAL11_PARTIAL_RESULTS.md) — 603/1,000 calls; matched comparisons.
- [Development human review](docs/DEVELOPMENT_REVIEW_AGREEMENT.md) — 288 review records, 90.6% pooled exact agreement.
- [Research plan](docs/RESEARCH_PLAN.md), [notebook index](notebooks/README.md), [final protocol](docs/FINAL_EVALUATION_11.md).

## Final project submission

| Deliverable | Where to find it |
|---|---|
| Written report (required) | [Research plan](docs/RESEARCH_PLAN.md), [partial final results](docs/FINAL11_PARTIAL_RESULTS.md), [human review](docs/DEVELOPMENT_REVIEW_AGREEMENT.md) |
| Presentation | [Presentation materials](docs/presentation/README.md) |
| Code and experiments | [Numbered notebooks](notebooks/README.md), [research modules](research/README.md) |
| Live demonstration | [Investigation Studio](demo_lab/README.md) |
| Full folder guide | [Repository map](docs/REPOSITORY_MAP.md) |

Confirm the current rubric, presentation date, report format and deadline with the instructor or Brightspace. The links above are supporting materials, not a claim that the final report is complete.

## Share a browser classroom preview

[Build and deployment instructions](docs/CLASSROOM_PREVIEW.md): a single static HTML teaching preview with browser-computed NLP and recorded Qwen decisions. No model server, private archives or API keys are deployed.

## Run the classroom demo

From the repository root on Windows:

```powershell
.\Run-Demo.cmd
```

The recorded replay works with Python and no model weights. Open `demo_lab/journey.html` directly for replay-only use without Python. The real CPU scanner requires the local server. The previous local interface remains at `/legacy`. The retired static dashboard is on the backup branch. The manual GitHub Pages workflow now publishes Studio as replay-only. Live mode uses the already installed local CUDA/Qwen environment; close other inference jobs first. No paid API key or Docker is required for replay; Docker is now an optional launch method. Live GPU execution must be tested on the target computer.

### Optional Docker launch (Windows)

```powershell
.\Run-Docker.ps1 -Mode Replay
```

For live Qwen with Docker Desktop's WSL2 NVIDIA GPU support: ` .\Run-Docker.ps1 -Mode Gpu ` (without the surrounding spaces). Stop the native server and other GPU jobs first. [Docker instructions](docs/DOCKER.md). Docker runtime is separate from frozen research and existing training.

### Presentation controls

Open http://127.0.0.1:8765/journey and click **Classroom challenge**, then **Presentation**. Use **Next step** to let the audience vote before the recorded decisions. The floating ghost is a decorative status guide; animated paths reflect the actual UI request sequence. Live mode requires the local server. Session JSON export is manual and local only; review it for private inputs before sharing.

## Research status

584 completed development calls plus **603 of 1,000 planned final-stage calls**. Final-stage experiment stopped after a reported PC interruption. The remaining 397 trials and original checkpoints are preserved. Do not restart, edit the frozen protocol or delete archives just to demonstrate the project. All partial comparisons use cases observed in both conditions; invalid outputs are included as failures, missing trials are not. No pooled accuracy or general safeguard claim.

| Suite | Planned | Observed | Goal |
| --- | ---: | ---: | --- |
| A | 400 | 239 | Verdicts under social influence |
| B | 240 | 151 | Hypothesis generation and ranking |
| C | 360 | 213 | HOLD, lure and evidence revision |

The human review pertains to development, not the final-stage sample. Final-stage semantic evaluation and independent validation of authored cases remain outstanding. The local app is a research demonstration, not a production decision system or fact checker. The separate Studio extension supports user-selected reference excerpts from local documents, Wikipedia, or optional Brave search. QLoRA training is implemented but unexecuted until the user trains locally; no adapter improvement is established. It shows prompts, outputs and brief justifications, not private model reasoning.

## Repository layout

- `demo_lab/`: current local classroom interface and Python server.
- `research/`: frozen experiment modules and authored case bank.
- `notebooks/`: research history and analysis.
- `docs/`: team handoff, research results, plans and historical notes.
- `tests/`: CPU checks; live CUDA is separate.
- `foresight_ai/`: earlier tested Python utilities retained for reproducibility.
- `docs/legacy/`: retired website and simulation notes; original assets remain on archive branches.
- [Complete repository map](docs/REPOSITORY_MAP.md).

Private data, raw benchmark archives, review worksheets and keys stay in authorized Drive storage. Older guides describe historical stages; this page supersedes stale progress labels. See the [archive branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-pilot-cleanup-2026-12-01) for earlier repository history.
