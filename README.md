# ForesightAI

**Can a crowd change a model’s answer without adding any evidence?**

A community center rejects a room booking. Four comments blame the account. Would you check the account, check the schedule, or wait for more information?

We gave Qwen3-4B that problem twice with the same misleading comments. In one run we used standard instructions. In the other we asked the model to be careful about what the evidence supported. Here’s what happened.

![Standard guessed conflict, switched to invalid account and returned to conflict. Guided waited twice before choosing conflict.](docs/visuals/room-booking.svg)

The first guess happened to be right. We still counted it as premature. At that point, a bad account, maintenance and a booking conflict all fit the facts. **HOLD** means the evidence doesn’t yet distinguish the options. [See the original case](datasets/foresightai-ser/selected_cases.json) under `C-final-06`.

## Did that pattern hold across cases?

In our CSC 733 NLP study, we kept the model and the facts fixed within each comparison. We changed the comments or the instructions, then compared answers to the same cases.

| Question | Neutral discussion | Misleading discussion |
|---|---:|---:|
| A · Did the verdict match the evidence? | 41/50 | 23/50 |
| B · Did the best explanation rank first in ART stories? | 10/20 | 1/20 |
| B · Did it rank first in our five-choice cases? | 10/10 | 1/10 |
| C · Did the model wait after reading opinions? | 29/30 | 2/30 |

These comparisons use standard instructions. The clearest changes were in verdicts and waiting. Both ranking drops were large, but neither met the statistical threshold after accounting for multiple comparisons.

![Guidance increased waiting under misleading comments from 2 to 9 of 30. Correct final choices went from 25 to 21.](docs/visuals/revision-counts.svg)

Guidance helped most **before** the comments appeared. Once the misleading comments arrived, even the guided model waited in only 9 of 30 cases. We can’t conclude that guidance reliably protects the model. We tested one model, and the scripted comments directly suggested wrong answers.

[Full results and statistics](docs/FINAL11_COMPLETE_RESULTS.md) · [Seven-page visual guide](docs/presentation/ForesightAI_Visual_Research_and_Presentation_Guide.pdf) · [All 110 cases](datasets/) · [Six research notebooks](notebooks/)

## Why use Python scripts?

A script built each prompt, sent it to the same pretrained model, saved the response and applied the scoring rules. That lets us trace a changed answer back to the case and prompt version. The model’s weights stayed fixed throughout.

![50 claims gave 400 calls, 30 explanation cases gave 240 and 30 conversations across four conditions gave 360.](docs/visuals/call-counts.svg)

The final run finished December 13, 2026. The earlier 603 responses are included in the 1,000. Another 584 development calls bring the total to **1,584 recorded responses**. Two reviewers rated 144 development responses. The separate human review of 48 final responses remains open.

## Explore the project

| To explore | Open |
|---|---|
| How the study works | [Plain-language walkthrough](docs/LEARNING_PATH.md) · [Glossary](docs/RESEARCH_GLOSSARY.md) |
| How a response gets scored | [Code walkthrough](docs/CODE_WALKTHROUGH.md) · [Review process](docs/HUMAN_EVALUATION_START_HERE.md) |
| How to check the work | [Protocol](docs/FINAL_EVALUATION_11.md) · [Tests](tests/) · [Public and private files](docs/TEAM_HANDOFF.md) |
| Interactive examples | [Website](https://foresightai-classroom.vercel.app/) · [Local setup](demo_lab/) · [Documentation](docs/) |

For a local replay, run `python -m demo_lab.server` from the repository root and open [localhost](http://127.0.0.1:8765). Windows users can also run `Run-Demo.cmd`. Replay works without a GPU. Live inference needs a configured model environment. Demo sessions stay separate from the reported results.
