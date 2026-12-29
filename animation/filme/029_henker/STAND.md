# 029 Der Henker von Nürnberg, Teil 1 (von 3)

**Fertig und geliefert am 29.12.2026.** 40,9 Sekunden, 25 Einstellungen, zwei Stimmen (Erzähler „Schattenfakten“, Markgraf). ElevenLabs: 463 Credits, nicht neu aufnehmen.

Der Nutzer wollte statt der leeren Bühne richtig gebaute, helle, bunte Orte (Vorbild vm.tiktok.com/ZGdVUmFtS), Gesichter bleiben schwarz. „Teil 1“ steht nur auf dem Titelbild, nicht im Film. Teil 1 endet mit einer offenen Frage und auf Wunsch des Nutzers mit „Das erfährst du in Teil 2“ (`ton/teil2.mp3`), dabei fährt die Kamera zum Käfigschatten hoch. Teil 2 und 3 erst, wenn der Nutzer Teil 1 gesehen hat.

**Bausteine für Teil 2 und 3** (alles in `echt/`)
- `orte29.py`: `markt('hof'|'franz', versatz=(x, y, Grad))` (Marktplatz am Tag, Platz vor der Stadtmauer am Abend), `stube('henker'|'baecker')`, `haus(...)` für weitere Fachwerkhäuser.
- `figuren.py`: Rollen in `ART`, Farben in `F_`, rote Hand mit `roete(rechts, links)`, Goldmuster `brokat`.
- `dinge29.py`: Schwert, Seile, Galgenbalken, Käfig mit Vogel, Hackblock, Brot, Kerze, Pult, Tagebuch, fliegende Seiten.
- `bewegung29.py`, `szenen29.py`: Bewegungen und Einstellungen.

**Neu bauen:** `umgebung.sh` laden, `echt/stoff29.py <Rolle>…` (Kleidung, je Rolle rund fünf Minuten), `echt/szenen29.py <Ordner> 720 1 <Szene>:alle`, `echt/szene_fertig.sh <Szene>`, `echt/worte.py`, `echt/film_bauen.sh <Ordner>`, `titelbild.py <Bild> 1`.

**Was beim Bau geholfen hat**
- Bilder in 720 Breite mit nur einem Rechendurchgang sehen nach dem Entrauschen gleich gut aus wie mit dreien und sind doppelt so schnell; vier Rechner nebeneinander mit `KERNE=1` oder `KERNE=2` statt vier mal alle Kerne. Zusammen etwa dreimal so schnell: 943 Bilder in rund 80 Minuten.
- Rutscht bei heftigen Armbewegungen der gerechnete Ärmel vom Arm, setzt `echt/aermel_fest.py <Rolle>:<R|L|RL>` ihn wieder fest. Hier nötig bei hieb, koepft, menge, steht, so_vater.
- Schnelle Schwenks brauchen 13 Zwischenbilder, sonst sieht man Stufen.
- Untertitel, die auf dem Wichtigsten im Bild lägen, werden in `worte.py` (`HOCH`) verschoben.

**Vorgabe des Nutzers für Teil 2 und 3 (29.12.2026):** Der Look gefällt. Aufwand sparen, wo es geht: keine gefalteten Hände, wenig und einfache Gesten. Also vorhandene Orte und Figuren wieder nutzen, Kleidung nur dort rechnen, wo man sie sich bewegen sieht, Hände hängen lassen oder einfach halten, Spannung über Kamera, Schnitt und Gegenstände.

## Teil 2 (fertig 29.12.2026, Ordner `teil2/`)

35,3 Sekunden, 17 Szenen, Stimme 426 Credits (ein Take). Schlichter Look: glatte Kleidung ohne Stoffrechnung, Haare als Form, Hände hängen. Wochennutzung von 27 auf 30 %, darin steckt auch der gleichzeitig laufende Chat für Teil 3.

**Wunsch des Nutzers (29.12.2026):** „Ja versuche es ein wenig schneller zu machen. Also so wie du gesagt hast. Es soll mehr passieren ohne dass irgendwas buggt.“ Umgesetzt mit flachen Auflagen über dem gerechneten Bild:
- `auflagen.js`: Etikett, Namensschild mit Strich, Zettel mit Haken, Stempel, Zähler, kurzer Ruck auf ein Wort (`RUECKE`), Wackeln (`STOESSE`), engerer Ausschnitt, wo eine Kulisse im Bild aufhört (`RAND`).
- `spuren.py` → `spuren.js`: Bildpunkte von Stellen im Raum je Bild, damit Schilder an Figuren mit der Kamera mitwandern (rechnet keine Bilder).
- `glatte_fahrt.py`: schließt die Stufen in einer schnellen Fahrt.

**Neu bauen:** `ton/plan.py`, `szenen2.py <Ordner> 720 1 <Szene>:alle` (vier Rechner mit `KERNE=1`, rund 45 Minuten), `beruhigen.py` je Szene (huete stattdessen `glatte_fahrt.py`, geld unverändert kopieren), `worte.py`, `film_bauen.sh <Ordner> .`, `../titelbild.py <Bild aus tisch> 2 330`.

**Vor dem Rechnen prüfen:** Ränder aller Kulissen im ersten und letzten Bild (Hügel und Wand hörten im Bild auf), Kragenspitzen hinter Gegenständen vor der Brust (Buch 0.42 weiter vor).
