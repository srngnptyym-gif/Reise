#!/bin/bash
# Richtet einen frischen Rechner für den 3D-Look ein (Blender als Python-Paket, Körper von MakeHuman). Mehrfach startbar, rund 1,6 GB.
# Aufruf: animation/drei_d/werkzeug/einrichten_3d.sh <Arbeitsordner>   danach: source animation/drei_d/werkzeug/umgebung.sh <Arbeitsordner>
set -e; [ -n "$1" ] || { echo "Arbeitsordner fehlt"; exit 1; }; mkdir -p "$1"; cd "$1"
[ -x env/bin/python ] || python3.13 -m venv env
env/bin/python -c "import bpy, scipy, cv2, skimage, fontTools, PIL" 2>/dev/null || env/bin/pip install -q bpy==5.3.1 numpy scipy scikit-image fonttools pillow opencv-python-headless
M=/home/user/makehumancommunity/makehuman
if [ ! -d "$M/makehuman/data" ] && [ ! -d makehuman/makehuman/data ]; then git clone -q https://github.com/makehumancommunity/makehuman makehuman; git -C makehuman checkout -q a8bc2d54ff0ac92e78ff71431b1023eda42bf482; fi
echo "bereit: $PWD"
