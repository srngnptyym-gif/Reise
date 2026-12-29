# Film 15: Nix springen beim Waschen

Zweiter Account (nicht Schattenfakten). Bestellt am 29.12.2026: „Um 18 Uhr heute möchte ich den nächsten Film haben. Versuche weniger Verdikts zu verwenden. Unter 200“ (gemeint sind Credits: die Stimmen eines Films kosten unter 200).

**Gebaut wie Film 14:** Stimmen nur im Vorspann, dann läuft das Lied des Nutzers bis zum Ende, die Geschichte geht stumm mit Schrift weiter. Verschickt wird nur `film-ohne-musik.mp4`; die Fassung mit eigener Musik gibt es nur zum Prüfen.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Waschpulver, der Karton steht daneben, und es schäumt wirklich. Niemand isst Pulver, niemand steckt in der Trommel. Alle Figuren erwachsen. Eltern schimpfen und springen nie, Oma darf mitspringen. Weiße Nase genau wie in Film 11 (`weissnase`). Text deutsch, nur die Aussprache polnisch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 waesche/zeitplan.py`)
1. Vorspann (0–11,5 s): Kopf auf den Waschmaschinen, links nach rechts; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist nur Waschpulver!“ – „Du hast noch NIE gewaschen!“ – die Maschine läuft an, er wackelt mit: „Ich bin im SCHLEUDERGANG!“ – „Ich muss springen!“ – „Nix springen! Die läuft sonst AUS!“
2. Lied (ab 11,48 s bis zum Ende, gleiche Takte wie Film 7 bis 14): Regler 30°, 60°, 90°, SCHLEUDERN; du springst auf die Maschine, die Maschine springt mit (die Knöpfe werden riesige Augen), es schäumt, Mama: „Hab ich GESAGT!“, Papa badet gemütlich, verschwindet im Schaum und ist eingelaufen („Das waren 90 Grad.“), das Bad ist voll, Oma: „Zwischen den Jahren wäscht man NICHT!“ und springt trotzdem, der Schaum läuft aus dem Fenster, der Nachbar schippt ihn für Schnee („Der riecht nach LAVENDEL!“), nur Mama springt nicht („MEIN BAD!“).
3. Schluss (33,2–36,3 s, nur Schrift): Mama: „Alles SAUBER!“ – „Und deine NASE?!“ – Patryk: „Weichspüler?“

## Bauen
Wie Film 14, dazu `stil/bad.js`: Bad mit Waschmaschinen (`maschine`: `dreh`, `knopf`, `fit` für die Augen, `hopp`), Wanne, Schaum (`schaumfeld` als Decke, `schaumhaufen` als Berg, `schaumlauf` aus dem Fenster), Seifenblasen, Ente, Waschpulver, Wäscheleine, Badehaube, Hof mit Hausfenster und Schneeschippe. In `szenen.js`: `aufm` (springen auf der Maschine), `berg` und `decke` (Schaum), `surft` (kleiner Papa auf der Ente), `luft` (Seifenblasen), `draussen` (Hof).
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 166 Credits, fertig, nicht noch einmal bezahlen.

## Stand (29.12.2026)
Fertig gebaut und geprüft am 29.12.2026 vormittags, geschickt am 29.12.2026 um 18:00 (deutsche Zeit), Rückmeldung offen: `waesche/film-ohne-musik.mp4`, `waesche/titelbild.jpg`, Text aus `beschreibung.txt`.
- Geprüft: 1087 Bilder, 36,2 s, kein Flackern, keine schwarzen Stellen, ab dem Lied wirklich still, −14 LUFS, alle Sätze zu verstehen.
- Das Waschpulver hängt an den Maschinen (`TR.k`, `WM.k`), sonst schneidet die rüttelnde Platte harte Kanten hinein; `puder(…, saum)` lässt den Staub zum Rand hin auslaufen.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, letzte Szene ab 33,16 s, Filmende 36,3 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 14).
- Credits: 166 (Mama 80,5, Patryk 85,5). Drei Sätze sind schon bezahlte Aufnahmen aus `garten/`, `sofa/` und `bett/`. Prüffassung: das Stück aus `bett/` in f-Moll, wird nicht verschickt.
- Fehlen die MP4 (nicht im Git, rund 15 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js waesche waesche/bilder 4` (rund 8 Minuten), `bash bau/film.sh waesche`.
