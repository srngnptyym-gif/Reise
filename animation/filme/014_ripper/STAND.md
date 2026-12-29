# 014 Jack the Ripper, echter Stil

**Stand 29.12.2026, 03:45 Uhr: ganzer Film fertig und geliefert** (vom Nutzer bestellt: „Ja mach einmal um 4:00 Uhr den ganzen Film fertig“). 39,9 Sekunden, 1080×1920, 24 Bilder je Sekunde. Hauptfassung `jack-the-ripper.mp4` mit leiser eigener Melodie, dazu `jack-the-ripper-ohne-melodie.mp4` (beide nicht im Git), `titelbild.png`, `beschreibung.txt`, `fakten.md`. Vorher am selben Tag: 5-Sekunden-Probe.

Zwei Stimmen: Erzähler „Schattenfakten“ und der Ripper selbst, tiefer gemacht. Zusammen 410 ElevenLabs-Credits. Nicht neu aufnehmen.

Schnittfolge (Sekunden): Gasse 0 bis 4,3 | Laternen gehen aus bis 9,1 | Polizist, Schatten hebt den Zylinder bis 12,6 | Brief fällt bis 15,4 | „Dear Boss“ bis 16,7 | Ripper spricht bis 21,9 | Unterschrift bis 23,8 | Zeitungen und Münzen bis 27,7 | Hand schreibt bis 31,1 | Reporter, Schatten bekommt Zylinder bis 35,1 | leere Gasse, nur der Schatten bis 39,9.

Gemessen am fertigen Film: Helligkeit springt im Mittel 0,17 (kein einzelnes helles Bild), −14,4 LUFS, Spitze −1,8 dB, Stimme 11 dB über allem anderen, alle Untertitel im freien TikTok-Bereich.

**Neu bauen:** Bilder je Szene mit `echt/szene.py` (nur `gasse`) und `echt/szenen14.py`, dann `echt/szene_fertig.sh <Szene> <Bilderzahl>` und `echt/film_bauen.sh <Ordner>`. Vorher `umgebung.sh` laden.

## Die erste Szene (aus der Probe)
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
