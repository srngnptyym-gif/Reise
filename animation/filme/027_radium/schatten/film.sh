#!/bin/bash
# Bildteile und Ton zusammenfügen: schatten/film.sh <ordner mit teilen> <ziel.mp4>
cd "$(dirname "$0")/.."; ffmpeg -v error -y -f concat -safe 0 -i "$1/liste.txt" -i ton/mischung7.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 36 -movflags +faststart "$2" && ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of compact "$2"
