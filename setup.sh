#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
echo "=== Project setup (demo + live camera/mic) ==="
if command -v python3 >/dev/null 2>&1; then
  PY=python3
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  echo "Python 3.10+ not found"
  exit 1
fi
echo "Found: $PY"
$PY -m pip install --user -r requirements.txt
if [ -f generate_samples.py ]; then
  $PY generate_samples.py
fi
echo "Run: $PY main.py"
echo "Modes: 1 Demo | 2 File/Text | 3 Camera live | 4 Mic live | 5 Quit"
