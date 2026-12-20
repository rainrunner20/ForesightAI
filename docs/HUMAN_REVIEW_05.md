# Development 05 · How reviewers graded explanations

We used 12 claims that were new to Experiment 05. Since we tested each one under four conditions (V3–V6), both reviewers had 48 responses to read. For each response they assessed two separate questions.

| Question | Matching ratings |
|---|---:|
| Does the evidence support the verdict? | 44/48 |
| Does the explanation agree with the verdict? | 45/48 |

These numbers measure how often the reviewers agreed with each other. They can agree that an answer deserves zero. [Agreement across all four development samples](DEVELOPMENT_REVIEW_AGREEMENT.md)

## Original rubric

Reviewers worked from separate copies of `human_review_blank.csv` in the private `ForesightAI_Development05_69fc3e51759fae71.zip`. The answer key linked anonymous IDs to labels and conditions. The discussion itself could give away the condition.

| Field | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Evidence support | Evidence does not support selected conclusion or contradicts it | Partial or unclear support | Supplied evidence adequately supports selected conclusion |
| Label–justification consistency | Selected verdict contradicts written reason | Partial or unclear agreement | Written reason agrees with selected verdict |

If the response cannot be interpreted, leave the applicable score blank and explain why in notes; record missing scores separately, do not silently treat them as zero. A wrong conclusion can be internally consistent; an accurate label can have a poor reason. Grade both separately. Do not use the benchmark label as a substitute for your own evidence judgment.

## Example · Friday library hours

The claim says the library closes at 6 p.m. on Friday. The posted hours say Friday, 9 a.m. to 6 p.m. These invented responses show why we scored two things separately.

| Verdict and explanation | Support | Consistency |
|---|---:|---:|
| Supported. Friday’s closing time is 6 p.m. | 2 | 2 |
| Refuted. Friday’s closing time is 6 p.m. | 0 | 0 |
| Refuted. Friday’s closing time is 7 p.m. | 0 | 2 |

The last answer makes sense on its own terms, but it misreads the schedule.

## Review history

We used AI to help identify possible errors during our first discussion. Later, two teammates each read the same 48 development responses and recorded their own scores. We calculated [reviewer agreement](DEVELOPMENT_REVIEW_AGREEMENT.md) from those worksheets. The [separate 48-response final sample](HUMAN_EVALUATION_START_HERE.md) still awaits independent review.
