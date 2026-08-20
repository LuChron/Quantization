#!/usr/bin/env python3
"""Fail closed when an Aider run used the wrong model or task set."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--exercise-dir", type=Path, required=True)
    parser.add_argument("--expected-count", type=int, required=True)
    parser.add_argument("--expected-model", required=True)
    parser.add_argument("--expected-commit", required=True)
    parser.add_argument("--expected-edit-format", required=True)
    args = parser.parse_args()

    expected_tasks = {
        path.name for path in args.exercise_dir.iterdir() if path.is_dir()
    }
    if len(expected_tasks) != args.expected_count:
        raise SystemExit(
            f"exercise directory has {len(expected_tasks)} tasks, "
            f"expected {args.expected_count}"
        )

    result_files = sorted(args.run_dir.glob("*/.aider.results.json"))
    if len(result_files) != args.expected_count:
        raise SystemExit(
            f"run has {len(result_files)} result files, expected {args.expected_count}"
        )

    rows = [json.loads(path.read_text(encoding="utf-8")) for path in result_files]
    actual_tasks = {row.get("testcase") for row in rows}
    if actual_tasks != expected_tasks:
        raise SystemExit(
            "task sets differ: "
            f"missing={sorted(expected_tasks - actual_tasks)}, "
            f"unexpected={sorted(actual_tasks - expected_tasks)}"
        )
    if len(actual_tasks) != len(rows):
        raise SystemExit("duplicate testcase values found in result files")

    expected = {
        "model": args.expected_model,
        "commit_hash": args.expected_commit,
        "edit_format": args.expected_edit_format,
    }
    for field, value in expected.items():
        actual = {row.get(field) for row in rows}
        if actual != {value}:
            raise SystemExit(f"wrong {field}: expected {value!r}, found {sorted(actual)!r}")

    for row in rows:
        outcomes = row.get("tests_outcomes")
        if not isinstance(outcomes, list) or not 1 <= len(outcomes) <= 2:
            raise SystemExit(
                f"invalid tests_outcomes for {row.get('testcase')!r}: {outcomes!r}"
            )
        if any(not isinstance(value, bool) for value in outcomes):
            raise SystemExit(
                f"non-boolean tests_outcomes for {row.get('testcase')!r}: {outcomes!r}"
            )

    print(
        f"validated {len(rows)} tasks: model={args.expected_model}, "
        f"commit={args.expected_commit}, edit_format={args.expected_edit_format}"
    )


if __name__ == "__main__":
    main()
