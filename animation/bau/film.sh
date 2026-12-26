#!/bin/bash
# Fügt Bildteile und Ton zusammen: ../../bau/film.sh <bildordner> <mischung.wav> <ziel.mp4> [messen.wav] [plus dB]
# messen.wav: Lautstärke an dieser Mischung messen statt an der eigenen. Für die Fassung ohne Musik die Mischung mit Musik angeben, sonst werden die Geräusche nach dem Drop viel zu laut.
set -e
m=$(ffmpeg -hide_banner -nostats -i "${4:-$2}" -af loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
w() { echo "$m" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
g=$(python3 -c "print(-14-($(w input_i))+${5:-0})")
ffmpeg -v error -y -f concat -safe 0 -i "$1/liste.txt" -i "$2" -af "volume=${g}dB,aresample=192000,alimiter=level=false:limit=0.78:attack=3:release=60,aresample=48000" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -shortest -movflags +faststart -metadata title="$(cat titel.txt)" "$3"
ffmpeg -hide_banner -nostats -i "$3" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,pix_fmt -show_entries format=size,duration -of default=nw=1 "$3" | tr '\n' ' '
