#!/bin/bash
# Linux: run ./start.sh
cd "$(dirname "$0")/app" || exit 1
[ -d .venv ] || python3 -m venv .venv
./.venv/bin/python -m pip install -q -r requirements.txt && ./.venv/bin/python main.py "$@"
