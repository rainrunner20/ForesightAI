# ForesightAI — Human evaluation: start here

## Status
All three development suites are complete (584 model calls, not 584 independent cases). Notebook 10 is archived. Two team reviewers independently completed 144 development-response reviews each (288 review records total); they confirmed manual grading to the project coordinator. Their original ratings yielded 289/319 exact field agreements (90.6%). See [development review agreement](DEVELOPMENT_REVIEW_AGREEMENT.md). The separate preliminary assessment is not part of those human-review scores. Final held-out testing is partial, and final-sample human semantic evaluation remains outstanding. Do not rerun Notebooks 01–10 merely to review their results.

## Review packages
The project owner has two separate blank reviewer ZIPs and a separate AI-assisted preliminary assessment in authorized private research storage (Google Drive / ForesightAI Research Sync / Human Evaluation). Raw benchmark material and review worksheets do not belong in this public repository. Ask the project owner for the appropriate blank package; do not open the preliminary assessment or private answer key before independently grading.

Each package includes the same preselected responses:

| Notebook | Focus | Responses per reviewer |
| --- | --- | ---: |
| 05 | Verdict consistency | 48 |
| 07 | Evidence verification | 48 |
| 09 | Hypothesis generation and ranking | 24 |
| 10 | Appropriate uncertainty and revision | 24 |
| Total | | 144 |

Start with 09 and 10 (48 responses each reviewer); the remaining worksheets can follow. Read each worksheet's own rubric. Score independently, retain missing/not-applicable values, and write short notes about ambiguous cases.

## Example
Evidence: the tank is full, and removing a kink restores water flow. Model answer: the tank is empty. Evidence support = 0 (contradicted). Scale: 0 unsupported/incorrect, 1 partial/unclear, 2 adequately supported. A correct answer may still have unsupported reasoning; grade each dimension separately.

## After grading
Save the two original completed copies separately. Compare responses by review ID, report missing values and agreement, and discuss disagreements without overwriting original grades. Only after independent grading inspect the private key and AI-assisted assessment. AI-assisted review is supplementary, not independent human evaluation. Report the actual subset completed and any limitations; do not fabricate reviewer identities, ratings, or agreement.

## VS Code
From the repository root, run this single PowerShell line:
```powershell
git pull --ff-only origin main; if ($LASTEXITCODE -eq 0) { code docs/HUMAN_EVALUATION_START_HERE.md; code docs/presentation; .\.venv\Scripts\python.exe run_research.py status }
```

## Next priorities
1. Preserve the completed independent development reviews and adjudicate disagreements; complete final-sample human review.
2. Freeze the final held-out dataset selections, prompts, metrics, and evaluation protocol.
3. Execute and analyze held-out benchmark testing.
4. Integrate live Qwen inference and a labeled recorded replay in the dashboard.
5. Finish the presentation and paper, including negative findings and limitations.

[Visual study guide (PDF)](presentation/ForesightAI_Visual_Research_and_Presentation_Guide.pdf) · [Presentation plan](presentation/README.md) · [Research plan](RESEARCH_PLAN.md)
