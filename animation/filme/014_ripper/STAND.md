# 014 Jack the Ripper, echter Stil

**Stand 29.12.2026:** 5-Sekunden-Probe, vom Nutzer bestellt („Ja mach die 5 Sekunden Probe mit Jack the Ripper“). Ohne Stimme, 0 Credits. Der ganze Film kommt erst, wenn der Nutzer die Probe gut findet.

Geliefert am 29.12.2026 gegen 01:25 Uhr (`jack-the-ripper-probe.mp4`, nicht im Git). Gemessen: Hand, Hut und Kopf höchstens 2,8 mm ineinander, Mantel und Körper höchstens 5 mm (Stichprobe alle 10 Bilder), Helligkeit springt nirgends. Rechenzeit: Stoff 5 Minuten, 120 Bilder rund 20 Minuten.

Drei Einstellungen in einer Gasse (`echt/szene.py`, Szene `gasse`, 120 Bilder):
1. 0 bis 2,0 s: Mann mit Zylinder kommt aus dem Nebel, „Jeder kennt seinen NAMEN.“
2. 2,0 bis 3,3 s: nah, die Hand fasst die Krempe und hebt den Hut, „Niemand kennt sein GESICHT.“
3. 3,3 bis 5,0 s: er verbeugt sich höflich, sein Schatten behält den Hut auf und hebt eine Klauenhand.

Signalfarbe Rot (`#ff3b30`): Halstuch, Hutband, Schlüsselwörter.

## Dateien
- `echt/wer.py`: Körper, Gang, Hutgriff, Mantel (Jacke und Schoß); `wer.py` rechnet den Stoff (etwa 5 Minuten), `wer.py .3 .85` nur ein Stück.
- `echt/griff_hut.py` sucht den Griff an der Krempe (alle Gelenke zugleich, `such 0`, etwa 1 Minute) → `griff.json`.
- `echt/vorschau.py vorn|seite|mess`: Bewegung ohne Stoff als Bilderreihe (4 Sekunden) und Messung Hand, Hut, Kopf, Rumpf.
- `echt/szene.py <Ordner> <Breite> <Proben> gasse[:Sek,…] | stand:<Bild> | umriss:Sek,…`; `OHNESTOFF=1` prüft Licht und Kamera ohne Stoffrechnung.
- `echt/ton.py`: Schritte, Glocke, Stoff, Schatten (selbst erzeugt). `echt/fertig.js`, `film.js`, `worte.js`, `probe.json`: Fertigmachen.

## Gelernt (gilt auch für andere Filme)
- Griff an dünnen Dingen (Krempe): nicht Hand vorgeben und Finger schließen, sondern Handgelenk, Finger und Daumen gemeinsam suchen lassen. Ergebnis 0,7 mm Abstand, nichts steckt drin, Handgelenk nur 18 Grad geknickt.
- Lange Mäntel brauchen wenig Reibung am Körper (`simuliere(..., reibung=1.5)`) und wenig Luft (`luft=.15`), sonst klettert der Saum beim Gehen von 3 auf 4,5 dm hoch.
- Ausgefranste Säume mit `saum()` auf eine Ebene ziehen; ausgeschnittene Stoffteile ganz weglassen, sonst fallen lose Punkte endlos.
- Eigenwilliger Schatten: zweite Figur ohne Stoffrechnung, für die Kamera unsichtbar, nur im Wandlicht als Schattenwerfer; echter Mann im selben Licht ausgenommen.
