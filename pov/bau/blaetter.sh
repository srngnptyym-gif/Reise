#!/bin/bash
# Prüfblätter: bau/blaetter.sh <film> <name> <schläge...>  (12 Bilder je Blatt, Blätter gleichzeitig)
F=$1; N=$2; shift 2; i=0; while [ $# -gt 0 ]; do T=("${@:1:12}"); shift $(( $# < 12 ? $# : 12 )); ( timeout 110 node bau/stand.js $F $F/pruefung/$N$i- "${T[@]}"; ffmpeg -v error -y -i $F/pruefung/$N$i-%03d.jpg -frames:v 1 -vf "scale=400:-1,tile=6x2" $F/pruefung/blatt_$N$i.jpg ) & i=$((i+1)); done; wait
