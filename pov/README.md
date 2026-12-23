# Filme aus der eigenen Perspektive (eigener Account)

Eigenständig: eigener Stil, eigene Stimme, eigene Musik. Hat nichts mit dem Ordner `animation/` zu tun.

**Stil „Siebdruck-Comic in 3D“** (`stil/`): Figuren und Räume in 3D, gedruckt wie ein altes Comicheft
(Rasterpunkte, Tuschelinien, wenige Farben). Die Farben kippen mit der Geschichte. Alles aus Ich-Sicht:
gelbe Ärmel = du. Oben eine Anzeige, die immer weiter steigt; am Ende eine Wendung und eine Frage.

**Musik**: selbst erzeugt, 135 Schläge pro Minute, wippender Bass, gesungener Refrain aus dem Film.
Klicks und Schnitte liegen auf dem Takt. Zum Nachdenken setzt sie aus und kommt dann voll zurück.

**Länge**: höchstens 90 Sekunden, 1080 × 1920, 30 Bilder pro Sekunde.

## Ein Film = ein Ordner (Beispiel `milgram/`)

| Datei | Inhalt |
|---|---|
| `skript.json` | Sätze mit Sprecher |
| `ablauf.json` | Zeitplan in Taktschlägen |
| `regie/`, `ton/neu/*.mp3` | Regieanweisungen und bezahlte ElevenLabs-Aufnahmen (Erzähler Finn, Versuchsleiter Rupert, Mister Wallace Helmut; eleven_v4) |
| `pruefe_aufnahme.py`, `aufnahme.py` | Aufnahmen anhören lassen, in Sätze schneiden, Wortzeiten messen |
| `stimmen.py`, `klang.py` | Refrain mit freier Stimme (Supertonic 3), Musik und Geräusche |
| `szenen.js` | Räume, Kamera, Handlung |
| `fakten.md`, `beschreibung.txt` | Belege, TikTok-Text |

## Bauen

```bash
npm install
python milgram/stimmen.py <Ordner mit Stimmmodellen> h01 h02      # nur der Refrain
python milgram/aufnahme.py <Ordner mit Stimmmodellen> && python milgram/klang.py
bash bau/blaetter.sh milgram probe 2 21 76.5 153      # Prüfbilder bei diesen Taktschlägen
node bau/bilder.js milgram milgram/bilder 4           # alle Bilder, etwa 7 Minuten
bash bau/film.sh milgram                              # fertige MP4 mit und ohne Musik
node bau/titel.js milgram milgram/titelbild.jpg
```

## Profilbild

`marke/profilbild.png`, gebaut mit `node bau/titel.js marke marke/profilbild.png`.
