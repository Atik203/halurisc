$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$py = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $py)) { $py = "python" }

$required = @(
    "data/processed/features_full.parquet",
    "data/processed/external_features.parquet",
    "data/processed/calibration_features.parquet"
)

foreach ($rel in $required) {
    if (-not (Test-Path (Join-Path $Root $rel))) {
        throw "Missing $rel. Follow paper/README.md to build the precomputed features first."
    }
}

Write-Host "1/3  Reproducing the controlled transfer and label-budget tables..."
& $py "scripts/reproduce_transfer.py" --out "paper/results/generated"

Write-Host "2/3  Recomputing row-level support coverage..."
& $py "paper/support_coverage.py" --out "paper/results/generated/support_coverage.json"

Write-Host "3/3  Comparing with the frozen paper results..."
& $py "paper/check_results.py"
