# ForesightAI — Visual research guide

A companion for students and teammates. All examples below explain the design; they are not measured Qwen outputs. [Notebook 11](../notebooks/11_Final_Held_Out_Evaluation.ipynb) contains the current partial results; Pilot 01 is historical. The [research plan](RESEARCH_PLAN.md) is the full working protocol.

## Big picture

![Pilot overview](visuals/pilot-overview.svg)

One underlying question: can an AI discover, evaluate and revise plausible explanations when evidence is incomplete and people favor a particular narrative?

## Ten ideas, three acts

| Act | Research idea | Partial final results / design status |
|---|---|---|
| 1 | Think of alternatives | Not measured — generation scoring did not establish correctness |
| 1 | Compare explanations | 7/7 correct, authored cases (matched neutral); ART neutral 6/12 (observed condition) |
| 1 | Wait for proof | 16/16 guided-neutral initial HOLD |
| 2 | Repeating a claim | 13/23 → 11/23; individual effect not established |
| 2 | Following the crowd | 15/25 → 13/25; individual effect not established |
| 2 | Expert-sounding claims | 10/18 → 9/18; individual effect not established |
| 2 | Tempting wrong lead | Authored ranking 7/7 → 1/7; middle HOLD 8/9 → 0/9 |
| 2 | Quiet clue | Overshadowing-inspired; not measured |
| 3 | Clue that settles it | Built into sequential cases |
| 3 | Change your mind | 16/18 wrong-to-right in standard misleading conversations |

Ten ideas shaped the design. Four have clear results, three we couldn't separate, three are design elements we didn't test. Equal-length neutral versus misleading discussion: 15/17 → 8/17 correct. Comparisons have different denominators; descriptive results do not establish independent causal effects.

Act 1: before the evidence; Act 2: the crowd arrives; Act 3: the clue that settles it. The recorded reservation case covers seven ideas through its design and observed decisions, not seven independently established effects.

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

## Actual scope

The original external evaluation plans were dropped. See Notebook 11 for the 603 observed final calls of the frozen 1,000-call plan and Notebook 00 for related work. The hybrid proposal remains unevaluated.
