$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$py = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $py)) { $py = "python" }

# Prefer the bundled derived features so the check runs on a fresh clone.
$dataDir = "paper/data"
if (-not (Test-Path (Join-Path $Root "$dataDir/features_full.parquet"))) {
    $dataDir = "data/processed"
}

$required = @(
    "$dataDir/features_full.parquet",
    "$dataDir/external_features.parquet",
    "$dataDir/calibration_features.parquet"
)

foreach ($rel in $required) {
    if (-not (Test-Path (Join-Path $Root $rel))) {
        throw "Missing $rel. Follow paper/README.md to build the precomputed features first."
    }
}

Write-Host "Using feature data from $dataDir"

Write-Host "1/3  Reproducing the controlled transfer and label-budget tables..."
& $py "scripts/reproduce_transfer.py" --out "paper/results/generated" --data-dir $dataDir

Write-Host "2/3  Recomputing row-level support coverage..."
& $py "paper/support_coverage.py" --out "paper/results/generated/support_coverage.json" --data-dir $dataDir

Write-Host "3/3  Comparing with the frozen paper results..."
& $py "paper/check_results.py"
