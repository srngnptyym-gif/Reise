"""Verteilt die Sätze der Aufnahme auf den Film (Pausen aus pausen.json) und schreibt ton/zeit.json und js/zeit.js.

Regel des Kanals: 60 bis 80 Sekunden. Liegt der Film daneben, endet das Skript mit Fehler; dann die Pausen in pausen.json anpassen.
"""
import json, sys
P = json.load(open("pausen.json"))          # {"vor": .3, "ende": 3.2, "nach": {"satz-id": Sekunden}}
saetze = json.load(open("ton/woerter.json")); ids = [z["id"] for z in saetze]
fremd = [k for k in P["nach"] if k not in ids]
if fremd: sys.exit(f"pausen.json nennt unbekannte Sätze: {fremd}")
t, aus = P["vor"], []
for z in saetze:
    d = t - z["von"]
    aus.append(dict(id=z["id"], t=z["t"], k=z["k"], von=z["von"], bis=z["bis"], film=round(t, 3), a=round(z["a"] + d, 3), b=round(z["b"] + d, 3),
                    w=[[w, round(a + d, 3), round(b + d, 3)] for w, a, b in z["w"]]))
    t += z["bis"] - z["von"] + P["nach"].get(z["id"], 0)
dauer = round(aus[-1]["b"] + P["ende"], 2)
json.dump(dict(dauer=dauer, saetze=aus), open("ton/zeit.json", "w"), ensure_ascii=False, indent=0)
open("js/zeit.js", "w").write("const ZEIT=" + json.dumps(dict(dauer=dauer, saetze=aus), ensure_ascii=False) + ";\n")
for z in aus: print(f'{z["a"]:6.2f}-{z["b"]:6.2f} {z["id"]:12} {z["t"]}')
print(f"Filmlänge {dauer} s, davon Pausen {sum(P['nach'].values()):.1f} s")
if not 60 <= dauer <= 80: sys.exit("ACHTUNG: erlaubt sind 60 bis 80 Sekunden.")
