# Film 14: Nix springen auf dem Sofa

Zweiter Account (nicht Schattenfakten). Bestellt am 28.12.2026: „18 Uhr das nächste aber mach nur ca 30 Sekunden und nur Stimme bis zum Lied. Gib mir auch nur die Version ohne Lied wo ich das Lied rein mache. Also Intro kennst du ja und dann Lied und dann ist das Video irgendwann vorbei nach 30-40 Sekunden“.

**Anders als Film 11 bis 13:** Nach dem Lied kommt nichts mehr. Stimmen nur im Vorspann, dann läuft das Lied des Nutzers bis zum Ende, die Geschichte geht stumm mit Schrift weiter. Verschickt wird nur `film-ohne-musik.mp4`; die Fassung mit eigener Musik gibt es nur zum Prüfen.

**Zahlen von Film 13 (Bildschirmfotos des Nutzers, 28.12.2026, rund 5 Stunden nach dem Hochladen):** 5.253 Aufrufe, im Schnitt 20,2 von 57 Sekunden geschaut, die meisten sind bei Sekunde 1 weg. Darum ruft Mama hier schon nach 0,8 s, und der Kopf ist vom ersten Bild an unterwegs.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Staub aus dem Sofa, und es kommt wirklich Staub heraus. Alle Figuren erwachsen. Eltern schimpfen und springen nie, Oma darf mitspringen. Niemand wird verletzt, auch beim geplatzten Beutel nicht. Weiße Nase genau wie in Film 11 (`weissnase`). Text deutsch, nur die Aussprache polnisch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 sofa/zeitplan.py`)
1. Vorspann (0–11,5 s): Kopf auf dem Tisch, links nach rechts; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist nur Staub! Aus dem Sofa!“ (zeigt auf das neue Sofa) – „In meinem SOFA?!“ – er zittert und trommelt: „Ich bin SO fit!“ – „Ich spring den raus!“ – Mama stellt sich davor: „Nix springen! Da ist noch FOLIE drauf!“
2. Lied (ab 11,48 s bis zum Ende, gleiche Takte wie Film 7 bis 13): Du springst vom Tisch aufs Sofa, die Folie knistert, es kommt echt Staub heraus, das Sofa spuckt alles aus (Fernbedienung, Socke, Schlappen, Pierogi), Oma findet ihre Zähne wieder, Papa kommt aus der Ritze („war seit Donnerstag weg“), Mama saugt, der Beutel wird immer dicker, BUMM, alles ist weiß, Oma ist jetzt auch fit, nur Mama springt nicht („MEINE FOLIE!“).
3. Schluss (33,2–36,3 s, nur Schrift): „Mama? Warum ist DEINE Nase weiß?“ – Mama mit weißer Nase und riesigen Augen: „Staub.“

## Bauen
Wie Film 13, dazu `stil/sofa.js`: Sofa mit Folie (`druck`, `wackel`, Schild NEU!), Bürstsauger (`beutel(k)` von schlaff bis riesig, Griff bei `GRIFF`), Fernbedienung, Socke, Gebiss, Pierog, Schlappen, Münze. Raum, Fenster, Bilder, Schrank und Radio aus `stil/stube.js`. In `szenen.js`: `auf` (springen auf dem Sofa), `steckt` (Papa in der Ritze), `saugt` (Mama am Sauger), `fliegt` (Sachen aus der Ritze), `weisswelt` (alles eingestaubt).
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 230 Credits, fertig, nicht noch einmal bezahlen.

## Stand (28.12.2026)
Fertig gebaut und geprüft am 28.12.2026 gegen 17:00 (deutsche Zeit), geschickt am 28.12.2026 um 18:00 (deutsche Zeit), Rückmeldung offen: `sofa/film-ohne-musik.mp4`, `sofa/titelbild.jpg`, Text aus `beschreibung.txt`.
- Geprüft: 1087 Bilder, 36,2 s, kein Flackern, keine schwarzen Stellen, ab dem Lied wirklich still, −14 LUFS, alle Sätze zu verstehen.
- Über Oma steht „HATSCHI!“, nicht „SCHNIEF“: Niemand zieht etwas hoch, es fliegt nur Staub.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, letzte Szene ab 33,16 s, Filmende 36,3 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 13).
- Credits: 230 (Mama 114, Patryk 116). Mamas erster Satz kommt aus `garten/`, der Chor der Prüffassung aus `cabrio/`. Prüffassung: das Stück aus `bett/` in es-Moll, wird nicht verschickt.
- Fehlen die MP4 (nicht im Git, rund 15 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js sofa sofa/bilder 4` (rund 8 Minuten), `bash bau/film.sh sofa`.
