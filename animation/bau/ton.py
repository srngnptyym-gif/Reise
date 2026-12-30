"""Mischt den Ton eines Films: python ../../bau/ton.py <ziel.wav> [ordner für Einzelspuren]

Schreibt <ziel.wav> (mit Musik) und <ziel>-ohne-musik.wav (nur Stimme und Geräusche). Alles außer der Stimme wird hier berechnet.
Die Geräusche und die Musik des Films stehen in klang_szenen.py im Filmordner.
"""
import pathlib
g = pathlib.Path(__file__).resolve().parent.parent / "gemeinsam"
for datei in (g / "klang.py", g / "erkennung.py", pathlib.Path("klang_szenen.py"), g / "mischen.py"):
    exec(compile(datei.read_text(), str(datei), "exec"))
