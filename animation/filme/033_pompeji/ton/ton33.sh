#!/bin/bash
# ton33.sh <Arbeitsordner>: rechnet den ganzen Ton in <Arbeitsordner>/bk/filme/pompeji/ton -> fertig_mit.wav und fertig_ohne.wav. Vorher umgebung.sh laden, plan_bauen.py und plan.py laufen lassen
set -e; H=$(cd "$(dirname "$0")" && pwd); B=$H/../../../baukasten3d; Z=$1/bk; rm -rf "$Z"; mkdir -p "$Z/filme/pompeji"; cp -r "$B/werkzeuge" "$Z/"; cp -r "$H" "$Z/filme/pompeji/ton"; cp "$B/filme/petrow/ton/stimme_bauen.py" "$Z/filme/pompeji/ton/"
(cd "$Z/filme/pompeji/ton" && $PY3D stimme_bauen.py); PYTHON=$PY3D "$Z/werkzeuge/ton.sh" pompeji
