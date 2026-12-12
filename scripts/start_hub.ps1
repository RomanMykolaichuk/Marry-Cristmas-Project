$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
$python = Join-Path $PWD ".venv\Scripts\python.exe"
if (!(Test-Path $python)) { throw "Run the existing setup launcher first." }
& $python -m hub.server @args
exit $LASTEXITCODE
