#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ ! -x .venv/bin/python ]]; then
  echo "Run bash scripts/run.sh --setup first." >&2; exit 1
fi
echo "Open http://127.0.0.1:8000 in your browser. Press Ctrl+C to stop."
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
