# SchattenFakten-Schnittsystem

Bilder + Voiceover + `video.yaml` ergeben ein fertiges TikTok.

## Ablauf pro Video
1. **Thema wählen.** `python sf.py neu 002_tanzwut` legt den Ordner aus der Vorlage an.
2. **Skript schreiben** nach `MARKE.md`, jeden Fakt in `fakten.md` belegen.
3. **Bildprompts** aus `bildprompts.md` in ChatGPT einfügen, Bilder in `bilder/` legen.
4. **Voiceover** mit der festen ElevenLabs-Stimme „Schattenfakten“ aufnehmen: normales Tempo, Text aus `sprechtext.txt`, als `stimme.mp3` ablegen. Beschleunigt wird automatisch. Ein Testsatz am Anfang wird entfernt.
5. **Rendern:** `python sf.py render 002`. Ergebnis und Prüfbericht liegen in `ausgabe/`.
6. **Prüfbögen ansehen** (`ausgabe/pruefung/`), erst danach posten.
7. **Titelbild:** `cover.jpg` entsteht beim Rendern aus dem Block `cover` in `video.yaml`, einzeln mit `python sf.py cover 002`. `ausgabe/cover_vorschau.png` zeigt, wie TikTok es im Profil zuschneidet.

Mit Claude reicht: Bilder schicken. Themen stehen in `THEMENPLAN.md`, den Rest macht Claude nach `CLAUDE.md`.

## Einrichten auf dem eigenen Rechner
1. Python 3.12 oder neuer und FFmpeg installieren (Windows: `winget install Gyan.FFmpeg`, Mac: `brew install ffmpeg`).
2. In diesem Ordner: `pip install -r requirements.txt` (Mac und Linux: `./einrichten.sh` erledigt das samt Spracherkennung)
3. Test: `python sf.py render 000`. Die Spracherkennung (rund 490 MB) wird einmal geladen, sie läuft danach ohne Internet.

Die Schriften liegen in `schriften/`, es muss nichts installiert werden. Liegt FFmpeg an einem besonderen Ort, die Umgebungsvariablen `FFMPEG` und `FFPROBE` auf die Dateien setzen.

## Rechte
Beat, Atmosphäre und Effekte berechnet `schnitt/klang.py` selbst. Schriften: Bebas Neue und Inter (OFL), Special Elite (Apache 2.0). Die Stimme im Testclip ist die freie Computerstimme „Thorsten“ (CC0).
