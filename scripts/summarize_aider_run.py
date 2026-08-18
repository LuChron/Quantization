#!/usr/bin/env python3
"""Summarize one Aider benchmark run from per-task result files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_run(run_dir: Path) -> list[dict]:
    files = sorted(run_dir.glob("*/.aider.results.json"))
    if not files:
        raise SystemExit(f"No .aider.results.json files found under {run_dir}")
    return [json.loads(path.read_text()) for path in files]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    rows = load_run(args.run_dir)
    models = sorted({row["model"] for row in rows})
    commits = sorted({row["commit_hash"] for row in rows})
    formats = sorted({row["edit_format"] for row in rows})
    pass1 = sum(bool(row["tests_outcomes"][0]) for row in rows)
    pass2 = sum(any(row["tests_outcomes"]) for row in rows)

    summary = {
        "run_dir": str(args.run_dir.resolve()),
        "tasks": len(rows),
        "models": models,
        "edit_formats": formats,
        "aider_commits": commits,
        "pass_at_1": pass1,
        "pass_at_1_rate": pass1 / len(rows),
        "pass_at_2": pass2,
        "pass_at_2_rate": pass2 / len(rows),
        "malformed_responses": sum(row["num_malformed_responses"] for row in rows),
        "error_outputs": sum(row["num_error_outputs"] for row in rows),
        "test_timeouts": sum(row["test_timeouts"] for row in rows),
        "syntax_errors": sum(row["syntax_errors"] for row in rows),
        "indentation_errors": sum(row["indentation_errors"] for row in rows),
        "duration_seconds": sum(row["duration"] for row in rows),
        "tasks_detail": {
            row["testcase"]: row["tests_outcomes"] for row in rows
        },
    }

    if args.as_json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return

    print(f"tasks: {summary['tasks']}")
    print(f"model: {', '.join(models)}")
    print(f"edit_format: {', '.join(formats)}")
    print(f"aider_commit: {', '.join(commits)}")
    print(f"pass@1: {pass1}/{len(rows)} ({summary['pass_at_1_rate']:.1%})")
    print(f"pass@2: {pass2}/{len(rows)} ({summary['pass_at_2_rate']:.1%})")
    print(f"malformed_responses: {summary['malformed_responses']}")
    print(f"error_outputs: {summary['error_outputs']}")
    print(f"test_timeouts: {summary['test_timeouts']}")
    print(f"duration_seconds: {summary['duration_seconds']:.1f}")
    print("per_task:")
    for task, outcomes in summary["tasks_detail"].items():
        print(f"  {task}: {outcomes}")


if __name__ == "__main__":
    main()
