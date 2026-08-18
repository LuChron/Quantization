#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT=/root/量化Agent实验
BENCHMARK_ROOT=/tmp/aider-benchmark
FP16_LABEL=aider059-qwen25coder7b-fp16-full133
GPTQ_MODEL=/root/autodl-tmp/models/Qwen2.5-Coder-7B-Instruct-GPTQ-Int4
GPTQ_MODEL_ID=Qwen2.5-Coder-7B-Instruct-GPTQ-Int4
FP16_RUN_PID=${FP16_RUN_PID:?Set FP16_RUN_PID to the active full-133 runner PID}

echo "Waiting for FP16 full-133 runner PID $FP16_RUN_PID ..."
while kill -0 "$FP16_RUN_PID" 2>/dev/null; do
  sleep 30
done

fp16_run=$(find "$BENCHMARK_ROOT" -mindepth 1 -maxdepth 1 -type d \
  -name "*--$FP16_LABEL" | sort | tail -n 1)
fp16_count=$(find "$fp16_run" -name .aider.results.json | wc -l)
if [[ "$fp16_count" -ne 133 ]]; then
  echo "Refusing to continue: FP16 produced $fp16_count/133 result files" >&2
  exit 2
fi
echo "FP16 complete with 133 result files: $fp16_run"

mapfile -t server_pids < <(pgrep -f \
  "convcode_serve.py --model /root/autodl-tmp/models/Qwen2.5-Coder-7B-Instruct --fp16 --port 7777" || true)
if [[ "${#server_pids[@]}" -ne 1 ]]; then
  echo "Expected exactly one FP16 server, found ${#server_pids[@]}" >&2
  exit 3
fi
kill "${server_pids[0]}"
for _ in $(seq 1 60); do
  if ! kill -0 "${server_pids[0]}" 2>/dev/null; then
    break
  fi
  sleep 1
done
if kill -0 "${server_pids[0]}" 2>/dev/null; then
  echo "FP16 server did not terminate cleanly" >&2
  exit 4
fi

cd "$PROJECT_ROOT"
nohup /root/miniconda3/bin/python scripts/convcode_serve.py \
  --model "$GPTQ_MODEL" --port 7777 \
  > /root/serve_aider_full133_gptq_20260817.log 2>&1 &
gptq_server_pid=$!
echo "Started GPTQ server PID $gptq_server_pid"

ready=0
for _ in $(seq 1 120); do
  response=$(curl -fsS http://127.0.0.1:7777/v1/models 2>/dev/null || true)
  if [[ "$response" == *"\"id\":\"$GPTQ_MODEL_ID\""* ]]; then
    ready=1
    break
  fi
  sleep 2
done
if [[ "$ready" -ne 1 ]]; then
  echo "GPTQ server failed to become ready" >&2
  exit 5
fi

echo "GPTQ server ready; starting full 133 tasks"
bash scripts/run_aider_full133_gptq.sh
echo "FP16 and GPTQ full-133 runs completed"
