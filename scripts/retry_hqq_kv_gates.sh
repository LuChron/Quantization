#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
MODEL_PATH=/root/autodl-tmp/models/Qwen2.5-Coder-7B-Instruct
SERVICE_PYTHON=/root/venv-quant/bin/python
SERVICE_SCRIPT=$PROJECT_ROOT/scripts/convcode_serve.py
MATRIX_RUNNER=$PROJECT_ROOT/scripts/run_aider_matrix.sh
OUTPUT_ROOT=$PROJECT_ROOT/outputs/quant-gate-queue
PASSED_FILE=$OUTPUT_ROOT/passed.txt
FAILED_FILE=$OUTPUT_ROOT/failed.txt
RETRY_LOG=$OUTPUT_ROOT/hqq-kv-retry.log
RETRY_MARKER=$OUTPUT_ROOT/hqq-kv-retry.complete
QUEUE_LOCK=/tmp/aider-hqq-kv-retry.lock

mkdir -p "$OUTPUT_ROOT"
rm -f "$RETRY_MARKER"
exec 9>"$QUEUE_LOCK"
if ! flock -n 9; then
  echo "Another HQQ KV retry queue is already running" >&2
  exit 2
fi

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

wait_for_main_gate_queue() {
  while pgrep -af '^bash /root/量化Agent实验/scripts/run_transformer_quant_gate_queue.sh$' >/dev/null; do
    echo "[$(date --iso-8601=seconds)] waiting for main gate queue"
    sleep 30
  done
  grep -Fq 'gate queue complete' "$OUTPUT_ROOT/queue.log"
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

run_retry() {
  local slug=$1
  local model_id=$2
  local bits=$3
  local resume_run_dir=${4:-}
  local service_log=$OUTPUT_ROOT/service-${slug}-retry.log
  local gate_log=$OUTPUT_ROOT/gate-${slug}-retry.log

  echo "[$(date --iso-8601=seconds)] RETRY $slug"
  stop_service
  env \
    PATH="/root/venv-quant/bin:/usr/local/cuda-12.8/bin:$PATH" \
    CUDA_HOME=/usr/local/cuda-12.8 \
    "$SERVICE_PYTHON" "$SERVICE_SCRIPT" \
    --model "$MODEL_PATH" \
    --served-model-name "$model_id" \
    --host 127.0.0.1 \
    --port 7777 \
    --fp16 --kv-backend hqq --kv-bits "$bits" >"$service_log" 2>&1 &
  service_pid=$!

  if ! wait_for_service "$model_id" || ! smoke_service "$model_id"; then
    echo "$slug retry_service_or_smoke_failed" >>"$FAILED_FILE"
    stop_service
    return 1
  fi
  local matrix_args=(gate20 "$model_id" "$slug")
  if [[ -n "$resume_run_dir" ]]; then
    matrix_args+=("$resume_run_dir")
  fi
  if ! "$MATRIX_RUNNER" "${matrix_args[@]}" >"$gate_log" 2>&1; then
    echo "$slug retry_gate20_failed" >>"$FAILED_FILE"
    stop_service
    return 1
  fi

  grep -v -E "^${slug} " "$FAILED_FILE" >"${FAILED_FILE}.tmp" || true
  mv "${FAILED_FILE}.tmp" "$FAILED_FILE"
  grep -Fxq "$slug" "$PASSED_FILE" || echo "$slug" >>"$PASSED_FILE"
  echo "[$(date --iso-8601=seconds)] PASS $slug retry"
  stop_service
  sleep 5
}

echo "[$(date --iso-8601=seconds)] HQQ KV retry queue created"
wait_for_main_gate_queue

status=0
if grep -Fxq hqq4-kv "$PASSED_FILE"; then
  echo "[$(date --iso-8601=seconds)] SKIP hqq4-kv: already passed"
else
  run_retry hqq4-kv Qwen2.5-Coder-7B-Instruct-HQQ4-KV 4 || status=1
fi

if grep -Fxq hqq8-kv "$PASSED_FILE"; then
  echo "[$(date --iso-8601=seconds)] SKIP hqq8-kv: already passed"
else
  hqq8_resume_path=$(find /tmp/aider-benchmark -mindepth 1 -maxdepth 1 -type d \
    -name '*--aider059-qwen25coder7b-hqq8-kv-gate20-seed42' | sort | tail -n 1)
  hqq8_resume_dir=""
  if [[ -n "$hqq8_resume_path" ]]; then
    hqq8_result_count=$(find "$hqq8_resume_path" -type f -name '.aider.results.json' | wc -l)
    if [[ "$hqq8_result_count" -gt 0 && "$hqq8_result_count" -lt 20 ]]; then
      hqq8_resume_dir=$(basename "$hqq8_resume_path")
      echo "[$(date --iso-8601=seconds)] RESUME hqq8-kv from $hqq8_result_count/20 in $hqq8_resume_dir"
    fi
  fi
  run_retry hqq8-kv Qwen2.5-Coder-7B-Instruct-HQQ8-KV 8 "$hqq8_resume_dir" || status=1
fi

if [[ "$status" -eq 0 ]]; then
  echo "retry complete" >"$RETRY_MARKER"
  echo "[$(date --iso-8601=seconds)] HQQ KV retry complete"
else
  echo "retry failed" >"$RETRY_MARKER"
  echo "[$(date --iso-8601=seconds)] HQQ KV retry failed" >&2
  exit 3
fi
