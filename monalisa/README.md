# Der Mona-Lisa-Raub

Animierter Kurzfilm (1:43, 1080×1920, 30 Bilder/s) über den echten Diebstahl vom 21. August 1911.
Alle Bilder sind Code (Canvas), Musik und Geräusche rechnet `bau/ton.py`. Nur die Stimme ist eine Aufnahme
(ElevenLabs, Stimme „Schattenfakten“, 654 Credits).

- `sprechtext.txt`, `skript.json`: Text der Aufnahme und derselbe Text satzweise mit Schlüsselwörtern
- `fakten.md`: Faktencheck mit Quellen
- `js/figuren.js`, `js/welt.js`, `js/szenen.js`: Figuren, Schauplätze, 50 Einstellungen
- `js/film.js`: Übergänge, Untertitel, Filmkorn; `js/titelbild.js`: Titelbild

## Neu bauen

```bash
python bau/ausrichten.py <modellordner>        # Wortzeiten aus ton/stimme.mp3 (sherpa-onnx, parakeet)
python bau/zeit.py                             # Pausen, js/zeit.js
node bau/bild.js bilder 4                      # Bilder in 4 Prozessen (rund 2,5 Minuten); nur=3 rendert nur Teil 3
python bau/ton.py ton/mischung.wav             # schreibt auch ton/mischung-ohne-musik.wav
bash bau/film.sh bilder ton/mischung.wav mona-lisa-raub.mp4
bash bau/film.sh bilder ton/mischung-ohne-musik.wav mona-lisa-raub-ohne-musik.mp4
node bau/titelbild.js titelbild.png
```

Die Fassung ohne Musik ist für TikTok gedacht, wenn dort ein eigener Song darübergelegt wird.
