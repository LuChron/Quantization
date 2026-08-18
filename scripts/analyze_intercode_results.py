#!/usr/bin/env python3
"""Summarize an InterCode-Python local evaluation JSON."""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    result_path = Path(args.result)
    records = json.loads(result_path.read_text())
    if not records:
        raise SystemExit("result file contains no tasks")

    first_turn_solved = 0
    final_solved = 0
    recovered = 0
    partial = 0
    turns: list[int] = []
    total_outputs = 0
    format_repairs = 0
    submissions = 0
    execution_errors = 0
    input_tokens = 0
    output_tokens = 0

    for record in records.values():
        history = record["turn_history"]
        rewards = history["rewards"]
        turns.append(len(rewards))
        total_outputs += len(rewards)
        format_repairs += sum(bool(value) for value in history["format_repairs"])
        submissions += sum(
            value is not None for value in history.get("submitted_functions", [])
        )
        input_tokens += sum(history.get("input_tokens", []))
        output_tokens += sum(history.get("output_tokens", []))
        execution_errors += sum(
            str(observation).startswith("Error executing action:")
            for observation in history["observations"]
        )

        first_success = rewards[0] == 1.0
        any_success = max(rewards, default=0.0) == 1.0
        first_turn_solved += first_success
        final_solved += any_success
        recovered += any_success and not first_success
        partial += 0.0 < max(rewards, default=0.0) < 1.0

    task_count = len(records)
    initially_failed = task_count - first_turn_solved
    summary = {
        "source": str(result_path),
        "task_count": task_count,
        "turn0_solved": first_turn_solved,
        "turn0_pass_at_1": first_turn_solved / task_count,
        "final_solved": final_solved,
        "final_success_rate": final_solved / task_count,
        "recovered_after_feedback": recovered,
        "recovery_rate_among_initial_failures": (
            recovered / initially_failed if initially_failed else 0.0
        ),
        "partial_credit_tasks": partial,
        "average_turns": statistics.mean(turns),
        "total_model_outputs": total_outputs,
        "format_repairs": format_repairs,
        "format_repair_rate": format_repairs / total_outputs,
        "submitted_functions": submissions,
        "execution_errors": execution_errors,
        "input_tokens": input_tokens or None,
        "output_tokens": output_tokens or None,
    }

    rendered = json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
    print(rendered, end="")
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered)


if __name__ == "__main__":
    main()
