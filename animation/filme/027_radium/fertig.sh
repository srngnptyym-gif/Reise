#!/bin/bash
# Wartet, bis alle Szenen gerechnet sind, baut dann Film und Titelbild und sichert sie. fertig.sh <Rechenordner>
R=$1; cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf; P=$S/env/bin/python
until [ "$(ls szenen/s*.mp4 2>/dev/null | grep -vc '\.t\.mp4')" -ge 11 ]; do sleep 20; done
[ -f $S/cover/s8/0084.png ] || $P szenen3d.py $S/cover 1080 24 s8:3.5
$P titelbild.py $S/cover/s8/0084.png
rm -rf $S/alle $S/nach; $P zusammen.py $R $S/alle && $P ../../drei_d/nach.py $S/alle $S/nach ton/texte.json 24 || exit 1
[ -f ton/mischung.wav ] || $P ton3d.py
ffmpeg -v error -y -framerate 24 -i $S/nach/%04d.png -i ton/mischung.wav -t 36 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart radium-girls.mp4
flock /tmp/radium_git.lock bash -c "git add -f radium-girls.mp4 titelbild.png; git commit -qm 'Radium Girls 3D: Film und Titelbild

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8LH9ucEJcoh4ypLHhZDE5' -- radium-girls.mp4 titelbild.png; for i in 1 2 3 4; do git push -q origin HEAD:claude/practical-johnson-osgitu && break; sleep 10; done"
echo "FILM FERTIG $(date +%H:%M)"
