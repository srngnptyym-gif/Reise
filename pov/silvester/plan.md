# Film 16: Nix springen an Silvester

Zweiter Account (nicht Schattenfakten). Bestellt am 30.12.2026: „18 Uhr das nächste Video bitte. Auch so kurz“ (also wie Film 14 und 15: rund 36 Sekunden).

**Gebaut wie Film 14 und 15:** Stimmen nur im Vorspann, dann läuft das Lied des Nutzers bis zum Ende, die Geschichte geht stumm mit Schrift weiter. Verschickt wird nur `film-ohne-musik.mp4`; die Fassung mit eigener Musik gibt es nur zum Prüfen.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Streusalz, der Sack steht daneben. Niemand isst Salz. Kein Alkohol, auch kein Sekt. Feuerwerk nur draußen weit weg am Himmel, nie im Zimmer oder in der Hand. Alle Figuren erwachsen. Eltern schimpfen und springen nie, Oma darf mitspringen. Weiße Nase genau wie in Film 11 (`weissnase`). Text deutsch, nur die Aussprache polnisch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 silvester/zeitplan.py`)
1. Vorspann (0–11,5 s): Kopf auf dem Tisch, links nach rechts; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist nur Streusalz! Für den guten Rutsch!“ (und rutscht) – „Im WOHNZIMMER?!“ – „Ich spring ins neue JAHR!“ – „Nix springen! Es ist erst ACHT!“
2. Lied (ab 11,48 s bis zum Ende, gleiche Takte wie Film 7 bis 15): Uhr groß, „Es ist erst acht“, 3, 2, 1, du springst vom Sofa; die Uhr springt mit (21, 22, 23, 24 Uhr); Feuerwerk im Fenster, das Jahr reißt ab; Mama: „Ich hab noch WICKLER drin!“; jeder Sprung ist ein Jahr (2027 bis 2080); Papa ist eingenickt, sein Bart wächst bis über den Teppich („Ist schon ZWÖLF?“); Oma ist 104 und springt trotzdem; der Nachbar mit weißem Bart: „Seit 40 JAHREN dieses Gehüpfe!“; Seilspringen mit den zwei Bärten; nur Mama springt nicht („Es ist erst ACHT!“).
3. Schluss (33,2–36,3 s, nur Schrift): Mama: „Spring ZURÜCK!“ – Uhr und Jahre laufen rückwärts – wieder acht Uhr, der Kopf liegt wieder auf dem Tisch. Das letzte Bild geht nahtlos ins erste über, der Film läuft als Schleife.

## Bauen
Wie Film 15, dazu `stil/silvester.js`: Wohnzimmer mit Tür (`auf`), Wanduhr (`stelle`, `hopp`), Jahreszahl (`zeige`, `blatt`), Feuerwerk im Fensterbild (`lass`), Konfetti (`regne`), Salzsack, Partyhüte, Vollbart im Gesicht (`vollbart`), wachsender Bart entlang einer Linie (`bart` mit `leg`), Knoten, Stock. In `szenen.js`: `uhr`, `kalender`, `schlaeft` (Papa auf dem Sofa), `papabart`, `seil`, `haelt`, `huepfseil` (Seilspringen, Umlauf zwei Schläge), `anfang` (erstes Bild, am Ende noch einmal für die Schleife).
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 173 Credits, fertig, nicht noch einmal bezahlen.

## Stand (30.12.2026)
Fertig gebaut und geprüft am 30.12.2026 mittags, geschickt am 30.12.2026 um 18:00 (deutsche Zeit), Rückmeldung offen: `silvester/film-ohne-musik.mp4`, `silvester/titelbild.jpg`, Text aus `beschreibung.txt`.
- Geprüft: 1087 Bilder, 36,2 s, kein Flackern, keine schwarzen Stellen, ab dem Lied wirklich still, −14 LUFS, alle Sätze zu verstehen, letztes Bild passt ans erste.
- Der Zeigefinger aus `stil/puppe.js` sitzt mitten auf der Faust und sieht von hinten wie ein Mittelfinger aus. In `szenen.js` (oben bei `LEUTE.forEach`) sitzt er jetzt neben dem Daumen, die anderen Finger sind als Knöchel zu sehen. Für neue Filme übernehmen.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, letzte Szene ab 33,16 s, Filmende 36,3 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 15).
- Credits: 173 (74 + 99). Mamas erster Satz und „Nix springen!“ sind schon bezahlte Aufnahmen aus `garten/` und `sofa/`. Prüffassung: das Stück aus `bett/` in a-Moll, wird nicht verschickt.
- Fehlen die MP4 (nicht im Git, rund 15 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js silvester silvester/bilder 4`, `bash bau/film.sh silvester`.
