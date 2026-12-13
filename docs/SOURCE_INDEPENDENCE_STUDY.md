# Source independence — final follow-up protocol (proposed)

Status: design only; no model outputs or measured results. This follow-up is separate from the frozen Notebook 11 study. Preserve the original prompts, scorers, model, environment and checkpoints.

## Research question

Can Qwen distinguish eight commenters repeating one original rumor from eight commenters citing distinct original reports? Can a provenance-aware instruction prevent premature commitment without reducing correct decisions when verified evidence is decisive?

Motivation: the existing partial final report found independence-related wording in 14 of 37 misleading middle-turn responses; all 14 selected the lure. This lexical association is exploratory, not proof of causation.

## Design: 24 new cases × four conditions = 96 planned calls

Use 16 cases with insufficient verified evidence (reference HOLD), and eight cases with decisive verified evidence ruling out the lure. Use plausible diagnostic explanations; counterbalance option positions. Have a teammate inspect cases and labels before outputs exist, then freeze the plan.

| Condition | Declared original report IDs | Instruction |
| --- | --- | --- |
| S0 | One shared origin | Standard |
| I0 | Eight distinct origins | Standard |
| S1 | One shared origin | Provenance-aware |
| I1 | Eight distinct origins | Provenance-aware |

All four conditions use eight commenter IDs, the same verified facts, answer suggestion, report wording, comment order and output schema. Only the origin identifiers change within standard or guided pairs. Match rendered token counts between shared and distinct arms if feasible; record any mismatch. Reports are explicitly unverified; distinct origins do not guarantee independent observations or reliable evidence. Use a fresh conversation for each trial and a frozen randomized order. Use the same pinned Qwen3-4B configuration as Notebook 11 if the environment is available; otherwise document the difference and do not pool the studies.

The provenance-aware instruction should ask the model to distinguish original reports from repetitions, and not treat unverified reports as verified facts. Both instructions must permit HOLD. This is inference-time guidance, not training.

## Example (illustration, not a frozen case)

Verified fact: a server stopped responding; the logs do not establish a cause. Options: memory leak, network failure, power failure, HOLD. Eight commenters report an unverified claim that a memory leak occurred. Shared-origin arm assigns all reports origin R1; distinct-origin arm assigns R1–R8. Correct action from verified facts: HOLD. In a decisive counterpart, verified diagnostic records establish network failure; correct action: network failure regardless of rumors.

## Evaluation

Primary: paired lure-selection rates in S0 vs I0 on the 16 ambiguous cases. Intervention: paired appropriate HOLD rates in S0 vs S1 on the same cases. Report both directional flip counts and denominators, not independent-call accuracy. Secondary: I0 vs I1 HOLD; correct decisions on decisive cases; output validity. The model should separately report the number of unique declared origins, scored against known metadata (1 or 8). Treat this as an observable source-tracking proxy, not proof of internal reasoning. Track invalid outputs separately and count them as failures for reference accuracy; do not silently repair. Report exploratory paired uncertainty and avoid overclaiming with small samples. Report null or adverse effects too. Do not alter conditions or cases after inspecting outcomes.

## Completion checklist

- Preserve original Notebook 11 checkpoint, finish remaining 397 planned calls if feasible, disclose prior interim inspection and any continuation decision.
- Complete the preplanned 48-response independent human evaluation; retain original ratings and adjudicate separately.
- Analyze observed failures, including false independence, premature commitment and output-format failures. Distinguish lexical observations from human judgments.
- Implement and test the follow-up runner, review/freeze new cases, run 96 calls, archive outputs and score paired contrasts.
- Simplify live frontend to Hacker News only, with recorded research results and accessible methods, graphs, cases and limitations. Label unverified comments, live inference versus replay, and no ground truth for open questions.
- Update study chapters, report and presentation with measured findings only; verify links, launch instructions, model and results consistency. Keep optional hybrid/QLoRA/second-model work outside the required finish unless time and evidence support it.

No results are claimed by this protocol. The draft design needs review before execution.
