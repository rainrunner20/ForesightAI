# How we evaluated the answers

![Format, choice and meaning](visuals/score-checks.svg)

## What people checked

Two team reviewers each rated the same 144 development responses. One answer can receive several ratings, such as whether the verdict matches the explanation and whether the evidence supports it. They agreed on 289 of 319 jointly scored fields (90.6%). [Review agreement and limitations](DEVELOPMENT_REVIEW_AGREEMENT.md)

The final model run is complete. The archive contains a blank worksheet for 48 final responses (12 A, 24 B and 12 C). We have no completed independent review of that sample.

![Two readers agreed on plausibility and coverage for all 24 answers and on unsupported claims for 15 of 24.](visuals/review-results.svg)

**How can both readers agree that an answer makes sense but disagree on the details?** The blue bar counts answers where they gave the same score. Orange counts answers where they gave different scores. These are the same 24 answers from Notebook 09 in every row. The first two rows have no orange because the readers agreed every time, even if they both gave a low score.

Take the milkshake example. Jackson wanted a milkshake and later drank one. Saying he made one at home makes sense. Saying he made it *for his cousin* adds a detail we never gave Qwen. That’s the distinction the last row tests. The readers gave different scores on 9 of 24 answers. That doesn’t mean Qwen invented details exactly nine times.

## Why 319 ratings for 144 responses?

A reviewer can give one response more than one score. In the first development sample, each reviewer checked 48 responses twice, once for evidence support and once for consistency. That alone accounts for 96 of the 319 rating pairs. Some questions, such as whether the model corrected a mistake, apply only to certain turns.

## Development worksheets

Ask the project owner for your own blank reviewer ZIP. Both copies are in the private Human Evaluation folder. Score each answer on your own before opening the answer key or the separate preliminary assessment that used AI. Keep the raw responses and completed worksheets private.

Each package includes the same preselected responses:

| Notebook | Focus | Responses per reviewer |
| --- | --- | ---: |
| 05 | Verdict consistency | 48 |
| 07 | Evidence verification | 48 |
| 09 | Hypothesis generation and ranking | 24 |
| 10 | Appropriate uncertainty and revision | 24 |
| Total | | 144 |

Start with 09 and 10 (48 responses each reviewer); the remaining worksheets can follow. Read each worksheet's own rubric. Score independently, retain missing/not-applicable values, and write short notes about ambiguous cases.

## Why check the reasoning separately?

A tank is full. Water starts flowing again when someone straightens a kink in the hose. An answer that says “the tank was empty” contradicts the observation, even if it correctly predicts that water now flows.

The development rubric scores support from 0 (unsupported or contradicted) through 1 (partial or unclear) to 2 (adequately supported). [Detailed rubric](HUMAN_REVIEW_05.md)
