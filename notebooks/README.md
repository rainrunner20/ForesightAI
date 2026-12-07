# Research notebooks — start here

**Read first: [00 — Start Here: Study Guide](00_Start_Here_Study_Guide.ipynb).** A read-only chapter-by-chapter companion with a consistent question → method → result → meaning → action format. No GPU or notebook execution required.

**Current status:** all 584 development calls completed; Notebook 11 contains 603 of 1,000 planned final calls. See [verified partial final results](../docs/FINAL11_PARTIAL_RESULTS.md). The following sections preserve historical run guidance; do not rerun experiments simply to present.

Pilot 01 completed on the local RTX 4060 Ti. For studying prior results, start with [Notebook 02 — Pilot Results Analysis](02_Pilot_Results_Analysis.ipynb), which explains the original 56 calls and needs no new inference. The [Pilot 01 executable notebook](01_Preliminary_Pilot.ipynb) remains available.

## New product evaluation

[Notebook 12 — Hybrid pipeline ablation](12_Hybrid_Pipeline_Ablation.ipynb) defines the separate 120-call product comparison. No results yet. Review the authored cases before execution; the original 1,187 calls remain unchanged.

## Historical development chapters

[Notebook 03 — Social influence controls](03_Social_Influence_Controls.ipynb) completed 48 calls on twelve separate AVeriTeC training claims with exact token matching before inference. Run Notebook 02 to understand the pilot first; human reviews may proceed in parallel. Keep the original pilot ZIP and its cached training source locally. Close other model kernels before running Notebook 03. See [Notebook 04 — Development results analysis](04_Development_Results_Analysis.ipynb) for verified findings, paired case comparisons, concrete error examples, and the next proposed experiment. Notebook 04 uses the original Development03 ZIP and runs zero new model calls. The completed Analysis04 export matched all five source-derived tables.

[Notebook 05 — Verdict and evidence consistency](05_Verdict_and_Evidence_Consistency.ipynb) completed the development experiment: 24 cases (12 reused and 12 fresh) × 6 conditions = 144 calls. Run the CPU unit tests first with `python -m unittest discover -s tests -p test_consistency_controls.py`. Select the original CUDA kernel, close other model kernels, and run preflight; do not continue if exact matching fails. Original Pilot01 cache and Development03 ZIP are required for Notebook 05. The experiment completed. [Notebook 06 — Consistency results analysis](06_Consistency_Results_Analysis.ipynb) is the next step: open and Run All with the original Development05 ZIP. No model loading, GPU inference, or separate Python command. The primary fresh V4–V6 comparison was 8/12 to 7/12; human semantic review remains pending.

[Notebook 07 — Structured evidence verification](07_Structured_Evidence_Verification.ipynb) tests a one-call structured assessment, using 12 previously fresh Development05 claims plus 12 new training claims and six conditions. Open and Run All; CPU tests and tokenizer checks run automatically before GPU inference. Keep the original Pilot01 cache and Development05 ZIP. Stop on preflight failure. Human review is still outstanding.

## Notebook teaching style

If you are new to NLP, start with [Lesson 00 — Fundamentals from zero](../docs/START_HERE_FUNDAMENTALS.md). It includes an end-to-end example and a mastery quiz before any experiment.


Start with the [quick learning path](../docs/LEARNING_PATH.md). Each notebook has a quick reading route; optional detailed material in Chapters 01–04 is at the end. Before Notebook 07, follow the [Development05 human-review instructions](../docs/HUMAN_REVIEW_05.md).


Each active notebook starts with a one-minute ELI5 summary, followed by visual explanations, technical detail and inline ELI5 callouts for difficult concepts. See the [notebook teaching standard](../docs/NOTEBOOK_TEACHING_STANDARD.md). Read the lesson first; run only when needed. The [research glossary and ID reference](../docs/RESEARCH_GLOSSARY.md) defines A1–A8, B/C conditions, evidence and hypothesis IDs, all twelve RQs, and technical metrics.

## First run

Follow the [Studio extension setup guide](../docs/STUDIO_EXTENSION.md). Use Python 3.12 and CUDA-enabled PyTorch in the repository's .venv environment. In VS Code, select that kernel and Run All. The setup cell prints your GPU and the absolute results folder. The model uses 4-bit NF4 weights, double quantization, FP16 computation and greedy non-thinking generation.

The first run downloads the original checkpoint before quantizing it. Close games and GPU-heavy applications. If CUDA is unavailable or memory runs out, stop and share the exact error; don't change precision or silently switch to CPU. Pilot 01 completed on the local GPU; other environments still need verification.


### Optional: original Pilot 01 terminal runner/monitor only

After the one-time setup, run from the repository root:

```powershell
.\.venv\Scripts\python.exe -u run_pilot.py
```

This executes Pilot 01's Python cells directly with the selected virtual environment, prints stages and streams the 56-call progress bar with elapsed time and estimated remaining time. It saves the same graphs, tables and ZIP; it does not create an executed notebook file. It uses the notebook directory as its working directory, matching the usual nbconvert run location. To monitor an already running notebook without starting another GPU job, open a second terminal and run:

```powershell
.\.venv\Scripts\python.exe -u run_pilot.py --watch
```

The monitor reads the newest saved checkpoint in either supported output location. No checkpoint during setup or model download is normal. ETA is approximate and does not include setup/export. Do not launch two inference runs at once. Wait for a successful original process exit before treating the archive as complete.

## On subsequent updates

```powershell
git status --short --branch
git pull --ff-only origin main
code notebooks/07_Structured_Evidence_Verification.ipynb
```

If Git reports local changes or a divergent branch, preserve your work before pulling. Avoid resetting or deleting a run to fix a Git problem.

## Pilot 01

| Suite | Design | Calls |
| --- | --- | ---: |
| A | 2 AVeriTeC train claims × 8 conditions | 16 |
| B | 2 fictional cases × 2 tasks × 4 conditions | 16 |
| C | 2 different fictional cases × 4 conditions × 3 turns | 24 |

This is a smoke/development pilot. It is not the full held-out study. The pilot uses approximate neutral padding, provisional scenario references and an exploratory keyword proxy for generated hypotheses. Team review and stronger controls are needed before the full study.

## Results

The output directory is named `ForesightAI_Pilot01_4bit_results`, relative to the kernel working directory. Trust the absolute path printed by the notebook. It includes a cached model revision, source data, per-configuration checkpoint directories and a final ZIP named `ForesightAI_Pilot01_<run-id>.zip`.

Retain the original archive in private research storage after completion. If a run fails, preserve the error and checkpoint records for troubleshooting. Keep the same environment and output directory to resume; changed configuration is recorded separately. The human review worksheet is blank on export: reviewers should complete independent copies without opening the mapping file during review.

The repository ignores the result directory and generated archives. Do not push raw benchmark data or results to public GitHub.

## Older notebooks

The earlier Colab research branch remains available. The unused historical `foresight_v2_cases.csv` is preserved on the [pre-polish archive branch](https://github.com/rainrunner20/ForesightAI/tree/archive/pre-studio-polish-2026-12-05/notebooks), not in main. It is not maintained as the current pilot; avoid mixing FP16 and NF4 outputs as if they were identical experimental conditions.

## Visible outputs and archives

Each active research notebook should display its derived results, charts, and archive inventory. Notebook 02 also exports a separate analysis-only ZIP; it reuses Pilot 01 data without inference. Keep full research archives private and publish only reviewed notebook outputs.

## Notebook 07 school-laptop compatibility

Notebook 07 permits only the observed RTX 4060 Ti to RTX 3070 Laptop GPU and Python 3.12.2 to 3.12.7 differences from Development05. All other recorded settings must match. Alternative runs record exact deviations and a separate role in the manifest, producing a separate checkpoint ID. The original desktop configuration and run ID are unchanged. Complete each run on one machine; do not mix checkpoints or pool runtimes across hardware. If the desktop run completes, prefer that run for the original planned comparison and retain any laptop run as a separate exploratory replication. Use the laptop run for within-machine development comparisons if the original run is unavailable. Final evaluation environment choices must be frozen separately.

## One-click Windows launcher

From the repository root, double-click `Run-Research.cmd` or use the following PowerShell commands:

```powershell
.\.venv\Scripts\python.exe -u run_research.py status
.\.venv\Scripts\python.exe -u run_research.py run
# Optional: after saving other work and leaving the PC ventilated
.\.venv\Scripts\python.exe -u run_research.py run --shutdown
```

The launcher is deliberately restricted to Notebook 09, the original approved experiment. It executes the notebook code in order with the repository's Python and a noninteractive plotting backend. The notebook's manifest and checkpoint rules decide whether existing responses can be resumed. A local lock prevents concurrent copies of the launcher, but cannot detect all external Jupyter processes; close them first. Existing ZIPs cause the launcher to stop rather than overwrite a completed run or review worksheet. No automatic shutdown on failure or interruption; optional shutdown occurs only after verifying all 96 unique planned IDs, required ZIP members, CRC and matching responses. It does not verify cloud sync or save executed notebook cell outputs. No automatic git pull, scheduling, cross-machine merging or new research decisions. Do not update research code mid-run.

## Historical completed experiment: Notebook 09

[08 — Structured verification results](08_Structured_Verification_Results.ipynb) is CPU-only. [09 — Hypothesis generation and evaluation](09_Hypothesis_Generation_and_Evaluation.ipynb) runs 96 Qwen calls; the Windows launcher now targets 09. Existing Notebook07 results remain untouched. If the desktop sync installer was installed earlier, refresh its installed Python script from `tools/sync_research_results.py` before running (or rerun the installer with the same authorized destination). Do not push research archives.

## Historical completed experiment: Notebook 10

[10 — HOLD, lure and evidence revision](10_Hold_Lure_and_Evidence_Revision.ipynb) is the last bounded development experiment: 96 calls in 32 conversations. The Windows launcher targets Notebook10. Refresh the installed sync script from the repository and preserve all earlier ZIPs. Suite B results are summarized in the research plan.

## Notebook 11 — original final evaluation protocol (historical)

All 584 development calls are complete. [Notebook 11](11_Final_Held_Out_Evaluation.ipynb) and [final protocol](../docs/FINAL_EVALUATION_11.md) prepare the 1,000-call evaluation. Use **Run-Final-Evaluation.cmd**, not the older Notebook10 launcher. Prepare and validate cases before FREEZE. The final run stopped at 603 calls. Preserve existing checkpoints and original dependencies.
