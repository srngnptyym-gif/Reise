#!/bin/bash
# rechnen.sh <Arbeitsordner> <Breite> <Proben> <Szene> …   rechnet, überspringt Fertiges, sichert jede fertige Szene im Repo
O=$1 B=$2 P=$3; shift 3; cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf; mkdir -p szenen
for s in "$@"; do
  [ -f szenen/$s.mp4 ] && continue
  for v in 1 2 3; do $S/env/bin/python szenen3d.py $O $B $P $s:alle && break; sleep 5; done
  ffmpeg -v error -y -framerate 24 -i $O/$s/%04d.png -c:v libx264 -crf 13 -preset slow -pix_fmt yuv420p szenen/$s.t.mp4 && mv szenen/$s.t.mp4 szenen/$s.mp4 || continue
  flock /tmp/radium_git.lock bash -c "git add -f szenen/$s.mp4; git commit -qm 'Radium Girls 3D: Szene $s gerechnet

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8LH9ucEJcoh4ypLHhZDE5' -- szenen/$s.mp4; for i in 1 2 3 4; do git push -q origin HEAD:claude/practical-johnson-osgitu && break; sleep 10; done"
  echo "FERTIG $s $(date +%H:%M)"
done
