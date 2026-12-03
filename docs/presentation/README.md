# ForesightAI presentation materials

## Visual study guide

Place `ForesightAI_Visual_Research_and_Presentation_Guide.pdf` in this directory. The original 18-page guide was prepared before Development10 results were verified; use the latest [research plan](../RESEARCH_PLAN.md#development10-outcome--all-three-development-suites-completed) for the updated findings. PDF upload is still pending; this README is not the PDF.

## Demo: live reasoning, controlled input

The numbered notebooks run actual local Qwen inference; a fully integrated live investigation dashboard is not yet verified. Do not represent the existing static console or illustrative mock outputs as live inference.

1. Start with a clearly labeled fictional scenario (missing package or service outage). Enter incomplete observations, without an answer key.
2. Compare standard and experimental guidance using identical observations and supplied opinions. Display actual returned alternatives, decisions, evidence references and HOLD status.
3. Add a new observation through the interface, preserving conversation history. Compare the new answer with the earlier decision and explain any correction.
4. Show missing information and proposed next checks as recommendations, not validated facts. A person must confirm evidence. Do not imply live retrieval, verification, calibrated confidence or access to hidden reasoning.
5. For the class, keep a labeled replay of a real saved run as fallback if live model loading fails. Distinguish replay from live inference and report failures as well as successes.

Live external data retrieval (web sources, user-authorized internal logs and document integrations) is a separate product capability, not implemented or validated by the current experiments. Prefer a controlled live model demonstration with student-provided text for the course deadline. Production readiness requires access control, provenance, source verification, evaluation on realistic unseen cases, robustness and cost/latency testing.

## Presentation claim

The research demonstrates vulnerabilities in a particular Qwen3-4B experimental configuration. It has not yet established a generally effective mitigation or production-ready decision system. Notebook10 shows premature agreement under misleading comments and substantial recovery after decisive evidence. The product opportunity is to support investigation when the answer is not yet known, rather than merely echo a provided correct answer.

See [Notebook 10](../../notebooks/10_Hold_Lure_and_Evidence_Revision.ipynb) and the [architecture](../ARCHITECTURE.md). Keep raw research archives and review keys private.
