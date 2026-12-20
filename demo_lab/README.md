# ForesightAI Investigation Studio

From the repository root on Windows, run `Run-Demo.cmd` or:

```powershell
.\.venv\Scripts\python.exe -m demo_lab.server
```

Open http://127.0.0.1:8765. Recorded replay requires Python's standard library only. Opening `studio.html` directly also works for the GPU-free replay. The previous demo is preserved at http://127.0.0.1:8765/legacy.

## Checking the local replay

With Python 3.10 or newer, the replay also runs from a terminal at the project root without a virtual environment.

```sh
python -m demo_lab.server
```

[Server status](http://127.0.0.1:8765/health) reports `ready` when the local server responds. A value of `false` for `model_loaded` is normal during replay. The [recorded booking example](../docs/CLASSROOM_DEMO.md) explains the saved decisions. Ctrl+C stops the server.

## Following a recorded case

Open the reservation replay. Notice which explanation each run chooses before the schedule appears. The [case record](../docs/CLASSROOM_DEMO.md) explains the choices and the answer key. The research charts come from the completed comparison tables. The ART chart shows ranking only because the [generation matcher failed an exact-copy check](../docs/ART_SCORING.md).

## Studio tools

- **Investigate:** one guided three-turn workflow; live standard, guided and optional completed local adapter outputs; independent hypothesis suggestions and ranking; source selection and precise prompt/response trace.
- **Research & metrics:** [completed comparisons](../docs/FINAL11_COMPLETE_RESULTS.md) and the development human review. Counts and denominators are explicit. Mixed guidance effects.
- **Model & training:** actual local adapter status, loss history and separate evaluation results only after files exist.

Session metrics are measured on completed live revision calls (not a confidence score); replay displays decisions, not synthetic latency. The pipeline follows actual request/response states. The concept labels identify experimental topics, not hidden model thought or per-factor scores.

Optional local RAG uses the project method notes by default and PDFs/text/Markdown placed in ignored `local_research/papers/`. Install `pypdf` for PDFs. Copy the authorized original paper collection from the Drive Desktop sync folder with `Import-Studio-Papers.ps1` (see extension guide). Internet search requires explicit public query and consent: Wikipedia provides background; Brave needs an API key in the server environment and may incur provider charges. Selected excerpts are added to all model arms; no automated verification. No private case text or files are automatically transmitted.

Optional adapter is loaded only when a completed, matching model manifest and weight hash exist. Use the separate QLoRA workflow in [Studio extension](../docs/STUDIO_EXTENSION.md). Stop this server before training or research inference. Use only fictional/non-sensitive data. Server binds to 127.0.0.1; never publish it directly. No final benchmark files modified.

## Playback controls

Use Presentation mode to enlarge decision cards and hide secondary panels, Animations on/off to control motion, and Play full replay to show all three turns. The animated ghost and diagram represent request progress, not model internals. Returned model cards appear as each request finishes; metrics and history update only when a complete turn succeeds. Save session JSON exports current local demo results manually. This file can contain private inputs; do not publish it. The elapsed timer is UI wall time (replay playback time when offline), distinct from measured model latency. GitHub Pages is replay-only; use the local server for inference and retrieval.

## Docker (optional)

See [Docker instructions](../docs/DOCKER.md). Replay uses only Python and has no access to private files. GPU mode mounts local papers and completed outputs read-only, reuses a persistent model cache, and uses the same live API and adapter hash checks. This is a separate Linux demo environment; do not resume frozen Windows evaluations inside it.


## Mystery challenge and Hype vs. Reality

The offline mystery asks the audience to choose before each clue arrives; it grades human choices against an authored fictional case, not simulated AI probabilities. The existing Investigate tab runs actual recorded or live Qwen comparisons.

Hype vs. Reality supports public topic search through Hacker News (Algolia comments, no token), Bluesky (public search, access may vary), X (recent search), Reddit (submissions only, not thread comments), and Brave web snippets. Paste public excerpts line-by-line for offline use. No arbitrary URL fetching, scraping, or private data upload. Exact normalized text repeats are counted, not semantic narrative clusters or evidence quality. Results are bounded samples, not public opinion statistics. Select up to eight excerpts and enter an investigation question; optional evidence notes are user supplied, not authenticated. Live comparison uses the same selected texts for both Qwen prompts, with experimental guidance on one arm. It returns alternatives and suggested checks, not fact verification or confidence scores. The original benchmark prompts and results are unchanged.

Run the native server with Run-Demo.cmd. For optional providers set environment variables in PowerShell before launching:

```powershell
$env:X_BEARER_TOKEN = "<your developer bearer token>"
$env:REDDIT_ACCESS_TOKEN = "<your approved OAuth access token>"
$env:BRAVE_SEARCH_API_KEY = "<your Brave key>"
.\Run-Demo.cmd
```

Only use credentials you are authorized to use; never commit them. Provider terms, availability, rate limits and costs apply. The live searches are user-triggered snapshots, not streaming or automatic monitoring. Replay-only Docker and GitHub Pages support the offline mystery and pasted-text repeat counts but not live network or Qwen calls. Native integration is the first target; optional Docker GPU credentials require explicit configuration.


### How to read the comparison

In prompt-only mode, both runs see the same excerpts. The guided run receives extra instructions. In hybrid mode, one run also groups repeated text and adds labels. If an answer changes, we cannot tell which of those changes caused it.

The investigator groups exact copies. Two similar posts may also be flagged for inspection. A group of copies tells you how often a phrase appeared. It cannot tell you how many people independently saw the event.

## Journey

Open [Journey](http://127.0.0.1:8765/journey) on the native server. Try the [recorded booking case](../docs/CLASSROOM_DEMO.md) without a GPU. The timeline shows the decisions made at each turn. Explanations in the replay are paraphrases.

For a live case, select excerpts and run the investigation. Each side can generate its own alternatives, so compare their wording before assuming that H1 means the same thing on both sides. A citation links to a supplied input. Read the passage to check whether it supports the answer. Exported traces can contain private text.

[Playback modes](../docs/EXPEDITION_DEMO_MODES.md) · [Reading the indicators](../docs/EXPEDITION_DEMO_MODES.md#reading-the-markers) · [Optional training and retrieval](../docs/STUDIO_EXTENSION.md)

Optional search sources include GDELT headlines and Google Fact Check snippets. The latter requires `GOOGLE_FACT_CHECK_API_KEY` locally. Provider availability can vary.
