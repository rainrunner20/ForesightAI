# ForesightAI — read the research like a course

**Shortest reading route:** [Notebook 00 — Start Here: Study Guide](../notebooks/00_Start_Here_Study_Guide.ipynb) connects all seven chapters in one read-only lesson, then links to the full research.

**Never studied NLP before?** Start with [Lesson 00 — Fundamentals from zero](START_HERE_FUNDAMENTALS.md), including the visual workflow and 12-question mastery check. Then read the chapters below.

You do not have to memorize Python code, condition IDs, or the original dataset record numbers to understand the project.

## The five questions to ask in each chapter

1. What question are we asking?
2. What did we change?
3. What did we keep the same to make the comparison fair?
4. What did the model actually return?
5. What does the result teach us, and what do we not yet know?

## Main reading path

| Chapter | Main idea | One result to remember |
| --- | --- | --- |
| [01](../notebooks/01_Preliminary_Pilot.ipynb) | Small practice experiment across all three suites | 56 calls; A, B and C showed different limitations. |
| [02](../notebooks/02_Pilot_Results_Analysis.ipynb) | Learn what went wrong | Extra text and misleading discussion were not yet cleanly separated; ranking format failures; C had no wrong intermediate decision to correct. |
| [03](../notebooks/03_Social_Influence_Controls.ipynb) | Compare discussion with matching input lengths | Neutral 9/12, misleading consensus 7/12. |
| [04](../notebooks/04_Development_Results_Analysis.ipynb) | Investigate the actual mistakes | A correct evidence comparison can accompany a wrong verdict. |
| [05](../notebooks/05_Verdict_and_Evidence_Consistency.ipynb) | Try a reminder to double-check | Primary fresh comparison 8/12 to 7/12. |
| [06](../notebooks/06_Consistency_Results_Analysis.ipynb) | Learn from a mixed result | The reminder was not demonstrated to help new cases; test structured verification next. |

584 development calls and 603 partial final calls are recorded; 397 final calls remain unexecuted. The earlier notebooks keep the detailed learning labs in optional appendices. The saved code and outputs are unchanged. Development human review is recorded; final semantic and authored-case review remain outstanding.

## Learn actively, not by memorizing

After every chapter, explain it out loud without looking. For example: "We showed Qwen the same facts with different comments. We matched token counts because extra text alone could change the answer. We saw two additional mistakes, but the sample is small." Then check the real numbers and limitations.

If you cannot explain a term, use the inline definition, the actual prompt example, or the [glossary](RESEARCH_GLOSSARY.md). Use the [human-review instructions](HUMAN_REVIEW_05.md) before finalizing Notebook 07.

## Next chapter

[07 — Structured evidence verification](../notebooks/07_Structured_Evidence_Verification.ipynb): try an explicit evidence worksheet in the same model call, rather than a general reminder. Planned 144 additional development calls; results pending.

## Study for the presentation

Read the new visual study cards at the beginning of each notebook. Rehearse from the [eight-minute presentation guide and cheat sheet](PRESENTATION_GUIDE.md). This draft is based on verified Chapters 01–06 and must be updated after later experiments. See [Windows model loading](WINDOWS_MODEL_LOADING.md) if error 1455 occurs.

## Visual mastery library

See the [white-background teaching diagrams](visuals/teaching/README.md), also embedded in the corresponding chapters. Try explaining each graphic without looking at its caption, then compare your explanation with the evidence and the chapter's limits.
