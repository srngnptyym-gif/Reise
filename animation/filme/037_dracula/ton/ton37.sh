#!/bin/bash
# ton37.sh <Arbeitsordner>: rechnet den ganzen Ton in <Arbeitsordner>/bk/filme/dracula/ton -> fertig_mit.wav und fertig_ohne.wav. Vorher umgebung.sh laden und plan.py laufen lassen
set -e; H=$(cd "$(dirname "$0")" && pwd); B=$H/../../../baukasten3d; Z=$1/bk; rm -rf "$Z"; mkdir -p "$Z/filme/dracula"; cp -r "$B/werkzeuge" "$Z/"; cp -r "$H" "$Z/filme/dracula/ton"
(cd "$Z/filme/dracula/ton" && $PY3D stimme_bauen.py); PYTHON=$PY3D "$Z/werkzeuge/ton.sh" dracula
