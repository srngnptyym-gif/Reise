#!/bin/bash
# bogen33.sh <Ordner> <Breite> <Szene:Sek,Sek …>   Proben von vier Rechnern gleichzeitig, dann ein Übersichtsbogen bogen.png (umgebung.sh vorher laden)
O=$1; B=$2; shift 2; mkdir -p "$O"; N=4; A=("$@"); for i in $(seq 0 $((N-1))); do L=(); for j in "${!A[@]}"; do [ $((j % N)) = $i ] && L+=("${A[$j]}"); done; [ ${#L[@]} -gt 0 ] && KERNE=1 $PY3D "$(dirname "$0")/szenen33.py" "$O" $B 1 "${L[@]}" 2>&1 | grep "FEHLER\|BILD" & done; wait
$PY3D - "$O" "$@" <<'P'
import sys, glob, os; from PIL import Image, ImageDraw
O = sys.argv[1]; L = [(a.split(':')[0], f'{O}/{a.split(":")[0]}/{round(float(x) * 24):04d}.png') for a in sys.argv[2:] for x in a.split(':')[1].split(',')]; L = [(n, p) for n, p in L if os.path.exists(p)]; I = [Image.open(p).convert('RGB') for _, p in L]; w, h = I[0].size; S = 6 if len(I) > 5 else len(I); z = -(-len(I) // S); b = Image.new('RGB', (S * w, z * h)); d = ImageDraw.Draw(b)
for i, im in enumerate(I): b.paste(im, (i % S * w, i // S * h)); d.text((i % S * w + 6, i // S * h + 4), os.path.basename(os.path.dirname(L[i][1])) + ' ' + L[i][1][-8:-4], fill=(255, 255, 0), stroke_width=2, stroke_fill=(0, 0, 0))
b.save(f'{O}/bogen.png'); print(b.size)
P
