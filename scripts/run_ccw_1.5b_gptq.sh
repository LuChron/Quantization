#!/bin/bash
set -x
cd /root/量化Agent实验
PY=/root/venv-convcode/bin/python
OUT=outputs/convcodeworld/qwen25coder1.5b_gptq_turn0.jsonl
$PY scripts/gen_turn0.py --base_url http://127.0.0.1:7777/v1 \
  --model_name Qwen2.5-Coder-1.5B-Instruct-GPTQ-Int4 \
  --n_tasks 20 --temperature 0.0 --max_tokens 2048 \
  --save_path "$OUT"
$PY -m bigcodebench.sanitize --samples "$OUT" --calibrate
$PY scripts/eval_turn0.py --samples "${OUT/.jsonl/-sanitized-calibrated.jsonl}" --write_results
echo "=== DONE 1.5B GPTQ ConvCodeWorld ==="
