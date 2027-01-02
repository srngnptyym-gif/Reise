#!/bin/bash
# film_bauen.sh <Arbeitsordner> <1|2>: beruhigt die Bilder aus <Ordner>/roh, setzt Untertitel und Schilder, schneidet genau an der Naht, Ton mit und ohne Musik -> <Ordner>/fertig. Vorher umgebung.sh laden, worte.py, spuren.py und ton/ton37.sh laufen lassen
set -e; O=$(realpath "$1"); T=$2; cd "$(dirname "$0")"; mkdir -p "$O/ruhig" "$O/fertig"; python3 - "$O" $T <<'P'
import json, os, sys
F = json.load(open('film.json')); N = F['naht']; O, T = sys.argv[1], int(sys.argv[2]); a, e = (0, N) if T == 1 else (N, F['dauer']); S = [x for x in F['schnitt'] if x[1] < e - 1e-6 and x[2] > a + 1e-6]; f = [(s, i) for s, u, v, *_ in S for i in range(round((v - u) * 24)) if not os.path.exists(f'{O}/roh/{s}/{i:04d}.png')]; print('Teil', T, 'fehlende Bilder', len(f), f[:6]); json.dump(dict(F, schnitt=S, ab=a, dauer=e - a, stoss=[x for x in F['stoss'] if a - 1e-6 <= x < e]), open(f'{O}/film{T}.json', 'w')); open(f'{O}/szenen{T}.txt', 'w').write('\n'.join(x[0] for x in S) + '\n'); sys.exit(1 if f else 0)
P
while read s; do [ -f "$O/ruhig/$s/fertig" ] || echo "$s"; done < "$O/szenen$T.txt" | xargs -P4 -I{} sh -c 'if [ {} = aus ]; then mkdir -p "'"$O"'/ruhig/aus"; cp "'"$O"'/roh/aus/"*.png "'"$O"'/ruhig/aus/"; else "$PY3D" "$D3/beruhigen.py" "'"$O"'/roh/{}" "'"$O"'/ruhig/{}"; fi && touch "'"$O"'/ruhig/{}/fertig"'
FILM="$PWD/film.html" node fertig37.js "$O/ruhig" "$O/film$T.json" "$O/stumm$T.mp4"
for v in mit ohne; do "$PY3D" - "$O" $T $v <<'P'
import json, sys, numpy as np, soundfile as sf
O, T, v = sys.argv[1], int(sys.argv[2]), sys.argv[3]; F = json.load(open(f'{O}/film{T}.json')); x, r = sf.read(f'{O}/bk/filme/dracula/ton/fertig_{v}.wav'); a = round(F['ab'] * r); y = x[a:a + round(F['dauer'] * r)].copy(); n = round(.002 * r); y[:n] *= np.linspace(0, 1, n)[:, None]; y[-n:] *= np.linspace(1, 0, n)[:, None]; sf.write(f'{O}/ton{T}_{v}.wav', y, r, subtype='FLOAT')
P
ffmpeg -v error -y -i "$O/stumm$T.mp4" -i "$O/ton${T}_$v.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "$O/fertig/dracula-teil-$T-$v-musik.mp4"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact "$O/fertig/dracula-teil-$T-$v-musik.mp4"; done
