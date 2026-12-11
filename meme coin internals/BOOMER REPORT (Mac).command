#!/bin/bash
# Double-click to see what the recorded data says about boomers so far.
cd "$(dirname "$0")/app" || exit 1
[ -d .venv ] || { echo "Run START first (it sets things up)."; read -r -p "Press Enter..." _; exit 1; }
./.venv/bin/python ../research/boomer_report.py "$@"
read -r -p "Press Enter to close..." _
