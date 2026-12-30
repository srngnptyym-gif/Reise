#!/bin/bash
# Wartet auf alle Szenen von szenen6.py, baut Film und Titelbild im Hausstil und sichert sie. fertig6.sh <neue Bilder> <alte Bilder>
cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf; P=$S/env/bin/python
N=$(python3 -c "import re; print(sum(q is None for _, _, q in eval(re.search(r'FILM = (\[.*?\])\nDAUER', open('szenen6.py').read(), re.S).group(1))) - 1)")
zahl() { ls szenen6/*.mp4 2>/dev/null | grep -vc '\.t\.mp4'; }
until [ "$(zahl)" -ge $N ]; do pgrep -f rechnen6.sh > /dev/null || { sleep 8; [ "$(zahl)" -ge $N ] || { echo "RECHNEN STEHT: $(zahl) von $N"; exit 1; }; }; sleep 10; done
$P szenen6.py $S/tb6 1080 16 a4:0.9 > /dev/null 2>&1 & 
$P schnitt6.py $1 $2 && $P post6.py ton/schnitt6.json $S/nach6 ton/worte.json || { echo "POST FEHLER"; exit 1; }
ffmpeg -v error -y -framerate 24 -i $S/nach6/%04d.png -i ton/mischung6.wav -t 36 -c:v libx264 -crf 19 -preset slow -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart radium-girls-hausstil.mp4; wait
flock /tmp/radium_git.lock bash -c "git add -f radium-girls-hausstil.mp4 ton/mischung6.wav; git commit -qm 'Radium Girls im Hausstil: fertiger Film

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8LH9ucEJcoh4ypLHhZDE5'; for i in 1 2 3 4; do git push -q origin HEAD:claude/practical-johnson-osgitu && break; sleep 10; done"
echo "FILM FERTIG $(date +%H:%M)"
