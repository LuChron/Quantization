#!/bin/bash
set -x
cd /root/量化Agent实验
PY=/root/venv-convcode/bin/python
OUT=outputs/convcodeworld/qwen25coder3b_gptq_turn0.jsonl
echo "=== [1/3] gen_turn0 (3B GPTQ) ==="
$PY scripts/gen_turn0.py --base_url http://127.0.0.1:7777/v1 \
  --model_name Qwen2.5-Coder-3B-Instruct-GPTQ-Int4 \
  --n_tasks 20 --temperature 0.0 --max_tokens 2048 \
  --save_path "$OUT"
echo "=== [2/3] sanitize --calibrate ==="
$PY -m bigcodebench.sanitize --samples "$OUT" --calibrate
echo "=== [3/3] eval_turn0 ==="
$PY scripts/eval_turn0.py --samples "${OUT/.jsonl/-sanitized-calibrated.jsonl}" --write_results
echo "=== DONE 3B GPTQ ConvCodeWorld ==="
