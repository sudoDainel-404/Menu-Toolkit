#!/usr/bin/env bash
# Convenience launcher for Linux and macOS: picks whichever of python3/python
# is available and runs the toolkit from this script's own folder.
set -e
cd "$(dirname "$0")"

if command -v python3 >/dev/null 2>&1; then
    PY=python3
elif command -v python >/dev/null 2>&1; then
    PY=python
else
    echo "Python 3.10+ was not found on PATH. Install it and try again." >&2
    exit 1
fi

exec "$PY" main.py
