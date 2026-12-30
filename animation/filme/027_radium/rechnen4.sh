#!/bin/bash
# rechnen4.sh <Ordner> <Breite> <Proben> <Szene> …  rechnet Szenen von szenen4.py, überspringt Fertiges
O=$1 B=$2 P=$3; shift 3; cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf; mkdir -p szenen4
for s in "$@"; do [ -f szenen4/$s.mp4 ] && continue; for v in 1 2 3; do $S/env/bin/python szenen4.py $O $B $P $s:alle && break; sleep 3; done; ffmpeg -v error -y -framerate 24 -i $O/$s/%04d.png -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p szenen4/$s.t.mp4 && mv szenen4/$s.t.mp4 szenen4/$s.mp4; echo "FERTIG $s $(date +%H:%M)"; done
