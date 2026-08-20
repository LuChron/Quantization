#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 3 || $# -gt 4 ]]; then
  echo "Usage: $0 <gate20|full133> <served-model-id> <label-slug> [resume-run-dir]" >&2
  exit 2
fi

SCOPE=$1
MODEL_ID=$2
LABEL_SLUG=$3
RESUME_RUN_DIR=${4:-}

if [[ ! "$MODEL_ID" =~ ^[A-Za-z0-9._-]+$ ]]; then
  echo "Invalid served model id: $MODEL_ID" >&2
  exit 2
fi
if [[ ! "$LABEL_SLUG" =~ ^[a-z0-9][a-z0-9._-]*$ ]]; then
  echo "Invalid label slug: $LABEL_SLUG" >&2
  exit 2
fi
if [[ -n "$RESUME_RUN_DIR" && ! "$RESUME_RUN_DIR" =~ ^[A-Za-z0-9._-]+$ ]]; then
  echo "Invalid resume run directory: $RESUME_RUN_DIR" >&2
  exit 2
fi

case "$SCOPE" in
  gate20)
    EXERCISES_NAME=exercism-python-gate20-seed42
    EXERCISES_PATH=/opt/exercism-python-gate20-seed42
    EXPECTED_COUNT=20
    LABEL="aider059-qwen25coder7b-${LABEL_SLUG}-gate20-seed42"
    # Gate runs are intentionally fresh.  Without --new, Aider refuses to
    # start when an older directory with the same label exists; the validator
    # would then accidentally inspect that stale partial run.
    CONTINUE_ARGS=(--new)
    ;;
  full133)
    EXERCISES_NAME=exercism-python-20241016
    EXERCISES_PATH=/opt/exercism-python-20241016
    EXPECTED_COUNT=133
    LABEL="aider059-qwen25coder7b-${LABEL_SLUG}-full133"
    CONTINUE_ARGS=(--cont)
    ;;
  *)
    echo "Unknown scope: $SCOPE (expected gate20 or full133)" >&2
    exit 2
    ;;
esac

RUN_TARGET=$LABEL
if [[ -n "$RESUME_RUN_DIR" ]]; then
  if [[ "$SCOPE" != gate20 ]]; then
    echo "Explicit resume directories are supported only for gate20" >&2
    exit 2
  fi
  RUN_TARGET=$RESUME_RUN_DIR
  CONTINUE_ARGS=(--cont)
fi

PROJECT_ROOT=/root/量化Agent实验
AIDER_ROOT=/opt/aider059
AIDER_PYTHON=/opt/conda-aider059/bin/python
VALIDATOR_PYTHON=/root/miniconda3/bin/python3
BENCHMARK_ROOT=/tmp/aider-benchmark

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
    '$AIDER_PYTHON' benchmark/benchmark.py '$RUN_TARGET' \
      ${CONTINUE_ARGS[*]} \
      --model openai/'$MODEL_ID' \
      --edit-format whole \
      --threads 1 \
      --tries 2 \
      --exercises-dir '$EXERCISES_NAME'
"

if [[ -n "$RESUME_RUN_DIR" ]]; then
  run_dir="$BENCHMARK_ROOT/$RESUME_RUN_DIR"
else
  run_dir=$(find "$BENCHMARK_ROOT" -mindepth 1 -maxdepth 1 -type d \
    -name "*--$LABEL" | sort | tail -n 1)
fi
if [[ -z "$run_dir" ]]; then
  echo "Run completed but no result directory was found" >&2
  exit 3
fi

"$VALIDATOR_PYTHON" "$PROJECT_ROOT/scripts/validate_aider_run.py" "$run_dir" \
  --exercise-dir "$EXERCISES_PATH" \
  --expected-count "$EXPECTED_COUNT" \
  --expected-model "openai/$MODEL_ID" \
  --expected-commit 7729974 \
  --expected-edit-format whole

mkdir -p "$PROJECT_ROOT/outputs/aider"
rsync -a "$run_dir/" "$PROJECT_ROOT/outputs/aider/$(basename "$run_dir")/"
echo "Results copied to $PROJECT_ROOT/outputs/aider/$(basename "$run_dir")"
