#!/bin/sh
# Render every script (EN + VI, only changed chunks) and build the strict podcast site.
# Needs data/bank.json (python3 build/site.py) and ffmpeg.
# Usage, from anywhere:  sh "<site>/podcast-build/all.sh"
set -e
SITE="$(cd "$(dirname "$0")/.." && pwd)"
PY="${BP311_PY:-$SITE/../../_work/podcast-L2/venv/bin/python3}"
if [ ! -x "$PY" ]; then
  python3 -m venv "$(dirname "$(dirname "$PY")")"
  "$PY" -m pip install -q 'edge-tts>=7.4.3'
fi
"$PY" "$SITE/podcast-build/make_part.py" --tts
"$PY" "$SITE/podcast-build/build_site.py"
