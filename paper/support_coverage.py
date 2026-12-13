"""Compute row-level feature-support coverage for the 900 RAGTruth QA rows.

This is the number reported in the paper: the share of target rows with at
least one feature outside the source training range.

Run from the repo root:
  python paper/support_coverage.py --out paper/results/support_coverage.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
META = {"sample_id", "item_idx", "label", "split"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "paper/results/support_coverage.json")
    ap.add_argument("--data-dir", type=Path, default=ROOT / "data/processed")
    args = ap.parse_args()

    feat = pd.read_parquet(args.data_dir / "features_full.parquet")
    ext = pd.read_parquet(args.data_dir / "external_features.parquet")

    feats = [c for c in feat.columns if c not in META]
    train = feat[feat["split"] == "train"]
    target = ext[(ext["task"] == "qa") & (ext["split"] == "test")].copy()

    lo = train[feats].min()
    hi = train[feats].max()
    outside = ((target[feats] < lo) | (target[feats] > hi)).any(axis=1)

    result = {
        "target_rows": int(len(target)),
        "features": len(feats),
        "outside_any_feature": int(outside.sum()),
        "fraction_outside": round(float(outside.mean()), 6),
        "inside_all_features": int((~outside).sum()),
        "fraction_inside": round(float((~outside).mean()), 6),
        "median_answer_length_source": float(train["n_words"].median()),
        "median_answer_length_target": float(target["n_words"].median()),
        "median_overlap_source": round(float(train["overlap_answer_context"].median()), 4),
        "median_overlap_target": round(float(target["overlap_answer_context"].median()), 4),
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
