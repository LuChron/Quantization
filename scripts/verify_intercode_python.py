#!/usr/bin/env python3
"""Verify one InterCode-Python (MBPP) environment with its gold function.

Same idea as ``verify_intercode.py`` for Bash: submit the reference (gold)
function directly and confirm the official scorer returns reward == 1.0. This
only checks that container + execution + scoring agree; it is not a model
result and must not be included in experimental accuracy.

Prerequisite: build the project Dockerfile from the InterCode repository root.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INTERCODE_ROOT = PROJECT_ROOT / "benchmarks" / "intercode"
if str(INTERCODE_ROOT) not in sys.path:
    sys.path.insert(0, str(INTERCODE_ROOT))

from intercode.envs import PythonEnv  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--task-index", type=int, default=0)
    parser.add_argument("--task-indices", default=None,
                        help="comma-separated indices; overrides --task-index")
    parser.add_argument("--manifest", default=None,
                        help="InterCode-Python task manifest; highest priority")
    parser.add_argument(
        "--data_path",
        default=str(INTERCODE_ROOT / "data" / "python" / "mbpp" / "ic_mbpp.json"),
    )
    parser.add_argument("--image_name", default="intercode-python")
    args = parser.parse_args()

    if args.manifest:
        manifest = json.loads(Path(args.manifest).read_text())
        if manifest.get("benchmark") != "InterCode-Python":
            raise SystemExit("manifest is not for InterCode-Python")
        indices = [int(task["task_index"]) for task in manifest["tasks"]]
    elif args.task_indices:
        indices = [int(item.strip()) for item in args.task_indices.split(",")]
    else:
        indices = [args.task_index]

    # is_agent=True avoids the interactive multiline-input path in exec_action.
    env = PythonEnv(args.image_name, data_path=args.data_path, is_agent=True)
    checked = 0
    try:
        total = len(env.data_loader)
        for task_index in indices:
            if task_index < 0 or task_index >= total:
                raise SystemExit(f"task index {task_index} is outside [0, {total})")
            env.reset(task_index)
            record = env.data_loader.get(task_index)
            gold = record["gold"]
            m = re.search(r"def\s+(\w+)\s*\(", gold)
            if not m:
                raise SystemExit(
                    f"gold for task {task_index} has no function definition"
                )
            func_name = m.group(1)

            env.step(gold)
            _, reward, _, info = env.step("submit " + func_name)
            print(
                f"[gold-check] task={task_index} function={func_name} "
                f"reward={reward}",
                flush=True,
            )
            if reward != 1.0:
                print(f"info={info}")
                raise SystemExit(
                    "Harness verification failed: gold function did not score 1.0"
                )
            checked += 1
    finally:
        env.close()

    print(f"gold verification passed: {checked}/{checked}")


if __name__ == "__main__":
    main()
