# Film 13: Nix springen auf dem Bett

Zweiter Account (nicht Schattenfakten). Bestellt am 27.12.2026: „Heute 18 Uhr das nächste“. Gebaut wie Film 12: Anfang ohne Spruch und ohne Erzähler, Kopf auf dem Tisch, weiße Nase, rote Augen, harmlose Ausrede, er muss springen, Mama verbietet es, dann das eigene Lied des Nutzers.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Babypuder, und die Flasche liegt von Anfang an auf dem Tisch. Alle Figuren erwachsen (Patryk ist 32, Vollbart; ein Baby kommt nur im Text vor). Eltern schimpfen und tanzen nie, Oma darf mitspringen. Niemand wird verletzt oder gehauen, auch beim Krach durch den Boden springen alle weiter. Weiße Nase genau wie in Film 11 (`weissnase`), nicht mehr. Text deutsch, nur die Aussprache polnisch; der Nachbar spricht normales Deutsch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 bett/zeitplan.py`)
1. Vorspann (0–11,5 s): Nacht, 2:59 Uhr, Papa schnarcht mit Schlafmaske. Kopf auf dem Tisch, links nach rechts; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist Babypuder!“ – „Babypuder?! Wir haben kein Baby!“ – er zittert und trommelt: „Ich bin SO wach!“ – hüpft auf der Stelle und zeigt auf das Bett: „Ich muss springen!“ – Mama stellt sich davor: „Nix springen! Bett ist neu!“
2. Lied (11,48–33,16 s, gleiche Takte wie Film 7 bis 12): Der Radiowecker springt auf 3:00, du springst vom Tisch ins neue Bett, Papa fliegt bei jedem Sprung hoch und schläft weiter, das Kissen platzt, dein Kopf kommt bei Oma oben aus dem Boden, Oma springt durch das Loch hinterher, Mama und Papa sind voller Federn und sehen aus wie Hühner (Papa legt ein Ei), unten sitzt Herr Krause wach im Bett und klopft mit dem Besen, alle springen außer Mama und Papa, es klopft an der Tür (Schlussschlag: Tür auf).
3. Danach: „Guten Tag. Ich wohne unten. Ich kann nicht schlafen!“ – „Ich auch nicht! Seit DREI Tagen!“ – „Und was ist das Weiße hier?“ – Papa als Huhn mit der Flasche: „Babypuder.“ – „Sie haben doch gar kein Baby!“ – „Noch nicht.“ – Mama guckt – Papa drückt auf die Flasche, pfft – der Nachbar hat eine weiße Nase: „Ich bin SO wach!“ – jetzt springt er auch – das Bett kracht durch den Boden – Mama hängt im Loch: „Nix springen, hab ich gesagt!“

## Bauen
Wie Film 12, dazu `stil/bett.js`: Schlafzimmer mit Tür (`auf`) und Löchern in Decke und Boden (`loecher`), Omas Zimmer darüber, Zimmer des Nachbarn darunter, goldenes Bett (`druck`, `wackel`), Steppdecke und Schlafmaske an Papa, Radiowecker (`zeit`, `puls`), Puderflasche, Federn (`fall`, `platz`, `frei`), Huhn-Verkleidung für jede Figur, Nachbar mit Zipfelmütze, Besen, Ei. Papa liegt mit `schlaeft` auf dem Rücken.
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 520 Credits, fertig, nicht noch einmal bezahlen.

## Stand (27.12.2026)
Fertig gebaut und geprüft am 27.12.2026 gegen 16:00, geschickt am 27.12.2026 um 18:00 (deutsche Zeit), Rückmeldung offen: `bett/film-ohne-musik.mp4` (freier Platz für das eigene Lied), `bett/film.mp4` (eigene Musik), `bett/titelbild.jpg`, Text aus `beschreibung.txt`.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, Schlussschlag bei 33,16 s, Filmende 56,9 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 12).
- Credits: 520 (vier Aufnahmen: 145,5, 153,5, 141,5 und 79,5). Mamas erster Satz kommt aus `garten/`, der Chor aus `cabrio/`. Eigene Musik: gis-Moll, Wecker-Rave mit Federbass, Weckerpiepen und Uhrenticken.
- Geprüft: 1707 Bilder, 56,9 s, kein Flackern, keine schwarzen Stellen, freier Platz im Lied wirklich still, −12 LUFS (mit Musik) und −14 LUFS (ohne), alle Sätze zu verstehen.
- Fehlen die MP4 (nicht im Git, rund 20 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js bett bett/bilder 4` (rund 12 Minuten), `bash bau/film.sh bett`.
