# ForesightAI — eight-minute presentation (review draft)

One Case, Three Lenses: audience experience → live CPU text processing → recorded Qwen decisions and aggregate research evidence.

| Time | Show |
|---|---|
| 0:00–1:00 | Reservation case, first vote and recorded answers |
| 1:00–2:45 | Four identical opinions, second vote and live NLP scanner |
| 2:45–4:15 | Recorded responses, decisive evidence, final vote, decision time machine |
| 4:15–6:30 | Three-act scorecard, actual matched results and limitations |
| 6:30–7:30 | Related work and proposed hybrid; practical uses as motivation, not validated business claims |
| 7:30–8:00 | Conclusion: follow evidence, not popularity |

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

See [Notebook 00 related work](../notebooks/00_Start_Here_Study_Guide.ipynb#related-work) and [Notebook 11](../notebooks/11_Final_Held_Out_Evaluation.ipynb). Strict scoring remains primary. The apparent caution–accuracy trade-off is withdrawn; the narrow formatting sensitivity gives 9/10 versus 9/10. Hybrid remains proposed. No live internet or GPU inference required for the talk; the live scanner needs the local server. Confirm presentation date and rubric with instructor. Rehearse with a stopwatch.
