#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
FULL_QUEUE_LOG=$PROJECT_ROOT/outputs/quant-full-queue/queue.log
MATRIX_RUNNER=$PROJECT_ROOT/scripts/run_aider_matrix.sh
LLAMA_SERVER=/opt/llama.cpp/build-cuda/bin/llama-server
GGUF_MODEL=/root/autodl-tmp/models/Qwen2.5-Coder-7B-Instruct-GGUF/qwen2.5-coder-7b-instruct-q4_k_m.gguf
GGUF_SHA256=509287f78cb4d4cf6b3843734733b914b2c158e43e22a7f4bf5e963800894d3c
MODEL_ID=Qwen2.5-Coder-7B-Instruct-GGUF-Q4_K_M
OUTPUT_ROOT=$PROJECT_ROOT/outputs/gguf
QUEUE_LOCK=/tmp/aider-gguf-queue.lock

mkdir -p "$OUTPUT_ROOT"
exec 9>"$QUEUE_LOCK"
if ! flock -n 9; then
  echo "Another GGUF queue is already running" >&2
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

while pgrep -af '^bash /root/量化Agent实验/scripts/run_transformer_quant_full_queue.sh$' >/dev/null; do
  echo "[$(date --iso-8601=seconds)] waiting for the transformer full queue"
  sleep 30
done
if ! grep -Fq 'full queue complete' "$FULL_QUEUE_LOG"; then
  echo "Transformer full queue did not complete successfully; GGUF queue stopped" >&2
  exit 3
fi

if [[ ! -x "$LLAMA_SERVER" ]]; then
  echo "Missing llama-server binary: $LLAMA_SERVER" >&2
  exit 4
fi
echo "$GGUF_SHA256  $GGUF_MODEL" | sha256sum --check --status

"$LLAMA_SERVER" \
  --model "$GGUF_MODEL" \
  --alias "$MODEL_ID" \
  --host 127.0.0.1 \
  --port 7777 \
  --ctx-size 32768 \
  --n-gpu-layers all \
  --parallel 1 \
  --jinja >"$OUTPUT_ROOT/service.log" 2>&1 &
service_pid=$!

for attempt in $(seq 1 180); do
  if ! kill -0 "$service_pid" 2>/dev/null; then
    tail -n 120 "$OUTPUT_ROOT/service.log" || true
    exit 5
  fi
  if curl -fsS http://127.0.0.1:7777/v1/models 2>/dev/null \
      | grep -Fq "\"id\":\"$MODEL_ID\""; then
    break
  fi
  if [[ "$attempt" -eq 180 ]]; then
    echo "Timed out waiting for llama-server" >&2
    exit 5
  fi
  sleep 5
done

response=$(curl -fsS http://127.0.0.1:7777/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d "{\"model\":\"$MODEL_ID\",\"messages\":[{\"role\":\"user\",\"content\":\"Reply with exactly GGUF_OK\"}],\"temperature\":0,\"max_tokens\":16}")
RESPONSE_JSON="$response" /root/miniconda3/bin/python - <<'PY'
import json
import os

data = json.loads(os.environ["RESPONSE_JSON"])
assert data["choices"][0]["message"]["content"].strip() == "GGUF_OK", data
PY

"$MATRIX_RUNNER" gate20 "$MODEL_ID" gguf-q4-k-m >"$OUTPUT_ROOT/gate20.log" 2>&1
"$MATRIX_RUNNER" full133 "$MODEL_ID" gguf-q4-k-m >"$OUTPUT_ROOT/full133.log" 2>&1

echo "[$(date --iso-8601=seconds)] GGUF gate20 and full133 complete"
