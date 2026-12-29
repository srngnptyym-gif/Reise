#!/bin/bash
# film_bauen.sh <Bilderordner> <Zielordner>: prüft die Bilder, schneidet, Untertitel, Ton mit und ohne Melodie. Vorher umgebung.sh laden und worte.py laufen lassen
set -e; mkdir -p "$B3D/t3"; B=$(realpath "${1:?Bilder}"); Z=$(realpath "${2:?Ziel}"); cd "$(dirname "$0")"; python3 - "$B" <<'P'
import json, os, sys
S = json.load(open('film.json'))['schnitt']; f = [(s, i) for s, a, b, *_ in S for i in range(round((b - a) * 24)) if not os.path.exists(f'{sys.argv[1]}/{s}/{i:04d}.png')]; print('fehlende Bilder', len(f), f[:6]); sys.exit(1 if f else 0)
P
($PY3D ton3.py "$B3D/t3/m.wav") & (MUSIK=0 $PY3D ton3.py "$B3D/t3/o.wav") & FILM="$PWD/film.html" node ../echt/fertig.js "$B" film.json "$B3D/t3/stumm.mp4"; wait
mux() { ffmpeg -v error -y -i "$B3D/t3/stumm.mp4" -i "$1" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact "$2"; }
mux "$B3D/t3/m.wav" "$Z/der-henker-teil-3.mp4"; mux "$B3D/t3/o.wav" "$Z/der-henker-teil-3-ohne-melodie.mp4"
