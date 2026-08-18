#!/usr/bin/env python3
"""Create deterministic InterCode-Bash task manifests without gold answers."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import random


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = PROJECT_ROOT / "benchmarks" / "intercode" / "data" / "nl2bash"
MANIFEST_ROOT = PROJECT_ROOT / "benchmarks" / "manifests"
SEED = 20260814
PILOT_PER_FILE_SYSTEM = 5


def public_record(fs: int, index: int, query: str) -> dict[str, object]:
    return {
        "instance_id": f"intercode-bash-fs{fs}-{index:03d}",
        "file_system": fs,
        "task_index": index,
        "source_file": f"nl2bash_fs_{fs}.json",
        "query_sha256": hashlib.sha256(query.encode("utf-8")).hexdigest(),
    }


def main() -> None:
    rng = random.Random(SEED)
    full: list[dict[str, object]] = []
    pilot: list[dict[str, object]] = []

    for fs in range(1, 5):
        records = json.loads((DATA_ROOT / f"nl2bash_fs_{fs}.json").read_text())
        fs_records = [public_record(fs, i, row["query"]) for i, row in enumerate(records)]
        full.extend(fs_records)
        pilot_indices = sorted(rng.sample(range(len(records)), PILOT_PER_FILE_SYSTEM))
        pilot.extend(fs_records[i] for i in pilot_indices)

    MANIFEST_ROOT.mkdir(parents=True, exist_ok=True)
    (MANIFEST_ROOT / "intercode_bash_full_200.json").write_text(
        json.dumps({"benchmark": "InterCode-Bash", "seed": None, "tasks": full}, indent=2)
        + "\n"
    )
    (MANIFEST_ROOT / "intercode_bash_pilot_20.json").write_text(
        json.dumps(
            {
                "benchmark": "InterCode-Bash",
                "purpose": "pipeline and baseline feasibility pilot only",
                "seed": SEED,
                "sampling": "5 tasks sampled independently from each of fs1, fs2, fs3 and fs4",
                "tasks": pilot,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"wrote full={len(full)} pilot={len(pilot)}")


if __name__ == "__main__":
    main()
