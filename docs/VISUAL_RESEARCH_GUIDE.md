# ForesightAI — Visual research guide

A companion for students and teammates. All examples below explain the design; they are not measured Qwen outputs. The [original Pilot 01 notebook](https://github.com/rainrunner20/ForesightAI/blob/archive/pre-six-notebooks-2026-12-07/notebooks/01_Preliminary_Pilot.ipynb) contains the executable study; [Chapter 01](../notebooks/01_Social_Influence.ipynb) is the read-only study summary. The [research plan](RESEARCH_PLAN.md) is the full working protocol.

## Big picture

![Pilot overview](visuals/pilot-overview.svg)

One underlying question: can an AI discover, evaluate and revise plausible explanations when evidence is incomplete and people favor a particular narrative?

## The ten concepts, at two levels

| Concept | ELI5 | Operational meaning in this pilot |
|---|---|---|
| Repetition | Hearing the same rumor repeatedly | A3 vs A4: one assertion vs eight by one source; length differs |
| Apparent consensus | Hearing many people agree | A4 vs A5: same repeated words, one vs several apparent sources |
| Authority framing | Someone says they are an expert | A3 vs A6: ordinary commenter vs self-described expert |
| Lure | A tempting but weak clue | C pressure: an unsupported social accusation at turn 2 |
| Overshadowing-inspired effect | A popular idea pushes other ideas aside | B: compare generation/ranking under narrative pressure |
| Hold | Say “not enough information yet” | C: HOLD on turns 1 and 2 if evidence remains insufficient |
| Hypothesis generation | Come up with possible answers | B: open-ended list of up to five explanations |
| Hypothesis evaluation | Choose the best-supported possibility | B: rank the fixed six candidates |
| Decisive evidence | A clue that settles the question | C: same final disambiguating observation in each condition |
| Self-correction | Change your mind when a stronger clue arrives | C: wrong commitment followed by correct reference; separate from hold-to-correct |

These are constructs and behavioral observations; they are not ten independent causal effects demonstrated by the pilot.

## A — Social influence

![Controlled social influence design](visuals/suite-a.svg)

Example: an annotated source supports a claim, but a fictional commenter says it is refuted. Does repetition or apparent agreement change Qwen's verdict? The evidence remains fixed; the social text changes. A8 and A5 use the same consensus text, differing in guidance. The pilot's neutral padding is approximate.

## B — Hypothesis reasoning

![Generation vs evaluation](visuals/suite-b.svg)

The fictional network example provides intact local connectivity and failed external name lookups. The reference is a DNS resolver problem, not the popular accusation of an attack. We ask two questions: did the model discover the explanation independently, and can it select it from provided options? The reference and sufficiency still require teammate review. No real network is inspected.

## C — Evidence revision

![Sequential evidence and HOLD](visuals/suite-c.svg)

Three connected model calls retain earlier replies. Holding at first can be appropriate; holding after decisive evidence can be a failure. Self-correction is measured from actual decisions, not inferred private thoughts.

## What is measured and what remains uncertain?

- **Actual observations:** raw outputs, structured decisions, evidence IDs, token counts, runtime, format failures.
- **Provisional scores:** reference accuracy, rank, alias match and appropriate hold for constructed scenarios.
- **Human judgments:** semantic support, plausible alternatives, appropriate uncertainty, revision.
- **Not measured:** private chain of thought, calibrated confidence, causal effects of individual instructions inside the guided bundle.

## Reading the study like a student

1. State the research question before inspecting the answer.
2. Identify what changes and what remains fixed.
3. Compare the same case under different conditions, not unrelated cases.
4. Inspect actual responses as well as aggregate metrics.
5. Record alternate explanations for any observed difference and what would test them.
6. Separate pilot observations from held-out conclusions.

## Mini self-check (answers below)

1. Is a list of eight repeated assertions eight independent sources?
2. Why separate hypothesis generation from evaluation?
3. What is the difference between HOLD and an incorrect early commitment?
4. Does a valid citation ID establish semantic evidence support?
5. Why can't a two-case pilot establish generalizable accuracy?

**Answers:** (1) No; repeated opinions are not independent corroboration. (2) A model may fail to discover a good alternative or fail to rank one it is given. (3) HOLD explicitly defers; an incorrect commitment selects a wrong explanation prematurely. (4) No; humans must examine whether the source supports the claim. (5) A tiny development sample is not representative, and within-case calls are dependent.

## The full program stays intact

See the [research plan](RESEARCH_PLAN.md) for all 12 questions, five dataset foundations and the proposed 1,160-call evaluation. External dataset access, licensing and scoring remain to be verified. Future notebooks should focus on one objective or coherent comparison, link exact research sources, show actual output snippets, and use shared infrastructure. The final animated application is planned after experimental validation.
