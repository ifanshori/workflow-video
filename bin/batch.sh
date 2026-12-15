#!/bin/bash
# batch.sh <manifest.yaml> [--pods N] [--dry|--sampai prep|--smoke|--tahap teardown]: one-command batch (see bin/batch.py)
cd "$(dirname "$0")/.." || exit 1
if [ -x .venv/bin/python ]; then PY=.venv/bin/python; else PY=python3; fi
exec "$PY" bin/batch.py "$@"
