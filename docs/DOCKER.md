# Docker — optional classroom packaging

The native Windows launcher remains supported and is the recommended fallback for live training/evaluation. Docker is an **additional demo runtime**, not a migration of the research environment. No retraining or re-running experiments is required.

## Prerequisites

- Docker Desktop, running Linux containers; Windows GPU mode requires the WSL 2 backend and an NVIDIA driver that supports WSL GPU access. See https://docs.docker.com/desktop/features/gpu/ and https://docs.docker.com/compose/how-tos/gpu-support/.
- Stop the native demo server (Ctrl+C) before Docker starts: both use host port 8765. Close other GPU jobs before GPU mode.
- GPU image needs substantial disk space and internet for dependencies and initial model download. Replay is much smaller. No paid API key is needed for replay, local RAG or Wikipedia.

## Start

Run these from the repository root in PowerShell.

Replay, no Python setup, model weights or GPU:
~~~powershell
.\Run-Docker.ps1 -Mode Replay
~~~

Live Qwen GPU mode:
~~~powershell
.\Run-Docker.ps1 -Mode Gpu
~~~

The helper builds the selected target, switches off only this project's existing containers, checks CUDA in GPU mode, waits for the service health check, and opens http://127.0.0.1:8765. If script execution is blocked, use the direct Compose commands below rather than altering global execution policy.

~~~powershell
docker compose up -d --build --wait replay
~~~
~~~powershell
docker compose --profile gpu down; if ($LASTEXITCODE -eq 0) { docker compose --profile gpu up -d --build --wait gpu }
~~~

Make sure local_research/papers and outputs exist before the direct GPU command. The helper creates them if absent.

## Verify, stop and inspect

~~~powershell
.\Run-Docker.ps1 -Mode Status
~~~
~~~powershell
.\Run-Docker.ps1 -Mode Logs
~~~
~~~powershell
.\Run-Docker.ps1 -Mode Stop
~~~

Stopping containers does not delete the model-cache volume or host data. Do not use docker compose down -v if you want to retain the downloaded cache. Do not run both replay and GPU services simultaneously; both intentionally publish the same loopback port.

## Mode comparison

| Capability | Replay | GPU |
|---|---|---|
| Ghost, animations, saved case, research charts | Yes | Yes |
| Live Qwen | No | CUDA required |
| Completed QLoRA adapter | No | Mount existing output; compatible PEFT required |
| Local PDF retrieval | No | Yes |
| Wikipedia / Brave API retrieval | No | Yes, user consent required; Brave needs key |
| Train or resume original experiments | No | Not supported by this Docker workflow |

The GPU image uses a pinned candidate Linux package set (PyTorch 2.9.1 CUDA 12.6 wheels, Transformers 4.57.3, PEFT 0.18.0, Accelerate 1.12.0, bitsandbytes 0.48.2). It is not the exact Windows research environment. If an adapter was created using a different PEFT version, inspect outputs/foresight_adapter/training_manifest.json and use the matching compatible version via the FORESIGHT_PEFT_VERSION environment variable before rebuilding the GPU image. Other build arguments are available in compose.yaml. No dependency changes are made to the native .venv. Live CUDA/model/adapter compatibility needs a real GPU run; a CPU container smoke test does not establish it.

## Persistence and privacy

- The model cache is a Docker named volume. First live request may download the pinned Qwen checkpoint; later starts reuse the cache.
- GPU mounts ./local_research/papers and ./outputs read-only, so the existing papers, adapter and metrics stay on your machine and are not copied into the Docker image. Do not share these mounts with untrusted software. For Linux hosts the mounted files must be readable by container user UID 10001; on Windows Docker Desktop file sharing handles access subject to host permissions.
- A deny-by-default .dockerignore excludes private archives, notebooks, environment files, model caches, and .venv. Replay has no private mounts. Containers run non-root; host port is bound only to 127.0.0.1. Do not expose the server publicly.
- Internet retrieval is API-based: Wikipedia background and optional Brave search snippets. It does not scrape arbitrary pages or verify factual claims. The user explicitly chooses and confirms public search queries. For Brave, set BRAVE_SEARCH_API_KEY in your PowerShell environment without committing the key. Do not paste it into chat or public logs. Provider billing may apply.
- The original Windows training/evaluation remains the source of research results. Docker does not resume or overwrite those archives. GPU inference uses the existing server and adapter hash checks; this is a classroom runtime, not a new measured experimental condition.

## Automated checks

CI builds and starts only the small replay image, verifies HTTP health, blocked inference and retrieval, non-root execution and absence of private files. GPU image and actual NVIDIA inference need hardware validation.

Official references: https://docs.docker.com/desktop/features/gpu/ ; https://docs.docker.com/compose/how-tos/gpu-support/ ; https://pytorch.org/get-started/previous-versions/
