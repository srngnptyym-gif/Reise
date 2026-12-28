#!/bin/bash
# Fehlende Bilder nachziehen und Film schreiben (nach Änderungen an post6.py). bau6.sh
cd "$(dirname "$0")"; S=/tmp/claude-0/s/943395051818/scratchpad/b3d; export SCHRIFT=$S/b800.ttf
$S/env/bin/python post6.py ton/schnitt6.json $S/nach6 ton/worte.json || exit 1
ffmpeg -v error -y -framerate 24 -i $S/nach6/%04d.png -i ton/mischung6.wav -t 36 -c:v libx264 -crf 19 -preset slow -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart $S/neu6.mp4 && mv $S/neu6.mp4 radium-girls-hausstil.mp4 && echo "BAU FERTIG $(date +%H:%M)"
