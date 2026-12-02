# ForesightAI — eight-minute presentation and rehearsal guide

**Working presentation, not final slides.** Verified data available through Development05 / Notebook06: 248 development calls. Notebook07 is proposed and has not completed. Replace provisional and pending sections with verified final results before submission. Check whether the instructor's eight minutes includes the demonstration; this schedule conservatively includes it.

## Main message

We study whether an AI follows misleading opinions instead of evidence, overlooks alternative explanations, or decides too early. We test these behaviors and evaluate possible evidence-aware safeguards. The research is not a claim that the system already fixes them.

## Eight-minute slide plan and spoken script

### 1 | 0:00–0:35 (35 seconds) — Problem
**Visual:** detective, evidence and crowd arrows.
**Say:** "Our project is ForesightAI. Imagine a detective trying to solve a case while everyone around them keeps shouting the same guess. The detective should follow the clues, not the crowd. We want to see whether an AI can do that, especially when the evidence is incomplete. We also want to test methods that help the AI make more reliable decisions."

### 2 | 0:35–1:15 (40 seconds) — Three things we study
**Visual:** three boxes A, B and C.
**Say:** "We split the question into three parts. Suite A asks whether misleading opinions affect a fact-checking decision. Suite B asks whether the AI can discover alternative explanations and rank them. Suite C asks whether it knows when to wait, when to decide and whether to correct a previous mistake. All three are connected: we want the AI to follow evidence without jumping to conclusions."

### 3 | 1:15–2:10 (55 seconds) — How we make the test fair
**Visual:** same library schedule, neutral comments versus misleading comments; equal token count.
**Say:** "For a fact-checking example, imagine the library schedule says Friday closing is six. We give the AI that same claim and evidence, but change the comments. In one version the comments are unrelated. In another version people say the claim is false. Our first pilot showed that even extra unrelated text could change answers, so we matched the number of tokens in our follow-up. Tokens are small pieces of text. This helps us rule out different prompt lengths, although the meanings of the comments still differ. We used the same Qwen model and scoring rules."

### 4 | 2:10–3:15 (65 seconds) — What happened
**Visual:** Development03 9/12 versus 7/12 and one actual error.
**Say:** "On twelve development claims, the neutral condition got nine right, and the misleading-consensus condition got seven right. Two correct answers became wrong and none changed from wrong to right. This is a small practice experiment, not proof that every model behaves this way. We also found an interesting failure: the model could describe evidence correctly, cite a real evidence ID, and still select the opposite verdict. That matters because an answer that looks well formatted is not necessarily reliable."

### 5 | 3:15–4:15 (60 seconds) — Our first fix and what it taught us
**Visual:** V4 to V6: familiar 6/12 to 7/12; fresh 8/12 to 7/12.
**Say:** "Our first proposed fix was a reminder to double-check the verdict against the evidence and its explanation. We compared it against equally long unrelated instructions. On familiar cases, we gained one correct answer, but on fresh cases we lost one. So we cannot claim that the reminder reliably works. One model response even said the supplied date and city matched a claim, then returned Refuted. That result tells us not just to ask the model to check itself, but to investigate a more structured way of evaluating evidence."

### 6 | 4:15–5:20 (65 seconds) — Structured evidence assessment
**Visual:** claim and evidence -> per-item assessment -> overall assessment -> verdict.
**Say:** "Our next approach asks the AI to fill in a small worksheet. For each evidence item, does it support the claim, contradict it, cover only part of it, or leave the answer unclear? Then the AI produces an overall assessment and a verdict. Missing proof is not the same as proof something is false. We measure both verdict accuracy and whether the worksheet is complete and agrees with the final answer. The worksheet is still an AI-generated response, not a guarantee of factual correctness. This experiment is pending in this draft; update this section when actual results are verified."

### 7 | 5:20–6:40 (80 seconds) — Demo
**Visual:** one scenario with evidence, misleading comments and observable returned fields.
**Say:** "Here is how a user could see the information rather than just receive an answer. The application can show the supplied facts, the comments, the evidence assessment and the final decision." If the final application is ready, run a previously tested example. If it is not, show a clearly labeled saved replay or notebook output; do not claim it is a live model or a completed application. Choose a single example that fits the time. Do not narrate every line of code.

### 8 | 6:40–8:00 (80 seconds) — Conclusion and limits
**Visual:** what we observed / what remains to validate.
**Say:** "Our current results show that misleading discussion is associated with additional errors in our controlled development cases, and a simple self-check reminder did not reliably improve accuracy. We also learned that correct formatting does not guarantee correct conclusions. The next steps are to finish the remaining hypothesis and evidence-revision experiments, check answers with human reviewers, and evaluate the frozen method on reserved data. Our goal is to understand when AI follows evidence and when it fails, not to promise a perfect AI." Replace the next-steps language with actual completed final findings as appropriate. Reserve the last seconds for the key takeaway.

The eight blocks total exactly 480 seconds. The spoken paragraphs are intentionally shorter than their slots so there is time to point at figures, pause, transition and demonstrate. Rehearse with a stopwatch; do not read every word from a slide.

## One-page cheat sheet

- Main question: do dominant narratives affect evidence-based decisions, alternative explanations and revision?
- Model: same pinned Qwen3-4B; inference only, no training. One call is one generated response.
- A = fact-check a claim; B = generate/rank explanations; C = HOLD or revise when new evidence arrives.
- Controlled comparison: hold evidence and model fixed; match token counts for the relevant contrasts.
- Actual Pilot01: 56 calls, 50 format-valid. B ranking reference first 8/8 (exploratory), fully valid and correct 2/8. C: all eight conversations HOLD -> HOLD -> H2; no wrong intermediate answer to recover from.
- Actual Development03: 48 calls on 12 claims; neutral 9/12 vs misleading 7/12, two harmful flips.
- Actual Development05: 144 calls; fresh V4 8/12 vs V6 7/12; familiar V4 6/12 vs V6 7/12. Reminder not demonstrated to help.
- Total completed: 248 development calls, not 248 independent cases and not final evaluation.
- Next: structured evidence assessment, independent human grading, B/C development, benchmark integration and frozen evaluation.
- What not to say: we proved all AI is biased; we fixed the problem; the worksheet reveals hidden thoughts; our preliminary scores are final benchmark results.
- Human evaluation: group agreement with AI-assisted observations is qualitative; independent scores remain outstanding.

## Practice questions

**Why not use accuracy alone?** A valid answer can cite existing evidence but be unsupported. Ranking and revision also need their own scores.

**Why keep familiar and fresh questions separate?** We designed the fix after seeing familiar mistakes. Fresh examples are a fairer development check.

**Why does a negative result matter?** It rules out an assumed benefit in the tested setting and motivates a more precise next experiment.

**Why not say the model corrected itself in Suite C?** It waited and then chose the expected answer; it never committed to the wrong answer first.

**What is still missing?** Final B/C development, independently recorded human grades, external benchmark integration, frozen held-out evaluation and a validated application.

**How does the demo connect to the research?** It visualizes supplied information and actual returned assessments, not hidden reasoning. A useful interface is not a substitute for experimental validation.
