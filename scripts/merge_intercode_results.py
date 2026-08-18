#!/usr/bin/env python3
"""Merge corrected task reruns into an InterCode result with provenance."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--override", required=True, action="append")
    parser.add_argument("--output", required=True)
    parser.add_argument("--reason", required=True)
    args = parser.parse_args()

    base_path = Path(args.base).resolve()
    override_paths = [Path(value).resolve() for value in args.override]
    output_path = Path(args.output).resolve()

    merged = json.loads(base_path.read_text())
    original_ids = set(merged)
    replaced: list[str] = []
    for override_path in override_paths:
        override = json.loads(override_path.read_text())
        unknown = set(override) - original_ids
        if unknown:
            raise ValueError(f"override contains tasks absent from base: {sorted(unknown)}")
        for task_id, record in override.items():
            if str(record.get("task_id")) != task_id:
                raise ValueError(f"task id mismatch in override: {task_id}")
            merged[task_id] = record
            replaced.append(task_id)

    if len(merged) != len(original_ids):
        raise AssertionError("merge changed task count")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n")
    provenance = {
        "base": str(base_path),
        "overrides": [str(path) for path in override_paths],
        "replaced_task_ids": sorted(set(replaced), key=int),
        "reason": args.reason,
        "task_count": len(merged),
    }
    output_path.with_name(output_path.stem + "_provenance.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n"
    )
    print(
        f"merged {len(merged)} tasks; replaced={provenance['replaced_task_ids']}"
    )


if __name__ == "__main__":
    main()
