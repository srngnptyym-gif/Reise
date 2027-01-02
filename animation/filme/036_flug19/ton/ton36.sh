#!/bin/bash
# ton36.sh <Arbeitsordner>: rechnet den ganzen Ton in <Arbeitsordner>/bk/filme/flug19/ton -> fertig_mit.wav und fertig_ohne.wav. Vorher umgebung.sh laden und plan.py laufen lassen
set -e; H=$(cd "$(dirname "$0")" && pwd); B=$H/../../../baukasten3d; Z=$1/bk; rm -rf "$Z"; mkdir -p "$Z/filme/flug19"; cp -r "$B/werkzeuge" "$Z/"; cp -r "$H" "$Z/filme/flug19/ton"
(cd "$Z/filme/flug19/ton" && $PY3D stimme_bauen.py); PYTHON=$PY3D "$Z/werkzeuge/ton.sh" flug19
