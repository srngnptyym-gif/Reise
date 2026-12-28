# Stilsuche (28.12.2026)

Auftrag des Nutzers: einen neuen Animationsstil finden, falls die bisherigen Filme nicht laufen.
Er soll zwischen den Puppenfiguren (zu unrealistisch, machen viele) und dem echten 3D der Radium Girls
(zu aufwendig, Personen sehen nicht gut aus) liegen, sich deutlich abheben und zum Markenzeichen werden.
Die Uhr aus dem Radium-Film gefiel ihm sehr. Ein Film mit Kartenflug war **nicht** gemeint.

Regel aus dem Vergleich: keine echten Gesichter. Gegenstände, Licht und Material sind die Stärke.

| Nr. | Stil | Idee |
|---|---|---|
| 1 | Dingköpfe | Jede Figur trägt als Kopf das Ding, um das es in der Geschichte geht (Uhr, Bullauge, leerer Rahmen). **Empfehlung** |
| 2 | Schattenmenschen | Menschen sind schwarz, nur Lichtkante und glühende Augen. Passt zum Namen |
| 3 | Statuen mit Rissen | Menschen aus Marmor, Risse glühen |
| 4 | Geister aus Licht | Menschen aus leuchtendem Staub, der verweht |

Dateien: `proben.py` (Standbilder), `clip.py` (Bewegungstest), `ton.py`, `schnitt.py` (Leuchten, Blätter, Clip).
**Entscheidung des Nutzers am 28.12.2026: Mischung aus 1 und 2.** Erster ganzer Film als Probe: Radium Girls (`filme/027_radium/radium-girls-hausstil.mp4`, 28.12.2026). Ob der Stil bleibt, entscheidet der Nutzer danach.

Regeln für die Mischung:
- Hauptfigur trägt das Ding der Geschichte als Kopf (Krieg: Helm, Funkgerät, Periskop; Mittelalter: geschlossener Ritterhelm, Glocke, Sanduhr).
- Alle anderen sind schwarze Schatten mit Lichtkante und glühenden Augen (Soldaten, Menschenmengen, Tiere, Dinosaurier).
- Bei Themen mit vielen Opfern nur Schatten, keine Dingköpfe: sonst wirkt es wie ein Witz.
- Gefühl kommt über den Kopf (Uhr bleibt stehen, Wasser schwappt, Licht flackert) und über Hände, nicht über Mimik.
- Noch nicht getestet: laufende und kämpfende Figuren, Hände. Bisher nur Oberkörper am Tisch.
- Jede Szene braucht eine helle Leuchtfarbe, sonst ist sie auf dem Handy zu dunkel.

Angehalten auf Wunsch: Kartenflüge (`filme/027_radium/szenen5.py`, `drei_d/karte.py`) und die gemalte zweite Fassung
der Radium Girls (`szenen4.py`). Für einen Film zur Kubakrise gibt es schon eine Sprachaufnahme (383 Credits, 43 s,
im ElevenLabs-Konto unter "Eilmeldung! Im Atlantik …"); der Film war nicht bestellt.

**Rückmeldung am 28.12.2026 zum ersten ganzen Film:** Schattenfiguren als Grundgerüst gut, aber Uhr als Kopf und glühendes Gesicht nicht. Daraus entstand der Trickfilm-Stil mit gezeichneten Schattenfiguren: `gemeinsam/schatten.js`, Film `filme/027_radium/radium-girls-schatten.mp4`, Beschreibung in `ABLAUF.md`.

**Neue Richtung am 28.12.2026:** kein Zeichentrick, sondern fast echte Kleidung, Dinge und Orte, die Gesichter bleiben im Schatten. Probe: `filme/027_radium/echt/`, Regeln in `ABLAUF.md` unter „Echter Stil mit Schattengesichtern“.
