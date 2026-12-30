"""Verteilt die Sätze der Aufnahme auf den Film (Pausen aus pausen.json) und schreibt ton/zeit.json und js/zeit.js.

Regel des Kanals: 60 bis 80 Sekunden. Liegt der Film daneben, endet das Skript mit Fehler; dann die Pausen in pausen.json anpassen.
"""
import json, sys
# pausen.json: {"vor": .15, "ende": 3.2, "nach": {"satz-id": Sekunden}, "tempo": {"satz-id": 1.1}, "handlung": "satz-id"}
# tempo: Satz schneller sprechen lassen (Tonhöhe bleibt), höchstens 1.15. handlung: erster Satz der eigentlichen Geschichte, spätestens bei HANDLUNG_BIS
HANDLUNG_BIS = 10.0
P = json.load(open("pausen.json")); TEMPO = P.get("tempo", {})
saetze = json.load(open("ton/woerter.json")); ids = [z["id"] for z in saetze]
fremd = [k for k in [*P["nach"], *TEMPO, P["handlung"]] if k not in ids]
if fremd: sys.exit(f"pausen.json nennt unbekannte Sätze: {fremd}")
BPM = P.get("bpm", 0); RASTER = 30 / BPM if BPM and not P.get("frei") else 0       # "frei": 1 schaltet das Einrasten ab; bpm gesetzt: jeder Satz beginnt genau auf einem halben Schlag
t, aus = P["vor"], []
for z in saetze:
    f = TEMPO.get(z["id"], 1)
    if RASTER:
        an = t + (z["a"] - z["von"]) / f; k = round(an / RASTER); t += k * RASTER - an
        if t < 0 or aus and k * RASTER < aus[-1]["b"] + .05: t += RASTER
    um = lambda x: round(t + (x - z["von"]) / f, 3)      # Aufnahmezeit -> Filmzeit
    aus.append(dict(id=z["id"], t=z["t"], k=z["k"], von=z["von"], bis=z["bis"], film=round(t, 3), tempo=f, a=um(z["a"]), b=um(z["b"]),
                    w=[[w, um(a), um(b)] for w, a, b in z["w"]]))
    t += (z["bis"] - z["von"]) / f + P["nach"].get(z["id"], 0)
dauer = round(P.get("dauer") or aus[-1]["b"] + P["ende"], 2); KOPF = dict(dauer=dauer, **({"bpm": BPM} if BPM else {}), **{k: P[k] for k in ("takt0", "stille", "stimme_db", "kino", "stil") if k in P})       # dauer: feste Länge für Filme mit stummem Hauptteil, takt0: Raster verschieben, stille: [[von, bis]] ganz ohne Ton, stimme_db: Stimme lauter
json.dump(dict(**KOPF, saetze=aus), open("ton/zeit.json", "w"), ensure_ascii=False, indent=0)
open("js/zeit.js", "w").write("const ZEIT=" + json.dumps(dict(**KOPF, saetze=aus), ensure_ascii=False) + ";\n")
for z in aus: print(f'{z["a"]:6.2f}-{z["b"]:6.2f} {z["id"]:12} {z["t"]}')
print(f"Filmlänge {dauer} s, davon Pausen {sum(P['nach'].values()):.1f} s")
los = next(z["a"] for z in aus if z["id"] == P["handlung"]); print(f"Die Geschichte beginnt bei {los:.1f} s")
if max(TEMPO.values(), default=1) > 1.15: sys.exit("ACHTUNG: tempo über 1.15 klingt gehetzt.")
if los > HANDLUNG_BIS: sys.exit(f"ACHTUNG: Einstieg zu lang, die Geschichte muss bis {HANDLUNG_BIS:.0f} s losgehen.")
if not P.get("kurz") and not 60 <= dauer <= 80: sys.exit("ACHTUNG: erlaubt sind 60 bis 80 Sekunden (\"kurz\": 1 in pausen.json nur, wenn der Nutzer einen kürzeren Film bestellt hat).")
