# Film 9: Nix springen an Weihnachten

Zweiter Account (nicht Schattenfakten). Bestellt in der Nacht zum 26.12.2026: „nochmal so ein Video wie eben“ (Film 8, `freibad/`), wieder polnischer Akzent, eigenes Lied des Nutzers läuft durch,
„du“ (Bartek, 32, erwachsen) bist völlig drauf. Dazu: „Mach es auch so ähnlich“ wie zwei Beispielvideos, also neuer weicher Knet-Look mit klar erkennbaren Figuren. Lieferung 26.12.2026, 8:00 Uhr deutscher Zeit (07:00 UTC).

**Regeln:** Zustand nur über riesige Pupillen, rote Augenränder, mahlenden Kiefer und Unsinn zeigen. Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags. Alle Figuren erwachsen.
Eltern schimpfen und tanzen nie, Oma darf mitspringen. Niemand wird verletzt oder gehauen. Text deutsch, nur die Aussprache polnisch.

## Geschichte (Schläge und Sekunden: `python3 weihnachten/zeitplan.py`)
1. Vorspann (0–11,5 s): Spruch „einen reingeorgelt“ → bei Mama am Weihnachtstisch → „Was ist mit deine Augen?“ – „Nix, Mama. Lichterkette.“ → „Heute du nix springen! Ist schon dritte Baum!“ → Oma macht das Radio an.
2. Lied (11,48–33,16 s, gleiche Länge und gleiche Takte wie Film 7 und 8): du springst, Mama und Papa rasten aus, der Karpfen guckt dich an („Weiter.“), du sortierst den Kartoffelsalat nach Farben, Oma macht mit,
   du redest mit dem Baum („Bruder. Dönerladen.“ – „Bin dabei.“), Oh oh, Sprung in den Baum, Baum kippt, Papa zieht den Stecker (Schlussschlag).
3. Danach: „Was ich habe gesagt?“ – „Nix springen.“ – „Und was du hast gemacht?“ – „Springen.“ – Papa: „Ich hole Baum Nummer vier.“ – „Und Oma? Oma war komplett nüchtern.“ – Oma: „Noch mal!“, Baum vier wackelt.

## Bauen
Neuer Look: `stil/knete.js` (Bild, Material, Formen, Schrift), `stil/puppe.js` (Figur mit Gesicht, Armen, Beinen), `stil/familie.js` (Bartek, Mama, Papa, Oma, Karpfen), `stil/stube.js` (Wohnzimmer). Nicht mit `stil/stil.js` mischen.
Reihenfolge wie in `bau/ABLAUF.md`: `aufnahme.py` → `zeitplan.py` → `klang.py` → `bau/bilder.js` → `bau/film.sh` → `bau/pruefen.py` → `bau/titel.js`. Aufnahmen: rund 474 Credits, fertig, nicht noch einmal bezahlen.

## Stand (26.12.2026, nachts)
Geschickt am 26.12.2026 um 8:00 Uhr, Rückmeldung offen. Geschickt wurden: `weihnachten/film-ohne-musik.mp4` (freier Platz für das eigene Lied), `weihnachten/film.mp4` (eigene Musik), `weihnachten/titelbild.jpg`, Text aus `beschreibung.txt`.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, Schlussschlag bei 33,16 s, Filmende 51,0 s (155 Schläge/min, gleiche Zeiten wie Film 7 und 8).
- Credits: rund 474.
- Dazu sagen: Das Wort „Shem“ und Drogen kommen bewusst nirgends vor, damit TikTok nichts sperrt; man sieht es an Augen, Zähneknirschen und Verhalten. Nach Akzent und neuem Look fragen.
- Geprüft: 1530 Bilder, freier Platz 11,48–33,15 s wirklich still, alle Sätze verständlich, keine Stimme im Lied.
- Fehlen die MP4 (nicht im Git, rund 20 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js weihnachten weihnachten/bilder 4` (rund 9 Minuten), `bash bau/film.sh weihnachten`.
