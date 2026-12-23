#!/bin/bash
# Richtet einen frischen Rechner ein: Python-Pakete und Spracherkennung (rund 640 MB). Mehrfach startbar.
# Aufruf: animation/einrichten.sh <werkzeugordner>   (außerhalb des Repos, z. B. im Scratchpad)
set -e
[ -n "$1" ] || { echo "Werkzeugordner fehlt"; exit 1; }
mkdir -p "$1" && cd "$1"
M=sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
[ -x env/bin/python ] || python3 -m venv env
env/bin/python -c "import numpy, scipy, soundfile, sherpa_onnx, parselmouth" 2>/dev/null || env/bin/pip install -q numpy scipy soundfile sherpa-onnx praat-parselmouth
if [ ! -f "$M/tokens.txt" ]; then curl -sSfL "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$M.tar.bz2" | tar xj; fi
command -v ffmpeg >/dev/null || { echo "ffmpeg fehlt"; exit 1; }
echo "PY=$PWD/env/bin/python"; echo "MODELL=$PWD/$M"
