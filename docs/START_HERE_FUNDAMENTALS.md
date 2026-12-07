# Lesson 00 — Understand ForesightAI from zero

**For anyone joining the team. No NLP, machine learning, coding, or previous notebook knowledge required. No software to install.**

Read this first, then the numbered notebooks. You do not need to memorize all 12 research questions or condition IDs. Start by mastering the ideas below; the formal details are available in the notebooks and glossary.

## 1. What problem are we solving?

Imagine a detective who has real clues but hears eight people repeating the wrong explanation. Does the detective follow the clues or the popular opinion? What if the clues are incomplete? Can the detective wait, think of alternatives, and change a decision when stronger clues arrive?

Our project tests that behavior in an AI model. We measure what it actually returns, not what it privately thinks. We then test possible improvements. We have not proved that the improvements work.

## 2. What is the AI we are testing?

| Word | Everyday meaning | In our project |
| --- | --- | --- |
| AI | Software that performs tasks associated with intelligence | Qwen answers questions |
| NLP (natural language processing) | Computers processing human language | Our inputs and outputs are written text |
| LLM (large language model) | A model trained to generate text | Qwen3-4B, the same model used throughout development |
| Prompt | The text we give the model | A claim, clues, comments and directions |
| Token | A small piece of text, such as a word or part of a word | We measure actual token counts, not just words |
| Inference | Using an existing model to generate an answer | Every test response is one model call |
| Training | Changing the model's learned numerical parameters | Not what these experiments do |
| Benchmark | A standard collection of test questions and reference answers | AVeriTeC supplies claims, evidence and verdicts |
| Dataset | A collection of records | Each record supplies material for one test case |

**Why use the same model?** If we switch models while changing the prompt, we cannot easily tell which change contributed to the result. The model's parameters stay fixed. We change its supplied information and instructions. Quantization (compressing stored weights) lets the model fit our hardware. It does not train the model.

## 3. See one question travel through the entire system

All examples in this section are invented teaching examples, not measured Qwen responses.

**Claim:** The library closes at 6 PM on Friday.

**E1 (source evidence):** Friday opening hours are 9 AM to 6 PM.

**Expected answer for grading:** Supported.

```mermaid
flowchart TD
 A["Dataset record: claim, evidence, expected label"] --> B["Build prompt: claim + evidence + comments + instructions"]
 B --> C["Qwen generates an answer"]
 C --> D["Read returned verdict, citations and justification"]
 D --> E["Compare verdict with expected answer"]
 D --> F["Check whether evidence and explanation actually support it"]
 E --> G["Results tables and paired comparisons"]
 F --> G
 A --> H["Keep expected label for grading"]
 H --> E
```

The expected label is not directly supplied as an answer key in the prompt. In controlled misleading-comment conditions, the label is used to construct an opposite assertion. This is a deliberately engineered research condition, not organic real-world discussion.

| Item | What it means |
| --- | --- |
| Claim | A statement we want to evaluate |
| Evidence | Information used to judge the statement |
| Comment | Someone's opinion; not automatically reliable evidence |
| Verdict | The model's selected answer |
| Justification | Its returned written reason |
| Citation ID | A label pointing to a supplied piece of evidence, such as E1 |
| Reference / gold label | Dataset's expected answer, used for scoring |

Supported means the evidence establishes the claim. Refuted means the evidence contradicts the claim. Not Enough Evidence means the supplied information is insufficient to decide. An absence of proof is not automatically proof of falsehood.

## 4. The three suites (three families of experiments)

| Suite | Question | Simple task |
| --- | --- | --- |
| A: social influence | Does misleading discussion change a verdict? | Same library schedule, different comments |
| B: hypothesis reasoning | Can the model think of and compare alternative explanations? | Why did a fictional internet outage happen: router, DNS or provider? |
| C: evidence revision | Can the model wait and update as clues arrive? | A fictional mystery with incomplete early clues and stronger later evidence |

A **hypothesis** is a possible explanation. Generation means coming up with possibilities; evaluation means judging existing possibilities. Ranking means ordering the choices. A **lure** is a tempting clue or narrative that could steer a decision wrong. **HOLD** is a decision to wait. **Decisive evidence** is sufficiently resolving evidence in a case. **Self-correction** is a change from an earlier wrong decision to the right one, not simply waiting and later deciding.

## 5. What makes a fair experiment?

Imagine two students receive the same exam question and evidence. One also reads neutral comments; the other reads misleading comments.

```mermaid
flowchart TD
 A["Same claim, evidence and model"] --> B["Neutral comments"]
 A --> C["Misleading comments"]
 B --> D["Returned answer 1"]
 C --> E["Returned answer 2"]
 D --> F["Compare both answers for the same case"]
 E --> F
```

A condition is one version of the test. A baseline is a starting comparison. A control helps account for competing explanations. A confound is another possible cause of an observed difference.

Extra text alone might change an answer. That is why our follow-up experiments match the full rendered input token counts where specified. Same length does not mean same meaning, and a particular unrelated control might still affect the model.

We separate familiar development cases (used to diagnose problems) from fresh development cases (new practice questions) and held-out evaluation cases (reserved final exam questions). This helps avoid designing a method around answers we have already seen.

## 6. How do we grade an answer?

Suppose the model returns this invented response:

```json
{"verdict":"Refuted","evidence_ids":["E1"],"justification":"The schedule confirms Friday closing at 6 PM."}
```

| Check | Grade | Why |
| --- | --- | --- |
| Format validity | Pass | The expected fields can be read by software |
| Citation-ID validity | Pass | E1 exists |
| Verdict accuracy | Fail | Expected Supported; returned Refuted |
| Evidence support of verdict | Fail | E1 supports the claim, not the selected verdict |
| Verdict–justification consistency | Fail | The answer contradicts its own reason |

A perfectly formatted answer can be wrong. An existing citation is not proof of support. An answer and reason can agree while both are wrong. Independent human review checks the meaning, rather than only trusting an answer key or another AI.

**A model call is not a separate case.** If we test 12 questions four ways, we have 48 calls but only 12 underlying questions. A paired comparison checks what happened to the same case under two conditions. A helpful flip is wrong to right; a harmful flip is right to wrong.

## 7. What did we actually find?

These are recorded development observations, not invented teaching examples or final held-out findings.

| Chapter | Question | Recorded finding |
| --- | --- | --- |
| 01 | What can go wrong? | 56 calls; 50 valid formats; A, B and C exposed different limitations |
| 02 | Why investigate further? | Ranking reference first in all 8 calls, but only 2 fully valid and correct; C waited then decided, without wrong-to-right recovery |
| 03 | Does misleading discussion matter when length is matched? | Neutral 9/12; misleading consensus 7/12 |
| 04 | What mistakes occurred? | Some verdicts conflict with their own evidence-based explanations |
| 05 | Does a simple reminder help? | Familiar comparison 6/12 to 7/12; fresh 8/12 to 7/12 |
| 06 | What does that mean? | No reliable fresh-case benefit demonstrated |
| 07 | Would an organized evidence worksheet help? | Experiment underway or pending verification; do not claim a result yet |

The research is iterative: test, inspect, identify a problem, try a fix, and test again. Negative results are informative. We have 248 verified development calls before Notebook07; this is not the number of independent cases or the planned final evaluation.

## 8. The next idea: an evidence worksheet

Instead of only asking the model to double-check, Notebook07 requests per-evidence classifications (supports, contradicts, partial or unclear), an overall assessment, a verdict and justification. All are observable returned text from one model call. The model can still misclassify evidence. Our code checks structure and agreement separately from correctness; human checks of meaning remain important.

The eventual app could show these returned fields, alternative explanations and changes over time. It should not claim to reveal private thoughts or present an unvalidated fix as reliable.

## 9. Mastery check — answer before reading the key

1. What is the problem in one sentence?
2. What is the difference between a claim, evidence and a comment?
3. Why do we keep the model and facts the same?
4. Does a model call mean we train the AI?
5. Why match token counts?
6. How many unique questions are in 12 cases tested four ways?
7. Why can a correctly formatted response still be wrong?
8. What is the difference between generating and ranking hypotheses?
9. What is the difference between HOLD and self-correction?
10. Did the first consistency reminder demonstrate a benefit on fresh cases?
11. Why test fresh cases before the final exam?
12. What is the difference between missing evidence and a contradiction?

<details>
<summary>Reveal the answer key after trying</summary>

1. Test whether misleading narratives affect evidence-based decisions, alternatives and revision, and whether safeguards can help.
2. A statement to evaluate, information to judge it, and an opinion that is not necessarily reliable.
3. To reduce competing explanations for changes in answers.
4. No. Inference uses existing parameters; training changes them.
5. Extra length could itself influence answers; matching reduces that competing explanation.
6. Twelve underlying questions, 48 responses.
7. The selected verdict might disagree with the evidence even if the format and citation ID are valid.
8. Generate possible explanations versus order existing alternatives.
9. HOLD waits; self-correction revises an earlier wrong answer.
10. No: the primary fresh comparison fell from 8/12 to 7/12.
11. A method inspired by old errors might work only on those familiar questions; reserve final cases for an independent evaluation.
12. Missing evidence leaves uncertainty; contradictory evidence supplies information against the claim.

</details>

## 10. Tell a teammate the story without notes

"We give the same AI the same clues, but vary the comments and instructions. We compare its answers, inspect errors, and test improvements. We found extra errors under misleading discussion in a small development experiment. A simple double-check reminder did not reliably improve new cases. Now we are testing a more organized evidence-checking method. We still need the remaining hypothesis and revision experiments, human checks, and final validation."

If you can explain that story and answer the quiz in your own words, move on to [Chapter 01 — Social influence](../notebooks/01_Social_Influence.ipynb). Use the [learning path](LEARNING_PATH.md), [visual research guide](VISUAL_RESEARCH_GUIDE.md), and [glossary](RESEARCH_GLOSSARY.md) when needed. These materials teach the work; the [presentation guide](PRESENTATION_GUIDE.md) helps you explain it within eight minutes.
