# ForesightAI — Team start here

**Read this before opening the research code.** Current review branch: `review/final-scorecard-dec06`. This is a research prototype for CSC 733, not a fact checker or a validated commercial product. Main is unchanged.

## Our project in one sentence
We test whether Qwen follows misleading opinions when the actual evidence stays fixed, whether it can compare alternatives and wait, and whether guidance can help it revise. We demonstrate real duplicate grouping as a proposed improvement, not a proven safeguard.

## Your 30-minute preparation
1. [Notebook 00](../notebooks/00_Start_Here_Study_Guide.ipynb) — five minutes: research map and related work.
2. [Notebook 11](../notebooks/11_Final_Held_Out_Evaluation.ipynb) — ten minutes: static scorecard and CPU audit; no GPU run needed.
3. [Notebook 04](../notebooks/04_Development_Results_Analysis.ipynb) — ten minutes: why we control prompt length.
4. [Notebook 10](../notebooks/10_Hold_Lure_and_Evidence_Revision.ipynb) — five minutes: HOLD and revision, and the difference from MINT.

## What to remember
- Equal-length neutral vs misleading discussion: 15/17 → 8/17 correct. Individual repetition, consensus and authority effects cannot be separated.
- Authored ranking: 7/7 → 1/7 correct. ART neutral condition: 6/12; under misleading comments, 12/12 rank the lure first (condition totals, not necessarily matched cases).
- Guided-neutral initial HOLD: 16/16. Standard matched middle HOLD: 8/9 → 0/9 under misleading comments. Guided vs standard misleading: 0/10 → 5/10 HOLD. Final strict correctness: 9/10 → 7/10, but narrow extra-brace sensitivity: 9/10 → 9/10. No established caution–accuracy trade-off.
- Standard misleading conversations: 16/18 wrong-to-right after decisive evidence.
- The final archive is partial (603/1,000 calls). Development human review is separate from pending final semantic review. No claims of general effectiveness or production readiness.

## Classroom rehearsal (no GPU/internet needed)
Stop any running server. Save local notebook edits; do not reset or pop stashes. Fetch the review branch and use a separate worktree:

```powershell
git fetch origin
git worktree add --detach "../ForesightAI-classroom-review" origin/review/final-scorecard-dec06
cd "../ForesightAI-classroom-review"
.\Run-Demo.cmd
```

Open http://127.0.0.1:8765/journey, select Classroom challenge, then Presentation. Use Next step. In round two, click Scan these comments · live NLP. Return to the vote and reveal both recorded decisions. The scanner requires the local Python server, not Qwen. Offline fallback: open demo_lab/journey.html directly; the recorded replay remains available and the live scanner is explicitly unavailable.

Follow [Classroom demo](CLASSROOM_DEMO.md) and [eight-minute timing](PRESENTATION_GUIDE.md). Explain LIVE CPU vs RECORDED QWEN vs STATIC aggregate results. The reservation case demonstrates seven ideas, not seven causal effects. The hybrid has no recorded decision in that case.

## Team responsibilities (suggested, not assignments already accepted)
- Coordinator: confirm presentation date, duration, rubric and author list; run demonstration; integrate paper/deck.
- Abayomi: independently grade assigned final-stage reviewer package and prepare results explanation.
- Vitaliy: independently grade assigned final-stage reviewer package and review authored case labels/evidence, including the two cases flagged in Claude's review.
- Both reviewers: work independently; return completed sheets before discussion; record disagreements rather than editing original scores. Do not substitute AI ratings for human ratings.

## Submission gates
Confirm professor's instructions, complete/label final human review, check all citations against originals, approve the review branch and rehearse the talk. Notebook 12 is optional and unexecuted: dedicated output schema and identical guided-arm instructions are prepared; run only after the 20 cases are reviewed, team agrees to report any outcome, and presentation is at least three days away. Otherwise say proposed.

[Partial results](FINAL11_PARTIAL_RESULTS.md) · [Development human review](DEVELOPMENT_REVIEW_AGREEMENT.md) · [Research plan](RESEARCH_PLAN.md)
