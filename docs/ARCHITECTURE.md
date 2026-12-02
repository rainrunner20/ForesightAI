# Architecture — current pilot and future application

## Current executable path

```text
AVeriTeC training sample + original fictional cases
               |
       build controlled prompts
               |
  Qwen3-4B (NF4 weights, FP16 compute)
               |
  raw outputs + parsed decisions + short justifications
               |
  case-level checkpoints, scores, timings, tokens
               |
   graphs + human review sheet + results ZIP
```

The numbered [research notebooks](../notebooks/README.md) run locally in VS Code using Transformers and bitsandbytes, without Ollama. The pilot covers Suites A, B and C; Development03 and Development05 are completed Suite A development experiments. Notebook06 analyzes Development05, and Notebook07 tests the next proposed method (results not yet verified). Model revision and inference settings are recorded. Suite C passes actual conversation history to successive calls. Final held-out results remain pending. The current helper modules live in [research](../research/README.md).

## Retained earlier prototype

`foresight_ai/` implements claim loading, social-context generation, Ollama/mock inference, token controls, paired metrics, statistics and human evidence review. Stance-classification modules and optional echo-chamber simulations are earlier supporting work. Tests and CI remain in place. `web/` is a static research console with fictional example scores; earlier Python JSON reports can be imported. The pilot notebook ZIP uses a different schema and is not currently integrated into that dashboard.

See the [archive](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-pilot-cleanup-2026-12-01) for the original architecture and prior instructions. These components are preserved for reuse, not all required for the final project.

## Planned application (not yet implemented)

```text
User question + optional supplied evidence
               |
       one Analyze button
               |
  evidence-aware reasoning workflow
  (techniques selected by experiments)
               |
  structured events and evidence references
               |
  live highlights, alternative explanations,
  uncertainty, revision timeline and final answer
```

The user interface is simple; the private research notebook retains experiment controls. Fictional murder and network-outage examples use the same reasoning engine. Live retrieval or uploaded-document retrieval would need separate validation; it is not part of the current pilot. The interface should show observable model outputs and logged analysis stages, not claim access to private reasoning.

## Data and trust boundaries

Only public/licensed benchmark data and fictional scenarios. Do not execute instructions embedded in input data, scan real school networks, identify individuals as culprits from device observations, or publish raw results and secrets. Human validation is required for factual support. See [security](../SECURITY.md).
