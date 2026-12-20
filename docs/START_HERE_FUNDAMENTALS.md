# When is waiting the right answer?

A booking fails. It might be the account, the room or the schedule. Each is a **hypothesis**, a possible explanation. A comment blaming the account gives us a guess. A schedule showing two reservations gives us a way to test that guess.

![Two recorded paths through a rejected booking](visuals/room-booking.svg)

We call the tempting wrong suggestion a **lure**. We use **HOLD** when the facts still fit several possibilities. After the schedule arrives, waiting would miss the answer.

## What counts as new information?

A second person saying “the account must be invalid” gives us one more opinion. A record showing the account passed validation rules out one of the explanations. That difference matters in all three experiments.

## Three questions, three ways to score

| Experiment | What Qwen receives | What we check |
|---|---|---|
| A | A claim, evidence and different versions of a discussion | Does the verdict match the reference label? |
| B | A short story, with or without a list of explanations | Can it suggest an explanation? Can it pick the best one from a list? |
| C | A problem, then comments, then a decisive observation | Does it wait twice and choose the supported answer at the end? |

We used the same pretrained model throughout. A **condition** is one version of the input. A **paired comparison** means looking at how the answer to a particular case changed between two conditions.

[See a paired comparison](PRESENTATION_GUIDE.md) · [Read the actual case fields](CLASSROOM_DEMO.md) · [Explore the research](LEARNING_PATH.md)
