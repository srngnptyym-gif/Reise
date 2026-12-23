#!/bin/bash
# Bilder + Ton -> MP4: bau/film.sh <film>
set -e; F=$1; ffmpeg -v error -y -framerate 30 -i $F/bilder/%05d.jpg -c:v libx264 -preset medium -crf 23 -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" $F/stumm.mp4
for v in "mischung film" "ohne-musik film-ohne-musik"; do set -- $v; ffmpeg -v error -y -i $F/stumm.mp4 -i $F/ton/$1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest $F/$2.mp4 & done; wait
