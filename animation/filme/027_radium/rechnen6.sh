#!/bin/bash
# rechnen6.sh <Ordner> <Breite> <Proben> <Szene> …  Mehrere gleichzeitig starten: jede Szene wird nur einmal gerechnet und danach gesichert
O=$1 B=$2 P=$3; shift 3; cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf; mkdir -p szenen6 $O/sperre
for s in "$@"; do [ -f szenen6/$s.mp4 ] && continue; mkdir $O/sperre/$s 2>/dev/null || continue
for v in 1 2 3; do $S/env/bin/python szenen6.py $O $B $P $s:alle && break; sleep 4; done
ffmpeg -v error -y -framerate 24 -i $O/$s/%04d.png -c:v libx264 -crf 13 -preset slow -pix_fmt yuv420p szenen6/$s.t.mp4 && mv szenen6/$s.t.mp4 szenen6/$s.mp4 && echo "FERTIG $s $(date +%H:%M)"
flock /tmp/radium_git.lock bash -c "git add -f szenen6/$s.mp4; git commit -qm 'Radium Girls im Hausstil: Szene $s

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8LH9ucEJcoh4ypLHhZDE5' -- szenen6/$s.mp4; git push -q origin HEAD:claude/practical-johnson-osgitu"; done; echo "ARBEITER ENDE $(date +%H:%M)"
