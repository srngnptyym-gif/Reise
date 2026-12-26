# Film 10: Nix springen auf der Hochzeit

Zweiter Account (nicht Schattenfakten). Bestellt am 26.12.2026 nach Film 9: „Ja der Look ist gut. Wenn es geht mach den polnischen Akzent noch bisschen mehr aber er ist schon ganz gut. Für 13:00 das nächste“.
Also gleicher Bau und gleicher Knet-Look wie Film 9 (`weihnachten/`), stärkerer Akzent, eigenes Lied des Nutzers läuft durch. Lieferung 26.12.2026, 13:00 Uhr deutscher Zeit (12:00 UTC).

**Regeln:** Zustand nur über riesige Pupillen, rote Augenränder, mahlenden Kiefer und Unsinn zeigen. Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags. Alle Figuren erwachsen, auch das Brautpaar und die Figuren auf der Torte.
Eltern schimpfen und tanzen nie, Oma und Braut dürfen mitspringen. Niemand wird verletzt oder gehauen. Text deutsch, nur die Aussprache polnisch. Vor dem Lied ist der Tisch leer („Gibt noch nix zu essen“).

## Geschichte (Schläge und Sekunden: `python3 hochzeit/zeitplan.py`)
1. Vorspann (0–11,5 s): Spruch „das Licht ausgeknipst“ → völlig drauf zwischen dem Brautpaar → „Warum du kaust? Gibt noch nix zu essen!“ – „Vorfreude, Mama.“ → „Heute du nix springen! Torte hat fünf Etagen!“ → „Und rate mal, wer DJ ist.“ Oma.
2. Lied (11,48–33,16 s, gleiche Takte wie Film 7 bis 9): du springst auf den Tisch, die Torte springt mit und kippelt, Papa rennt dahinter hin und her, du hältst eine Rede („Ich liebe euch.“ – „Wer seid ihr?“), das Tortenpaar guckt dich an („Spring.“),
   die Braut macht mit, Oma dreht durch, Flug, Platsch in die Torte, Papa zieht den Stecker (Schlussschlag).
3. Danach: „Was ich habe gesagt?“ – „Nix springen.“ – „Und wo du sitzt?“ – „In … Torte.“ – Papa: „Ich hole neue Kuchen. Von Tankstelle.“ – „Und Oma? Oma hat den Brautstrauß gefangen.“ – Oma: „Jetzt ICH heiraten!“ – Torte Nr. 2 (minus 30 Prozent), und du guckst sie schon wieder an.

## Bauen
Wie Film 9, dazu `stil/saal.js`: Festsaal, Tanzfläche, Torte (`wippe` schiebt sie schief), Tortenhaufen, DJ-Pult, Brautpaar, Festkleidung für die Familie. Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 522 Credits, fertig, nicht noch einmal bezahlen.

## Stand (26.12.2026, mittags)
Geschickt am 26.12.2026 kurz vor 12 Uhr deutscher Zeit (eine Stunde früher als bestellt), Rückmeldung offen. Geschickt wurden: `hochzeit/film-ohne-musik.mp4` (freier Platz für das eigene Lied), `hochzeit/film.mp4` (eigene Musik), `hochzeit/titelbild.jpg`, Text aus `beschreibung.txt`.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, Schlussschlag bei 33,16 s, Filmende 51,1 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 9).
- Credits: 522. Eigene Musik: fis-Moll, im Intro und am Schluss der Hochzeitsmarsch von Wagner (1850, gemeinfrei) selbst eingespielt.
- Geprüft: 1534 Bilder, freier Platz 11,49–33,15 s wirklich still, alle Sätze verständlich, keine Stimme im Lied. Die am stärksten gefärbten Sätze („Vorfreude“, „Ich hole neue Kuchen“, „Jetzt ich heiraten“) versteht man mit der Sprechblase.
- Fehlen die MP4 (nicht im Git, rund 15 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js hochzeit hochzeit/bilder 4` (rund 10 Minuten), `bash bau/film.sh hochzeit`.
