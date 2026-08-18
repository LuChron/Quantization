#!/usr/bin/env python3
"""Run a local (quantized) model through InterCode-Python (MBPP).

Prerequisites
-------------
1. Build the execution image (once)::

       cd benchmarks/intercode
       docker build -t intercode-python -f docker/python.Dockerfile .

2. Run from the conda env that has ``torch`` + ``transformers`` + the
   quantization backend for your chosen weights (auto-gptq / autoawq /
   bitsandbytes).

Example (20-task pilot, 4-bit GPTQ)::

    python scripts/run_local_eval.py \
        --model_path ../论文复现/Quantize_with_Confidence_Code_Generation/models/Qwen2.5-Coder-7B-Instruct-GPTQ-Int4 \
        --num_tasks 20 --seed 20260814

The output JSON mirrors ``eval_n_turn.py``'s log format (one entry per task,
``max_reward == 1.0`` means the task was solved).
"""

from __future__ import annotations

import argparse
import ast
import json
import random
import sys
import time
from pathlib import Path

import torch

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INTERCODE_ROOT = PROJECT_ROOT / "benchmarks" / "intercode"
for p in (str(INTERCODE_ROOT), str(PROJECT_ROOT / "scripts")):
    if p not in sys.path:
        sys.path.insert(0, p)

from intercode.envs import AGENT_OBS, PythonEnv  # noqa: E402
from local_policy import LocalTransformersPolicy  # noqa: E402


def top_level_function_names(code: str) -> list[str]:
    """Return functions actually defined by a syntactically valid action."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []
    return [
        node.name
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model_path", required=True, help="path to local model dir")
    parser.add_argument(
        "--data_path",
        default=str(INTERCODE_ROOT / "data" / "python" / "mbpp" / "ic_mbpp.json"),
    )
    parser.add_argument("--image_name", default="intercode-python")
    parser.add_argument("--template", default="function", help="PROMPT_MAP key")
    parser.add_argument("--max_turns", type=int, default=10)
    parser.add_argument("--max_new_tokens", type=int, default=512)
    parser.add_argument("--repetition_penalty", type=float, default=1.1)
    parser.add_argument("--num_tasks", type=int, default=None,
                        help="run a seeded random subset of this size")
    parser.add_argument("--task_indices", type=str, default=None,
                        help="comma-separated explicit indices (overrides --num_tasks)")
    parser.add_argument("--manifest", type=str, default=None,
                        help="fixed task manifest (overrides --task_indices/--num_tasks)")
    parser.add_argument("--seed", type=int, default=20260814)
    parser.add_argument("--output",
                        default=str(PROJECT_ROOT / "outputs" / "local_eval_python.json"))
    args = parser.parse_args()

    model_path = Path(args.model_path).expanduser().resolve()
    if not model_path.is_dir():
        raise FileNotFoundError(f"local model directory does not exist: {model_path}")
    data_path = Path(args.data_path).expanduser().resolve()
    if not data_path.is_file():
        raise FileNotFoundError(f"benchmark data file does not exist: {data_path}")
    args.model_path = str(model_path)
    args.data_path = str(data_path)
    if args.manifest:
        manifest_path = Path(args.manifest).expanduser().resolve()
        if not manifest_path.is_file():
            raise FileNotFoundError(f"manifest does not exist: {manifest_path}")
        args.manifest = str(manifest_path)

    run_started = time.perf_counter()
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()

    env = PythonEnv(args.image_name, data_path=args.data_path, is_agent=True)
    policy = LocalTransformersPolicy(
        language="python",
        setting="Python 3 Interpreter",
        template=args.template,
        model_path=args.model_path,
        max_new_tokens=args.max_new_tokens,
        repetition_penalty=args.repetition_penalty,
    )

    total = len(env.data_loader)
    if args.manifest:
        manifest = json.loads(Path(args.manifest).read_text())
        if manifest.get("benchmark") != "InterCode-Python":
            raise ValueError("manifest is not for InterCode-Python")
        indices = [int(task["task_index"]) for task in manifest["tasks"]]
    elif args.task_indices:
        indices = [int(x) for x in args.task_indices.split(",")]
    elif args.num_tasks is not None:
        rng = random.Random(args.seed)
        indices = sorted(rng.sample(range(total), args.num_tasks))
    else:
        indices = list(range(total))

    if not indices:
        raise ValueError("no task indices selected")
    if len(indices) != len(set(indices)):
        raise ValueError("task indices contain duplicates")
    invalid = [idx for idx in indices if idx < 0 or idx >= total]
    if invalid:
        raise ValueError(f"task indices outside [0, {total}): {invalid}")

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    log: dict = {}
    try:
        for idx in indices:
            env.reset(idx)
            policy.reset()
            observation, reward = None, None
            turn_history = {
                "raw_outputs": [],
                "actions": [],
                "submitted_functions": [],
                "format_repairs": [],
                "input_tokens": [],
                "output_tokens": [],
                "observations": [],
                "rewards": [],
            }
            task_started = time.perf_counter()

            for _ in range(args.max_turns):
                submitted_function = None
                action, is_code = policy.forward(
                    env.query, observation, reward, env.get_available_actions()
                )
                if not is_code:
                    reward = 0
                    observation = policy.template.get_retry_msg()
                else:
                    function_names = top_level_function_names(action)
                    if function_names:
                        observation, reward, _, info = env.step(action)
                        execution_error = (
                            "error" in observation and bool(observation["error"])
                        )
                        if not execution_error:
                            submitted_function = function_names[-1]
                            _, reward, _, info = env.step(
                                "submit " + submitted_function
                            )
                        if reward != 1 and any(
                            len(v["error"]) > 0
                            for v in info.get(AGENT_OBS, {}).values()
                        ):
                            observation = "Test case did not pass. Please try again."
                    else:
                        observation, reward, _, info = env.step(action)

                turn_history["raw_outputs"].append(policy.last_raw_output)
                turn_history["actions"].append(action)
                turn_history["submitted_functions"].append(submitted_function)
                turn_history["format_repairs"].append(
                    policy.last_format_repaired
                )
                turn_history["input_tokens"].append(policy.last_input_tokens)
                turn_history["output_tokens"].append(policy.last_output_tokens)
                turn_history["observations"].append(str(observation))
                turn_history["rewards"].append(reward)

                if reward == 1:
                    break

            max_reward = max(turn_history["rewards"]) if turn_history["rewards"] else 0.0
            log[str(idx)] = {
                "task_id": idx,
                "query": env.query,
                "turn_history": turn_history,
                "summary": {
                    "max_reward": max_reward,
                    "turns_taken": len(turn_history["rewards"]),
                    "turns_max": args.max_turns,
                    "elapsed_seconds": time.perf_counter() - task_started,
                },
            }
            out.write_text(json.dumps(log, indent=2) + "\n")
            print(
                f"[{idx}] max_reward={max_reward} "
                f"turns={len(turn_history['rewards'])}",
                flush=True,
            )
    finally:
        env.close()
        out.write_text(json.dumps(log, indent=2) + "\n")
        run_metadata = {
            "model_path": str(Path(args.model_path).resolve()),
            "data_path": str(Path(args.data_path).resolve()),
            "manifest": str(Path(args.manifest).resolve()) if args.manifest else None,
            "selected_indices": indices,
            "completed_tasks": len(log),
            "max_turns": args.max_turns,
            "max_new_tokens": args.max_new_tokens,
            "do_sample": False,
            "repetition_penalty": args.repetition_penalty,
            "seed": args.seed,
            "elapsed_seconds": time.perf_counter() - run_started,
            "peak_cuda_memory_bytes": (
                int(torch.cuda.max_memory_allocated())
                if torch.cuda.is_available()
                else None
            ),
        }
        out.with_name(out.stem + "_run.json").write_text(
            json.dumps(run_metadata, indent=2) + "\n"
        )

    n = len(log)
    solved = sum(1 for v in log.values() if v["summary"]["max_reward"] == 1.0)
    print(
        f"done: {n} tasks, solved={solved}, success_rate={solved / n:.4f}",
        flush=True,
    )


if __name__ == "__main__":
    main()
