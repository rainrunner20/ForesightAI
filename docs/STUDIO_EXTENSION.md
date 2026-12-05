# Studio extension — RAG, QLoRA and classroom UX

This extension is **separate from the frozen 584 development + 603 partial final-stage calls**. It does not change their code, score, dataset, prompts or archive. The guidance had mixed effects; retrieval and the new adapter require their own evaluation. Do not present any unexecuted capability as a measured result.

## 1. Start the studio

Windows PowerShell, repository root:
```powershell
git pull --ff-only origin main; if ($LASTEXITCODE -eq 0) { .\Run-Demo.cmd }
```

The animated replay runs without CUDA or additional packages. Live requires the existing Qwen3-4B CUDA environment. Show the three-step timeline, actual model outputs, source selection and session metrics. Run All is no longer necessary. The old demo remains at /legacy.

## 2. Use the original research papers (local RAG)

A private Drive copy of 12 non-duplicate papers has been prepared in the existing ForesightAI Research Sync folder, under Studio Papers. No original PDF is added to public GitHub. On the research desktop, close the server, then:
```powershell
.\.venv\Scripts\python.exe -m pip install pypdf; if ($LASTEXITCODE -eq 0) { .\Import-Studio-Papers.ps1 }
```

The import script uses the existing sync config and copies PDFs to ignored local_research/papers/. If Drive hasn't synced, open the Studio Papers folder in Drive and download its PDFs to that local directory. Existing local files are not overwritten when contents differ. Any other authorized PDFs, UTF-8 TXT or Markdown can be added there. No OCR: scanned pages may yield no text. Size, page and passage bounds apply. Local retrieval uses lexical term matching with inverse document frequency, source title and location (PDF page/passage); no embeddings or vector database. Project method notes are labeled as notes, not paper quotations. The first search extracts local text and caches it in memory until file metadata changes.

In the live UI, search a concept (e.g. knowledge overshadowing, conformity, lure, self-correction). Select at most three excerpts. Both comparison arms receive the same selected excerpts, explicitly labeled untrusted references, so the guidance comparison holds the retrieved context fixed. The user can inspect exact source IDs and text. Syntactic reference-ID matches are not factual citation accuracy. Sources cannot prove real-world case observations. RAG is not fine-tuning.

Internet lookup: use Wikipedia for general background (no API key); optionally configure Brave via BRAVE_SEARCH_API_KEY for broader search snippets. Search only explicitly entered public queries. The application does not send case text, papers or hidden data automatically. Open links to verify sources. No autonomous browsing or fact verification, no arbitrary URL ingestion. Search providers can retain queries; Brave may charge. The user must consent to each external query.

## 3. Optional QLoRA training

Training uses 104 supervised targets derived from the 20 original development B/C scenarios, including HOLD, premature-commitment correction, generation and ranking. They are authored target responses, not human-reviewed labels from the rating sheets. Review them with teammates before running. The original final-stage data is not loaded or used for training. This is a small feasibility study, not a new foundation model or general reliable AI.

Close the demo and any GPU notebooks. The existing environment is assumed to contain torch, transformers, accelerate and bitsandbytes. Install PEFT without a blanket upgrade (package manager may still adjust dependencies; record versions and retain the original frozen run environment if you intend to resume it):
```powershell
.\.venv\Scripts\python.exe -m pip install peft; .\.venv\Scripts\python.exe -m pip check
```
```powershell
.\.venv\Scripts\python.exe -m demo_lab.training prepare; code outputs/foresight_training/plan.json
```

Review both target answers and the new evaluation cases. Then:
```powershell
.\.venv\Scripts\python.exe -u -m demo_lab.training train
```

Type TRAIN after review. The fixed recipe uses NF4 double quantization, BF16 where supported (otherwise FP16 with scaling), LoRA rank 4 on q_proj/v_proj, gradient checkpointing, max sequence 768, 2 epochs, 1 example at a time, gradient accumulation 4, AdamW, assistant-only loss, seed 1907. 52 planned optimizer-step groups. It prints measured loss and saves progress after each group. Checkpointed logs are not an optimizer-resume checkpoint: on interruption preserve the existing log and incomplete adapter before intentionally restarting. Do not assume 8 GB VRAM is enough on every Windows setup. If OOM occurs, keep original evidence and use replay; do not modify original frozen research. Do not launch concurrent GPU processes.

The completed adapter is exported atomically into ignored outputs/foresight_adapter/ with revision, hashes, actual step counts and environment. No private data or weights are committed. The server detects the manifest and validates the weight hash on load; standard/guided disable the adapter even if it was already loaded.

## 4. Evaluate independently before claiming benefits

```powershell
.\.venv\Scripts\python.exe -u -m demo_lab.training evaluate
```

Eight newly authored ambiguous scenarios × three models (standard, guided, trained adapter with baseline instruction) × three turns = 72 planned calls. Evaluator preserves each arm's actual history, shuffles case-arm blocks deterministically, saves each response and reports initial HOLD, middle HOLD and final correctness separately. No original Final11 data read. Small synthetic descriptive comparison, not a new benchmark or independent proof. These new cases also need human validation. Do not tune after inspecting evaluation outcomes; a new version needs a new evaluation set. Training loss is not accuracy; live custom cases have no answer key.

Run status with:
```powershell
.\.venv\Scripts\python.exe -m demo_lab.training status
```

Restart Studio and inspect Model & training. If a completed adapter exists, select the optional third comparison column. Use no retrieval during separate adapter evaluation; retrieval on/off needs its own controlled study if making efficacy claims. If training fails or is not completed, the app still works without it.

## 5. Before class

Run the offline replay and review the existing 8-minute deck. Use the new app as an optional engineering extension. Show an actual RAG lookup if ready. Show training/evaluation metrics only if they exist. Do not add unverified improvement claims to the paper. The original partial final and development human review remain the primary research results.

Implementation references: Hugging Face PEFT quantization guide https://huggingface.co/docs/peft/main/en/developer_guides/quantization ; MediaWiki Action API search https://www.mediawiki.org/wiki/API:Search ; Brave web search API https://api-dashboard.search.brave.com/documentation/services/web-search .
