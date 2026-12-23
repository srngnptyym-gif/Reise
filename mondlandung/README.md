# War die Mondlandung gefälscht?

Einmaliger Extrafilm in Rot und Schwarz, genau im Stil von `../eiffelturm` (1080 × 1920, 30 Bilder/s, 60,0 s = 145 Schläge bei 145 BPM, erster Schlag bei 0,0 s). Die täglichen Filme folgen weiter `animation/ABLAUF.md`.

Der Nutzer legt „Matryoshka II“ in TikTok selbst darüber, ab 0:00. Dafür ist `mondlandung-ohne-musik.mp4` (Stimme und Geräusche). `mondlandung.mp4` hat eigenen Techno auf demselben Takt.

Stimme: eine Aufnahme vom 23.12.2026 (432 Credits), in `ton/stimme.mp3` um 6 % verlangsamt, Tonhöhe unverändert.

Neu bauen (in diesem Ordner, Werkzeuge aus `../animation/bau`):

```
python takt.py                      # legt jedes Sprechstück auf einen Schlag, Pausen in pausen.json
python fotos.py                     # schreibt js/fotos.js aus fotos/
node ../animation/bau/bild.js teile 4
python ../animation/bau/ton.py ton/mischung.wav
bash ../animation/bau/film.sh teile ton/mischung.wav mondlandung.mp4
bash ../animation/bau/film.sh teile ton/mischung-ohne-musik.wav mondlandung-ohne-musik.mp4
python ../animation/bau/pruefen.py <modellordner> mondlandung.mp4
node ../animation/bau/titelbild.js titelbild.png
```

- `js/stil.js`: Herzschlag, Hintergründe, Schrift, Fotos, Bildstörung (wie beim Eiffelturm)
- `js/figuren.js`: Astronaut, Landefähre, Flagge, Tonbandgerät, Studio, Spiegel, Telegramm
- `js/szenen.js`: alle Szenen, jede beginnt auf einem Schlag
- `klang_szenen.py`: eigener Techno und Geräusche
- `fakten.md`: Quellen, Unsicheres, Bildnachweise
