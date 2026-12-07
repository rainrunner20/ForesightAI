# One case, three lenses — classroom demonstration

1. Start Journey, select Classroom challenge, then Presentation. Invite a show-of-hands vote on the initial clue. Reveal both recorded decisions.
2. On round 2, show the exact four archived opinion texts. Ask the class whether the comments establish the answer.
3. Click **Scan these comments · live NLP**. This calls the existing local CPU /ledger endpoint with neural=false. Four texts group into one distinct normalized wording; the result is computed, not an animation of model behavior. Try two wording variants only if time allows. They are illustrative inputs, never part of the archived Qwen prompt. Similarity is TF-IDF cosine; pairs at or above 0.65 are flagged and never merged. Copies are not evidence of independent sources. The ledger is not a truth classifier.
4. Return to the vote or click Next step to reveal actual Qwen decisions. Vote again after decisive evidence. End on the time machine with both recorded paths and the guided-neutral counterexample.
5. Zoom out to controlled benchmark findings, human review, related work and limitations.

The original model decisions remain recorded, not live. The hybrid is an implemented but unevaluated proposal. No GPU or external API is necessary for the classroom scanner; a local server is required. Offline file replay still works without a scanner. Suggested real-world use cases: support-ticket triage, review aggregation, mixed-source public discussions. These are motivating scenarios, not validated business claims.

A public or business-facing exploration is optional after class: preserve source provenance, organize repeated claims, and identify missing evidence. It does not verify truth, identity, independent witnesses or business impact.
