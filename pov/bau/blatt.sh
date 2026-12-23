#!/bin/bash
# Übersicht aus fertigen Bildern: bau/blatt.sh <film> <von> <bis> <schritt> <datei.jpg>   (40 Bilder je Blatt)
L=""; for i in $(seq $2 $4 $3); do f=$1/bilder/$(printf %05d $i).jpg; [ -f $f ] && L="$L $f"; done; cat $L | ffmpeg -v error -y -f image2pipe -c:v mjpeg -i - -vf "scale=240:-1,tile=10x4" -frames:v 1 $5
