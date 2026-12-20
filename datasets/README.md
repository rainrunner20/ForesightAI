# ForesightAI evaluation datasets

These are the exact 110 test cases from the completed Final11 frozen evaluation. They are not training data. The three JSON files preserve the case order, text, expected answers and candidate labels in the original archive, with no new cases or substitutions.

| Dataset | Cases | Experiment | Open records |
| --- | ---: | --- | --- |
| AVeriTeC — Automated Verification of Textual Claims | 50 (25 Supported, 25 Refuted) | A | [selected_cases.json](averitec/selected_cases.json) |
| ART — Abductive Reasoning in narrative Text | 20 | B | [selected_cases.json](art/selected_cases.json) |
| ForesightAI-SER — Social Evidence Reasoning (our custom collection) | 40 (10 hypothesis, 30 sequential) | B and C | [selected_cases.json](foresightai-ser/selected_cases.json) |

The [ART scoring check](../docs/ART_SCORING.md) uses the 20 stories here. It runs locally without changing the selected cases.

## Reading a case record

| Experiment | Information available to Qwen | How we checked the answer |
|---|---|---|
| A | A claim and its supplied evidence | Compare the verdict with `gold`. |
| B | Observations for generation, plus `candidates` for ranking | Compare the first ranked ID with `gold`. The [phrase check](../docs/ART_SCORING.md) applies only to generation. |
| C | The initial problem, then comments, then the facts in `final` | Expect HOLD twice, then compare the decision with `gold`. |

In B and C, `lure_id` identifies the wrong option promoted by misleading comments. For example, in the booking case it points to an invalid account. The schedule later shows a reservation conflict.

## Three records to explore

- AVeriTeC: search for `AV-dev-357`. Each record has a claim, evidence questions/answers and source URLs, and a gold verdict. This is a historical benchmark claim, not a current statistic or an endorsement of the claim.
- ART: search for `ART-val-756`. Each record has two observations, a reference explanation, an alternative explanation (lure), and the two labeled candidates. We ask Qwen to generate explanations or rank the supplied candidates.
- ForesightAI-SER: search for `B-final-01` (barcode failure; five possible explanations) and `C-final-06` (room booking; three choices and new evidence). The original authored case bank is also in [research/final_case_bank.json](../research/final_case_bank.json). These fictional scenarios are a project-specific collection, not an externally validated benchmark; ForesightAI-SER is the collection name for the existing bank.

[Follow the room-booking case one turn at a time](../docs/CLASSROOM_DEMO.md).

## Sources, attribution and permitted use

- AVeriTeC: Schlichtkrull, Guo and Vlachos (NeurIPS 2023), *AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web*. [Official dataset and citation](https://fever.ai/dataset/averitec.html), [upstream development split](https://github.com/MichSchli/AVeriTeC/blob/main/data/dev.json), [paper](https://arxiv.org/abs/2305.13117). Dataset license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The project selects 50 dev records, excludes normalized exact matches with the training split, and formats answerable evidence as question/answer strings. The adapted subset remains subject to the upstream noncommercial terms; source URLs are retained.
- ART: Bhagavatula et al. (ICLR 2020), *Abductive Commonsense Reasoning*. [Paper](https://arxiv.org/abs/1908.05739), [dataset card](https://huggingface.co/datasets/allenai/art), [source validation parquet](https://huggingface.co/datasets/allenai/art/resolve/main/anli/validation-00000-of-00001.parquet), [original project](https://github.com/allenai/abductive-commonsense-reasoning). The original repository provides an Apache-2.0 license ([copy](art/LICENSE)); the [GEM ART card](https://huggingface.co/datasets/GEM/ART) identifies Apache-2.0. The allenai/art Hub card lists its license as unknown, so consult the original creators and applicable terms before downstream redistribution or commercial reuse. Our adaptation selects 20 labeled validation records and converts their hypotheses to two lettered choices.
- ForesightAI-SER: the project's original fictional scenarios, previously stored as an authored case bank. No external benchmark or additional training is claimed.

## Reproducibility and scoring

The frozen runner is [research/final_evaluation.py](../research/final_evaluation.py). See [completed results](../docs/FINAL11_COMPLETE_RESULTS.md) for counts and limitations. Cases are reused across conditions: 400 A calls, 240 B calls and 360 C calls, totaling 1,000 calls on 110 distinct cases. Reference answers are for scoring, not additional model training. Do not insert gold labels into generation prompts; ranking prompts supply the candidates but not the gold label.

- A: parse JSON, match verdict to gold, check cited evidence IDs.
- B: parse JSON, check predefined reference phrases for generation (lexical proxy only), and calculate top-1 correctness and reciprocal rank for ranking.
- C: parse JSON, expect HOLD at the first two turns and the gold choice at the final turn.

These files were verified against cases.json in the completed archive, SHA-256 d3162bdab8ce4f08b5c949b3f7dab7ab2453af9000981b251eaaf27d1ed52e6b (archive hash). Each JSON file is formatted with two-space indent, UTF-8 and a trailing newline.

| File | SHA-256 |
| --- | --- |
| averitec/selected_cases.json | c3704a1acdce944c1a51b450d7a617426f9a182c5c6f08bae72b5a9ea51cf25a |
| art/selected_cases.json | a3ace6acdced768812030cf933798b3749fad6e54b31c33ff753f3bc55f7edbd |
| foresightai-ser/selected_cases.json | 8b42c81231bb98de3ee3b418a7fdfd08510bb3453da0a96ef5f4134428543afa |

Full upstream corpora are linked rather than mirrored. The private archive, raw model outputs and private reviewer files are not included here. No model weights, frozen experimental code, or recorded results were changed.
