# So entsteht ein neuer komischer Film (Vorlage: `papa/`)

Regeln: höchstens 90 Sekunden, „du“-Sicht, erster Satz = noch nicht benutzter Spruch, wild übertrieben mit Kraftausdrücken.
Tanz zwischen Sekunde 8 und 15, großer Techno-Einsatz gegen Ende, Wendung am Schluss. Man sieht nur, wie durch „du“ bist:
nie Drogen, Alkohol oder Konsum, auch nicht in Caption und Hashtags. Alle Figuren sind erwachsen. Alte Filme nicht ändern.

1. Frischer Rechner: `npm install` in `pov/`, dann `bash bau/einrichten.sh <werkzeugordner>` (außerhalb des Repos).
2. `skript.json` (Sätze), `regie/*.txt` (Regie für die Stimmen). Preis zuerst mit `estimate_only` holen: **alle Stimmen zusammen unter 1000 Credits**, eine Aufnahme je Text.
3. Aufnahmen nach `ton/neu/`, `aufnahme.py <werkzeug> liste`, SCHNITT eintragen, `aufnahme.py <werkzeug>`.
4. `zeitplan.py` (PLAN: Reihenfolge und Pausen) → `ablauf.json`.
5. `szenen.js`: Szenen je Marke. Figuren `stil/typen.js` (neu, ab `papa/`; `stil/leute.js` nur für den Klopapier-Film), klares Bild mit `uKlar = 1`, Haus und Garten `stil/haus.js`, Straße und Wohnzimmer bei Nacht `stil/nacht.js`. Sprechblasen unter das Kinn, nie über Augen oder Mund. Prüfbilder: `bash bau/blaetter.sh <film> a 2 21 76.5`.
6. `klang.py`: eigenes Stück (andere Tonart, andere Melodie als bisher; benutzt: f, g-Moll, f-Moll, a-Moll) und Geräusche; darf kein `LEISE` oder `UEBERLAPPT` melden.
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
| strenger Mann | Rupert | `89gcX1AeMGgcsN8ypHLu` |
| Mann, der schreit, Papa | Helmut | `OwYx4Jd2f6DQax9m8SVa` |
| wütende Mama | Klara (Angry and Powerful) | `vPFocGjG5CEBbSByU2UY` |

## Sprüche für den ersten Satz

Benutzt: Lampen ausschießen (`klopapier/`), Birne wegballern (`papa/`).
Frei: hinter die Binde kippen, Leber auf Montage schicken, Licht ausknipsen, Pegel pflegen, flüssig zu Abend essen, Gehirnzellen verabschieden, Kehle ölen, sich einen reinorgeln.
