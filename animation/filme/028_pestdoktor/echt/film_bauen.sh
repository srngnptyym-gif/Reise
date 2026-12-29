#!/bin/bash
# film_bauen.sh <Zielordner>: prüft, ob alle Bilder da sind, schneidet, legt Untertitel darüber und mischt den Ton dazu (mit und ohne Melodie). Ordner: $B3D/ruhig_pest
set -e; Z=${1:?Zielordner}; cd "$(dirname "$0")"; python3 - "${B3D:?}/ruhig_pest" <<'P'
import json, os, sys
S = json.load(open('film.json'))['schnitt']; f = [(s, i) for s, a, b, *_ in S for i in range(round((b - a) * 24)) if not os.path.exists(f'{sys.argv[1]}/{s}/{i:04d}.png')]; print('fehlende Bilder', len(f), f[:6]); sys.exit(1 if f else 0)
P
(nice -n 2 $PY3D ton28.py "$B3D/pest_m.wav") & (MUSIK=0 nice -n 2 $PY3D ton28.py "$B3D/pest_o.wav") & node fertig.js "$B3D/ruhig_pest" film.json "$B3D/pest_stumm.mp4"; wait
mux() { ffmpeg -v error -y -i "$B3D/pest_stumm.mp4" -i "$1" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact "$2"; }
mux "$B3D/pest_m.wav" "$Z/der-pestdoktor.mp4"; mux "$B3D/pest_o.wav" "$Z/der-pestdoktor-ohne-melodie.mp4"
