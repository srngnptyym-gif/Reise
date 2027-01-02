# So entsteht ein neuer komischer Film (Vorlage: `papa/`)

Regeln: höchstens 90 Sekunden, „du“-Sicht, erster Satz = noch nicht benutzter Spruch, wild übertrieben mit Kraftausdrücken.
Tanz zwischen Sekunde 8 und 15, großer Techno-Einsatz gegen Ende, Wendung am Schluss. Man sieht nur, wie durch „du“ bist:
nie Drogen, Alkohol oder Konsum, auch nicht in Caption und Hashtags. Alle Figuren sind erwachsen (Ausnahme: `cabrio/` und `freibad/` mit Kuba, dort weder Spruch noch Alkohol). Alte Filme nicht ändern.

**Ab Film 8 (Rückmeldung vom 25.12.2026):** wieder „Du hast dir mal wieder geisteskrank …“ mit neuem Spruch, aber nicht aggressiv, sondern locker und amüsiert wie in `klopapier/` (Regie dort in `regie/`). Nicht zu viel auf einmal, man soll sofort verstehen, was passiert. Bis Sekunde 8–10 lustig darauf hinführen, dass man nicht springen soll oder so etwas, dann kommt das Lied.

**Kurze Bauart (Wunsch vom 28.12.2026, Film 14):** 30 bis 40 Sekunden, Stimmen nur im Vorspann, dann läuft das Lied des Nutzers bis zum Ende, danach redet niemand mehr; verschickt wird nur `film-ohne-musik.mp4`. Vorlage ist `sofa/`, genauso gebaut sind `waesche/`, `silvester/`, `fitness/` und `flugzeug/`. Gesagt für Film 14, für Film 16 am 30.12.2026 noch einmal („Auch so kurz“). Die meisten Zuschauer gehen in der ersten Sekunde (Zahlen von Film 13), darum muss sofort etwas passieren.

**Jeden Morgen um 10:00 deutscher Zeit ein neuer Film (Wunsch vom 01.01.2027):** Die geplante Aufgabe startet um 8:11, geschickt wird um 10:00. **Schniefen am Anfang:** muss wieder deutlich zu hören sein, während der Kopf über den Tisch fährt (`sauger` ab Sekunde 0 wie in `sofa/klang.py`) und beim Hochkommen (`schnief`, lauter und länger als zuletzt, etwa `schnief(.36, 1)` mit .80 wie in `backen/`). In `waesche/`, `silvester/` und `fitness/` fehlte `sauger`, dort war nur ein leises `schnief` übrig. Nur als Geräusch, zu sehen ist weiter nichts. Mamas Ruf „Patryk!“ muss trotzdem zu verstehen sein. **Vorlage ist jetzt `flugzeug/klang.py`:** `sauger` leise ab Sekunde 0, zwei lange `schnief` vor Mamas Ruf und einer beim Hochkommen, fast so laut wie die Stimmen.

**Schon benutzte Ausreden:** Puderzucker, Schnee, Babypuder, Staub aus dem Sofa, Waschpulver, Streusalz, Magnesium, Kaffeeweißer. **Orte:** Küche, Garten, Schlafzimmer, Wohnzimmer mit Sofa, Bad, Silvester, Fitnessstudio, Flugzeug.

**Ab Film 9 (Wunsch vom 26.12.2026):** neuer Look wie weiche Knet- oder Vinylfiguren in 3D, weil man die Comic-Figuren schlecht erkennen konnte. Vorlage ist `weihnachten/`: Figuren aus `stil/puppe.js` und `stil/familie.js`, Raum `stil/stube.js`, Festsaal `stil/saal.js`, Küche `stil/kueche.js` oder Garten `stil/garten.js`, Schlafzimmer mit Zimmern darüber und darunter `stil/bett.js`, Wohnzimmer mit Foliensofa `stil/sofa.js`, Bad mit Waschmaschinen und Schaum `stil/bad.js`, Silvester-Wohnzimmer mit Wanduhr, Jahreszahl und wachsendem Bart `stil/silvester.js`, Turnhalle mit Laufband und Straße mit Ziel `stil/fitness.js`, Flugzeugkabine, Himmel, Mond und Strand `stil/flugzeug.js`, Bild `stil/knete.js`. Nicht mit `stil/stil.js` und den alten Figuren mischen. Ein Schnitt etwa jede Sekunde, Köpfe groß im Bild, oben Platz für den Kasten lassen (Gesicht unter y 400). **Name:** Der erwachsene Sohn heißt ab Film 11 **Patryk** (Wunsch vom 26.12.2026), in Film 9 und 10 noch Bartek; im Code heißt die Figur weiter `bartek()`. **Text und TikTok-Knöpfe (Wunsch vom 26.12.2026):** Nichts zu Lesendes zu weit unten oder rechts, dort liegen Folgen, Liken und Kommentieren. Sprechblasen enden spätestens bei x 900 und y 1480 (`RECHTS`, `TIEF` in `backen/szenen.js`), dafür etwas kleiner; Titel oben zwischen y 180 und 400. Kamera so neigen, dass der Mund trotzdem frei bleibt.

1. Frischer Rechner: `npm install` in `pov/`, dann `bash bau/einrichten.sh <werkzeugordner>` (außerhalb des Repos).
2. `skript.json` (Sätze), `regie/*.txt` (Regie für die Stimmen). Preis zuerst mit `estimate_only` holen: **alle Stimmen zusammen unter 200 Credits** (Wunsch vom 29.12.2026, vorher unter 1000; für Film 17 am 01.01.2027 unter 120). Seit 2027 kostet ein Zeichen 1 Credit statt 0,5, die Regie in Klammern zählt mit. Wörter in Lautschrift nie ganz groß schreiben, wenn sie wie eine Abkürzung aussehen („LOJFBANT“ wurde buchstabiert). Eine Aufnahme je Text. Schon bezahlte Sätze aus früheren Filmen wiederverwenden (`SCHNITT` in `waesche/aufnahme.py` nimmt Stücke aus mehreren Aufnahmen).
3. Aufnahmen nach `ton/neu/`, `aufnahme.py <werkzeug> liste`, SCHNITT eintragen, `aufnahme.py <werkzeug>`.
4. `zeitplan.py` (PLAN: Reihenfolge und Pausen) → `ablauf.json`.
5. `szenen.js`: Szenen je Marke. Figuren `stil/typen.js` (neu, ab `papa/`; `stil/leute.js` nur für den Klopapier-Film), klares Bild mit `uKlar = 1`, Haus und Garten `stil/haus.js`, Straße und Wohnzimmer bei Nacht `stil/nacht.js`, Bäckerei und Brote `stil/laden.js`, Aufzug, Büro und Dach `stil/aufzug.js`, Cabrio, Wohnstraße am Tag, Imbiss und Kita `stil/cabrio.js`, Freibad mit Becken, Zehner, Liegen, Wasserfontäne und Musikbox `stil/freibad.js`. Ab Film 9 stattdessen die Knet-Module (siehe oben). Sprechblasen unter das Kinn, nie über Augen oder Mund. Prüfbilder: `bash bau/blaetter.sh <film> a 2 21 76.5`.
6. `klang.py`: eigenes Stück (andere Tonart, andere Melodie als bisher; benutzt: f, g-Moll, f-Moll, a-Moll als Humpa-Tekk, a-Moll als Jumpstyle mit 155, d-Moll harmonisch als Polka mit Donk-Bass und 155, c-Moll als Pump-House mit Orgelbass und 155, e-Moll als Hands-Up mit Steel Drum und 155, h-Moll als Schellen-Hardbass mit Akkordeon, Glockenspiel und 155, fis-Moll als Disco-Polo-Hardbass mit Pumpbass, Akkordeon und 155, b-Moll als Küchen-Hardbass mit Donk, Töpfen und 155, cis-Moll als Schlitten-Rave mit Gummibass, Schlittenglocken und 155, gis-Moll als Wecker-Rave mit Federbass, Uhrenticken und 155; frei ist noch es-Moll; `sofa/`, `waesche/`, `silvester/`, `fitness/` und `flugzeug/` benutzen das Stück aus `bett/` in es-Moll, f-Moll, a-Moll, h-Moll und c-Moll nur als Prüffassung) und Geräusche; darf kein `LEISE` oder `UEBERLAPPT` melden.
7. `node bau/bilder.js <film> <film>/bilder 4` (rund 6 Minuten, im Hintergrund), nur einzelne Stellen neu: letztes Argument `52-57,212-221`.
8. `bash bau/film.sh <film>`, `python bau/pruefen.py <film> <werkzeug>`, Bilder mit `bau/blatt.sh` ansehen.
9. `window.titelbild` + `node bau/titel.js <film> <film>/titelbild.jpg`, `beschreibung.txt` (zwei kurze Zeilen, fünf Hashtags), Tabelle in `README.md`.
10. Schicken: Film, Titelbild, Film ohne Musik, Caption.

## Stimmen (ElevenLabs, Modell `eleven_v4`)

| Rolle | Stimme | voice_id |
|---|---|---|
| Erzähler und „du“ (immer) | Finn | `6n4YmXLiuP4C7cZqYOJl` |
| lauter, fröhlicher Mann | Rumble Rufus | `6H3bSMYtaOIq4PGDaXum` |
| alter Mann | Opa Johann | `R3XXDwKMU2YHwBcuYUH3` |
| strenger Mann, Polizist | Rupert | `89gcX1AeMGgcsN8ypHLu` |
| Mann, der schreit, Papa | Helmut | `OwYx4Jd2f6DQax9m8SVa` |
| wütende Mama, strenge Bäckerin | Klara (Angry and Powerful) | `vPFocGjG5CEBbSByU2UY` |
| Mama mit polnischem Akzent | Paula (Polin) | `d6HbSxCEp91Je5dgMDY2` |
| Papa mit polnischem Akzent | Niko (Pole) | `v9e5F9pKWRDItizJqtVi` |
| Kind mit polnischem Akzent (in `aufnahme.py` höher gestimmt) | Lidia (Polin) | `krT8bQ9QkNHGgJmCDKmG` |
| erwachsener Sohn mit polnischem Akzent | Bartlomiej (Pole) | `mE4ZaAjuN2kFvhpzKG06` |
| Oma mit polnischem Akzent | Babcia Bożenka (Polin) | `6qkrzTbAj75WW5U8X5mB` |
| freundliche Durchsage | Ramona (Professional and Calm) | `6CS8keYmkwxkspesdyA7` |

**Akzent:** Der Text bleibt immer deutsch, nur die Aussprache ist fremd. Deutsche Rechtschreibung plus Akzent-Hinweis klang fast akzentfrei. Deshalb die deutschen Wörter für die Stimme in polnischer Rechtschreibung schreiben („Hojte du niks szpringen baj Autofaren“); in Untertiteln und Blasen steht normales Deutsch. Großbuchstaben und kurze Wörter wie „FIR“ werden buchstabiert, lieber umschreiben („numer fija“). **Stärker (ab Film 10):** jede Aufnahme mit einem echten polnischen Satz beginnen und ihn wegschneiden, Hinweis `[very thick Polish accent, rolled R]`, dazu doppeltes r („Szprringen“, „Torrte“); siehe `hochzeit/regie/familie.txt`. Der Mund folgt ab Film 9 der Lautstärke der Aufnahme (`mund` in `ton/huelle.json`).

## Sprüche für den ersten Satz

Benutzt: Lampen ausschießen (`klopapier/`), Birne wegballern (`papa/`), Gehirnzellen verabschieden (`baeckerei/`), Leber auf Montage schicken (`fahrstuhl/`), einen reinorgeln (`weihnachten/`), Licht ausknipsen (`hochzeit/`). `backen/`, `garten/`, `bett/`, `sofa/`, `waesche/`, `silvester/`, `fitness/` und `flugzeug/` fangen auf Wunsch ohne Spruch und ohne Erzähler an (Kopf auf dem Tisch, links nach rechts, hoch, weiße Nase).

**Das Verbot braucht einen Grund (Rückmeldung vom 27.12.2026 zu `garten/`):** „Nix springen!“ darf nicht aus dem Nichts kommen. Erst muss die Figur selbst springen wollen, und zwar wegen dem, was vorher passiert ist (aufgedreht, „so viel Energie“, sieht die Hüpfburg), dann verbietet Mama es, dann kommt das Lied.
Frei: hinter die Binde kippen, Pegel pflegen, flüssig zu Abend essen, Kehle ölen.

## Wenn ein fremdes Lied eingeblendet werden soll (Vorlagen: `baeckerei/`, `fahrstuhl/`)

- Das Lied nie in eine Datei hier einbauen. Den Film im Tempo des Liedes bauen und den Platz dafür in vollen Takten frei lassen.
- Aufbau: Spruch → ein Satz, der zum Lied führt → ab da läuft das Lied ohne Pause bis zum Filmende. Darunter keine Stimmen mehr: Die Geschichte geht stumm weiter (kurze Sprechblasen, höchstens vier Wörter je Zeile), und alle tanzen dabei im Takt.
- Gesprungen wird ab etwa Sekunde 7, der Film ist nach rund 30 Sekunden aus. Die letzte Eins bekommt einen Schlussschlag mit Hall, damit nichts abreißt.
- Im stummen Teil sagt oben ein kurzer Kasten je Szene, was passiert (`KAP` in `fahrstuhl/szenen.js`, höchstens etwa 22 Zeichen, Gesicht darunter frei lassen). Rückmeldung zu Film 6: Ohne solche Kästen war die Geschichte nicht klar genug, und der Anfang muss sofort zeigen, dass „du“ besoffen bist (nur leere Krüge, niemand trinkt).
- Soll der Bass auf einer bestimmten Sekunde liegen (`fahrstuhl/`: genau 12,00 = Schlag 31, `vor` 0): sonst im Zeitplan `vor` setzen. So viele Bilder lässt der Film vorn weg, `szenen.js`, `klang.py` und `pruefen.py` rechnen damit.
- `klang.py` schreibt beide Fassungen: `mischung.wav` mit eigener Musik, `ohne-musik.wav` mit stillem Platz. Der eigene Aufbau steht im gleichen Grundton wie das Lied, hat aber eine eigene Melodie.
- Beim Schicken auf zwei Stellen genau dazuschreiben: Beginn, Bass, Schlussschlag, Filmende.
