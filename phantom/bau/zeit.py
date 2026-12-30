"""Verteilt die Sätze der Aufnahme auf den Film (mit Pausen für die Bilder) und schreibt js/zeit.js."""
import json
VOR = 0.30                      # Stille vor dem ersten Wort
ENDE = 7.2                      # Nachspann nach dem letzten Wort
PAUSE = dict(kilo=.45, null=.15, nennt=.15, phantom=1.7, museum=.15, drei=.25, laser=.1, falk=.35, jagt=.1, falle=.45,
             gitter=.45, geraeusch=.45, menschen=.55, hoch=1.0, undfalk=.25, klicken=.7, umdreht=.45, weg=.75,
             alarm=.35, streifen=.1, heli=.15, sucht=.8, katze=.1, niemand=.9, heim=.15, geschlagen=.5, tuer=.55, minka=.8,
             erzaehlt=.2, wkam=.15, wlas=.15, wtre=.6, undminka=.35, hoert=1.0, unddann=.6)
saetze = json.load(open("ton/woerter.json"))
t, aus = VOR, []
for z in saetze:
    d = t - z["von"]
    aus.append(dict(id=z["id"], t=z["t"], k=z["k"], von=z["von"], bis=z["bis"], film=round(t, 3),
                    a=round(z["a"] + d, 3), b=round(z["b"] + d, 3),
                    w=[[w, round(a + d, 3), round(b + d, 3)] for w, a, b in z["w"]]))
    t += z["bis"] - z["von"] + PAUSE.get(z["id"], 0)
dauer = round(aus[-1]["b"] + ENDE, 2)
json.dump(dict(dauer=dauer, saetze=aus), open("ton/zeit.json", "w"), ensure_ascii=False, indent=0)
open("js/zeit.js", "w").write("const ZEIT=" + json.dumps(dict(dauer=dauer, saetze=aus), ensure_ascii=False) + ";\n")
for z in aus: print(f'{z["a"]:6.2f} {z["b"]:6.2f} {z["id"]}', end=" | ")
print("\nFilmlänge", dauer)
