# Where everything belongs

## Current project (use these first)

```text
ForesightAI/
  README.md                  Start here
  notebooks/                 Numbered research lessons and experiments
  research/                  Helpers used by current development notebooks
  docs/                      Learning, research, presentation, run guidance
    visuals/                 Original explanatory figures
    legacy/                  Earlier prototype documentation
  tests/                     Current and historical automated checks
  data/                      Small synthetic fixtures; local benchmark caches
  .github/                   Automated checks and manual deployment
```

## Earlier prototype (retained for compatibility)

```text
  foresight_ai/              Previous Python engine and utilities
  web/                       Previous static dashboard
  simulations/               Earlier agent-based simulation
  notebooks/foresight_v2_cases.csv
                             Historical scenario fixture; not a current experiment input
  run_pilot.py               Pilot 01 runner/monitor; not a Notebook 07 runner
  pyproject.toml              Earlier Python package and optional dependencies
  .env.example                Earlier provider configuration template
```

These items are not removed or moved: imports, test discovery, deployment workflows, historical links and ongoing desktop runs rely on established paths. Review the older code before integrating any component into the eventual application.

## Private local files — not part of GitHub

The model cache, `.venv`, downloaded benchmark data, run checkpoints, private human-review worksheets and research ZIPs stay local or in authorized private storage. The result directories are deliberately ignored by Git. Do not move them during an experiment: notebook helpers locate prior runs at established paths. The notebook ZIP is the source of truth; publish only reviewed derived outputs. 

## How to navigate

For study, use the root README, the numbered notebooks and [learning path](LEARNING_PATH.md). For coding, use research and tests. For the eight-minute class presentation, use [presentation guide](PRESENTATION_GUIDE.md). For older experiments, use [legacy documentation](legacy/README.md). No new research claims were made by reorganizing the files.
