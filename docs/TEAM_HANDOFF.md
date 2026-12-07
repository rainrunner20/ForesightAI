# Team handoff — ForesightAI

## What to study first

Start with the [five-minute overview](../notebooks/00_Start_Here_Study_Guide.ipynb) and [master learning guide](LEARNING_PATH.md). Use the [six study chapters](../notebooks/README.md); do not rerun experiments for the presentation.

Read the team's new visual study guide (PDF), eight-minute deck (eight main slides plus technical appendix) with speaker notes, and research paper draft in the authorized Drive handoff folder. Ask the coordinator for access. This public page links research summaries rather than private worksheets.

The research question: when popular opinions compete with incomplete evidence, will Qwen follow the crowd? Can an evidence-aware instruction reduce premature commitment without hurting later correctness?

**Results to remember:** 584 development calls; 603/1,000 final calls; 288 development human review records. A2→A5 neutral vs misleading consensus: 15/17→8/17 correct (equal rendered length); ART ranking 4/7→0/7, authored ranking 7/7→1/7; C2→C4 appropriate middle HOLD 0/10→5/10; final strict correctness 9/10→7/10, but narrow extra-brace sensitivity 9/10→9/10. The apparent accuracy penalty is a formatting artifact in this subset. See FINAL11_PARTIAL_RESULTS.md. Exact reviewer agreement 289/319 (90.6%); 30 disputed fields. No general mitigation claim.

## Classroom rehearsal

1. Pull the main branch. Run `Run-Demo.cmd` or open `demo_lab/demo.html` directly for GPU-free replay.
2. Select Recorded case replay, Slow or Manual, and step through the reservation example. The standard model guessed C prematurely, changed to A after opinions, then returned to C with evidence. Guided held twice then selected C. Explain that the decisions are recorded and explanations are paraphrased.
3. Test Live Qwen on the desktop before class. Generate and rank alternatives, then start a fresh revision timeline. Enter new evidence in future fields as the timeline progresses. Show exact prompts and raw responses. No accuracy score for custom cases.
4. If GPU fails, close the live path and use recorded replay. Do not claim replay is live.
5. Rehearse the eight main slides in eight minutes including demo (confirm assigned time). Read the paper and correct the author list, references and instructor-required formatting before submission.

## Research integrity

Final evaluation stopped at 603 of 1,000 calls; 397 remain unexecuted. Paired cases are not all the same across contrasts. One model, benchmark adaptations, prompt lengths not fully matched, authored cases not independently validated before inference, final semantic review pending. Manual development reviews are confirmed by reviewers via coordinator; preserve both original ratings and unresolved disagreements. Do not substitute a lexical hit for semantic correctness, claim production readiness, or present optional MINT/AbductionBench as evaluated.

- [Full results](FINAL11_PARTIAL_RESULTS.md)
- [Review agreement](DEVELOPMENT_REVIEW_AGREEMENT.md)
- [Demo instructions](../demo_lab/README.md)

## Optional Studio extension

The new default interface is Investigation Studio. It adds real local document retrieval, optional external public search, and a separate experimental QLoRA workflow. No adapter results are assumed until local training and separate evaluation complete. [Extension instructions](STUDIO_EXTENSION.md). The presentation's frozen research counts remain unchanged.
