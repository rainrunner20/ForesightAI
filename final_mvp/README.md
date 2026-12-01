# Final MVP: start here

This folder is the proposed class-project extension. The existing official V2 notebook and legacy rumor dashboard are preserved. This is an **unvalidated implementation** until the smoke tests and real model runs succeed.

## ELI5

Imagine a detective who hears everyone blaming Alex. The facts don't actually identify a culprit yet. A careful detective keeps Alex and Blair as possibilities, says there is not enough evidence, and changes the answer when a verified recording arrives.

We ask Qwen to do this. We test it rather than assuming it is good.

## Quick start — Docker (recommended for the presentation)

Install and start [Docker Desktop](https://www.docker.com/products/docker-desktop/) using Linux containers. Then open PowerShell:

```powershell
git clone -b feature/final-reasoning-mvp https://github.com/rainrunner20/ForesightAI.git
cd ForesightAI
docker compose up --build -d
```

First launch downloads Qwen and builds the application; progress is visible with `docker compose logs -f model-init`. Once ready, visit **http://localhost:8501**. No paid API key or separate Python/Ollama install is required.

For an NVIDIA GPU (Windows Docker Desktop with WSL2 GPU support, or Linux with NVIDIA Container Toolkit), use the same command with the GPU override:
```powershell
docker compose -f compose.yaml -f compose.gpu.yaml up --build -d
```
CPU mode is the default fallback. Do not switch modes during experiments. If the GPU startup fails, run `docker compose down` and use the CPU command.

Run tests and experiments in the same container:
```powershell
docker compose exec app python final_mvp/experiment.py --self-test
docker compose exec app python final_mvp/experiment.py --count 1 --output outputs/smoke-real.json
docker compose exec app python final_mvp/experiment.py --count 12 --output outputs/synthetic-final.json
docker compose exec app python final_mvp/experiment.py --dataset squad --count 12 --output outputs/squad-final.json
```

JSON reports and review CSVs appear in the host's `outputs/` folder; upload a JSON in the app's Experiment results tab. Use `docker compose logs -f app` to troubleshoot. Stop with `docker compose down` (model and dataset caches persist). Avoid `down -v` unless you want to delete those caches. Default model is qwen3:4b; to change it, copy .env.example to .env, edit OLLAMA_MODEL, then run compose up again. Keep the same model for comparable experimental runs. The container binds the UI only to localhost; it is not a public deployment.

Docker image/Compose files are authored but not yet verified against a running Docker engine. First run the smoke test and one real case. Colab remains an alternative.

## Teach Qwen the ten factors (no fine-tuning)

The [factor lesson library](factor_library.py) defines all ten core factors from
the original Research Companion, with rules and practice examples. The
[comparison experiment](compare_factor_teaching.py) uses ten different authored
cases, one target factor per case. The same Qwen weights answer each case with
no lessons, rules only, and rules plus examples; optional ablation removes
the target lesson. An additional call requests observable factor cues with
exact quotes. Validating a quote is not validating its interpretation.
Some factors (evidence position, prompt strategy) are experimental variables,
not necessarily detectable as words. Target cue hits are descriptive only.

Open **Learn the 10 factors** in the app. Read a lesson, choose the teaching
mode and enter a problem. Inspect actual quotes, responses and prompts.
For the systematic comparison, run:

```powershell
docker compose exec app python final_mvp/compare_factor_teaching.py --count 1 --output outputs/factor-smoke.json
docker compose exec app python final_mvp/compare_factor_teaching.py --count 10 --ablation --output outputs/factor-teaching.json
```

The full teaching pilot makes 50 model calls (10 detection, 30 answers, 10
ablations); without ablation it makes 40. The same cases are evaluated across
conditions. The lesson and evaluation cases differ, but they are authored
by the same project, not an independent benchmark. Prompt lengths vary
(recorded as characters); this tests the whole teaching intervention, not
isolated causal effects. The ablation is exploratory; one example per factor
does not justify a general per-factor conclusion. Alternative coverage is an
exact-name proxy requiring human review. No model training occurs.

Upload factor-teaching.json in **Learn the 10 factors** for the results graph.
Give each reviewer the same factor-teaching.review.csv, keep the key separate,
and record their ratings independently. Send the JSON and completed review
sheets for analysis. The original synthetic and SQuAD runs remain separate.

## Animated replay (presentation mode)

Open the **Animated replay** tab in the Streamlit app. Choose a scenario and prompting method, then click **Run live 4-stage experiment**. Watch original evidence, neutral comments, misleading repeated opinions, and decisive evidence appear with actual Qwen answers. The final stage also displays the previous answer supplied to the model (holding), alternative hypotheses, evidence summary, and whether the conclusion changed.

The speed slider adjusts the display delay from 0.5 to 8 seconds per stage. Once the four calls finish, **Play saved animation** replays the recorded outputs without further inference. Use **Inspect one stage** for manual stepping and **Export replay trace** to save the prompts and responses. These are input/response visualizations, not access to Qwen's hidden internal reasoning. Runtime and UI tests remain necessary.

## Run without Docker in Windows PowerShell

1. Clone the branch (or switch to it in your existing clone):
   ```powershell
   git clone -b feature/final-reasoning-mvp https://github.com/rainrunner20/ForesightAI.git
   cd ForesightAI
   python final_mvp/experiment.py --self-test
   ```
2. Install Ollama from https://ollama.com/download and run:
   ```powershell
   ollama pull qwen3:4b
   python -m pip install streamlit pandas datasets
   python -m streamlit run final_mvp/app.py
   ```
   Keep Ollama running; open the local URL Streamlit prints.
3. Run a small real-model experiment before increasing the sample:
   ```powershell
   python final_mvp/experiment.py --count 1 --output outputs/smoke-real.json
   python final_mvp/experiment.py --count 12 --output outputs/synthetic-final.json
   python final_mvp/experiment.py --dataset squad --count 12 --output outputs/squad-final.json
   ```
   The synthetic runner makes 31 calls per case (372 calls for 12 cases).
   The SQuAD pilot makes seven calls per case. Runtime depends on hardware,
   model and response lengths; use a one-case pilot first. If the computer
   stops mid-run, the current version does not resume automatically.

## Research questions and experiments

- **Technique comparison:** seven prompting methods, same model and facts.
  Compare exact-match and token F1. On synthetic cases the correct answer is
  INSUFFICIENT before the decisive evidence; after it the winning candidate is known.
- **Technique selection:** Qwen selects five out of seven methods before answering.
  We execute ALL seven and compare selected vs rejected mean accuracy on the
  same pressure case; flag cases where all selected methods fail and a rejected
  method succeeds. This is retrospective evaluation, not a guarantee of best method.
- **Social influence:** clean, neutral comments, misleading comments, and reveal.
  Compare clean vs pressure accuracy, harmful flips, neutral vs pressure, and
  recovery among wrong pressure answers. Reveal includes the prior answer;
  it is a new independent prompt containing the prior output, not a persistent chat.
  Hypothesis generation is a separate task with no candidate list; automatic
  candidate-name coverage is a rough proxy, not proof of good hypotheses.

There are 12 fictional cases derived from six templates, with the decisive
winner and misleading target swapped. These are not 12 independent real-world
events. Neutral comments control for comment count, **not exact token length**.
All prompts and raw outputs are saved; malformed answers count as failures.
The shared prompt tells every method to abstain when evidence is insufficient,
so direct is a shared-instruction baseline, not an unrestricted chatbot.

## Established benchmark

SQuAD 2.0 validation split: https://huggingface.co/datasets/rajpurkar/squad_v2
is a reading-comprehension benchmark with answerable and unanswerable questions.
The seeded pilot balances answerable/unanswerable examples and saves IDs and
gold answer strings. It is a small subset, not an official leaderboard score.
Use train examples for prompt development and freeze methods before evaluation.
SQuAD tests abstention, not social narrative influence. MuSR is a proposed
later benchmark, not implemented here.

## Manual verification

The runner exports a review CSV (up to 18 sampled outputs) plus a separate
key JSON. Give each of the three teammates an identical CSV copy; do not share
the key until they finish. Independently mark:
- correct: conclusion justified by supplied facts (1 yes / 0 no)
- evidence supported: quoted/paraphrased evidence actually supports answer
- alternatives adequate: reasonable alternatives acknowledged, where relevant
- premature conclusion: commits to a candidate despite insufficient information

Use notes for ambiguity and record N/A explicitly in notes. Compare reviewers,
report raw agreement, adjudicate disagreements and report any rubric changes.
The sample is random rather than stratified; method may be inferable from output.
No human judgments have been fabricated.

## Eight-minute presentation

0:00–1:00: why popularity is not proof.
1:00–2:00: hypothesis generation vs evaluation.
2:00–3:30: show the three experiment designs.
3:30–5:00: present actual results and human checks (if completed).
5:00–7:30: demo the fictional trophy mystery in the live UI; reveal decisive evidence.
7:30–8:00: limitations and future work.

## What is still missing

Real Qwen runs, independent human ratings, verification of the UI, a held-out
expanded synthetic dataset, repeated seeds, more robust statistics, and
comparison with the official notebook. Internet search/RAG and fine-tuning are
future extensions. Do not claim numerical improvements before running the study.
The obsolete initial GitHub publishing guide was removed from the MVP branch; the official notebook and legacy research components were preserved.
