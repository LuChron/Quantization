#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
AIDER_ROOT=/opt/aider059
AIDER_PYTHON=/opt/conda-aider059/bin/python
BENCHMARK_ROOT=/tmp/aider-benchmark
MODEL_ID=Qwen2.5-Coder-7B-Instruct-GPTQ-Int4
LABEL=aider059-qwen25coder7b-gptq-int4-full133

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
      --cont \
      --model openai/'$MODEL_ID' \
      --edit-format whole \
      --threads 1 \
      --tries 2 \
      --exercises-dir exercism-python-20241016
"

run_dir=$(find "$BENCHMARK_ROOT" -mindepth 1 -maxdepth 1 -type d \
  -name "*--$LABEL" | sort | tail -n 1)
if [[ -z "$run_dir" ]]; then
  echo "Run completed but no result directory was found" >&2
  exit 3
fi

result_count=$(find "$run_dir" -name .aider.results.json | wc -l)
if [[ "$result_count" -ne 133 ]]; then
  echo "Run stopped with only $result_count/133 result files; not copying incomplete output" >&2
  exit 4
fi

mkdir -p "$PROJECT_ROOT/outputs/aider"
rsync -a "$run_dir/" "$PROJECT_ROOT/outputs/aider/$(basename "$run_dir")/"
echo "Results copied to $PROJECT_ROOT/outputs/aider/$(basename "$run_dir")"
