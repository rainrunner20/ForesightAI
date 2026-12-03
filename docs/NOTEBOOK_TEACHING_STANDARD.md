# Notebook teaching standard

Every active ForesightAI research notebook is also a visual lecture for students, teammates and the professor. Make it easy to read without weakening the scientific method.

## Required opening (before setup code)

Use the heading **ELI5 — Start here (one-minute summary)**. In a short paragraph or a few bullets answer:
1. What did the previous notebook establish? (For Notebook 01, explain the problem instead.)
2. What question are we asking now?
3. What are we doing and why?
4. What did we learn, if the experiment has been run? Otherwise say results are pending.
5. How does this lead to the next notebook or the full project?

## Standard chapter flow

| Section | What to include |
| --- | --- |
| Recap | Actual prior findings and their limitations; link the preceding chapter |
| Learning objectives | What a reader should understand by the end |
| Research question | Plain English and technical wording, with relevant RQ IDs |
| Background | Exact verified paper or dataset connections; distinguish inspiration from replication |
| Visual explanation | Diagram, timeline, small worked example or chart with caption and source |
| Method | Variables, controls, cases, prompt snippets, scoring, reproducibility |
| Code | Small readable sections; move reusable infrastructure to Python modules when appropriate |
| Findings | Actual outputs and metrics; separate schema validity, accuracy, exploratory diagnostics and human judgments |
| Limitations | What cannot yet be established; confounds, sample size and uncertainty |
| Next step | Which remaining question motivates the next experiment |
| Teach it back | Short classroom explanation and a few self-check questions with answers |

## Inline ELI5 rule

At the first occurrence of a difficult concept, add a short labeled **ELI5** analogy next to the precise technical definition. Examples: confounding variable, tokenization, paired comparison, ablation, schema validity, hypothesis generation vs evaluation, ceiling effect, abstention, recovery rate, confidence interval. Do not repeat an analogy if it adds no value. Keep the real terminology so students learn the vocabulary.

## Condition labels and terminology

Before the first experiment or results chart, include a compact legend defining every condition ID, task ID, candidate/evidence identifier and relevant research question abbreviation. Use the full name next to abbreviated IDs in explanatory prose (for example A5 — Apparent social consensus). Explain any new metric and denominator before displaying its value. Preserve exact stored names in code and previously recorded outputs. Link the [research glossary](RESEARCH_GLOSSARY.md); do not assume the reader has memorized previous chapters. Add local ELI5 definitions when a technical term first matters, especially where interpretation depends on it.

## Visual and scientific integrity

Use orange for Suite A, purple for B, and green for C consistently. Label every figure as design, illustrative example, or actual measured result. Do not invent model output, confidence, hidden reasoning, or completed research. Preserve denominators, label post-hoc diagnostics, and distinguish held-out evaluation from development. Include reviewed outputs where appropriate for public reading; keep raw benchmark data, private paths and unreviewed results private. Do not change an executed protocol just to improve teaching material.

The full planned scope remains five dataset foundations, twelve research questions, ten concepts, three suites, approximately 1,160 full-evaluation calls, independent human checks, statistical analysis and an animated application after validation. External benchmark integration and scoring remain subject to verification. Simpler presentation is not a reduction in research scope.

## Results and export wording

Use neutral academic instructions such as `Research archive saved:`. Do not direct readers to a particular AI assistant. Display derived results, charts, and a file inventory in the notebook itself; mark unexecuted experiments as pending. Retain original ZIPs privately. Analysis-only chapters may export derived tables and graphs without rerunning inference.

## Worked text examples (required)

Before introducing any condition, task, metric or abstract reasoning concept, include a concrete worked example whenever the explanation would otherwise be ambiguous. Show the actual instruction wording and input format from the implemented protocol, the fixed claim/evidence or observations, the exact changed text or a clearly labeled illustrative variant, and an example of the required output. Use one consistent, invented teaching case across related prompt comparisons where practical. For authored fictional test cases, quote the actual input snippets when useful. Clearly distinguish teaching examples, actual generated prompt text, reference answers and measured model responses. Do not publish restricted benchmark passages or pretend that an illustrative neutral block has verified token matching. Where useful, display actual safe synthetic prompt components and measured token counts after preparation, without new model calls. Keep the examples before their charts and explain why each difference matters.

## Additional learning labs (required where relevant)

Show dataset record → prepared case → prompt → response → score, explain model settings and reasons, work through schema and semantic scoring, label graph axes/denominators, provide paired/statistical calculations with invented examples clearly labeled, show a calibrated human-review example, map research sources to implemented tasks (verify references), and connect findings to candidate application features without promising effectiveness. Keep teaching cells separate from protocol code. Use consistent numbered filenames and update runner/docs links when renaming.

## Chapter opening: visual findings recap (required)

Immediately after the one-minute ELI5 introduction and before setup or new methodology, insert a self-contained recap of the previous completed chapter. Include the actual sample size, calls, key numerical outcomes with denominators, a concrete case-level input/response example or clearly labeled teaching analogy, observed limitations, a captioned embedded chart/diagram, and a direct explanation of how those findings motivate the current research question and next action. Link the preceding chapter. Mark what is measured, what is interpretation, and what remains pending; never fabricate findings for a chapter that has not run. For Chapter 01, introduce the starting problem and label any completed results as a retrospective preview. If adding results to an already executed experiment's introduction, label them post-run rather than rewriting its predeclared design. Make the recap readable on GitHub without execution; retain original code, outputs, protocols and private data boundaries.

## Plain-English vocabulary in context (required)

At the first useful appearance of an unfamiliar term, keep the precise research word and put a short, natural synonym or definition in parentheses, for example preliminary (early, not a final conclusion). Add a short practical sentence showing how it applies to the current research. Explain words such as provisional, confound, baseline, mitigation, semantic, descriptive, retrospective, concordant and adjudication as well as NLP jargon. Include a chapter-specific word guide near the opening; use the full glossary for reference, not as a substitute for inline clarity. Avoid repeating parentheses every time a term appears or overloading a sentence. Preserve exact quoted prompts, stored condition names, JSON, code, model outputs, and measured findings. Distinguish actual examples from hypothetical or future application examples. Keep graduate-level terminology and accuracy while removing unnecessary reading friction.

## Visual replays and timelines (required when useful)

When a result is hard to picture from a score alone, show the actual ordered answers, input changes and observed decisions. For ranking, draw each returned candidate in its position, highlight the reference first choice separately from full-format validity, show missing and repeated IDs, and state the denominator. For sequential evidence, show input and actual decision at each conversation turn. For independent treatments, use side-by-side panels, not a chronological timeline that falsely implies conversation history. Mark whether a visual is measured data, a paraphrased source excerpt or a teaching illustration. Never visualize hidden model thoughts as observations. Embed readable figures and captions so a GitHub reader does not need to run the notebook. Use diagrams only where they clarify the science; do not add decorative images.

## Sequential reasoning vocabulary

When introducing Suite C, distinguish HOLD (a model decision) from LURE (an input). Show a concrete three-turn example and the three paths: HOLD-to-correct, wrong-to-correct, and wrong-to-wrong. Label observed sequences separately from hypothetical examples. Explain that recovery is undefined when there are no earlier wrong commitments, and measure excessive final abstention separately. Use the exact case-specific hypothesis meanings and keep the pilot's limitations visible.

## Reasoning and experiment vocabulary — practical clarifications

Explain abduction (best available explanation) separately from entailment (a conclusion follows from supplied information), premature convergence (settling too early), overshadowing-inspired effects, controls/treatments, robustness and meaning-level support in context. Use practical sentences, diagrams and explicit distinctions between observed outputs, hypothetical illustrations and future proposals. Preserve the exact prompt text, executable cells, saved outputs and measured findings. Introduce only currently relevant datasets; link the glossary for additional terms.

## Inline plain-language explanations (required)

At first use, gloss difficult technical and ordinary academic words in parentheses, even if defined in the glossary. After each important results table, figure or verification section, include a short ELI5 interpretation: what was changed, what the numbers mean, what happened, and what cannot be concluded. Explain dataset IDs, conditions, scoring, human-review tasks and timing with concrete everyday examples. Keep the formal terms, exact experiment details and limitations; distinguish teaching illustrations from measured outputs. Do not require readers to jump to the glossary to understand a chapter.

## Two reading paths

Every notebook starts with a short question, first-reading route, single takeaway and teach-back prompt. Place repeated vocabulary and standalone optional learning labs after the core chapter where useful. Preserve all content, figures, executable cell order and saved outputs. Main chapters should explain current results and limitations, not bury them behind repeated background. See [learning path](LEARNING_PATH.md).

## Beginner comprehension gate

Assume readers have no prior NLP or project knowledge. Link [Lesson 00](START_HERE_FUNDAMENTALS.md) at the opening. Use one simple end-to-end example, define jargon inline, explain why every experimental change is necessary, and distinguish real outputs from teaching illustrations. Include a short closed-book mastery check with answers. Verify claims against the actual experiment; readability is a design goal, not a guarantee of mastery without reader feedback. Keep the primary reading path short; put advanced implementation detail in optional labs.

## White-background visual walkthrough standard

Use white backgrounds, dark high-contrast text, large readable labels and restrained accent colors. Embed standalone, notebook-readable visual explanations near the actual concept or result (not just the opening summary). Explain what each diagram means and distinguish measured results from teaching illustrations. Prioritize case-to-prompt-to-score flow, controlled conditions, ranking completeness, decision revision, paired outcomes and actual error anatomy. A useful diagram teaches something the surrounding prose cannot convey as quickly. Provide reusable SVG sources in [teaching visuals](visuals/teaching/README.md). Preserve executed code, recorded outputs and experimental definitions. Do not modify notebooks while their runs are in progress.
