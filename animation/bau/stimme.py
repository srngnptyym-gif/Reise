"""Prüft, ob die Aufnahme tief bleibt (leichtes Schwanken ist erlaubt): python ../../bau/stimme.py [aufnahme.mp3]

Misst Tonhöhe und Sprechtempo jedes Satzes (braucht ton/woerter.json aus ausrichten.py). Vorbild ist der Mona-Lisa-Film mit rund 100 Hz.
Endet mit Fehler, wenn ein Satz nach oben ausreißt oder die Stimme insgesamt zu hoch liegt.
"""
import json, subprocess, sys
import numpy as np, parselmouth
HOCH, MITTE = 150, 118      # Hz: Obergrenze je Satz und für den Median der ganzen Aufnahme (Mona Lisa: höchster Satz 139, Median 103)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1] if len(sys.argv) > 1 else "ton/stimme.mp3", "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
p = parselmouth.Sound(x, 24000).to_pitch_ac(time_step=.01, pitch_floor=55, pitch_ceiling=350, very_accurate=True); t, f = p.xs(), p.selected_array["frequency"]; aus = []
for z in json.load(open("ton/woerter.json")):
    v = f[(t >= z["von"]) & (t <= z["bis"]) & (f > 0)]; w = z["w"]; satz = " ".join(a[0] for a in w); tempo = sum(len(a[0]) for a in w) / (w[-1][2] - w[0][1])
    if len(v) < 5: print(f'{z["id"]:12}  geflüstert         {satz}'); continue
    m = np.median(v); zu = bool(m > HOCH and len(v) > 25); aus += [z["id"]] * zu; print(f'{z["id"]:12} {m:4.0f} Hz {tempo:5.1f} Z/s  {"ZU HOCH" if zu else "       "} {satz}')
g = np.median(f[f > 0]); print(f"Ganze Aufnahme: {g:.0f} Hz")
if aus or g > MITTE: sys.exit(f"STIMME ZU HOCH: {aus or 'insgesamt zu hoch'}")
print("STIMME OK")
