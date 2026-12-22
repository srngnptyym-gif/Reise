#!/usr/bin/env bash
# Richtet das Schnittsystem auf einem frischen Rechner ein (Python-Pakete und Spracherkennung). Mehrfach startbar.
set -euo pipefail
cd "$(dirname "$0")"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
.venv/bin/python -c "from schnitt import sprache; print('Spracherkennung bereit:', sprache.modell())"
command -v ffmpeg >/dev/null || { echo "FFmpeg fehlt"; exit 1; }
echo "Bereit. Befehle mit .venv/bin/python sf.py starten."
