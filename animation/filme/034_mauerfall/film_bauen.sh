#!/bin/bash
# film_bauen.sh <Arbeitsordner>: beruhigt die Bilder aus <Ordner>/roh, schneidet, setzt Untertitel und Schilder, Ton mit und ohne Musik -> <Ordner>/fertig. Vorher umgebung.sh laden, worte.py, spuren.py und ton/ton34.sh laufen lassen
set -e; O=$(realpath "$1"); cd "$(dirname "$0")"; mkdir -p "$O/ruhig" "$O/fertig"; python3 - "$O/roh" <<'P'
import json, os, sys
S = json.load(open('film.json'))['schnitt']; f = [(s, i) for s, a, b, *_ in S for i in range(round((b - a) * 24)) if not os.path.exists(f'{sys.argv[1]}/{s}/{i:04d}.png')]; print('fehlende Bilder', len(f), f[:6]); sys.exit(1 if f else 0)
P
# Diese Szenen unverändert lassen: Zeichen am Schluss (hartes Lichtaus) und das Blinken im Alarm bleibt ohnehin erhalten
python3 -c "import json; print('\n'.join(x[0] for x in json.load(open('film.json'))['schnitt']))" | while read s; do [ -f "$O/ruhig/$s/fertig" ] || echo "$s"; done | xargs -P4 -I{} sh -c 'if [ {} = aus ]; then mkdir -p "'"$O"'/ruhig/aus"; cp "'"$O"'/roh/aus/"*.png "'"$O"'/ruhig/aus/"; else "$PY3D" "$D3/beruhigen.py" "'"$O"'/roh/{}" "'"$O"'/ruhig/{}"; fi && touch "'"$O"'/ruhig/{}/fertig"'
FILM="$PWD/film.html" node ../029_henker/echt/fertig.js "$O/ruhig" film.json "$O/stumm.mp4"
for v in mit ohne; do ffmpeg -v error -y -i "$O/stumm.mp4" -i "$O/bk/filme/mauerfall/ton/fertig_$v.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "$O/fertig/mauerfall-1989-$v-musik.mp4"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact "$O/fertig/mauerfall-1989-$v-musik.mp4"; done
