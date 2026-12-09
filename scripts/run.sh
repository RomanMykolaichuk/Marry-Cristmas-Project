#!/usr/bin/env bash
# Run with bash from any directory. No virtual environment activation required.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "${1:-}" == "--setup" ]]; then
  if [[ ! -x .venv/bin/python ]]; then
    python3.12 -m venv .venv
  fi
  .venv/bin/python -m pip install -r locks/ubuntu-py312.txt
fi
if [[ ! -x .venv/bin/python ]]; then
  echo "Run bash scripts/run.sh --setup first." >&2
  exit 1
fi
.venv/bin/python scripts/preflight.py
.venv/bin/python -m pytest -q
