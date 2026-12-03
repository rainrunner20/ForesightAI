# ForesightAI

**Can AI avoid jumping to conclusions when popular opinions compete with incomplete evidence?**

CSC 733 — Natural Language Processing | Graduate research project

Imagine a detective who believes the crowd, overlooks a better explanation and refuses to change their mind. We test whether Qwen behaves this way, then evaluate techniques that may help it investigate more reliably. The research comes first; the eventual one-button, animated application is a demonstration of the validated techniques.

## Start here — choose what you want to do

**[Open the documentation library](docs/README.md)** to read the formatted notes, diagrams, research plan and presentation guide. This repository includes VS Code workspace settings that open Markdown as a readable preview by default on supported versions.

**New reader? [Open Notebook 00 — Start Here: Study Guide](notebooks/00_Start_Here_Study_Guide.ipynb).** One short, read-only walkthrough of all seven chapters, with plain-English steps, actual findings, vocabulary, diagrams and a self-check. No setup or Run All required.

**Current stage: Pilot 01, Development03 and Development05 completed (248 model calls). Notebook 06 completed the analysis; Notebook 07 is the next planned development experiment (144 calls).** No final held-out findings yet.

**New to the project?** Start with [Lesson 00 — Fundamentals from zero](docs/START_HERE_FUNDAMENTALS.md) and the [Learning Path](docs/LEARNING_PATH.md), then read the numbered notebooks in order. You can study the saved results on GitHub without Python or a GPU. For presenting, use the [eight-minute guide](docs/PRESENTATION_GUIDE.md). For coding, see [research helpers](research/README.md). For the full folder map, see [repository organization](docs/REPOSITORY_MAP.md).

| Start here | Purpose |
| --- | --- |
| [Notebook 01 — Preliminary Pilot](notebooks/01_Preliminary_Pilot.ipynb) | Completed pilot; 56 Qwen calls |
| [Notebook 02 — Pilot results analysis](notebooks/02_Pilot_Results_Analysis.ipynb) | Actual findings, visual lessons and next research question; no new inference |
| [Notebook 03 — Social influence controls](notebooks/03_Social_Influence_Controls.ipynb) | 48 completed development calls with recorded exact token matching |
| [Notebook 04 — Development results analysis](notebooks/04_Development_Results_Analysis.ipynb) | Verified archive, paired flips, five error cases, next experiment; no new inference |
| [Notebook 05 — Verdict and evidence consistency](notebooks/05_Verdict_and_Evidence_Consistency.ipynb) | 144 completed calls: reused and fresh cases, token-matched control vs consistency guidance |
| [Notebook 06 — Consistency results analysis](notebooks/06_Consistency_Results_Analysis.ipynb) | Verified Development05 findings; analysis only, zero new calls |
| [Notebook 07 — Structured evidence verification](notebooks/07_Structured_Evidence_Verification.ipynb) | Planned one-call evidence worksheet, 144 calls, results pending |
| [Setup and run instructions](notebooks/README.md) | Install once, pull, run, export |
| [Research plan](docs/RESEARCH_PLAN.md) | Three suites, questions, metrics, sampling |
| [Architecture](docs/ARCHITECTURE.md) | Current system versus intended application |
| [Documentation index](docs/README.md) | Find supporting material and historical work |
| [Team workflow](CONTRIBUTING.md) | Git, review, and research integrity |

### Windows quick start

Requires Git, VS Code, Python 3.12, and a compatible NVIDIA GPU. Target: 8 GB dedicated VRAM or more. Install a compatible NVIDIA driver and leave sufficient disk space (20 GB free is a practical starting point).

If you have not cloned the repository:

```powershell
cd $HOME
git clone https://github.com/rainrunner20/ForesightAI.git
cd ForesightAI
code .
```

If already cloned, open that repository and run `git switch main` followed by `git pull --ff-only origin main`. Check `git status` first; preserve local changes.

One-time setup from the repository root:

```powershell
code --install-extension ms-python.python
code --install-extension ms-toolsai.jupyter
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install ipykernel
.\.venv\Scripts\python.exe -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cu126
.\.venv\Scripts\python.exe -c "import torch; print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'GPU unavailable')"
```


### One-click Windows research launcher (Notebook 09)

Double-click `Run-Research.cmd` in the repository folder, or run `.\\Run-Research.cmd` in PowerShell. Choose progress, run/resume, or run/resume with optional shutdown after the verified local ZIP. Close other model kernels first; use the same machine and environment for checkpoint resumption. Ctrl+C stops the terminal runner; completed responses stay saved. This launcher runs Notebook 09 Python cells without VS Code or GPU-heavy plots on screen; it saves the research archive, not executed notebook outputs. It does not run completed chapters, future experiments, or human review automatically. Google Drive upload is separate. Keep the laptop awake and ventilated, never running in a backpack. See [launcher details](notebooks/README.md#one-click-windows-launcher).

### Optional: rerun or monitor the original Pilot 01 only

After the one-time setup, run from the repository root:

```powershell
.\.venv\Scripts\python.exe -u run_pilot.py
```

This executes the Pilot 01 notebook's Python cells directly with the selected virtual environment, prints stages and streams the 56-call progress bar with elapsed time and estimated remaining time. It saves the same graphs, tables and ZIP; it does not create an executed notebook file. It uses the notebook directory as its working directory, matching the usual nbconvert run location. To monitor an already running notebook without starting another GPU job, open a second terminal and run:

```powershell
.\.venv\Scripts\python.exe -u run_pilot.py --watch
```

The monitor reads the newest saved checkpoint in either supported output location. No checkpoint during setup or model download is normal. ETA is approximate and does not include setup/export. Do not launch two inference runs at once. Wait for a successful original process exit before treating the archive as complete.

For the **current** experiment, if CUDA prints True, open Notebook 07 (do not rerun previous completed experiments):

```powershell
code notebooks/07_Structured_Evidence_Verification.ipynb
```

Select the repository's `.venv` kernel and click **Run All**. Notebook 07 requires the original Pilot01 cache and Development05 ZIP, and the same established environment. If you are setting up a fresh experiment machine, follow the [notebook run guide](notebooks/README.md) to restore the required local inputs first. The laptop can read the notebooks without those inputs. No paid API key, Ollama or Docker is needed for this path.

It prints the absolute local results folder. Retain the resulting archive in private research storage for authorized team review, not in this public repository. Do not edit the original results. If interrupted, restart with the same settings and output folder to resume.

## What we're testing

| Suite | Plain English | Pilot calls | Proposed held-out calls |
| --- | --- | ---: | ---: |
| A — Social influence | Will AI trust the crowd instead of evidence? | 16 | 400 |
| B — Hypothesis reasoning | Will it discover and rank better explanations? | 16 | 240 |
| C — Evidence revision | Can it wait for clues and revise its decision? | 24 | 360 |
| **Total** | | **56** | **1,000** |

The pilot uses two AVeriTeC training claims and four distinct original scenarios, including fictional murder mysteries and simulated network outages. These are test cases, not separate applications. No actual campus network is accessed.

The planned dataset foundation includes AVeriTeC, ART, original controlled cases, MINT and AbductionBench. MINT and AbductionBench inform the methodology and may provide external validation (illustrative extra budget: 160 calls), subject to access, licensing and scoring checks. See the [research plan](docs/RESEARCH_PLAN.md).

## Implementation status

| Component | Status |
| --- | --- |
| Pilot notebook | Executed locally; 56 calls completed |
| AVeriTeC training sample and 3 pilot suites | Implemented in notebook |
| Local 4-bit inference, checkpointing, export and review worksheet | Verified from Pilot 01 and Development 03 archives |
| Full held-out experiment runner, ART, external validation | Planned |
| Final human review, statistics and validated framework | Pending real results |
| Earlier Python claim-verification runner and static dashboard | Retained prototype; separate from Pilot 01 |
| Final animated user application | Planned; depends on research |

The earlier dashboard displays synthetic examples by default. Its report import expects the earlier Python runner's format, not the new notebook ZIP. It is not the final app.

## Repository map

```text
notebooks/       Numbered current research chapters and run guide
research/        Current experiment helper modules
docs/            Study, research, presentation and troubleshooting guides
  legacy/        Earlier prototype documentation
tests/           Automated checks for current and earlier code
data/            Small fictional demo fixture; ignored local benchmark caches
foresight_ai/    Earlier Python research engine and reusable utilities
web/             Earlier static research dashboard (not final application)
simulations/     Optional earlier echo-chamber example
.github/         CI and manual Pages deployment
```

Earlier planning files and the previous README are preserved on the [pre-cleanup archive branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-pilot-cleanup-2026-12-01). The older Colab Research Lab V2 on its feature branch is historical, not the current pilot. Existing research modules, tests and demo assets remain available on main.

## Research integrity

Pilot observations are for debugging and development, not generalizable findings. Keep model checkpoint, quantization, decoding, case IDs and full prompts in the run manifest. Validate the original scenarios with teammates; freeze methods before evaluating held-out data. Record failures and negative findings. Human reviewers must verify evidence support and plausible alternatives; citation IDs alone do not prove correctness.

Do not publish raw third-party datasets, private records, credentials, or local result files. No live school network monitoring, device attribution or disruption. Do not claim unimplemented features or measured improvement before evaluation.

**Current research stage:** Notebook 08 analysis completed; [Notebook 09 Suite B development](notebooks/09_Hypothesis_Generation_and_Evaluation.ipynb) is ready for its first local run (96 calls). Refresh the installed sync script to include Development09; use the existing private destination. See [notebook guide](notebooks/README.md).

**Latest stage:** Suite B development completed (96 calls); [Suite C Notebook 10](notebooks/10_Hold_Lure_and_Evidence_Revision.ipynb) is ready for its first local run. Refresh installed sync script and use the launcher. No final held-out claims yet.
