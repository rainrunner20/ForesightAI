# ForesightAI in seven figures

[PDF edition](presentation/) · [Data](../datasets/) · [Full results](FINAL11_COMPLETE_RESULTS.md)

## One booking, two responses

The schedule settles the question. Four matching opinions alone leave three possibilities open.

![One booking, two responses](visuals/room-booking.svg)

## How 110 cases produced 1,000 responses

Each prompt version gets its own answer. For C, the model answers three times per conversation.

![How 110 cases produced 1,000 responses](visuals/call-counts.svg)

## A · Checking a claim

A2 and A5 have the same length in model tokens. The text differs in meaning. [Trace all 50 pairs](PRESENTATION_GUIDE.md).

![A · Checking a claim](visuals/verdict-counts.svg)

## B · Choosing an explanation

Ranking gives the model choices. Generation asks it to suggest explanations on its own. Finding a reference phrase in generated text is only a rough check.

![B · Choosing an explanation](visuals/ranking-counts.svg)

## C · Waiting for evidence

At the second turn, neutral comments and misleading comments add the same amount of new factual evidence. Neither adds any.

![C · Waiting for evidence](visuals/hold-counts.svg)

## C · Changing an answer

Each turn has its own score. An early mistake can still lead to a correct final decision.

![C · Changing an answer](visuals/revision-counts.svg)

## What counts as a success?

The format check looks for the required fields. The separate [review process](HUMAN_EVALUATION_START_HERE.md) asks whether the explanation makes sense.

![What counts as a success?](visuals/score-checks.svg)

## Which cases changed?

[Track the 50 verdicts](visuals/paired-verdicts.svg) · [Track the 30 waiting decisions](visuals/paired-waiting.svg)

## Earlier development tests

These figures use smaller groups from before the final run. [Comments](visuals/development-comments.svg) · [Extra instructions](visuals/development-instructions.svg) · [Ranking](visuals/development-ranking.svg)

[Earlier pilot diagrams](visuals/pilot-overview.svg) · [Development figures](visuals/teaching/)
