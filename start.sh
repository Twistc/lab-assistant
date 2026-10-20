#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
test -x .venv/bin/python || bash setup.sh
exec .venv/bin/python -u app.py --port 9890 --open
