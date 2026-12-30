#!/bin/bash
# stoffe.sh <Filmordner mit rollen.py> <Rolle…> : rechnet Bewegung und Kleidung dieser Rollen nacheinander (vorher umgebung.sh laden). Vier Aufrufe nebeneinander sind richtig.
cd "$1" || exit 1; shift; mkdir -p "$LAGER"
for r in "$@"; do "$PY3D" rollen.py "$r" > "$B3D/log_stoff_$r.txt" 2>&1; echo "$r $(tail -1 "$B3D/log_stoff_$r.txt")"; done
