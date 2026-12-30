#!/bin/bash
# werkzeuge/ton.sh <film>     Melodie + Geraeusche rechnen, dann alles mischen -> filme/<film>/ton/fertig_mit.wav und fertig_ohne.wav
set -e; cd "$(dirname "$0")/.."; export FILM="$PWD/filme/$1"; PY=${PYTHON:-python3}
[ -f "$FILM/ton/einstellungen.sh" ] && . "$FILM/ton/einstellungen.sh"   # Lautstaerken nur fuer diesen Film (MELODIE, MELODIE_LEISER, GERAEUSCHE_LEISER)
$PY "$FILM/ton/melodie.py" & a=$!; $PY "$FILM/ton/geraeusche.py" & b=$!; wait $a; wait $b; PYTHONPATH=werkzeuge $PY werkzeuge/mischen.py
