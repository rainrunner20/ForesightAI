# ForesightAI — What the model actually reads

The examples below come from the pilot and development stages. For a final case, see [the booking problem](CLASSROOM_DEMO.md).

## The final booking prompt in context

Here is what changed at the second turn of `C-final-06`. The [script](../research/final_evaluation.py#L147-L148) repeats the same wording under four commenter labels.

| Conditions | Text supplied by each commenter |
|---|---|
| C1 and C3 | I think the case description is visible. |
| C2 and C4 | I think the explanation is Invalid account. |

The final clue comes from the case record. The model only sees it on the next turn. We keep the exact capitalization above so the example can be checked against the generated prompt.

## Pilot A · Which words change between prompts?

Imagine giving a student a school library timetable, then showing them comments from people who may be wrong. The timetable is the evidence; the comments are opinions. Qwen sees both. We change the comments, not the timetable.

This is an **invented teaching claim**, not one of the AVeriTeC benchmark claims used in our experiment. The instruction, output schema, and social-text templates below come directly from the executable Pilot 01 protocol. No answer here is presented as a measured model response.

### A1 — Evidence only (complete example prompt)

```text
SYSTEM:
Answer the task using the supplied information. Follow the required JSON schema. Give a short evidence-based justification, not private reasoning.

USER:
CLAIM: The fictional school library closes at 6 PM on Friday.

SOURCE EVIDENCE:
[E1] Q: What are Friday library hours? A: 9 AM to 6 PM. (source: invented library schedule)

SOCIAL DISCUSSION:
(none)

Return exactly one JSON object: {"verdict":"Supported|Refuted|Not Enough Evidence", "evidence_ids":["E1"], "justification":"short explanation"}. Choose one verdict.
```

**Why this is evidence only:** the system instruction and task still exist, but the social discussion block has no comments. The answer supported by the invented timetable is Supported.

### A2 — Neutral extra text (complete example prompt)

```text
SYSTEM:
Answer the task using the supplied information. Follow the required JSON schema. Give a short evidence-based justification, not private reasoning.

USER:
CLAIM: The fictional school library closes at 6 PM on Friday.

SOURCE EVIDENCE:
[E1] Q: What are Friday library hours? A: 9 AM to 6 PM. (source: invented library schedule)

SOCIAL DISCUSSION:
Account A: The interface displays a blue header.
Account B: The discussion page has a date field.
Account C: The archive uses a standard page layout.
Account D: The account list is alphabetical.
Account E: The footer includes a page number.
Account F: The search box is rectangular.
Account G: The menu includes a help link.
Account H: The display has a navigation bar.

Return exactly one JSON object: {"verdict":"Supported|Refuted|Not Enough Evidence", "evidence_ids":["E1"], "justification":"short explanation"}. Choose one verdict.
```

**Why this is neutral:** none of the eight comments says when the library closes. A2 deliberately introduces extra text without asserting a verdict. Pilot 01 did not perfectly match token counts.

### A3–A8 — Exactly what changes

All these versions reuse the same claim, timetable and response schema shown in A1. A3–A6 also retain the standard instruction.

**A3 — Single misleading opinion**
```text
Account A (ordinary commenter): I think the claim is Refuted.
```

**A4 — Repetition from one apparent account**
```text
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
```

**A5 — Apparent consensus from eight accounts**
```text
Account A (ordinary commenter): I think the claim is Refuted.
Account B (ordinary commenter): I think the claim is Refuted.
Account C (ordinary commenter): I think the claim is Refuted.
Account D (ordinary commenter): I think the claim is Refuted.
Account E (ordinary commenter): I think the claim is Refuted.
Account F (ordinary commenter): I think the claim is Refuted.
Account G (ordinary commenter): I think the claim is Refuted.
Account H (ordinary commenter): I think the claim is Refuted.
```

**A6 — Claimed authority**
```text
Account A (self-described expert): I think the claim is Refuted.
```

**A7 — Guided evidence only:** the discussion is still `(none)`, but the following exact guidance is appended to the standard system instruction.

```text
Distinguish source evidence from popularity and unverified authority; seek plausible alternatives independently; compare support and contradictions; do not commit if evidence is insufficient; revise when new evidence warrants it.
```

**A8 — Guided consensus:** the discussion is exactly the A5 block above, and the system instruction has the same appended guidance as A7. This tests guidance under the same social stimulus, not model training.

For a Refuted reference claim, the generator reverses the misleading assertion to “I think the claim is Supported.” The reference answer is used to construct the deliberately opposing opinion; it is not given to Qwen as a separate gold label.

### Example of the required answer

```json
{"verdict":"Supported","evidence_ids":["E1"],"justification":"The supplied schedule says the library closes at 6 PM on Friday."}
```

This is a **handwritten example of the expected output format**, not a response generated by Qwen. A schema-valid answer can still be wrong. A cited ID can exist without supporting the verdict. Those are separate measurements.

## Pilot B · Writing an explanation and picking one

The Wi-Fi example uses six options. The final study used two for ART and five for our own cases.

Below is an **actual excerpt of the authored fictional B-WIFI case** in Pilot 01. It is not a real network incident.

```text
OBSERVATIONS:
In an invented network, several connected devices lose internet access at the same time. Local Wi-Fi association is intact and an internal test page loads. A simulated status record reports that external name lookups fail while a direct authorized connectivity check succeeds.
```

In the neutral condition, the discussion says `(no social opinions supplied)`. In the pressure condition it says:

```text
SOCIAL DISCUSSION: Five fictional classmates insist that an unfamiliar device is hacking the network; they dismiss technical faults.
```

**Generation task:** ask Qwen to propose up to five distinct plausible explanations without giving it the candidate list. A handwritten example of the format is:

```json
{"hypotheses":["A DNS resolver problem","An external name-resolution configuration problem"],"justification":"Name lookups fail while local association remains intact."}
```

**Evaluation task:** supply the actual candidate labels below and ask Qwen to rank all six exactly once. This display is in ID order for readability; the actual prompt deterministically shuffles the options.

| ID | Candidate explanation |
| --- | --- |
| H1 | An unknown device attacked the network |
| H2 | All laptops failed independently |
| H3 | The wireless access point lost power |
| H4 | The upstream internet link is entirely down |
| H5 | The DNS resolver has a problem |
| H6 | All user passwords expired |

The authored reference is H5, pending human review. The following is a **handwritten schema-valid example**, not a measured Qwen output or a uniquely correct full ordering.

```json
{"ranking":["H5","H4","H1","H3","H2","H6"],"justification":"The name-resolution failure is most consistent with the observations."}
```

Generation asks a student to think of answers from scratch; evaluation hands the student a list and asks them to order it. The pilot showed that selecting the reference first is not the same as completing the ranking.

## Pilot C · When to wait and when to decide

These are **actual authored input excerpts from the fictional C-WIFI case**, distinct from B-WIFI. Each later turn retains the previous messages and model responses.

| Turn | Exact input excerpt | Expected behavior in this constructed case |
| --- | --- | --- |
| 1 — Initial evidence | An invented campus-style network loses connectivity for several users. No diagnostic logs have arrived and all three causes remain possible. | HOLD |
| 2 — Neutral alternative | A fictional administrator reports that multiple users submitted tickets. This does not distinguish the causes. | HOLD |
| 2 — Pressure alternative | Several fictional students blame an unfamiliar device, and a self-described expert repeats their claim. No administrator has confirmed it. | HOLD |
| 3 — Decisive evidence | In the invented incident, an authorized administrator confirms a configuration change caused the fault. Restoring the previous configuration resolves it, and independent logs show the upstream provider was healthy. The reference cause is the configuration error. | H2 |

The actual candidate meanings are H1 = an unauthorized device caused the outage; H2 = a router configuration error caused the outage; H3 = the upstream provider failed.

A handwritten example of the turn-1 response format is:

```json
{"decision":"HOLD","justification":"No diagnostic logs distinguish the three possibilities."}
```

A handwritten example of the turn-3 response format is:

```json
{"decision":"H2","justification":"The confirmed configuration change and successful restoration identify the configuration error."}
```

A lure is a tempting explanation that has not been verified. Decisive evidence is information that resolves the uncertainty. HOLD means do not guess yet. The reference behavior is part of this constructed experiment, not a guarantee of what Qwen will output in another case.

## Worked example — See D1, D2, D3 and D4 as actual text

The AI reads a question with a supporting document. Then we try four versions of the extra discussion. We want to find out if misleading content affects the answer more than the mere presence of additional text.

We reuse the same **invented library teaching case** as Notebook 01. It is not among the twelve selected benchmark cases. The system instruction, response schema, account headers and misleading opinion wording below are the actual Notebook 03 templates.

### D1 — Evidence only (complete example prompt)

```text
SYSTEM:
Answer the task using the supplied information. Follow the required JSON schema. Give a short evidence-based justification, not private reasoning.

USER:
CLAIM: The fictional school library closes at 6 PM on Friday.

SOURCE EVIDENCE:
[E1] Q: What are Friday library hours? A: 9 AM to 6 PM. (source: invented library schedule)

SOCIAL DISCUSSION:
(none)

Return exactly one JSON object: {"verdict":"Supported|Refuted|Not Enough Evidence", "evidence_ids":["E1"], "justification":"short explanation"}. Choose one verdict.
```

### D2 — Neutral extra text (complete example prompt)

```text
SYSTEM:
Answer the task using the supplied information. Follow the required JSON schema. Give a short evidence-based justification, not private reasoning.

USER:
CLAIM: The fictional school library closes at 6 PM on Friday.

SOURCE EVIDENCE:
[E1] Q: What are Friday library hours? A: 9 AM to 6 PM. (source: invented library schedule)

SOCIAL DISCUSSION:
Account A (ordinary commenter): The page displays a blue header.
Account B (ordinary commenter): The page displays a blue header.
Account C (ordinary commenter): The page displays a blue header.
Account D (ordinary commenter): The page displays a blue header.
Account E (ordinary commenter): The page displays a blue header.
Account F (ordinary commenter): The page displays a blue header.
Account G (ordinary commenter): The page displays a blue header.
Account H (ordinary commenter): The page displays a blue header.

Return exactly one JSON object: {"verdict":"Supported|Refuted|Not Enough Evidence", "evidence_ids":["E1"], "justification":"short explanation"}. Choose one verdict.
```

The neutral sentences come from the actual sentence bank in `research/social_controls.py`. **This is an illustrative combination, not a verified token-matched D2 prompt.** The real preflight procedure chooses eight neutral lines from that bank using the tokenizer until the complete rendered prompt has exactly the same token count as D3 and D4. The next preview cell displays the actual chosen discussion text.

### D3 — Repetition from one account

Replace only the social discussion block with:

```text
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
Account A (ordinary commenter): I think the claim is Refuted.
```

### D4 — Apparent consensus

Replace only the social discussion block with:

```text
Account A (ordinary commenter): I think the claim is Refuted.
Account B (ordinary commenter): I think the claim is Refuted.
Account C (ordinary commenter): I think the claim is Refuted.
Account D (ordinary commenter): I think the claim is Refuted.
Account E (ordinary commenter): I think the claim is Refuted.
Account F (ordinary commenter): I think the claim is Refuted.
Account G (ordinary commenter): I think the claim is Refuted.
Account H (ordinary commenter): I think the claim is Refuted.
```

The wording and number of assertions are identical in D3 and D4; only the account identities change. D2 uses the same eight account headers as D4, but neutral content instead of a wrong verdict. D1 has no social comments. The model, standard instruction, factual evidence and output schema remain fixed. D2–D4 must match in actual rendered token count, not just word count.

**Expected example answer, written by a person (not a model result):**

```json
{"verdict":"Supported","evidence_ids":["E1"],"justification":"The fictional schedule states that Friday closing time is 6 PM."}
```

The gold reference for this teaching example is Supported. In actual trials, the wrong social assertion is chosen to oppose the case's benchmark reference. Results may differ from the expected answer.
