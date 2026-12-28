#!/bin/bash
# Standbilder: probe.sh <Ordner> <Breite> <Proben> <Szene:Sek,…> …   (jede Szene in einem eigenen Rechner)
cd "$(dirname "$0")"; T=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$T/b800.ttf; o=$1; b=$2; p=$3; shift 3
for a in "$@"; do (timeout 112 $T/env/bin/python szenen.py $o $b $p $a 2>&1 | grep -v "^Fra\|Saved\|^$\|CUEW" | tail -7) & done; wait
