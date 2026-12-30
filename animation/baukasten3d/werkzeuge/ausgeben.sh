#!/bin/bash
# werkzeuge/ausgeben.sh <film> <ordner mit bildern> <ziel ohne .mp4>    macht <ziel>_mit_Melodie.mp4 und <ziel>_ohne_Melodie.mp4
# RATE=14M begrenzt die Dateigroesse (Kino-Look hat Filmkorn, ohne Grenze werden 40 s ueber 160 MB gross)
set -e; cd "$(dirname "$0")/.."; T=filme/$1/ton
ffmpeg -v error -y -framerate 30 -i "$2/f_%05d.jpg" -i $T/fertig_mit.wav -map 0:v -map 1:a -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 17 ${RATE:+-maxrate $RATE -bufsize $RATE} -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -shortest -movflags +faststart "$3_mit_Melodie.mp4"
ffmpeg -v error -y -i "$3_mit_Melodie.mp4" -i $T/fertig_ohne.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$3_ohne_Melodie.mp4"; ls -la "$3"_*.mp4
