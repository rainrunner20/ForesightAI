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
| `tools/` | Private research sync and the public ART scoring check |
| `foresight_ai/` | Earlier tested Python utilities retained for compatibility |
| `docs/legacy/` | [Methods from the earlier prototype](legacy/README.md) |

## Earlier versions

The [earlier dashboard and simulation](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-studio-polish-2026-12-05) remain in Git history. The local server still serves the older demo at `/legacy`. For the current study, start with the [completed comparisons](FINAL11_COMPLETE_RESULTS.md) and [what can be verified publicly](#public-and-private-files).


## Public and private files


| Available here | What it lets you check |
|---|---|
| [110 cases](../datasets/) | Inspect the facts, alternatives and answer keys. Compare file hashes with the dataset index. |
| [Final runner](../research/final_evaluation.py) | Trace prompt construction, saved progress and automatic scoring. |
| [Published counts](FINAL11_COMPLETE_RESULTS.md) | Recalculate rates and paired changes from the tables. |
| [ART reference check](ART_SCORING.md) | See why the recorded text search missed the reference itself. |
| [Software tests](../tests/) | Check how the implementation handles controlled inputs. |

The private archive contains raw responses and the original run records. Recomputing every score from the original text requires that archive. The [partial audit](../research/final11_partial_analysis.py) accepts only the original 603-response ZIP. It will reject the completed ZIP.

The archived notebooks describe the conditions at the time they were written. In particular, executable notebook 11 stops at the checkpoint. [Chapter 05](../notebooks/05_Final_Results.ipynb) covers the completed run.
