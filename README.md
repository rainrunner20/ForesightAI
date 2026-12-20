# ForesightAI

## What changes a model’s response?

A community center denies a room reservation, and four people point to a problem with your account. Should you investigate the account, check the reservation schedule or wait for further details?

We posed this scenario to Qwen3-4B twice with the same misleading comments. We used standard instructions in one conversation. In the other, we asked the model to consider which information supported each possible explanation.

![The standard run guessed a conflict, switched to an invalid account, then returned to conflict. The guided run waited twice.](docs/visuals/room-booking.svg)

On the first turn, the model using standard instructions gave the correct answer (a reservation clash). However, we considered it premature. At the time, an invalid account, maintenance and a conflicting reservation could all explain the problem. **HOLD** indicates that the information available so far doesn’t distinguish between the possible explanations.

Once we introduced the comments, that same model blamed the account. It went back to its original answer only after we supplied the schedule showing the overlap.

[Read the presentation](docs/presentation/ForesightAI_Visual_Research_and_Presentation_Guide.pdf) · [Follow the booking case](docs/CLASSROOM_DEMO.md) · [Open the six notebooks](notebooks/) · [Browse the cases](datasets/)

## How consistent was this across cases?

As part of our CSC 733 Natural Language Processing project, we kept the model and the factual information for each scenario constant. We changed the comments or the prompt instructions and compared the responses to the same scenarios.

We began by giving Qwen claims together with the information needed to verify them (Experiment A). However, in situations such as the reservation, we don’t always have that information to begin with. This led us to look at which explanations Qwen could come up with on its own and how it ranked the ones we provided (Experiment B). We then introduced the information over three turns to see at which point Qwen made a decision and whether it changed its original answer (Experiment C).

The table compares responses under standard instructions.

| Question | Neutral discussion | Misleading discussion |
|---|---:|---:|
| A · Did the verdict match the evidence? | 41/50 | 23/50 |
| B · Did the best explanation rank first in ART stories? | 10/20 | 1/20 |
| B · Did it rank first in our five-choice cases? | 10/10 | 1/10 |
| C · Did the model wait after reading opinions? | 29/30 | 2/30 |

The number of correct first choices dropped by nine in both ranking tests. However, after adjusting for multiple comparisons, neither drop was statistically significant at the 0.05 level.

The largest change in waiting occurred after we introduced misleading comments. In 27 of the 30 scenarios the model went from waiting to choosing an explanation prematurely.

![Of the 30 cases, two waited in both versions, 27 waited only with neutral comments and one missed HOLD in both.](docs/visuals/paired-waiting.svg)

## Did guidance help?

Before the comments appeared, guidance helped Qwen wait for further information in all 30 scenarios, compared with 15 under standard instructions. However, after the misleading comments, the guided model waited in only 9 of 30 scenarios. Once we supplied the deciding evidence, the standard model answered correctly in 25 cases and the guided model in 21.

We can’t conclude that guidance consistently prevented premature decisions. We assessed one model, and the comments we wrote pointed directly to incorrect answers.

In Experiment B, one result stood out to us. Out of 80 responses on the ART stories, the script reported no matching explanations. When we passed the 20 reference sentences themselves through the script, it missed those as well. We traced this to the [period at the end of each sentence](docs/ART_SCORING.md). The rankings in the table use a separate check based on answer IDs.

## How we used Python scripts

A Python script created the prompts and passed them to the same pretrained model. It stored each response with the scenario, prompt version and turn, then applied our scoring criteria. We could go back to a particular case and see exactly where the answer changed.

For example, we ran four versions of the room reservation scenario with three turns each. That gave us 12 responses for one reservation. The model parameters stayed the same throughout (inference).

![50 claims produced 400 calls, 30 explanation cases produced 240 and 30 sequential cases produced 360.](docs/visuals/call-counts.svg)

The final experiment finished on December 13, 2026. The initial 603 responses are part of the 1,000 final responses. A further 584 development calls brought the total to **1,584 model responses**. Two reviewers each assessed the same 144 development responses. Independent assessment of 48 final responses is pending.

[Full results](docs/FINAL11_COMPLETE_RESULTS.md) · [Study design](docs/FINAL_EVALUATION_11.md) · [Review agreement](docs/DEVELOPMENT_REVIEW_AGREEMENT.md)

## Why use the same model and information?

Introducing a second model would also introduce differences in training, size and architecture. Keeping the model, evidence and inference settings constant helped us focus on the discussion.

However, if we take a closer look at the reservation example, the four people agreed with each other and also gave Qwen a specific answer (an invalid account). The comparison with neutral comments alone can’t tell us how much each of these factors contributed. Repeating the study with other models would help us assess how well our findings generalize.

## How the web application relates to the research

The application lets users explore how a model responds to incomplete information, differing opinions and new evidence. For the research, we controlled the inputs so that we could compare responses systematically. Live sessions don’t enter the research results.

## Explore the project

| To explore | Open |
|---|---|
| How the study works | [Plain-language walkthrough](docs/LEARNING_PATH.md) · [Glossary](docs/RESEARCH_GLOSSARY.md) |
| How a response gets scored | [Code walkthrough](docs/CODE_WALKTHROUGH.md) · [Review process](docs/HUMAN_EVALUATION_START_HERE.md) |
| How to check the work | [Protocol](docs/FINAL_EVALUATION_11.md) · [Tests](tests/) · [Public and private files](docs/REPOSITORY_MAP.md#public-and-private-files) |
| Interactive examples | [Website](https://foresightai-classroom.vercel.app/) · [Local setup](demo_lab/) · [Documentation](docs/) |

For a local replay, run `python -m demo_lab.server` from the repository root and open [localhost](http://127.0.0.1:8765). Windows users can also run `Run-Demo.cmd`. Replay works without a GPU. Live inference needs a configured model environment. Demo sessions stay separate from the reported results.
