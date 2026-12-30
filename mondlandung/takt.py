"""Legt jedes Sprechstück genau auf einen Schlag (145 BPM, erster Schlag bei 0,0 s) und schreibt ton/zeit.json und js/zeit.js.

Die Aufnahme wird an Satzzeichen in den Pausen geschnitten. pausen.json: {"nach": {"<satz>.<stück>": zusätzliche Schläge}, "ende": Sekunden}
"""
import json, subprocess, sys
import numpy as np
BPM = 145; SCHLAG = 60 / BPM; SR = 48000; P = json.load(open("pausen.json"))
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "ton/stimme.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
H = 240; e = np.sqrt(np.convolve(q ** 2, np.ones(960) / 960, "same"))[::H]; db = 20 * np.log10(e + 1e-6); i_ = lambda t: int(np.clip(t * SR / H, 0, len(db) - 1)); stumm = -43
stuecke = []
for z in json.load(open("ton/woerter.json")):
    teil, n = [], 1
    for k, w in enumerate(z["w"]):
        teil.append(w); letztes = k == len(z["w"]) - 1
        if letztes or w[0][-1] in ".?!:,":
            if not letztes:
                a, b = i_(w[2] - .12), i_(z["w"][k + 1][1] + .1); tief = a + int(np.argmin(np.convolve(e, np.ones(5) / 5, "same")[a:b]))
                if db[tief] > stumm: continue      # keine echte Pause: zusammenlassen
                ende = tief * H / SR
            else: ende = z["bis"]
            von = stuecke[-1]["bis"] if stuecke and n > 1 else z["von"]; stuecke.append(dict(id=f'{z["id"]}.{n}', satz=z["id"], w=teil, k=z["k"], von=von, bis=ende)); teil = []; n += 1
for s in stuecke:                                  # hörbarer Anfang und hörbares Ende
    a, b = i_(s["von"]), max(i_(s["von"]) + 2, i_(s["bis"])); laut = np.flatnonzero(db[a:b] > stumm); s["an"] = (a + laut[0]) * H / SR; s["aus"] = (a + laut[-1] + 1) * H / SR
    s["von"] = max(s["von"], s["an"] - .05); s["bis"] = min(s["bis"], s["aus"] + .10)
ids = [s["id"] for s in stuecke]; fremd = [k for k in P["nach"] if k not in ids]
if fremd: sys.exit(f"pausen.json nennt unbekannte Stücke: {fremd}\n{ids}")
k, aus = P.get("vor", 0), []
for s in stuecke:
    d = k * SCHLAG - s["an"]; um = lambda x: round(max(0, x + d), 3); f = s["von"] + d
    if f < 0: s["von"] -= f; f = 0
    aus.append(dict(id=s["id"], satz=s["satz"], t=" ".join(w[0] for w in s["w"]), k=s["k"], von=s["von"], bis=s["bis"], film=round(f, 4), schlag=k, a=um(s["an"]), b=um(s["aus"]), w=[[w, um(max(a, s["an"])), um(min(b, s["aus"]))] for w, a, b in s["w"]]))
    k = int(np.ceil((s["aus"] + d + P.get("luft", .05)) / SCHLAG)) + P["nach"].get(s["id"], 0)
dauer = round(np.ceil((aus[-1]["b"] + P["ende"]) / SCHLAG) * SCHLAG, 3)
json.dump(dict(dauer=dauer, saetze=aus), open("ton/zeit.json", "w"), ensure_ascii=False, indent=0)
open("js/zeit.js", "w").write("const ZEIT=" + json.dumps(dict(dauer=dauer, saetze=aus), ensure_ascii=False) + ";\n")
for z in aus: print(f'{z["schlag"]:4} {z["a"]:6.2f}-{z["b"]:6.2f} {z["id"]:12} {z["t"]}')
print(f"Filmlänge {dauer} s, {round(dauer / SCHLAG)} Schläge")
if dauer > 60.01: sys.exit("ACHTUNG: Der Film darf höchstens 60 Sekunden lang sein (145 Schläge).")
