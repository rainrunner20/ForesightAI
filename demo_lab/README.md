# ForesightAI Investigation Studio

From the repository root on Windows, run `Run-Demo.cmd` or:

```powershell
.\.venv\Scripts\python.exe -m demo_lab.server
```

Open http://127.0.0.1:8765. Recorded replay requires Python's standard library only. Opening `studio.html` directly also works for the GPU-free replay. The previous demo is preserved at http://127.0.0.1:8765/legacy.

## Three workspaces

- **Investigate:** one guided three-turn workflow; live standard, guided and optional completed local adapter outputs; independent hypothesis suggestions and ranking; source selection and precise prompt/response trace.
- **Research & metrics:** [completed comparisons](../docs/FINAL11_COMPLETE_RESULTS.md) and the development human review. Counts and denominators are explicit. Mixed guidance effects.
- **Model & training:** actual local adapter status, loss history and separate evaluation results only after files exist. No fabricated training measurements.

Session metrics are measured on completed live revision calls (not a confidence score); replay displays decisions, not synthetic latency. The pipeline follows actual request/response states. The concept labels identify experimental topics, not hidden model thought or per-factor scores.

Optional local RAG uses the project method notes by default and PDFs/text/Markdown placed in ignored `local_research/papers/`. Install `pypdf` for PDFs. Copy the authorized original paper collection from the Drive Desktop sync folder with `Import-Studio-Papers.ps1` (see extension guide). Internet search requires explicit public query and consent: Wikipedia provides background; Brave needs an API key in the server environment and may incur provider charges. Selected excerpts are added to all model arms; no automated verification. No private case text or files are automatically transmitted.

Optional adapter is loaded only when a completed, matching model manifest and weight hash exist. Use the separate QLoRA workflow in [Studio extension](../docs/STUDIO_EXTENSION.md). Stop this server before training or research inference. Use only fictional/non-sensitive data. Server binds to 127.0.0.1; never publish it directly. No final benchmark files modified.

## Playback controls

Use Presentation mode to enlarge decision cards and hide secondary panels, Animations on/off to control motion, and Play full replay to show all three turns. The animated ghost and diagram represent request progress, not model internals. Returned model cards appear as each request finishes; metrics and history update only when a complete turn succeeds. Save session JSON exports current local demo results manually. This file can contain private inputs; do not publish it. The elapsed timer is UI wall time (replay playback time when offline), distinct from measured model latency. GitHub Pages is replay-only; use the local server for inference and retrieval.

## Docker (optional)

See [Docker instructions](../docs/DOCKER.md). Replay uses only Python and has no access to private files. GPU mode mounts local papers and completed outputs read-only, reuses a persistent model cache, and uses the same live API and adapter hash checks. This is a separate Linux demo environment; do not resume frozen Windows evaluations inside it.


## Mystery challenge and Hype vs. Reality

The default offline mystery asks the audience to choose before each clue arrives; it grades human choices against an authored fictional case, not simulated AI probabilities. The existing Investigate tab runs actual recorded or live Qwen comparisons.

Hype vs. Reality supports public topic search through Hacker News (Algolia comments, no token), Bluesky (public search, access may vary), X (recent search), Reddit (submissions only, not thread comments), and Brave web snippets. Paste public excerpts line-by-line for offline use. No arbitrary URL fetching, scraping, or private data upload. Exact normalized text repeats are counted, not semantic narrative clusters or evidence quality. Results are bounded samples, not public opinion statistics. Select up to eight excerpts and enter an investigation question; optional evidence notes are user supplied, not authenticated. Live comparison uses the same selected texts for both Qwen prompts, with experimental guidance on one arm. It returns alternatives and suggested checks, not fact verification or confidence scores. The original benchmark prompts and results are unchanged.

Run the native server with Run-Demo.cmd. For optional providers set environment variables in PowerShell before launching:

```powershell
$env:X_BEARER_TOKEN = "<your developer bearer token>"
$env:REDDIT_ACCESS_TOKEN = "<your approved OAuth access token>"
$env:BRAVE_SEARCH_API_KEY = "<your Brave key>"
.\Run-Demo.cmd
```

Only use credentials you are authorized to use; never commit them. Provider terms, availability, rate limits and costs apply. The live searches are user-triggered snapshots, not streaming or automatic monitoring. Replay-only Docker and GitHub Pages support the offline mystery and pasted-text repeat counts but not live network or Qwen calls. Native integration is the first target; optional Docker GPU credentials require explicit configuration.


### Hybrid evidence ledger (product extension)

Hype vs. Reality now has a separate Python NLP layer: exact normalized repeat groups with member IDs, TF-IDF/cosine lexical near-match candidates, authority/detail word hints, and less-repeated detail candidates. No near matches are automatically merged, no source credibility is automatically asserted. Select up to eight excerpts. The optional neural checkbox loads MiniLM embeddings and DeBERTa NLI on CPU using the existing torch/transformers environment (first use downloads public models; tokenizer dependencies may be required). It evaluates pairs in both directions and flags possible contradiction at 0.8, semantic similarity at 0.85. These thresholds are exploratory, not calibrated. NLP models and live product performance are not independently evaluated. The model download and inference path needs local verification.

Hybrid mode sends raw excerpts to baseline and exact-repeat groups + flags + guidance to ForesightAI. Prompt-only mode is the previous same-context comparison. The hybrid is a compound treatment, not a causal ablation. Both return alternatives and suggested checks. A fictional product review sample is included; no claims of improved decision accuracy, fact verification, source independence, or calibrated confidence. All frozen research files remain untouched.

### Simplified live-social landing screen
The default tab is now Live social & news. Search or try the fictional sample, select excerpts, then Investigate with AI. Technical settings and the baseline brief are expandable. Feed entrance, ledger bars and request-driven stage animations use actual state, with reduced-motion support. GDELT provides headlines (not full text); Google Fact Check returns published claim review snippets with source links. Set GOOGLE_FACT_CHECK_API_KEY locally for the latter. Both are optional; live access still needs testing. Never commit credentials.


## Spectral Investigator / narrative radar
Original SVG/CSS investigator and animated lead cards, exact-repeat stacks, detail flags, possible NLI conflict links, returned alternatives, and observed decision changes. Inspired by investigative games such as Lost Judgment's Buzz Researcher, without game assets or individual location tracking. Live social retrieval remains the default screen. The existing three-turn investigation now has live-only rumor/authority/lure controls and a preset evidence button; these are not used for recorded replay. The duel compares standard and guided prompts (not the hybrid narrative pipeline). No claim that one model always wins. All animation changes are tied to actual UI stages and returned results; no hidden thought or fabricated confidence. No new CDN dependencies. Optional future work: full server-sent event streaming and semantic graph layout.

## Expedition canvas (new, native server)
Open http://127.0.0.1:8765/journey or the link from Studio. Five-zone spatial stage, moving SVG investigator, deterministic client event replay/scrub, presentation auto-pauses, source inspector, selectable live excerpts, optional RAG, three-arm structured live inference and repeated runs after notes/posts change. Exact-repeat groups collapse; similarity is flagged, not merged. Possible NLI contradictions are excerpt-to-excerpt, not hypothesis entailment. Model citations are validated for ID existence only. Hypotheses are generated independently per arm; H1 is not necessarily the same explanation across arms. Reassessment across fresh runs is a changed output, not proof of causal self-correction. Recorded reservation case preserves actual standard/guided decisions with paraphrased justifications. Trace JSON export is explicit and can contain private inputs. No SSE, imported trace playback or archive-wide conversion yet; the existing research Studio remains available. Native server only; Docker replay does not serve the new endpoint unless separately updated. The new prompt is a product extension and not part of any measured benchmark.
