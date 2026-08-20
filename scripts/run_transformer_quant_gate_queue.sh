#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
MODEL_PATH=/root/autodl-tmp/models/Qwen2.5-Coder-7B-Instruct
SERVICE_PYTHON=/root/venv-quant/bin/python
SERVICE_SCRIPT=$PROJECT_ROOT/scripts/convcode_serve.py
MATRIX_RUNNER=$PROJECT_ROOT/scripts/run_aider_matrix.sh
OUTPUT_ROOT=$PROJECT_ROOT/outputs/quant-gate-queue
BNB_FULL_LOG=$PROJECT_ROOT/outputs/aider/aider_full133_bnb_20260818.log
QUEUE_LOCK=/tmp/aider-quant-gate-queue.lock

mkdir -p "$OUTPUT_ROOT"
exec 9>"$QUEUE_LOCK"
if ! flock -n 9; then
  echo "Another quantization gate queue is already running" >&2
  exit 2
fi

PASSED_FILE=$OUTPUT_ROOT/passed.txt
FAILED_FILE=$OUTPUT_ROOT/failed.txt
: >"$PASSED_FILE"
: >"$FAILED_FILE"

service_pid=""
stop_service() {
  if [[ -n "$service_pid" ]] && kill -0 "$service_pid" 2>/dev/null; then
    kill "$service_pid"
    wait "$service_pid" 2>/dev/null || true
  fi
  service_pid=""
}
trap stop_service EXIT
trap 'stop_service; exit 130' INT TERM

wait_for_current_benchmark() {
  while pgrep -af '^/opt/conda-aider059/bin/python benchmark/benchmark.py' >/dev/null; do
    echo "[$(date --iso-8601=seconds)] waiting for the current Aider run"
    sleep 30
  done
}

wait_for_bnb_validation() {
  local attempt
  for attempt in $(seq 1 24); do
    if grep -Fq 'validated 133 tasks' "$BNB_FULL_LOG" 2>/dev/null; then
      return 0
    fi
    sleep 5
  done
  return 1
}

wait_for_service() {
  local model_id=$1
  local attempt
  for attempt in $(seq 1 180); do
    if ! kill -0 "$service_pid" 2>/dev/null; then
      return 1
    fi
    if curl -fsS http://127.0.0.1:7777/v1/models 2>/dev/null \
        | grep -Fq "\"id\":\"$model_id\""; then
      return 0
    fi
    sleep 5
  done
  return 1
}

smoke_service() {
  local model_id=$1
  local response_one response_two
  response_one=$(curl -fsS http://127.0.0.1:7777/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -d "{\"model\":\"$model_id\",\"messages\":[{\"role\":\"user\",\"content\":\"Reply with exactly QUANT_OK\"}],\"temperature\":0,\"max_tokens\":16}")
  response_two=$(curl -fsS http://127.0.0.1:7777/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -d "{\"model\":\"$model_id\",\"messages\":[{\"role\":\"user\",\"content\":\"Reply with exactly QUANT_OK\"}],\"temperature\":0,\"max_tokens\":16}")
  RESPONSE_ONE="$response_one" RESPONSE_TWO="$response_two" \
    EXPECTED_MODEL="$model_id" /root/miniconda3/bin/python - <<'PY'
import json
import os

one = json.loads(os.environ["RESPONSE_ONE"])
two = json.loads(os.environ["RESPONSE_TWO"])
expected_model = os.environ["EXPECTED_MODEL"]
assert one["model"] == expected_model, one
assert two["model"] == expected_model, two
content_one = one["choices"][0]["message"]["content"].strip()
content_two = two["choices"][0]["message"]["content"].strip()
assert content_one, one
assert content_two == content_one, (one, two)
PY
}

run_gate() {
  local slug=$1
  local model_id=$2
  shift 2
  local service_log=$OUTPUT_ROOT/service-${slug}.log
  local gate_log=$OUTPUT_ROOT/gate-${slug}.log

  echo "[$(date --iso-8601=seconds)] START $slug"
  stop_service
  env \
    PATH="/root/venv-quant/bin:/usr/local/cuda-12.8/bin:$PATH" \
    CUDA_HOME=/usr/local/cuda-12.8 \
    "$SERVICE_PYTHON" "$SERVICE_SCRIPT" \
    --model "$MODEL_PATH" \
    --served-model-name "$model_id" \
    --host 127.0.0.1 \
    --port 7777 \
    "$@" >"$service_log" 2>&1 &
  service_pid=$!

  if ! wait_for_service "$model_id"; then
    echo "$slug service_start_failed" >>"$FAILED_FILE"
    tail -n 80 "$service_log" || true
    stop_service
    return 0
  fi
  if ! smoke_service "$model_id"; then
    echo "$slug deterministic_smoke_failed" >>"$FAILED_FILE"
    tail -n 80 "$service_log" || true
    stop_service
    return 0
  fi
  if ! "$MATRIX_RUNNER" gate20 "$model_id" "$slug" >"$gate_log" 2>&1; then
    echo "$slug gate20_failed" >>"$FAILED_FILE"
    tail -n 120 "$gate_log" || true
    stop_service
    return 0
  fi

  echo "$slug" >>"$PASSED_FILE"
  echo "[$(date --iso-8601=seconds)] PASS $slug"
  stop_service
  sleep 5
}

echo "[$(date --iso-8601=seconds)] queue created; waiting for BNB full133"
wait_for_current_benchmark
if ! wait_for_bnb_validation; then
  echo "BNB full133 did not finish with a successful validation; queue stopped" >&2
  exit 3
fi

# Stop the BNB service only after its full run and validator have completed.
pkill -f '^/root/venv-bnb/bin/python /root/量化Agent实验/scripts/convcode_serve.py' 2>/dev/null || true
sleep 5

# Weight quantization configurations from the APR paper.
run_gate hqq4-m Qwen2.5-Coder-7B-Instruct-HQQ4-M --hqq-bits 4
run_gate quanto4-m Qwen2.5-Coder-7B-Instruct-Quanto4-M --quanto-bits 4
run_gate hqq3-m Qwen2.5-Coder-7B-Instruct-HQQ3-M --hqq-bits 3
run_gate hqq8-m Qwen2.5-Coder-7B-Instruct-HQQ8-M --hqq-bits 8
run_gate quanto8-m Qwen2.5-Coder-7B-Instruct-Quanto8-M --quanto-bits 8

# KV-only configurations: weights remain FP16.
run_gate hqq2-kv Qwen2.5-Coder-7B-Instruct-HQQ2-KV --fp16 --kv-backend hqq --kv-bits 2
run_gate hqq4-kv Qwen2.5-Coder-7B-Instruct-HQQ4-KV --fp16 --kv-backend hqq --kv-bits 4
run_gate hqq8-kv Qwen2.5-Coder-7B-Instruct-HQQ8-KV --fp16 --kv-backend hqq --kv-bits 8
run_gate quanto2-kv Qwen2.5-Coder-7B-Instruct-Quanto2-KV --fp16 --kv-backend quanto --kv-bits 2
run_gate quanto4-kv Qwen2.5-Coder-7B-Instruct-Quanto4-KV --fp16 --kv-backend quanto --kv-bits 4

echo "[$(date --iso-8601=seconds)] gate queue complete"
echo "Passed:"
cat "$PASSED_FILE"
echo "Failed:"
cat "$FAILED_FILE"
