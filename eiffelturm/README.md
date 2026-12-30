# Der Mann, der den Eiffelturm verkaufte

Einzelner Film in Rot und Schwarz (1080 × 1920, 30 Bilder/s, 79 s). Alles schlägt auf 145 BPM, erster Schlag bei 0,0 s. **Dieser Stil gilt nur für diesen Film.** Die täglichen Filme folgen `animation/ABLAUF.md`.

Die Stimme ist die zweite Aufnahme vom 23.12.2026, durchgehend `[serious]`: Der Nutzer wollte sie hier einheitlich tief, die erste sprang bei `[urgently]` auf über 200 Hz. In `ton/stimme.mp3` sind vier Stücke mit `rubberband` um 2 bis 3,5 Halbtöne gesenkt (poisson.1, schmier.1, nochmal.1, beweis.2).

Neu bauen (in diesem Ordner, Werkzeuge aus `../animation/bau`):

```
python takt.py                      # legt jedes Sprechstück auf einen Schlag, Pausen in pausen.json
python fotos.py                     # schreibt js/fotos.js aus fotos/
node ../animation/bau/bild.js teile 4
python ../animation/bau/ton.py ton/mischung.wav
bash ../animation/bau/film.sh teile ton/mischung.wav eiffelturm.mp4
bash ../animation/bau/film.sh teile ton/mischung-ohne-musik.wav eiffelturm-ohne-musik.mp4
# Fassung für TikTok-Sounds, die nach 60 s enden: eigene Musik setzt erst bei 59,6 s ein
MUSIK=ab-minute python ../animation/bau/ton.py ton/mischung-ab-minute.wav
bash ../animation/bau/film.sh teile ton/mischung-ab-minute.wav eiffelturm-musik-ab-minute.mp4
python ../animation/bau/pruefen.py <modellordner> eiffelturm.mp4
node ../animation/bau/titelbild.js titelbild.png
```

- `js/stil.js`: Herzschlag, Hintergründe, Schrift, Fotos, Bildstörung, Zeiger, Zähler, Karte
- `js/figuren.js`: gezeichnete Figuren und Gegenstände
- `js/szenen.js`: alle Szenen, jede beginnt auf einem Schlag
- `klang_szenen.py`: eigener Techno und Geräusche
- `fakten.md`: Quellen, Unsicheres, Bildnachweise
