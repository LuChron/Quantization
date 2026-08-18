#!/usr/bin/env python3
"""Create deterministic InterCode-Python pilot and gate manifests."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = (
    PROJECT_ROOT
    / "benchmarks"
    / "intercode"
    / "data"
    / "python"
    / "mbpp"
    / "ic_mbpp.json"
)
MANIFEST_ROOT = PROJECT_ROOT / "benchmarks" / "manifests"
SEED = 20260814
PILOT_SIZE = 20
GATE_SIZE = 50


def public_record(index: int, row: dict) -> dict[str, object]:
    query = row["query"]
    return {
        "instance_id": f"intercode-python-{index:04d}",
        "task_index": index,
        "source_task_id": row.get("task_id"),
        "query_sha256": hashlib.sha256(query.encode("utf-8")).hexdigest(),
    }


def write_manifest(name: str, purpose: str, indices: list[int], rows: list[dict]) -> None:
    payload = {
        "benchmark": "InterCode-Python",
        "dataset": "MBPP",
        "purpose": purpose,
        "seed": SEED,
        "tasks": [public_record(index, rows[index]) for index in sorted(indices)],
    }
    (MANIFEST_ROOT / name).write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()

    rows = json.loads(DATA_PATH.read_text())
    if len(rows) < GATE_SIZE:
        raise SystemExit(f"dataset has only {len(rows)} tasks")

    rng = random.Random(SEED)
    shuffled = list(range(len(rows)))
    rng.shuffle(shuffled)
    gate_indices = shuffled[:GATE_SIZE]
    pilot_indices = gate_indices[:PILOT_SIZE]

    MANIFEST_ROOT.mkdir(parents=True, exist_ok=True)
    write_manifest(
        "intercode_python_pilot_20.json",
        "pipeline validation pilot; subset of gate_50",
        pilot_indices,
        rows,
    )
    write_manifest(
        "intercode_python_gate_50.json",
        "benchmark difficulty gate",
        gate_indices,
        rows,
    )
    print(
        "wrote InterCode-Python manifests: "
        f"pilot={len(pilot_indices)}, gate={len(gate_indices)}"
    )


if __name__ == "__main__":
    main()
