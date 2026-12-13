#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PY="${PYTHON:-python3}"

DATA_DIR="paper/data"
if [ ! -f "$DATA_DIR/features_full.parquet" ]; then
  DATA_DIR="data/processed"
fi

for rel in \
  "$DATA_DIR/features_full.parquet" \
  "$DATA_DIR/external_features.parquet" \
  "$DATA_DIR/calibration_features.parquet"
do
  if [ ! -f "$rel" ]; then
    echo "Missing $rel. Follow paper/README.md to build the precomputed features first." >&2
    exit 1
  fi
done

echo "Using feature data from $DATA_DIR"

echo "1/3  Reproducing the controlled transfer and label-budget tables..."
"$PY" scripts/reproduce_transfer.py --out paper/results/generated --data-dir "$DATA_DIR"

echo "2/3  Recomputing row-level support coverage..."
"$PY" paper/support_coverage.py --out paper/results/generated/support_coverage.json --data-dir "$DATA_DIR"

echo "3/3  Comparing with the frozen paper results..."
"$PY" paper/check_results.py
