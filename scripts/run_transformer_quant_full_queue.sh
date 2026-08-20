#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
MODEL_PATH=/root/autodl-tmp/models/Qwen2.5-Coder-7B-Instruct
SERVICE_PYTHON=/root/venv-quant/bin/python
SERVICE_SCRIPT=$PROJECT_ROOT/scripts/convcode_serve.py
MATRIX_RUNNER=$PROJECT_ROOT/scripts/run_aider_matrix.sh
GATE_OUTPUT=$PROJECT_ROOT/outputs/quant-gate-queue
GATE_QUEUE_LOG=$GATE_OUTPUT/queue.log
RETRY_MARKER=$GATE_OUTPUT/hqq-kv-retry.complete
OUTPUT_ROOT=$PROJECT_ROOT/outputs/quant-full-queue
QUEUE_LOCK=/tmp/aider-quant-full-queue.lock

mkdir -p "$OUTPUT_ROOT"
exec 9>"$QUEUE_LOCK"
if ! flock -n 9; then
  echo "Another quantization full queue is already running" >&2
  exit 2
fi

COMPLETED_FILE=$OUTPUT_ROOT/completed.txt
FAILED_FILE=$OUTPUT_ROOT/failed.txt
: >"$COMPLETED_FILE"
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

wait_for_gate_queue() {
  while pgrep -af '^bash /root/量化Agent实验/scripts/run_transformer_quant_gate_queue.sh$' >/dev/null; do
    echo "[$(date --iso-8601=seconds)] waiting for the gate queue"
    sleep 30
  done
  grep -Fq 'gate queue complete' "$GATE_QUEUE_LOG"
}

wait_for_hqq_kv_retry() {
  while pgrep -af '^bash /root/量化Agent实验/scripts/retry_hqq_kv_gates.sh$' >/dev/null; do
    echo "[$(date --iso-8601=seconds)] waiting for HQQ KV gate retries"
    sleep 30
  done
  [[ -f "$RETRY_MARKER" ]] && grep -Fq 'retry complete' "$RETRY_MARKER"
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

run_full_if_passed() {
  local slug=$1
  local model_id=$2
  shift 2
  local service_log=$OUTPUT_ROOT/service-${slug}.log
  local full_log=$OUTPUT_ROOT/full-${slug}.log

  if ! grep -Fxq "$slug" "$GATE_OUTPUT/passed.txt"; then
    echo "[$(date --iso-8601=seconds)] SKIP $slug: gate did not pass"
    return 0
  fi

  echo "[$(date --iso-8601=seconds)] START $slug full133"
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
  if ! "$MATRIX_RUNNER" full133 "$model_id" "$slug" >"$full_log" 2>&1; then
    echo "$slug full133_failed" >>"$FAILED_FILE"
    tail -n 120 "$full_log" || true
    stop_service
    return 0
  fi

  echo "$slug" >>"$COMPLETED_FILE"
  echo "[$(date --iso-8601=seconds)] COMPLETE $slug full133"
  stop_service
  sleep 5
}

echo "[$(date --iso-8601=seconds)] full queue created"
if ! wait_for_gate_queue; then
  echo "Gate queue did not complete successfully; full queue stopped" >&2
  exit 3
fi
if ! wait_for_hqq_kv_retry; then
  echo "HQQ KV gate retries did not complete successfully; full queue stopped" >&2
  exit 4
fi

run_full_if_passed hqq4-m Qwen2.5-Coder-7B-Instruct-HQQ4-M --hqq-bits 4
run_full_if_passed quanto4-m Qwen2.5-Coder-7B-Instruct-Quanto4-M --quanto-bits 4
run_full_if_passed hqq3-m Qwen2.5-Coder-7B-Instruct-HQQ3-M --hqq-bits 3
run_full_if_passed hqq8-m Qwen2.5-Coder-7B-Instruct-HQQ8-M --hqq-bits 8
run_full_if_passed quanto8-m Qwen2.5-Coder-7B-Instruct-Quanto8-M --quanto-bits 8
run_full_if_passed hqq2-kv Qwen2.5-Coder-7B-Instruct-HQQ2-KV --fp16 --kv-backend hqq --kv-bits 2
run_full_if_passed hqq4-kv Qwen2.5-Coder-7B-Instruct-HQQ4-KV --fp16 --kv-backend hqq --kv-bits 4
run_full_if_passed hqq8-kv Qwen2.5-Coder-7B-Instruct-HQQ8-KV --fp16 --kv-backend hqq --kv-bits 8
run_full_if_passed quanto2-kv Qwen2.5-Coder-7B-Instruct-Quanto2-KV --fp16 --kv-backend quanto --kv-bits 2
run_full_if_passed quanto4-kv Qwen2.5-Coder-7B-Instruct-Quanto4-KV --fp16 --kv-backend quanto --kv-bits 4

echo "[$(date --iso-8601=seconds)] full queue complete"
echo "Completed:"
cat "$COMPLETED_FILE"
echo "Failed:"
cat "$FAILED_FILE"
