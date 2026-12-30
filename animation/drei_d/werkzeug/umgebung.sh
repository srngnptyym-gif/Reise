# source umgebung.sh <Arbeitsordner>   setzt die Pfade für den 3D-Look (Arbeitsordner außerhalb des Repos, z. B. im Scratchpad)
export B3D="${1:-$B3D}"; [ -n "$B3D" ] || { echo "Arbeitsordner fehlt"; return 1; }
D3="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; export D3 PY3D="$B3D/env/bin/python" SCHRIFT="$D3/werkzeug/schrift.ttf" LAGER="$B3D/lager" MAKEHUMAN="${MAKEHUMAN:-$B3D/makehuman/makehuman/data}"
[ -d "$MAKEHUMAN" ] || export MAKEHUMAN=/home/user/makehumancommunity/makehuman/makehuman/data
