**Erledigt am 31.12.2026.** Look, Schattenmann und Film `filme/032_petrow` sind fertig, die Regeln stehen in `baukasten3d/STAND.md`.

# Auftrag: neuer Look, neuer Film, deutliches Erkennungszeichen (30.12.2026)

Vom Nutzer (Kanal „Schattenfakten“, TikTok), wörtlich: „Ja dann setze mal alle deine Punkte um. Erstelle dabei einen neuen Film der dazu passt. Ich brauche irgendeinen deutlichen Signatur“. Und: „Mach das in einen neuen Chat und stelle auf extra hoch“.

**Mit dem Nutzer reden:** Deutsch, kurz, fürs Handy, ohne Fachwörter.

## Zuerst lesen
1. `animation/baukasten3d/STAND.md` (Stand, Melodie, was vor dem nächsten Film umzustellen ist)
2. `animation/baukasten3d/LIES_MICH_ZUERST.md` (Technik) und `animation/BAUPLAN_VERGLEICH.md` (Aufbau, Humor, Grenzen, Lehren in 9b)
3. Muster: `animation/baukasten3d/filme/napoleon/film.js` samt `ton/` (letzter Film), `filme/kirk/film.js` (Kugel in Zeitlupe, Schlachtstimmung)

## Einrichten
In `animation/baukasten3d/` einmal `npm install`. Playwright, Chromium und ffmpeg sind da. Python braucht numpy, scipy, soundfile, pillow. `node_modules` und Bilder nicht ins Repository legen.
Ablauf: `node werkzeuge/bauen.js <film>`, Probebilder `SPALTEN=7 werkzeuge/bogen.sh <film> 300 <ordner> s1@.5 …` (dann `alle.jpg` ansehen), Ton `werkzeuge/ton.sh <film>`, groß `node werkzeuge/rendern.js <film> 1080 <ordner>` im Hintergrund (Napoleon brauchte rund 8 Minuten), `werkzeuge/ausgeben.sh <film> <ordner> <ziel>`, `node werkzeuge/bild.js <film> 1080 <ziel> titelbild`.
Stimme: `filme/napoleon/ton/plan_bauen.py` (Sätze aus der Aufnahme mit Pausen) und `stimme_bauen.py` sind das einfachste Muster.

## Teil 1: der neue Look (alle fünf Punkte sind vom Nutzer gewollt)
So einbauen, dass die alten Filme unverändert bleiben (zum Beispiel neue Datei `src/kino.js`, zuschaltbar je Film).
1. **Licht wie im Kino:** dunkler Hintergrund, starkes Licht von einer Seite, farbiger heller Rand um die Figur. Gesichter müssen trotzdem gut lesbar sein, auch auf einem Handy bei halber Helligkeit.
2. **Näher ran:** Gesichter, Hände, Gegenstände groß. Hintergrund leicht unscharf.
3. **Weniger Knetfigur:** kleinere Nasen, feinere Gesichter, sichtbarer Stoff, Falten in der Kleidung. Weiter gezeichnet, nicht echt wirkend.
4. **Mehr Leben:** Nebel, Staub im Lichtstrahl, Regen, wehende Kleidung, Figuren handeln und stehen nicht steif von vorn da.
5. **Stärkeres erstes Bild:** in der ersten halben Sekunde passiert etwas.

Dazu, ebenfalls vom Nutzer: **oben am Rand nichts mehr** (kein Titel, kein Schild über y 270 von 1920). Einzelheiten in `baukasten3d/STAND.md`.

Bevor der ganze Film gebaut wird, dem Nutzer ein Vorher-Nachher-Bild mit wenigen Szenen schicken.

## Teil 2: das Erkennungszeichen (Vorschlag, mit dem Nutzer noch nicht abgestimmt)
Der Nutzer fragt seit Tagen nach einer deutlichen Signatur. Die Melodie allein reicht ihm nicht.
**Der Schattenmann aus dem Profilbild:** schwarzer Hut mit rotem Band, hochgestellter Kragen, schwarzes Gesicht, nur zwei leuchtende Augen mit gelber Iris (`animation/profilbild/profilbild-schatten.png`). Er sagt nie etwas.
- **Anfang:** Er gehört ins erste Bild oder in die erste Sekunde, ohne den Aufhänger zu bremsen.
- **Mitte:** Einmal je Film ist er irgendwo im Hintergrund versteckt. Das gibt eine feste Frage für die Kommentare: „Hast du den Schatten gefunden?“
- **Ende, immer genau gleich:** Er knipst das Licht aus. Klick, alles schwarz, nur die Augen bleiben, sie blinzeln zu den vier Tönen der Melodie. Höchstens rund 1,2 Sekunden, damit niemand vorher wegwischt.
Warum: passt zum Namen und zum Profilbild, und das bisher beste Video auf dem Profil (Radium Girls, 2.908 Aufrufe) ist auch eine dunkle Figur mit leuchtenden Augen. Das ist ein Hinweis, kein Beweis.
Gleich bleiben: Stimme, Melodie (`werkzeuge/signatur.py`), Untertitel Wort für Wort, zweiteilige Schilder.

## Teil 3: das Thema (Empfehlung)
**Fehlalarm 1983, Nr. 017 im Themenplan:** In einem sowjetischen Bunker meldet der Computer fünf amerikanische Atomraketen. Der diensthabende Offizier Stanislaw Petrow meldet einen Fehlalarm, obwohl er es nicht sicher weiß.
Passt, weil: niemand stirbt (der Nutzer will zurzeit Themen ohne Mord), dunkler Bunker mit rotem Licht ist ideal für den neuen Look, Spannung von der ersten Sekunde an, trockener schwarzer Humor über Behörden.
Bei einer ersten Suche bestätigt: 26.09.1983, Serpuchow-15, erst eine Rakete, dann vier weitere, Ursache war Sonnenlicht auf Wolken, das Radar am Boden bestätigte nichts, Petrow war sich nach eigener Aussage nie sicher, seine Vorgesetzten befragten ihn hart.
**Noch nicht belegt, vor dem Drehbuch prüfen:** dass er einen Rüffel bekam, weil das Protokoll nicht ausgefüllt war (das wäre die beste Pointe), die Zahl der Leute im Bunker, die Sirene.
Tanzwut und Radium Girls gab es schon, nicht noch einmal.

## Regeln
- **Aufnahmen kosten Geld:** Preis vorher abfragen (`estimate_only`), Drehbuch und Kosten zeigen, auf ein Ja warten, dann genau eine Aufnahme. Erzähler: Stimme „Schattenfakten“, `bYLHvvEYUtmnW7UgbUcU`, Modell eleven_v4. Rund 400 Credits je Film, am 30.12. waren noch etwa 9.500 da. Zusätzliche Sätze sind ihm oft zu teuer, also gleich alles in einem Drehbuch.
- **Schwarzer Humor** von Anfang an in den Text einbauen, nicht nur in die Schilder. Nie über Opfer.
- 35 bis 42 Sekunden, 1080×1920, zwei Fassungen (mit und ohne Melodie), Titelbild, Text zum Posten mit Frage und fünf Hashtags.
- Kein Higgsfield, keine Helfer-Agenten.
- Ich kann nicht hören: Verständlichkeit nur gemessen, dem Nutzer das ehrlich sagen.
- Zweig `claude/practical-johnson-osgitu`: sichern und hochladen, kein Pull Request, nichts erzwingen. Danach `STAND.md` im Filmordner, `THEMENPLAN.md` und `baukasten3d/STAND.md` ergänzen und den neuen Look samt Erkennungszeichen als feste Regel eintragen.

## Lage auf TikTok (30.12.2026, 21:10 Uhr)
Napoleon 130 und Rasputin 306 (beide erst Stunden alt), Pestdoktor 784, Jack the Ripper 823, Radium Girls 2.908, Al Capone 929, Ballon 788, Schmetterlinge 771. Charlie Kirk danach hochgeladen. Der Nutzer will den Stil nach dem Aufwand wählen und bei diesem 3D-Stil bleiben, nur besser.
