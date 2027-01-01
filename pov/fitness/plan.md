# Film 17: Nix springen im Fitnessstudio

Zweiter Account (nicht Schattenfakten). Bestellt am 01.01.2027: „Jetzt aber halte ihn unter 120 credits wenn es geht“, „Die meisten Sachen hast du doch schon von der Stimme“. Gebaut wie Film 14 bis 16: rund 36 Sekunden, Stimmen nur im Vorspann, dann läuft das Lied des Nutzers bis zum Ende, die Geschichte geht stumm mit Schrift weiter. Verschickt wird nur `film-ohne-musik.mp4`; die Fassung mit eigener Musik gibt es nur zum Prüfen.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Magnesium (Turnkreide), die Packung wird gezeigt und er klatscht es in die Hände. Keine Witze über Gewicht, nichts über Doping. Alle Figuren erwachsen. Eltern schimpfen und springen nie, Oma darf. Weiße Nase genau wie in Film 11 (`weissnase`). Text deutsch, nur die Aussprache polnisch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 fitness/zeitplan.py`)
1. Vorspann (0–11,5 s), 1. Januar: Kopf auf dem Turnkasten, links nach rechts; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist nur Magnesium! Für die Hände!“ – „An deine NASE?!“ – auf dem Laufband: „Ich bin SO fit! Ich muss springen!“ – „Heute du nix springen!“ (auf dem Laufband steht es auch: NICHT SPRINGEN)
2. Lied (ab 11,48 s bis zum Ende, gleiche Takte wie Film 7 bis 16): „Das ist ein Laufband!“, 3, 2, 1, du springst; jeder Sprung macht es 10 km/h schneller (bis 99); das Laufband bekommt ein Gesicht und Beine, läuft … und läuft weg; Mama mit Pantoffel hinterher: „Ich hab ein JAHR bezahlt!“; Papa holt dich ein (auf dem Heimrad, das steht): „Hab ihn GLEICH!“; Oma wärmt sich auf (100 kg); der Nachbar mit Pizza: „Ich fang MORGEN an!“; Ziel, Platz eins: das Laufband; nur Mama springt nicht („Das ist KEIN Trampolin!“).
3. Schluss (33,2–36,3 s, nur Schrift): Mama zeigt auf den Kalender, 1. Januar: „Noch 364 TAGE!“ – nur kurz ausruhen, der Kopf fällt auf den Turnkasten – „Tag zwei“. Das letzte Bild geht nahtlos ins erste über, der Film läuft als Schleife.

## Bauen
Wie Film 16, dazu `stil/fitness.js`: Halle mit Sprossenwand (`halle`), Spruch, Kalender, Turnkasten, Magnesium-Packung, Laufband mit Anzeige (`regel`, `zahl`, `gesicht`, `medaille`) und Beinen (`stell`), Stirnband, Heimrad, Hantel, Pizza, Straße, Ziel, Treppchen, Pantoffel. In `szenen.js`: `tempo`, `rennt`, `radelt`, `stemmt`, `draussen`, `schweiss`, `anfang` (erstes Bild, am Ende noch einmal für die Schleife).
Die Anzeige vom Laufband hängt absichtlich hoch (y 2,16), sonst verdeckt Patryks Kopf Zahl und Verbot.
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 113 Credits, fertig, nicht noch einmal bezahlen.

## Stand (01.01.2027)
Fertig gebaut, geprüft und geschickt am 01.01.2027 mittags (deutsche Zeit), Rückmeldung offen: `fitness/film-ohne-musik.mp4`, `fitness/titelbild.jpg`, Text aus `beschreibung.txt`.
- Geprüft: 1087 Bilder, 36,2 s, kein Flackern, keine schwarzen Stellen, ab dem Lied wirklich still, −14 LUFS, alle Sätze zu verstehen, letztes Bild passt ans erste.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, letzte Szene ab 33,16 s, Filmende 36,3 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 16).
- Credits: 113 (84 + 29). Der Satz für 29 (Mama: „Das ist ein Laufband“) ist nicht im Film, das letzte Wort kam buchstabiert; der Grund steht jetzt auf der Anzeige. Alle anderen Sätze waren schon bezahlt. Prüffassung: das Stück aus `bett/` in h-Moll, wird nicht verschickt.
- Fehlen die MP4 (nicht im Git, rund 15 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js fitness fitness/bilder 4`, `bash bau/film.sh fitness`.
