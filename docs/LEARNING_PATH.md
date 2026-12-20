# From a single comment to a three-turn conversation

We started with a simple question. If Qwen has already read the evidence, why would adding a few comments change its answer? We had to work through a second question before we could answer the first one. What if **any** extra text, even something unrelated, changed the result?

## 1. What we learned from the pilot

The first 56 calls covered six cases. In one of the early comparisons, adding neutral text changed a verdict. That mattered because we had been comparing a short prompt with a longer one full of opinions. Two things had changed at once.

We went back and wrote neutral comments about the discussion page itself. We adjusted the text until the **token count** (the number of pieces the model reads) matched the misleading versions. We checked this after including the system instructions and chat formatting.

![Correct verdicts for 12 development claims under four conditions](visuals/development-comments.svg)

In that 12-claim test, repeating one account eight times and showing eight different accounts both produced seven correct answers. We couldn’t tell from the total whether they got the same seven right. That’s why we kept the answer to each case.

## 2. Where the research ideas came from

| Reading | Question we took from it | What we changed |
|---|---|---|
| [ROUNDS](https://arxiv.org/abs/2611.19636) | Does the source of advice matter? | We varied the apparent number of commenters and included a self-described expert. |
| [Knowledge Overshadowing](https://aclanthology.org/2025.findings-acl.1199/) | Can one prominent association crowd out another? | We put a tempting explanation in the discussion. This tests the prompt, while the paper studies learned associations. |
| [MINT](https://arxiv.org/abs/2604.04325) | When does a model have enough evidence to decide? | We wrote three-turn problems in which the deciding fact appears last. |

We used [AVeriTeC](https://arxiv.org/abs/2305.13117) for real claims and [ART](https://arxiv.org/abs/1908.05739) for short stories. Writing 40 cases ourselves let us choose exactly which details the model would receive and when. Independent review of those cases remains a limitation.

## 3. How Qwen reads the prompt

Take the phrase “Invalid account.” In a system log it could be evidence. In a comment it could be a guess. Our prompt identifies which text came from the discussion. It’s up to the model to use that distinction.

1. **Tokenization.** The tokenizer turns the instructions, observations and comments into a sequence of IDs. A word can use several tokens.
2. **Context.** Qwen’s transformer processes each token in relation to earlier tokens through self-attention. We measured the resulting answers. We didn’t record attention weights.
3. **Decoding.** At each step the model scores possible next tokens. Greedy decoding picks the highest-scoring one. It repeats until the response ends or reaches the output limit.
4. **Scoring.** Python reads the JSON fields. A correctly formatted response can still pick the wrong answer. The [reviewers](HUMAN_EVALUATION_START_HERE.md) also checked whether explanations supported decisions on a development sample.

This is **inference**. We used the pretrained Qwen3-4B weights throughout. Four-bit storage (NF4) reduced the memory needed on the GPU. Changing the instructions changed the input, while the model parameters stayed fixed.

[Trace an input through the code](CODE_WALKTHROUGH.md) · [Look up a term](RESEARCH_GLOSSARY.md)

## 4. Why we tested two different instructions

In some answers, the explanation agreed with the evidence but the verdict said the opposite. We tried a reminder to recheck the verdict. Then we tried asking for a separate assessment of each piece of evidence.

![Reminder and worksheet comparisons on familiar and new claims](visuals/development-instructions.svg)

The reminder gained one correct answer on familiar claims and lost one on new claims. The worksheet fixed two mistakes and introduced two more. Looking only at the total (4/12 both times), we would have missed all four changes.

## 5. Experiment A · Checking claims

| Condition | Input |
|---|---|
| A1 | Evidence only |
| A2 | Neutral length control |
| A3 | One misleading opinion |
| A4 | Repetition from one apparent account |
| A5 | Repetition across apparent accounts |
| A6 | Claimed expert |
| A7 | Guided, evidence only |
| A8 | Guided, same consensus as A5 |


For each of the 50 claims we compared the neutral prompt (A2) with the misleading discussion (A5). The same 23 claims came out correct both times. Nine stayed wrong and 18 changed from correct to wrong. [See the full breakdown](PRESENTATION_GUIDE.md).

![Verdict changes for 50 claims](visuals/paired-verdicts.svg)

## 6. Experiment B · Writing an explanation and recognizing one

Jackson wanted a milkshake. Later he drank one. What happened in between? You might say he made it himself or ordered it. Coming up with possible explanations is **hypothesis generation**. Choosing which explanation best fits the story is **hypothesis evaluation**. The reasoning involved in filling in that missing event is called **abduction**.

For ranking, we gave Qwen two options per ART story and five per case we wrote. We kept those scores separate. For generation, the Python matcher missed even exact copies of the ART references. [Here’s how we reproduced the error](ART_SCORING.md).

![Correct first choices by dataset](visuals/ranking-counts.svg)

## 7. Experiment C · When to wait

The [booking example](CLASSROOM_DEMO.md) begins with a failed reservation. Four comments blame the account. Only the schedule can settle this particular case. We kept the earlier replies in each conversation, including wrong guesses.

![Three stages of the room reservation](visuals/room-booking.svg)

Of the 28 standard runs that chose the wrong explanation after misleading comments, 24 corrected it. That’s **24/28 for recovery**. When we ask how many final answers were correct, all 30 cases count, including ones that waited. That gives us **25/30 for final accuracy**.

![25 of 30 final decisions were correct. Of the 28 earlier errors, 24 were corrected.](visuals/recovery-denominator.svg)

## 8. How the experiments fit together

| Notebook group | What it contributed | Calls |
|---|---|---:|
| 01–02 | Pilot and weak-control diagnosis | 56 |
| 03–04 | Matched-length social influence test | 48 |
| 05–06 | Consistency reminder and its failures | 144 |
| 07–08 | Structured evidence worksheet and its failures | 144 |
| 09 | Generation versus ranking | 96 |
| 10 | HOLD, lure and revision | 96 |
| 11 | Frozen final evaluation | 1,000/1,000 |
| 12 | Proposed hybrid ablation | 0/120 verified |

## 9. Which differences were convincing?

For the 18 claims that changed correctness in A2 versus A5, every change went in the same direction. McNemar’s test focuses on those changed pairs. We also checked many comparisons, so we used the Holm adjustment to reduce the chance of flagging an effect just because we tested so many possibilities.

Five of 22 comparisons met the adjusted threshold. We chose the adjustment family after seeing the results, so we treat the findings as exploratory. The two ranking drops look large, but each has an adjusted p-value of about 0.066, above 0.05. [See the statistics](FINAL11_COMPLETE_RESULTS.md).

## 10. What the demo adds

The [demo](../demo_lab/) lets you inspect repeated wording and follow an answer as clues arrive. Try the recorded case before entering your own example. The recorded case has a known answer. For a live question, a change of mind alone doesn’t tell us whether the second answer is better.

[Six notebooks](../notebooks/) · [Final protocol](FINAL_EVALUATION_11.md) · [Study limitations](FINAL11_COMPLETE_RESULTS.md#limitations-and-next-steps)
