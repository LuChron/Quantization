"""Minimal BigCodeBench evaluation for a small (gate) subset of tasks.

Replicates the exact evaluation semantics of ``bigcodebench.evaluate
--subset instruct --samples <...-sanitized-calibrated.jsonl> --no-gt``, but
only over the tasks present in the samples (the official script asserts every
one of the 1140 tasks is present, which is overkill for a 20-task gate).

Faithful details preserved from ``bigcodebench/evaluate.py``:

* for ``*-sanitized-calibrated`` samples, the evaluated code is
  ``code_prompt + "\\n    pass\\n" + solution`` (the trailing ``def task_func:
  pass`` is dead code that gets overridden by the real definition);
* execution goes through ``untrusted_check`` (in-process sandbox, unittest);
* a fixed ``gt_time_limit`` is used instead of ground-truth timing (``--no-gt``).

Writes both a console pass@1 summary and an ``<samples>_eval_results.json`` in
the same shape the ConvCodeWorld ``pot.py`` expects:
``{"eval": {task_id: [{"task_id", "solution", "status", "details"}]}}``.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime

from bigcodebench.data import get_bigcodebench, load_solutions
from bigcodebench.eval import PASS, untrusted_check


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", required=True,
                        help="Path to a sanitized-calibrated (or raw) jsonl.")
    parser.add_argument("--min_time_limit", type=float, default=1.0)
    parser.add_argument("--gt_time_limit", type=float, default=20.0)
    parser.add_argument("--write_results", action="store_true",
                        help="Also write <samples>_eval_results.json (for CF/EF).")
    args = parser.parse_args()

    problems = get_bigcodebench()
    is_calibrated = "sanitized-calibrated" in args.samples

    results = {"date": datetime.now().strftime("%Y-%m-%d %H:%M"), "eval": {}}
    n_pass = 0
    n_total = 0

    for sample in load_solutions(args.samples):
        task_id = sample["task_id"]
        if task_id not in problems:
            print(f"[skip] {task_id} not in dataset")
            continue
        solution = sample["solution"]
        if is_calibrated:
            solution = problems[task_id]["code_prompt"] + "\n    pass\n" + solution

        stat, details = untrusted_check(
            solution,
            problems[task_id]["test"],
            problems[task_id]["entry_point"],
            min_time_limit=args.min_time_limit,
            gt_time_limit=args.gt_time_limit,
        )
        n_total += 1
        if stat == PASS:
            n_pass += 1
        print(f"[{stat:>7}] {task_id}", flush=True)

        results["eval"][task_id] = [
            {
                "task_id": task_id,
                "solution": solution,
                "status": stat,
                "details": details,
            }
        ]

    print(f"\npass@1 = {n_pass}/{n_total} = {n_pass / n_total:.3f}",
          flush=True)

    if args.write_results:
        out = args.samples.replace(".jsonl", "_eval_results.json")
        with open(out, "w") as f:
            json.dump(results, f, indent=2)
        print(f"[eval] wrote {out}", flush=True)


if __name__ == "__main__":
    main()
