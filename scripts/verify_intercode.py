#!/usr/bin/env python3
"""Verify one InterCode-Bash environment with its reference action.

This script only checks that the container, task loader, action execution and
official scorer agree. It is not a model result and must not be included in
experimental accuracy.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INTERCODE_ROOT = PROJECT_ROOT / "benchmarks" / "intercode"
sys.path.insert(0, str(INTERCODE_ROOT))

from intercode.envs import BashEnv  # noqa: E402
from intercode.envs.bash.bash_env import IMAGE_TO_SETTINGS  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fs", type=int, choices=range(1, 5), default=1)
    parser.add_argument("--task-index", type=int, default=0)
    args = parser.parse_args()

    image_name = f"execquant-intercode-bash-fs{args.fs}"
    IMAGE_TO_SETTINGS[image_name] = "/bin/bash"
    data_path = INTERCODE_ROOT / "data" / "nl2bash" / f"nl2bash_fs_{args.fs}.json"

    env = BashEnv(image_name, data_path=str(data_path), verbose=False)
    try:
        env.reset(args.task_index)
        record = env.data_loader.get(args.task_index)
        gold = record["gold"]
        actions = [gold] if isinstance(gold, str) else gold
        for action in actions:
            env.step(action)
        _, reward, done, info = env.step("submit")
        print(f"fs={args.fs} task_index={args.task_index}")
        print(f"query={record['query']}")
        print(f"reward={reward} done={done} parts={info.get('reward')}")
        if reward != 1.0:
            raise SystemExit("Harness verification failed: reference action did not score 1.0")
    finally:
        env.close()


if __name__ == "__main__":
    main()
