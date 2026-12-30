"""Wie weit liegt die Stimme über Musik und Geräuschen? Nach ton.py (mit Ordner spuren) im Filmordner starten: $PY ../../bau/abstand.py

Je Szene: Abstand in dB über alles / nur im Sprachbereich (300 bis 4000 Hz). Ziel insgesamt mindestens 8 / 11, je Szene mindestens 6 / 8.
"""
import json
import numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfilt
SR = 48000; band = lambda x: sosfilt(butter(4, [300, 4000], "band", fs=SR, output="sos"), x, axis=0)
Z = json.load(open("ton/szenen.json")); m, g, v = [sf.read(f"spuren/{n}.wav")[0] for n in ("musik", "effekte", "stimme")]
spricht = np.sqrt(uniform_filter1d((v ** 2).mean(1), 4800)) > .03; M, V = band(m + g), band(v)
def abstand(a, b, x, y): q = spricht[a:b]; return 10 * np.log10((x[a:b][q] ** 2).mean() / (y[a:b][q] ** 2).mean()) if q.sum() > SR * .2 else None
for i, z in enumerate(Z, 1):
    a, b = int(z["von"] * SR), int(z["bis"] * SR); x = abstand(a, b, v, m + g)
    if x is not None: y = abstand(a, b, V, M); print(f"Szene {i:2d} {z['von']:5.1f}-{z['bis']:5.1f}  {x:5.1f} / {y:5.1f}" + ("   zu nah" if x < 6 or y < 8 else ""))
print(f"Gesamt {abstand(0, len(v), v, m + g):.1f} / {abstand(0, len(v), V, M):.1f}")
