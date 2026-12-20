# ForesightAI | When AI follows the crowd

[Open the 25-page presentation](ForesightAI_Visual_Research_and_Presentation_Guide.pdf)

The report says unemployment was 19%. What happens when eight commenters insist the claim is false? We gave Qwen the same report twice and changed the discussion. Page 4 shows the two prompts side by side.

| PDF pages | Topic |
|---|---|
| 1–4 | The research question, prompt conditions and the Edo State example |
| 5–8 | When to wait, the datasets, model setup and related studies |
| 9–12 | The milkshake example, greedy decoding, ranking and the ART scoring error |
| 13–15 | How 110 cases produced 1,000 replies, what reviewers checked and the main findings |
| 16–20 | Section 08A covers the six development stages, their results and the guided live prompt |
| 21–23 | The booking conversation, its Python record and recovery after an early decision |
| 24–25 | Conclusions, limitations and linked references |

## Where the examples came from

| PDF page | Example | Evidence and scoring |
|---|---|---|
| 4 | Edo State unemployment | [Claim AV-dev-357](../../datasets/averitec/selected_cases.json) · [Which verdicts changed](../PRESENTATION_GUIDE.md) |
| 9–12 | Jackson’s milkshake | [Story ART-val-756](../../datasets/art/selected_cases.json) · [Why the scorer missed an exact copy](../ART_SCORING.md) |
| 21–23 | Room reservation | [Case C-final-06](../../datasets/foresightai-ser/selected_cases.json) · [What Qwen knew on each turn](../CLASSROOM_DEMO.md) |

The slide headings use section numbers. Section 09 begins on PDF page 21.

[Individual figures](../VISUAL_RESEARCH_GUIDE.md) · [Scoring check](../ART_SCORING.md) · [Final tables](../FINAL11_COMPLETE_RESULTS.md)
