"""Verteilt die Sätze der Aufnahme auf den Film (mit Pausen für die Bilder) und schreibt js/zeit.js."""
import json
VOR = 0.30                      # Stille vor dem ersten Wort
ENDE = 3.6                      # Nachspann nach dem letzten Wort
PAUSE = dict(klaut=.15, keiner=1.5, paris=.1, zu=.2, drin=.1, kasten=.35, waerter=.35, wand=.3, rahmen=.35, tuer=.75,
             klempner=.3, auf=.75, dienstag=.1, maler=.3, foto=.3, nicht=.6, picasso=.45, spur=.35, finger=.1, merkt=.5,
             polizist=.2, fragt=.25, glaubt=.2, geht=.5, raum=.35, kiste=.2, boden=.5, jahre=.75, schlange=.2, leer=.7,
             dreizehn=.15, ichhabe=.1, preis=.3, prueft=.45, echt=.35, polizei=.6, strafe=.15, sieben=.45, beruehmt=.7, frage=.7)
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
