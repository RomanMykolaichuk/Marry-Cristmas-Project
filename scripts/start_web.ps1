$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
$Python = Join-Path $PWD ".venv\Scripts\python.exe"
if (-not (Test-Path $Python)) { throw "Run scripts/run.ps1 -Setup first." }
Write-Host "Open http://127.0.0.1:8000 in your browser. Press Ctrl+C to stop."
& $Python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
exit $LASTEXITCODE
