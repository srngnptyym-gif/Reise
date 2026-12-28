#!/bin/bash
# helfer.sh <Filmordner mit szenen.py> <Bilderordner> <Szene…> : rechnet alle fehlenden Bilder in Filmgröße. Viermal gleichzeitig starten, die Helfer teilen sich die Bilder (.nimmt-Dateien; nach einem Abbruch verwaiste löschen).
cd "$1" || exit 1; Z="$2"; shift 2; mkdir -p "$Z"
for s in "$@"; do nice -n 5 "$PY3D" szenen.py "$Z" 540 7 "$s:alle" > "$B3D/h_${s}_$$.log" 2>&1; grep -h "Error" "$B3D/h_${s}_$$.log" | grep -v CUEW; echo "$s $(ls "$Z/$s" | grep -c 'png$')"; done
