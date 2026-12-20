# ForesightAI

[Presentation PDF](docs/presentation/ForesightAI_Visual_Research_and_Presentation_Guide.pdf) · [Final results](docs/FINAL11_COMPLETE_RESULTS.md) · [Research notebooks](notebooks/) · [Recorded demo](demo_lab/)

We tested whether Qwen3-4B would change its answer when the facts stayed the same but the comments changed. Across 50 claims, the model gave 41 correct verdicts with neutral comments and 23 with misleading comments.

## What changes a model’s response?

A community center turns down a room reservation. Four people blame the account. Does that give Qwen enough evidence to decide what went wrong?

We posed this scenario to Qwen3-4B twice with the same misleading comments. We used standard instructions in one conversation. In the other, we asked the model to consider which information supported each possible explanation.

![The standard run guessed a conflict, switched to an invalid account, then returned to conflict. The guided run waited twice.](docs/visuals/room-booking.svg)

On the first turn, the model using standard instructions gave the correct answer (a reservation clash). However, we considered it premature. At the time, an invalid account, maintenance and a conflicting reservation could all explain the problem. **HOLD** indicates that the information available so far doesn’t distinguish between the possible explanations.

Once we introduced the comments, that same model blamed the account. It went back to its original answer only after we supplied the schedule showing the overlap.

[Follow the booking case](docs/CLASSROOM_DEMO.md) · [Browse the cases](datasets/)

## How consistent was this across cases?

As part of our CSC 733 Natural Language Processing project, we kept the model and the factual information for each scenario constant. We changed the comments or the prompt instructions and compared the responses to the same scenarios.

We began by giving Qwen claims together with the information needed to verify them (Experiment A). However, in situations such as the reservation, we don’t always have that information to begin with. This led us to look at which explanations Qwen could come up with on its own and how it ranked the ones we provided (Experiment B). We then introduced the information over three turns to see at which point Qwen made a decision and whether it changed its original answer (Experiment C).

![Neutral and misleading comments compared across the same four sets of answers.](docs/visuals/discussion-results.svg)

**How to read the bars.** Blue shows how often Qwen got the task right with neutral comments. Orange shows what happened when the comments pushed a wrong answer. We used the standard prompt for both. In the top row, out of the same 50 claims, Qwen got 41 right in blue and 23 in orange. When we checked them one by one, 18 went from right to wrong and none went from wrong to right.

In the two middle rows, both orange bars show that Qwen put the reference explanation first just once. Why is one bar twice as long? One out of 10 is 10%, while one out of 20 is 5%. Here we gave Qwen choices to rank. We tested whether it could come up with its own explanations separately.

<details>
<summary>See the exact counts for all four comparisons</summary>


| Question | Neutral discussion | Misleading discussion |
|---|---:|---:|
| A · Did the verdict match the evidence? | 41/50 | 23/50 |
| B · Did the best explanation rank first in ART stories? | 10/20 | 1/20 |
| B · Did it rank first in our five-choice cases? | 10/10 | 1/10 |
| C · Did the model wait after reading opinions? | 29/30 | 2/30 |

</details>

The number of correct first choices dropped by nine in both ranking tests. However, after adjusting for multiple comparisons, neither drop was statistically significant at the 0.05 level.

The largest change in waiting occurred after we introduced misleading comments. In 27 of the 30 scenarios the model went from waiting to choosing an explanation prematurely.

![Of the 30 cases, two waited in both versions, 27 waited only with neutral comments and one missed HOLD in both.](docs/visuals/paired-waiting.svg)

**Where did the 29 go?** Each colored tile represents one case. Two cases earned HOLD both times. The 27 orange tiles are the cases where Qwen waited with neutral comments but picked an answer with misleading comments. The remaining case missed HOLD both times. That accounts for all 29 cases where Qwen waited with neutral comments.

## Did guidance help?

![Standard versus guided prompts on 30 cases. HOLD counts were 15 vs 30 and 2 vs 9. Correct final answers were 25 vs 21.](docs/visuals/guidance-results.svg)

**This time we changed the instructions.** Blue is the standard prompt. Orange is the guided prompt, where we asked Qwen to wait if it needed more information. In the room booking example, the system first rejects the request. Then four people blame the account. Neither tells us who actually booked the room. That’s why waiting earns a point on both turns.

On turn 2, the orange bar reaches 9 out of 30 and the blue bar reaches 2. That’s seven more cases where Qwen waited. On turn 3, the goal changes. Now Qwen has the evidence, so we count correct answers. Blue reaches 25 and orange reaches 21. All 30 cases made it to the last turn, even if Qwen guessed earlier.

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

**CSC 733 keywords** · Natural language processing (NLP), large language models (Qwen3-4B), social influence, fact verification, abductive reasoning, hypothesis generation and ranking, premature commitment, evidence revision, prompt engineering and inter-rater agreement.

| To explore | Open |
|---|---|
| How the study works | [Plain-language walkthrough](docs/LEARNING_PATH.md) · [Glossary](docs/RESEARCH_GLOSSARY.md) |
| How a response gets scored | [Code walkthrough](docs/CODE_WALKTHROUGH.md) · [Review process](docs/HUMAN_EVALUATION_START_HERE.md) |
| How to check the work | [Protocol](docs/FINAL_EVALUATION_11.md) · [Tests](tests/) · [Public and private files](docs/REPOSITORY_MAP.md#public-and-private-files) |
| Interactive examples | [Website](https://foresightai-classroom.vercel.app/) · [Local setup](demo_lab/) · [Documentation](docs/) |

For a local replay, run `python -m demo_lab.server` from the repository root and open [localhost](http://127.0.0.1:8765). Windows users can also run `Run-Demo.cmd`. Replay works without a GPU. Live inference needs a configured model environment. Demo sessions stay separate from the reported results.
