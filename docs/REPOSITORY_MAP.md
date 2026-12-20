# Repository map — current delivery

| Folder/file | Purpose |
|---|---|
| `Run-Demo.cmd` | Start the maintained website locally |
| `Dockerfile`, `compose.yaml`, `Run-Docker.ps1` | Optional replay and GPU container launch |
| `demo_lab/studio.html` | Self-contained animated UI, replay, research dashboard and training status |
| `demo_lab/server.py` | Local Qwen inference and retrieval API |
| `demo_lab/retrieval.py` | Private local paper lookup and optional explicit public search |
| `demo_lab/training.py` | Separate QLoRA experiment (prepare/train/evaluate/status) |
| `notebooks/` | Six read-only study chapters; experiment records in `experiments/` and `optional/` |
| `datasets/` | The exact 110 cases used for the final evaluation |
| `research/` | Frozen research modules and case bank |
| `docs/` | Results, protocol, illustrated examples and setup guides |
| `tests/` | Unit tests for both current and retained research tools |
| `tools/` | Existing private Drive research sync |
| `foresight_ai/` | Earlier tested Python utilities retained for compatibility |
| `docs/legacy/` | Retired prototype notes, including [website](legacy/retired-website.md) and [simulation](legacy/retired-simulation.md) |

## Archive

The earlier standalone dashboard, NetLogo source and old scenario CSV are preserved at [archive/pre-studio-polish-2026-12-05](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-studio-polish-2026-12-05). Removed from main: `web/app.js`, `web/styles.css`, `web/index.html`, `web/visual-lab.html`, `web/assets/icon.svg`, `simulations/echo_chamber.nls`, `notebooks/foresight_v2_cases.csv`. The old local demo HTML remains intentionally because the existing server serves it at /legacy. Older docs with redirect notices remain to preserve links. Original Git history is intact; no force push.

Private outputs, checkpoints, model adapters, environment and PDFs are ignored by Git; no deletion or migration. The frozen modules, training module and inference server remain byte-identical so existing resume checks are not invalidated. UI animations represent actual request states and observed outputs, not hidden reasoning. See [what can be verified](TEAM_HANDOFF.md).
