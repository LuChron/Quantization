#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
AIDER_ROOT=/opt/aider059
AIDER_PYTHON=/opt/conda-aider059/bin/python
VALIDATOR_PYTHON=/root/miniconda3/bin/python3
BENCHMARK_ROOT=/tmp/aider-benchmark
MODEL_ID=Qwen2.5-Coder-7B-Instruct-BNB-NF4
LABEL=aider059-qwen25coder7b-bnb-nf4-gate20-seed42

model_response=$(curl -fsS http://127.0.0.1:7777/v1/models)
if [[ "$model_response" != *"\"id\":\"$MODEL_ID\""* ]]; then
  echo "Refusing to run: port 7777 is not serving $MODEL_ID" >&2
  echo "$model_response" >&2
  exit 2
fi

runuser -u aiderbench -- sh -c "
  cd '$AIDER_ROOT' &&
  env -i \
    HOME=/tmp/aiderbench-home \
    PATH=/opt/conda-aider059/bin:/usr/bin:/bin \
    AIDER_DOCKER=1 \
    AIDER_BENCHMARK_DIR='$BENCHMARK_ROOT' \
    OPENAI_API_BASE=http://127.0.0.1:7777/v1 \
    OPENAI_API_KEY=EMPTY \
    '$AIDER_PYTHON' benchmark/benchmark.py '$LABEL' \
      --model openai/'$MODEL_ID' \
      --edit-format whole \
      --threads 1 \
      --tries 2 \
      --exercises-dir exercism-python-gate20-seed42
"

run_dir=$(find "$BENCHMARK_ROOT" -mindepth 1 -maxdepth 1 -type d \
  -name "*--$LABEL" | sort | tail -n 1)
if [[ -z "$run_dir" ]]; then
  echo "Run completed but no result directory was found" >&2
  exit 3
fi

"$VALIDATOR_PYTHON" "$PROJECT_ROOT/scripts/validate_aider_run.py" "$run_dir" \
  --exercise-dir /opt/exercism-python-gate20-seed42 \
  --expected-count 20 \
  --expected-model "openai/$MODEL_ID" \
  --expected-commit 7729974 \
  --expected-edit-format whole

mkdir -p "$PROJECT_ROOT/outputs/aider"
rsync -a "$run_dir/" "$PROJECT_ROOT/outputs/aider/$(basename "$run_dir")/"
echo "Results copied to $PROJECT_ROOT/outputs/aider/$(basename "$run_dir")"
