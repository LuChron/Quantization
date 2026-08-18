#!/usr/bin/env python3
"""Paired comparison of two Aider benchmark result directories."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def load_run(run_dir: Path) -> dict[str, dict]:
    rows = {}
    for path in sorted(run_dir.glob("*/.aider.results.json")):
        row = json.loads(path.read_text())
        rows[row["testcase"]] = row
    if not rows:
        raise SystemExit(f"No result files found under {run_dir}")
    return rows


def exact_mcnemar_p(left_only: int, right_only: int) -> float:
    """Two-sided exact McNemar p-value under Binomial(n, 0.5)."""
    n = left_only + right_only
    if n == 0:
        return 1.0
    k = min(left_only, right_only)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / (2**n)
    return min(1.0, 2 * tail)


def status(row: dict, attempt: int) -> bool:
    outcomes = row["tests_outcomes"]
    if attempt == 1:
        return bool(outcomes[0])
    return any(outcomes)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    parser.add_argument("--left-name", default="left")
    parser.add_argument("--right-name", default="right")
    args = parser.parse_args()

    left = load_run(args.left)
    right = load_run(args.right)
    if left.keys() != right.keys():
        missing_left = sorted(right.keys() - left.keys())
        missing_right = sorted(left.keys() - right.keys())
        raise SystemExit(
            f"Task sets differ; missing from left={missing_left}, "
            f"missing from right={missing_right}"
        )

    tasks = sorted(left)
    print(f"paired_tasks: {len(tasks)}")
    for attempt in (1, 2):
        lpass = sum(status(left[t], attempt) for t in tasks)
        rpass = sum(status(right[t], attempt) for t in tasks)
        lonly = [t for t in tasks if status(left[t], attempt) and not status(right[t], attempt)]
        ronly = [t for t in tasks if status(right[t], attempt) and not status(left[t], attempt)]
        print(f"attempt_{attempt}:")
        print(f"  {args.left_name}: {lpass}/{len(tasks)} ({lpass / len(tasks):.1%})")
        print(f"  {args.right_name}: {rpass}/{len(tasks)} ({rpass / len(tasks):.1%})")
        print(f"  {args.left_name}_only: {lonly}")
        print(f"  {args.right_name}_only: {ronly}")
        print(f"  exact_mcnemar_p: {exact_mcnemar_p(len(lonly), len(ronly)):.6g}")


if __name__ == "__main__":
    main()
