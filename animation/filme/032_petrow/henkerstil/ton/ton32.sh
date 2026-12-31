#!/bin/bash
# ton32.sh <Arbeitsordner>: rechnet den ganzen Ton in einer Kopie (die alte Fassung bleibt unberührt) -> <Arbeitsordner>/bk/filme/petrow/ton/fertig_mit.wav und fertig_ohne.wav. Vorher umgebung.sh laden
set -e; H=$(cd "$(dirname "$0")" && pwd); B=$H/../../../../baukasten3d; Z=$1/bk; rm -rf "$Z"; mkdir -p "$Z/filme"; cp -r "$B/werkzeuge" "$Z/"; cp -r "$B/filme/petrow" "$Z/filme/"; T=$Z/filme/petrow/ton; cp "$H/geraeusche32.py" "$T/geraeusche.py"; cp "$H/melodie32.py" "$T/melodie.py"
(cd "$T" && $PY3D stimme_bauen.py); cmp "$Z/filme/petrow/tl.json" "$B/filme/petrow/tl.json" && echo "Wortzeiten unverändert"; PYTHON=$PY3D "$Z/werkzeuge/ton.sh" petrow
