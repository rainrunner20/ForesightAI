# Start here — ForesightAI (CSC 733)

**In one sentence:** We test whether AI jumps to conclusions when people repeat opinions or evidence is incomplete, and whether research-based instructions help.

## Run the project

From the final MVP branch with Docker Desktop running:

```powershell
docker compose -f compose.yaml -f compose.gpu.yaml up --build -d
```

If you lack NVIDIA GPU support, use `docker compose up --build -d`. Open
http://localhost:8501 once the model is ready. No API key. See [full run instructions](final_mvp/README.md)
or [Colab launcher](https://colab.research.google.com/github/rainrunner20/ForesightAI/blob/feature/final-reasoning-mvp/final_mvp/Final_MVP_Launcher.ipynb).

## What each folder/file does

| Path | Plain English |
| --- | --- |
| [final_mvp/](final_mvp/) | Main presentation application and new research experiments |
| [final_mvp/app.py](final_mvp/app.py) | Dashboard, animated replay, ask-anything and factor lesson lab |
| [final_mvp/experiment.py](final_mvp/experiment.py) | Seven reasoning methods, five-method shortlist, social influence, SQuAD |
| [final_mvp/factor_library.py](final_mvp/factor_library.py) | Ten research lessons, example prompts and quote validation |
| [final_mvp/compare_factor_teaching.py](final_mvp/compare_factor_teaching.py) | Tests Qwen with/without lessons and optional ablation |
| [final_mvp/Final_MVP_Launcher.ipynb](final_mvp/Final_MVP_Launcher.ipynb) | GPU Colab launcher (alternative to Docker) |
| outputs/ (generated locally) | Real model results, review CSVs, answer keys |
| [notebooks/](notebooks/) | Original research notebook; retained for academic context |
| [docs/Research_Companion.md](docs/Research_Companion.md) | Original paper connections and factor definitions |
| [foresight_ai/](foresight_ai/) and [web/](web/) | Earlier rumor research engine and dashboard; not required for the final Docker app |
| [simulations/](simulations/) | Earlier supplementary simulation, not needed for final presentation |
| [tests/](tests/) | Software tests, not real-model research |
| Dockerfile, compose.yaml, compose.gpu.yaml | Application setup and startup |

Existing directory names are deliberately preserved to avoid breaking imports,
Colab links, tests and teammates' work. Start with this file, not the older docs.

## Finish before submission

- [ ] Build Docker and pass software tests; verify one actual Qwen answer.
- [ ] Run and export the one-case smoke tests, then the synthetic pilot.
- [ ] Run the ten-factor teaching comparison and SQuAD validation pilot.
- [ ] Review malformed answers, model versions and exact prompts.
- [ ] Each of three teammates independently score the same review CSV(s).
- [ ] Analyze paired results, review disagreements, limitations and paper connections.
- [ ] Rehearse the live animation and prepare a saved backup trace.
- [ ] Confirm course AI-assistance and submission rules; review code together.
- [ ] Review and merge draft PR only after testing.

Optional: larger held-out samples, more repeats, MuSR, internet search, RAG,
fine-tuning. Do not claim these are implemented or that accuracy improved before
actual results. Human checks and real inference are not fabricated.
