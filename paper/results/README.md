# Frozen paper results

These files are the exact values used in the manuscript. They are copied from the local `artifacts/results/negative_result/` and review outputs so a reviewer can inspect them without rebuilding the data pipeline.

The three input feature matrices are bundled in `paper/data/`; `paper/reproduce.ps1` uses them by default.

| File | Paper use | Source |
|---|---|---|
| `transfer_summary.json` | Controlled transfer table, label-budget table | `scripts/reproduce_transfer.py --out artifacts/results/negative_result/reproduce` |
| `indomain_summary.json` | In-domain AUROC for the controlled 26-feature learners | `artifacts/results/b2/b2_model_comparison.csv` |
| `scores_qa.csv` | Per-row scores for the 900 RAGTruth QA rows | Same run |
| `hashes.json` | SHA-256 of the three input parquet files | Same run |
| `feature_support.json` | Per-feature support shift (Table: support) | `scripts/feature_support_check.py` |
| `support_coverage.json` | Row-level 84.11% outside at least one feature | `paper/support_coverage.py` |
| `label_budget.json` | Label-budget table | `scripts/label_budget.py` |
| `ec_xgb_deployed.json` | Deployed 35-feature EC-XGB result | `artifacts/results/review/per_task_metrics.json` |
| `transfer_by_task.json` | Per-task transfer breakdown | `scripts/class_of_models_by_task.py` |
| `indomain_vs_ood.json` | In-domain vs out-of-domain comparison | `scripts/class_of_models_indomain.py` |
| `class_of_models_qa.json` | Learner-class comparison on QA | `scripts/class_of_models_test.py` |

`hashes.json` records the input files used for the transfer run. The current hash values are:

- `features_full.parquet`
- `external_features.parquet`
- `calibration_features.parquet`

The generated outputs are written to `paper/results/generated/` by `paper/reproduce.ps1` and are intentionally not committed.
