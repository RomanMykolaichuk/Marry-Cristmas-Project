# Run from any directory; no activation or policy changes are required.
param([switch]$Setup)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
$Python = Join-Path $PWD ".venv\Scripts\python.exe"
if ($Setup) {
    if (-not (Test-Path $Python)) {
        py -3.12 -m venv .venv
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }
    & $Python -m pip install -r locks/windows-py312.txt
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
if (-not (Test-Path $Python)) { throw "Run scripts/run.ps1 -Setup first." }
& $Python scripts/preflight.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $Python -m pytest -q
exit $LASTEXITCODE
