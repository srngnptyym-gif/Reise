# Das Phantom

Animierter Kurzfilm (9:16, 1080 × 1920, 30 Bilder/s, rund 97 Sekunden) mit Sprecher, Untertiteln, Musik und Geräuschen.

**Geschichte:** Die meistgesuchte Diebin der Stadt wiegt vier Kilo. Kommissar Falk jagt das Phantom seit drei Jahren – und erzählt jeden Abend seiner Katze Minka, welchen Tresor er als Nächstes bewacht.

Alle Figuren und Kulissen sind in JavaScript gezeichnet, Musik und Geräusche rechnet `bau/ton.py`. Nur die Stimme ist eine Aufnahme (`ton/stimme.mp3`, ElevenLabs, Stimme „Anton“).

| Datei | Inhalt |
| --- | --- |
| `skript.json` | Sprechertext, gelb markierte Wörter |
| `ton/zeit.json` | Wann welches Wort im Film gesprochen wird |
| `js/figuren.js`, `js/welt.js` | Katze, Kommissar, Museum, Stadt, Wohnung |
| `js/szenen.js` | die 36 Szenen |
| `js/film.js` | Übergänge, Untertitel, Filmkorn |

## Film bauen

Braucht Node mit Playwright, ffmpeg und Python mit numpy, scipy und soundfile. Im Ordner `phantom` ausführen:

```bash
python bau/zeit.py                                  # Zeitplan (Pausen stehen in PAUSE)
node bau/bild.js bilder 4                           # Bilder rendern, auch ton/szenen.json
python bau/ton.py ton/mischung.wav                  # Ton mischen
bau/film.sh bilder ton/mischung.wav phantom.mp4     # zusammenfügen
```

Einzelne Zeitpunkte ansehen: `node bau/standbilder.js vorschau 3.5 48.2 88.9`

Die Schriften in `schriften/` stehen unter der SIL Open Font License.
