#!/bin/bash
# Legt einen neuen Film an: bau/neu.sh 003_sirupflut
set -e
cd "$(dirname "$0")/.."
[ -n "$1" ] || { echo "Name fehlt, z. B. 003_sirupflut"; exit 1; }
[ -e "filme/$1" ] && { echo "filme/$1 gibt es schon"; exit 1; }
cp -r vorlage "filme/$1" && echo "angelegt: animation/filme/$1"
