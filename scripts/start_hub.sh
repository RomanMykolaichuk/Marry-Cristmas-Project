#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ ! -x .venv/bin/python ]]; then echo "Run the existing setup launcher first."; exit 1; fi
exec .venv/bin/python -m hub.server "$@"
