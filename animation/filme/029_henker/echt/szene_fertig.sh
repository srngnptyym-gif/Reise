#!/bin/bash
# szene_fertig.sh <Szene> [Schnitte in der Szene]: gerechnete Bilder beruhigen -> $B3D/ruhig_henker/<Szene>
set -e; s=${1:?}; mkdir -p "${B3D:?}/ruhig_henker/$s"; $PY3D "$(dirname "$0")/../../../drei_d/beruhigen.py" "$B3D/film_henker/$s" "$B3D/ruhig_henker/$s" $2
