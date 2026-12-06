# Architecture — frozen study and current application

```text
Research notebooks 01–11 (frozen)
    -> controlled cases and Qwen prompts
    -> raw outputs / automatic scores / review records
    -> verified development and partial-final summaries

Investigation Studio (separate)
    -> recorded replay OR local Qwen server
    -> standard / guided / optional QLoRA adapter
    -> optional user-selected reference passages
    -> observed decisions, justifications and session metrics
    -> animated request state and decision revision timeline
```

The QLoRA extension trains separate adapter parameters from authored development targets and evaluates on eight new synthetic scenarios. It does not train on Final11 or replace the original results. Completion and results are local; see [extension guide](STUDIO_EXTENSION.md). Local lexical RAG uses private PDFs or project method notes, optional explicit Wikipedia/Brave queries. Neither external sources nor reference-ID matches prove factual support. The animated UI represents request states, not hidden thought. The manual Pages workflow publishes only offline replay; live model access is loopback-only.

Historical Python utilities remain in `foresight_ai/`; retired UI/simulation assets are on the [archive branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-studio-polish-2026-12-05). Research, inference and training source paths are stable. Private files remain ignored. See [repository map](REPOSITORY_MAP.md) and [security](../SECURITY.md).
