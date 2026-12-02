# Current research implementation

These Python modules support the numbered notebooks. Read the matching notebook first; the module is the implementation, not a separate lesson.

| Module | Notebook | Role |
| --- | --- | --- |
| `social_controls.py` | 03 | Case preparation, controlled prompts, scoring, checkpoints, review export |
| `consistency_controls.py` | 05 | Length-matched consistency-reminder comparison |
| `structured_verification.py` | 07 | Structured evidence assessment, control matching, compliance metrics |

Analysis notebooks 02, 04 and 06 read saved archives without new inference. Keep these module paths stable so the saved manifest and code references remain reproducible. New helpers should have matching tests in `tests/`. Notebook07 results remain unverified until its archive is inspected.
