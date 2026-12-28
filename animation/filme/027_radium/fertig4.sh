#!/bin/bash
# Wartet auf alle Szenen von szenen4.py, baut Film und Titelbild der zweiten Fassung und sichert sie. fertig4.sh <neue Bilder> <alte Bilder>
cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf; P=$S/env/bin/python
until [ "$(ls szenen4/*.mp4 2>/dev/null | grep -vc '\.t\.mp4')" -ge 25 ]; do pgrep -f rechnen4.sh > /dev/null || { sleep 5; [ "$(ls szenen4/*.mp4 | grep -vc '\.t\.mp4')" -ge 25 ] || { echo "RECHNEN STEHT"; exit 1; }; }; sleep 10; done
git add -f szenen4/*.mp4
$P schnitt4.py $1 $2 && rm -rf $S/nach4 && $P ../../drei_d/nach2.py ton/schnitt4.json $S/nach4 ton/worte.json || exit 1
ffmpeg -v error -y -framerate 24 -i $S/nach4/%04d.png -i ton/mischung4.wav -t 36 -c:v libx264 -crf 20 -preset slow -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart radium-girls-neu.mp4
flock /tmp/radium_git.lock bash -c "git add -f radium-girls-neu.mp4 szenen4/*.mp4; git commit -qm 'Radium Girls: neue Fassung im gemalten Stil

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8LH9ucEJcoh4ypLHhZDE5'; for i in 1 2 3 4; do git push -q origin HEAD:claude/practical-johnson-osgitu && break; sleep 10; done"
echo "FILM FERTIG $(date +%H:%M)"
