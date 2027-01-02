#!/bin/bash
# rechnen37.sh <Ordner> <Breite> <Proben> <Szene…>: verteilt die Szenen auf vier Rechner (jede Szene wird nur einmal aufgebaut), danach helfen alle bei den übrigen Bildern. umgebung.sh vorher laden
O=$1; B=$2; P=$3; shift 3; cd "$(dirname "$0")"; mkdir -p "$O"; L=($($PY3D - "$@" <<'Q'
import json, sys; D = {a: c - b for a, b, c in json.load(open('ton/plan.json'))['schnitt']}; SCHWER = dict(lager=40, heer=40, geisel=0, wach=40, tor_=20, kehrt=20, bleibt=20, radu=20, frieden=20, zug=20, wald=15); N = sorted(sys.argv[1:], key=lambda n: -(D[n] * 24 + SCHWER.get(n, 8))); T = [[], [], [], []]; S = [0] * 4
for n in N: i = S.index(min(S)); T[i].append(n); S[i] += D[n] * 24 + SCHWER.get(n, 8)
print(*[','.join(t) for t in T])
Q
)); for i in 0 1 2 3; do E=${L[$i]//,/ }; R=""; for j in 1 2 3; do R="$R ${L[$(((i+j)%4))]//,/ }"; done; KERNE=1 $PY3D szenen37.py "$O" $B $P $E $R > "$O/log$i" 2>&1 & done; wait; grep -h FEHLER "$O"/log* | cut -c1-500; echo "GERECHNET $(find "$O" -name '0*.png' | wc -l)"
