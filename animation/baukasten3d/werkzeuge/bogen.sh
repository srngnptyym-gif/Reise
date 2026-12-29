#!/bin/bash
# werkzeuge/bogen.sh <film> <breite> <ordner> <was> ...   viele Pruefbilder auf 4 Browser verteilt, dazu ein Uebersichtsbild <ordner>/alle.jpg  (SPALTEN=6 aenderbar)
cd "$(dirname "$0")/.."; F=$1;W=$2;O=$3;shift 3;mkdir -p "$O";A=("$@");N=${#A[@]};P=()
node werkzeuge/bauen.js "$F" >/dev/null || exit 1
for w in 0 1 2 3;do L=();for((i=w;i<N;i+=4));do L+=("${A[$i]}");done;[ ${#L[@]} -gt 0 ]&&{ node werkzeuge/bild.js "$F" "$W" "$O" "${L[@]}" & };done;wait
I=();n=0;for a in "${A[@]}";do f="$O/${a/@/_}.jpg";[ -f "$f" ]&&{ I+=(-i "$f");n=$((n+1)); };done;C=${SPALTEN:-6};[ $n -lt $C ]&&C=$n
ffmpeg -v error -y "${I[@]}" -filter_complex "concat=n=$n:v=1,tile=${C}x$(((n+C-1)/C))" -frames:v 1 "$O/alle.jpg"&&echo "$O/alle.jpg ($n Bilder)"
