"""Compare reproduced results with the frozen paper results.

Run after paper/reproduce.ps1 (or .sh):
  python paper/check_results.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT / "paper/results/transfer_summary.json"
GENERATED = ROOT / "paper/results/generated/summary.json"
FROZEN_SUPPORT = ROOT / "paper/results/support_coverage.json"
GENERATED_SUPPORT = ROOT / "paper/results/generated/support_coverage.json"

TOL_AUROC = 0.002
TOL_BUDGET = 0.01
TOL_SUPPORT = 0.01

checks: list[tuple[str, float, float, float, bool]] = []


def add(name: str, expected: float, actual: float, tol: float) -> None:
    checks.append((name, expected, actual, tol, abs(expected - actual) <= tol))


def main() -> int:
    if not FROZEN.exists():
        print(f"missing frozen results: {FROZEN}")
        return 2
    if not GENERATED.exists():
        print(f"missing generated results: {GENERATED}")
        print("run paper/reproduce.ps1 or paper/reproduce.sh first")
        return 2

    frozen = json.loads(FROZEN.read_text(encoding="utf-8"))
    generated = json.loads(GENERATED.read_text(encoding="utf-8"))

    for model in ("logit_3", "logit_26", "xgb_26"):
        add(
            f"QA AUROC {model}",
            float(frozen["auroc"][model]["qa"]),
            float(generated["auroc"][model]["qa"]),
            TOL_AUROC,
        )

    frozen_budget = {int(r["k"]): r for r in frozen.get("label_budget", [])}
    generated_budget = {int(r["k"]): r for r in generated.get("label_budget", [])}
    for k, model in ((50, "logit_3"), (50, "logit_26"), (500, "logit_26")):
        if k in frozen_budget and k in generated_budget:
            add(
                f"label budget k={k} {model}",
                float(frozen_budget[k][model]),
                float(generated_budget[k][model]),
                TOL_BUDGET,
            )

    if FROZEN_SUPPORT.exists() and GENERATED_SUPPORT.exists():
        fs = json.loads(FROZEN_SUPPORT.read_text(encoding="utf-8"))
        gs = json.loads(GENERATED_SUPPORT.read_text(encoding="utf-8"))
        add(
            "row-level support outside",
            float(fs["fraction_outside"]),
            float(gs["fraction_outside"]),
            TOL_SUPPORT,
        )

    width = max(len(c[0]) for c in checks)
    print(f"{'check'.ljust(width)}  {'expected':>9}  {'actual':>9}  {'delta':>9}  result")
    print("-" * (width + 43))
    for name, expected, actual, tol, ok in checks:
        delta = actual - expected
        print(f"{name.ljust(width)}  {expected:9.4f}  {actual:9.4f}  {delta:+9.4f}  {'PASS' if ok else 'FAIL'}")
    print()
    failed = [c for c in checks if not c[4]]
    print(f"{len(checks) - len(failed)}/{len(checks)} checks passed")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
