# How the research scripts fit together

These modules support the original experiment IDs listed below (not the new six study-chapter numbers). See [six chapters and original experiments](../notebooks/README.md). Module paths and frozen research code are unchanged.

| Module | Notebook | Role |
| --- | --- | --- |
| `social_controls.py` | 03 | Case preparation, controlled prompts, scoring, checkpoints, review export |
| `consistency_controls.py` | 05 | Length-matched consistency-reminder comparison |
| `structured_verification.py` | 07 | Structured evidence assessment, control matching, compliance metrics |
| `hypothesis_controls.py` | 09 | Hypothesis generation and ranking |
| `revision_controls.py` | 10 | Three-turn evidence revision |
| `final_evaluation.py` | 11 | Frozen final evaluation and checkpoint management |

Analysis notebooks 02, 04 and 06 read saved archives without new inference. Keep these module paths stable so the saved manifest and code references remain reproducible. New helpers should have matching tests in `tests/`. All development runs are complete. The final run completed all 1,000 calls. [Completed results](../docs/FINAL11_COMPLETE_RESULTS.md) · [Scoring examples](../docs/PRESENTATION_GUIDE.md)


To test the generation scorer on known reference sentences, run `python -m tools.check_art_scoring` from the repository root. [Interpret the output](../docs/ART_SCORING.md).
