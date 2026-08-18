"""Turn-0 code generation for ConvCodeWorld (BigCodeBench-Instruct subset).

Replicates the exact request ``bigcodebench``'s ``OpenAIChatDecoder`` sends
(see ``bigcodebench/gen/util/openai_request.py`` + ``model.py``), but talks to
our local GPTQModel thin server instead of importing ``bigcodebench.model``
(which would drag in torch/transformers/vllm).

Output is the jsonl that ``bigcodebench.sanitize`` / ``bigcodebench.evaluate``
expect: one ``{"task_id": ..., "solution": ...}`` per line.

Usage::

    .venv-convcode/bin/python scripts/gen_turn0.py \
        --base_url http://127.0.0.1:7777/v1 \
        --n_tasks 20 --temperature 0.0 \
        --save_path outputs/convcodeworld/qwen25coder7b_gptq_turn0.jsonl
"""

from __future__ import annotations

import argparse
import json
import os

import openai
from tqdm import tqdm

SYSTEM_MSG = "You are a helpful assistant good at coding."
USER_TEMPLATE = (
    "Please generate self-contained code to complete the following problem:"
    "\n```python\n{prompt}\n```"
)


def make_model_name(model_path: str) -> str:
    return model_path.rstrip("/").split("/")[-1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base_url", default="http://127.0.0.1:7777/v1")
    parser.add_argument("--model_name", default=None,
                        help="Model id reported to the server; defaults to path basename.")
    parser.add_argument("--n_tasks", type=int, default=20)
    parser.add_argument("--id_range", nargs=2, type=int, default=None,
                        help="[low, high) task index range; overrides --n_tasks.")
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--max_tokens", type=int, default=2048)
    parser.add_argument("--save_path", required=True)
    args = parser.parse_args()

    from bigcodebench.data import get_bigcodebench, write_jsonl

    dataset = get_bigcodebench()  # {task_id: {...}}
    task_ids = sorted(dataset.keys(), key=lambda x: int(x.split("/")[1]))

    if args.id_range is not None:
        low, high = args.id_range
        task_ids = [t for t in task_ids if low <= int(t.split("/")[1]) < high]
    else:
        task_ids = task_ids[: args.n_tasks]

    print(f"[gen] generating {len(task_ids)} tasks via {args.base_url}", flush=True)

    client = openai.OpenAI(base_url=args.base_url, api_key="EMPTY")
    model_name = args.model_name or "Qwen2.5-Coder-7B-Instruct-GPTQ-Int4"

    os.makedirs(os.path.dirname(args.save_path), exist_ok=True)
    # start clean (no resume for a small fixed gate)
    if os.path.exists(args.save_path):
        os.remove(args.save_path)

    for task_id in tqdm(task_ids, desc="Turn-0"):
        prompt = dataset[task_id]["instruct_prompt"].strip()
        user_msg = USER_TEMPLATE.format(prompt=prompt)
        resp = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": SYSTEM_MSG},
                {"role": "user", "content": user_msg},
            ],
            max_tokens=args.max_tokens,
            temperature=args.temperature,
            n=1,
            response_format={"type": "text"},
        )
        solution = resp.choices[0].message.content
        write_jsonl(args.save_path, [{"task_id": task_id, "solution": solution}],
                    append=True)

    print(f"[gen] wrote {args.save_path}", flush=True)


if __name__ == "__main__":
    main()
