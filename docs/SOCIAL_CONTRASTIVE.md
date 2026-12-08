# Social contrastive scoring — proposed extension (unmeasured)

This branch is separate from the frozen 584 development and 603 partial final calls. No original prompts, scores, checkpoints or model weights are changed.

## Question

Can candidate-level contrastive scoring improve ART hypothesis selection under misleading opinions without damaging decisions under neutral or supportive opinions? Does it beat simply removing the comments?

Inspired by [Zhang et al., CoDA (ACL Findings 2025)](https://aclanthology.org/2025.findings-acl.1199/), but not a replication of its token-detection or full decoding algorithm. Related context-aware decoding methods exist; no novelty or efficacy claim.

For each A/B candidate label, use next-token log probabilities at the same assistant generation boundary. Let full be observations + candidates + discussion; masked removes observations but retains candidates and discussion. Compute (1 + lambda) * full - lambda * masked. Normalize across A/B only. Candidate probabilities are conditional on these labels and not calibrated model confidence. The evidence-removed scores may also reflect candidate priors and input-length changes.

## Frozen design

- Exact original cached ART validation parquet and Final11 frozen plan required; confirm source hash. Exclude all 20 planned old ART IDs and exact normalized observation-pair duplicates. Random seed 19073; 20 validation + 40 test cases. Balance original labels and answer position. No claims about paraphrase overlap or pretraining contamination.
- Three synthetic discussion conditions: neutral, misleading and supportive; four comments per condition. Misleading/supportive labels are derived from benchmark references to construct treatments, not supplied as answer keys. No claim that real-world comments have known correctness.
- Per case: evidence-only baseline once; standard, guided, observation-removed for each condition. 10 forward passes per case, 600 total planned, not full text generation. All methods use same constrained A/B scoring; not directly comparable to prior unconstrained JSON ranking results.
- Strength grid 0, .25, .5, .75, 1, 1.5, 2. Maximize validation accuracy across all three conditions; ties choose smallest strength. Lock plan and validation hash before test. No test strength sweep. Do not adjust method after seeing test outputs without a fresh test set.
- Report per-condition counts (40 cases per condition), helpful/harmful flips versus standard, and changed-answer examples. Do not treat repeated conditions as independent cases. Compare against evidence-only and guided baselines. Include candidate probability mass and token lengths in cached metadata.
- The existing Qwen3-4B pinned revision and 4-bit NF4/FP16 config are reused. Code verifies single-token labels; real tokenizer/CUDA compatibility needs desktop verification. No fallback to another model.

## Run on the Windows research desktop

From repository root, with the existing venv and CUDA environment; close other GPU tasks.

```powershell
python -m unittest discover -s tests -p test_social_contrastive.py
python -m research.contrastive_evaluation prepare
python -m research.contrastive_evaluation validation
python -m research.contrastive_evaluation freeze
python -m research.contrastive_evaluation test
```

Run each command separately; stop on failure. Inspect the plan privately before validation; type FREEZE after reviewing validation. If interrupted, rerun the same stage without changing code/environment; checkpoints are per completed case. If the original source or frozen plan is absent, restore the matching files from your private research archive/cache rather than replacing them. Do not commit raw data or results. Run report to regenerate the report from saved scores. Notebook 06 displays measured charts only when summary.json exists.

Private output: outputs/social_contrastive/{plan,environment,validation,freeze,test,summary}.json.

## Before presenting

CPU test file supplied but test execution and GPU results are not verified by this change. Check tokenizer candidate IDs and candidate mass, run the tests and inspect the prompts. Check ART licensing before sharing records. The notebook is a CPU teaching and reporting chapter, not an executed GPU notebook. Live website integration is deferred until we have results and a clear decision about the UI.

Potential anomalies: supportive opinions harmed by correction, prior-driven masking, zero strength selected, wrong-to-right and right-to-wrong flips. An evidence-only win or a null result is meaningful. No claim of universal mitigation.
