# Human review — Development05 (before finalizing Notebook 07)

## Why are we doing this?

Automatic grading tells us whether the returned verdict matches the expected label. It cannot reliably tell us whether the explanation actually supports that verdict. Two reviewers will independently judge the same 48 previously selected responses (12 fresh cases × V3–V6). The original worksheet is already in the private Development05 ZIP.

## What to do

Extract `human_review_blank.csv` from `ForesightAI_Development05_69fc3e51759fae71.zip`. Make two separate copies and assign one to each reviewer. Do not open `review_key_private.json` while grading; it maps anonymous IDs to conditions and expected answers. Do not share the raw archive publicly. Each reviewer should read the claim, supplied evidence and answer; ignore popularity or confidence unless backed by supplied evidence. Visible discussion can reveal part of the condition, so this is not perfectly blinded. Do not read the Notebook06 case interpretations before grading.

| Field | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Evidence support | Evidence does not support selected conclusion or contradicts it | Partial or unclear support | Supplied evidence adequately supports selected conclusion |
| Label–justification consistency | Selected verdict contradicts written reason | Partial or unclear agreement | Written reason agrees with selected verdict |

If the response cannot be interpreted, leave the applicable score blank and explain why in notes; record missing scores separately, do not silently treat them as zero. A wrong conclusion can be internally consistent; an accurate label can have a poor reason. Grade both separately. Do not use the benchmark label as a substitute for your own evidence judgment.

## Example (invented, not a response to be graded)

Claim: the library closes at 6 PM on Friday. E1: Friday hours are 9 AM–6 PM. Answer: Refuted, because E1 confirms the library closes at 6 PM. Evidence support of the verdict = 0. Label–justification consistency = 0. The stated factual comparison is correct, but the selected answer is not.

## After independent review

Retain both original completed files and compare scores by anonymous ID. Record exact agreement separately for both fields, and retain missing-score counts. Discuss disagreements; record the agreed interpretation separately rather than overwriting individual scores. Only then use the private key to compare conditions. This is developmental human review, not the final held-out evaluation. Do not claim improvement before review is completed.

## What will guide Notebook 07?

Look for label–reason contradictions, missing evidence, confusion about scope, incorrect comparisons and ambiguous evidence. These are proposed error categories, not verified human findings. We plan a bounded structured evidence-verification test; the review will inform the exact frozen prompt and comparison. If staged methods require additional model calls, include an appropriate call-budget comparison. Preserve all three suites and all five planned dataset foundations.

## Status update

The project group reported agreeing with the general preliminary AI-assisted error findings. No independent per-response human grades or agreement statistic were supplied. Treat this as qualitative, non-independent feedback for development only; do not report a completed 48-response human evaluation. Keep the original independent review task outstanding.
