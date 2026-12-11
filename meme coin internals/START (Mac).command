#!/bin/bash
# Double-click this file on a Mac to start Meme Coin Internals.
cd "$(dirname "$0")/app" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is not installed. Get it from https://www.python.org/downloads/ then try again."
  read -r -p "Press Enter to close..." _; exit 1
fi
if [ ! -d .venv ]; then
  echo "First run: setting up (takes a minute)..."
  python3 -m venv .venv || { read -r -p "Setup failed. Press Enter to close..." _; exit 1; }
fi
./.venv/bin/python -m pip install -q --upgrade pip >/dev/null 2>&1
./.venv/bin/python -m pip install -q -r requirements.txt || { read -r -p "Install failed. Press Enter to close..." _; exit 1; }
./.venv/bin/python main.py
read -r -p "Bot stopped. Press Enter to close..." _
