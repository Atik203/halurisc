# Derived feature files

These three parquet files are the numeric feature matrices needed by `paper/reproduce.ps1`. They contain **feature values and binary labels only** — no raw questions, contexts, or answers.

| File | Rows | Contents |
|---|---:|---|
| `features_full.parquet` | 20,000 | HaluEval QA rows with the 26 base features and the 70/15/15 split |
| `external_features.parquet` | 13,506 | RAGTruth, FaithBench, MedHallu, and HaluBench rows with the same features |
| `calibration_features.parquet` | 5,034 | RAGTruth QA calibration rows used for the label-budget curve |

Provenance and licences follow the source datasets:

- **HaluEval** — MIT; official `RUCAIBox/HaluEval` repository.
- **RAGTruth** — see the official RAGTruth release and `src/data/download_ragtruth.py`.
- **FaithBench, MedHallu, HaluBench** — see their official releases and the notes in `src/data/`.

The files are derived numeric matrices, not the original text. The raw corpora are **not** redistributed; `paper/README.md` documents how to rebuild these files from the official sources.

If a licence holder objects to redistribution of the derived numeric matrices, delete this folder and rebuild the files with the commands in `paper/README.md`.
