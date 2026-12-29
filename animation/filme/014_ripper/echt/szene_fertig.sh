#!/bin/bash
# szene_fertig.sh <Szene> <Bilderzahl> [Schnitte]: Bilder kopieren, Lücken füllen, beruhigen -> $B3D/ruhig/<Szene>
set -e; s=${1:?}; n=${2:?}; R="${B3D:?}/roh/$s"; mkdir -p "$R" "$B3D/ruhig/$s"
$PY3D - "$B3D/film/$s" "$R" "$n" <<'P'
import sys, os, shutil
q, z, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); [os.remove(f'{z}/{f}') for f in os.listdir(z)]
[shutil.copy(f'{q}/{i:04d}.png', z) for i in range(n + 1) if os.path.exists(f'{q}/{i:04d}.png')]
P
$PY3D zwischen.py "$R" "$n"; $PY3D ../../../drei_d/beruhigen.py "$R" "$B3D/ruhig/$s" $3
