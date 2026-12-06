# syntax=docker/dockerfile:1
# The replay target has no model, GPU packages or private files.
FROM python:3.12-slim-bookworm AS replay
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY demo_lab/*.py demo_lab/*.html ./demo_lab/
COPY research/social_controls.py research/revision_controls.py research/hypothesis_controls.py ./research/
RUN mkdir -p /app/outputs /app/local_research/papers /cache/huggingface \
    && groupadd -g 10001 studio && useradd -u 10001 -g 10001 -M studio \
    && chown -R studio:studio /cache /app/outputs /app/local_research
USER studio
EXPOSE 8765
CMD ["python","-m","demo_lab.container_entry","replay"]

# GPU runtime is independent of the existing Windows virtual environment.
FROM replay AS gpu
USER root
ENV HF_HOME=/cache/huggingface \
    HF_HUB_DISABLE_TELEMETRY=1 \
    NVIDIA_DRIVER_CAPABILITIES=compute,utility \
    PIP_NO_CACHE_DIR=1
# These versions are an independent candidate Linux inference environment,
# not the exact frozen Windows benchmark environment.
ARG TORCH_VERSION=2.9.1
ARG TORCH_INDEX=https://download.pytorch.org/whl/cu126
ARG TRANSFORMERS_VERSION=4.57.3
ARG PEFT_VERSION=0.18.0
ARG ACCELERATE_VERSION=1.12.0
ARG BNB_VERSION=0.48.2
ARG PYPDF_VERSION=6.4.0
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 libstdc++6 ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --index-url "$TORCH_INDEX" "torch==$TORCH_VERSION" \
    && python -m pip install "transformers==$TRANSFORMERS_VERSION" "peft==$PEFT_VERSION" \
      "accelerate==$ACCELERATE_VERSION" "bitsandbytes==$BNB_VERSION" "pypdf==$PYPDF_VERSION" \
    && python -m pip check
USER studio
CMD ["python","-m","demo_lab.container_entry","gpu"]
