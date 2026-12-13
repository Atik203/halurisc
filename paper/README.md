# Paper reproduction — Cross-Domain Hallucination Detection

This folder is the reviewer-facing entry point for the paper:

> **Cross-Domain Hallucination Detection for Large Language Models with Evidence-Consistent Feature Models**

**Repository:** https://github.com/Atik203/halurisc  
**Tag for the submission version:** `paper-v1.0`

It contains the frozen result files and a short, portable reproduction path. The full product/demo code remains in the repository root; it is not required to check the paper's numbers.

## Frozen results (no data needed)

`paper/results/` contains the exact files used in the paper:

| File | What it contains |
|---|---|
| `transfer_summary.json` | Controlled transfer results and label-budget table |
| `indomain_summary.json` | In-domain AUROC for the controlled 26-feature learners |
| `scores_qa.csv` | Per-row scores for every learner on the 900 RAGTruth QA rows |
| `feature_support.json` | Per-feature support shift between source and target |
| `support_coverage.json` | Row-level support: 757/900 rows outside at least one feature range |
| `label_budget.json` | AUROC by number of target labels |
| `ec_xgb_deployed.json` | Deployed 35-feature EC-XGB result (AUROC 0.5491) |
| `hashes.json` | SHA-256 of the three input parquet files |

Key numbers:

| Result | Value |
|---|---:|
| In-domain AUROC, full feature sets | > 0.99 |
| Out-of-domain RAGTruth QA, logistic regression (26 features) | 0.7856 |
| Out-of-domain RAGTruth QA, XGBoost (26 features) | 0.5374 |
| Out-of-domain RAGTruth QA, EC-XGB (35 features, deployed) | 0.5491 |
| Target rows outside the source feature range | 757 / 900 = 84.11% |
| Median answer length, source → target | 4 → 101 words |
| Median source overlap, source → target | 0.9592 → 0.6935 |
| Three-feature screen at 50 labels | 0.8032 |
| 26-feature linear model at 500 labels | 0.8152 |

## Reproduce from the bundled derived features

The three numeric feature files are bundled in `paper/data/`:

- `features_full.parquet`
- `external_features.parquet`
- `calibration_features.parquet`

They contain feature values and binary labels only — no raw questions, contexts, or answers.

Prerequisites:

- Python 3.12
- `pip install -r requirements.txt`

Run one command:

```powershell
pwsh -File paper/reproduce.ps1
```

or:

```bash
bash paper/reproduce.sh
```

If `paper/data/` is absent, the script falls back to `data/processed/`.

The script:

1. retrains the controlled learners and the label-budget curve,
2. recomputes row-level support coverage,
3. compares both with `paper/results/` and prints **7/7 checks passed**.

Expected output is exactly:

```text
QA AUROC logit_3                0.7928     0.7928    +0.0000  PASS
QA AUROC logit_26               0.7856     0.7856    +0.0000  PASS
QA AUROC xgb_26                 0.5374     0.5374    +0.0000  PASS
label budget k=50 logit_3       0.8032     0.8032    +0.0000  PASS
label budget k=50 logit_26      0.7386     0.7386    +0.0000  PASS
label budget k=500 logit_26     0.8152     0.8152    +0.0000  PASS
row-level support outside       0.8411     0.8411    +0.0000  PASS
```

## Full reproduction from raw data

The raw corpora are not committed; the bundled `paper/data/` files are derived numeric matrices. To rebuild them from the official sources:

```powershell
python src/data/download.py
python src/data/prepare.py
python src/features/extract_features.py

python src/data/download_ragtruth.py
python src/features/extract_external_features.py

python src/models/run_b6_modified.py
python src/models/fit_ec_xgb_calibrator.py
```

Then run `paper/reproduce.ps1` again.

Feature extraction downloads the NLI, SBERT, and spaCy models on first use and is the slowest step. The reproduction check itself only trains linear models and XGBoost on the precomputed features.

## Hardware and environment used for the paper

- Windows 11, Python 3.12
- NVIDIA RTX 3060 6 GB, CUDA 12.8, torch 2.11.0+cu128, 32 GB RAM
- scikit-learn 1.9.0, XGBoost 3.3.0, SHAP 0.52.0, spaCy 3.8.14, sentence-transformers 5.6.1

The CPU-only reproduction check works on a laptop; the GPU is only needed for the full feature-extraction path.

## What each script does

| Script | Purpose |
|---|---|
| `scripts/reproduce_transfer.py` | Trains the six controlled learners on HaluEval, evaluates on 900 RAGTruth QA rows, repeats the label-budget curve, writes scores/summary/hashes |
| `paper/support_coverage.py` | Computes row-level support coverage and median source/target length and overlap |
| `paper/check_results.py` | Compares generated results with the frozen files and exits non-zero on mismatch |

## Data and code licensing

- Code: MIT (`LICENSE`).
- HaluEval: MIT, from the official RUCAIBox/HaluEval repository.
- RAGTruth, FaithBench, MedHallu, HaluBench: original licences; download scripts and licence notes are in `src/data/` and `README.md`.
- Raw and restricted datasets are not redistributed.

## Citation

If you use this code or the frozen results, cite the paper and see `CITATION.cff`.
