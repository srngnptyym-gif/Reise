#!/bin/bash
# werkzeuge/neuer_film.sh <name>     legt filme/<name> als Kopie der Vorlage an
set -e; cd "$(dirname "$0")/.."; [ -e "filme/$1" ] && { echo "filme/$1 gibt es schon"; exit 1; }
mkdir -p "filme/$1/ton"; cp filme/vorlage/{film.js,text.txt,tl.json} "filme/$1/"; cp filme/vorlage/ton/*.py "filme/$1/ton/"; echo "angelegt: filme/$1"
