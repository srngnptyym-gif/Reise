# 3D-Baukasten (vom Nutzer am 29.12.2026 geschickt): Stil von Titanic und Rasputin

Zuerst `LIES_MICH_ZUERST.md` lesen. **Der Nutzer findet diesen Stil am besten**, für neue Filme hiermit anfangen. Ein Film mit 40 Sekunden rechnet in rund 20 Minuten.

Nicht im Repository: `node_modules` (einmal `npm install` hier im Ordner) und die 3D-Dateien aus `modelle/` (für Filme nicht nötig).

Neu dazugekommen beim Kirk-Film: Kleidung `outfit:'shirt'` (Pullover, mit `hood:1` Kapuze), Mützenfarbe `hatC`, in `filme/kirk/film.js` Campus in Lebensgröße und im Kleinen mit 1.500 Leuten, Mikrofon, Zelt, Stuhl, Gerichtssaal, Hammer, Kalender, Stadion, Zelle, Treppenhaus, Fernseher. Ernste Gesichter: `blush:.12`, kleine Nase.
`filme/kirk/ton/stimme_bauen.py` baut Stimme und Wortzeiten aus `schnitt.json` (Schnittplan wie bei den Henker-Filmen).

## Kino-Look und Schattenmann (31.12.2026, vom Nutzer bestellt; ab jetzt für jeden neuen Film)
Im `film.js` einschalten mit `export const KINO=1,SCHILD_Y=330;` und `export const TITEL={von:.34,bis:3.1,zeilen:[{s:'ATOMALARM 1983',y:392,g:122},{s:'WAHRE GESCHICHTE',y:478,g:80,c:'#ff3a26'}]};` (Titel wird scharf übers Bild gemalt, `titles()` im Raum würde unscharf). Ohne `KINO` bleibt alles beim Alten. Nachgewiesen: 31 Bilder aus Napoleon, Rasputin, Kirk und Titanic vor und nach dem Umbau in gleicher Reihenfolge gerechnet, alle bitgleich. (Andere Reihenfolge im selben Browser gibt von sich aus winzige Abweichungen, also immer gleich vergleichen.)
- `src/kino.js`: `kinolicht(S,{key,kc,seite,rand,rc,…})` Hauptlicht von einer Seite plus farbige Lichtkante (`S.L.rand(x)` lässt sie pulsieren), `strahl` Lichtkegel, `staub`, `nebel`, `regen`, Stoffe `stoff(farbe,{art:'koeper'|'wolle'|'leinen'|'leder'})`, `glatt`, `km`. Unschärfe über `S.post.fokus` (Punkt) und `S.post.dof` (0 aus, .4 normal).
- `src/kinoleute.js`: `mensch({haar,kleid,farbe,alter,dick,muede,stoppel,hatM,orden,…})`. Arme mit `c.arm('L',punkt,{pose,finger,flaeche,pol,welt})`, Handhaltungen in `POSE`, `misch(a,b,k)` dazwischen, `amOhr(c,'L',hoerer())` Telefon am Ohr. Gesicht `setFace` wie früher.
- `src/kinodinge.js`: Telefon, Hörer, Mikrofon, Teeglas, Formular, Stempel, Pult, Röhrenschirm, Weltkarte, Leuchttafel, Alarmlampe, Hängelampe, Stuhl, Beton.
- `src/schattenmann.js`: `schattenmann()` als Figur. **Fest in jedem Film:** erste Einstellung `shot('auf',()=>0,augenAuf)` (0,3 s Augen im Dunkeln, Klick, Licht an), letzte `shot('aus',()=>TOT()-AUS,lichtAus)` (1,25 s: Profilbild, zieht an der Schnur, Klick, schwarz, Augen blinzeln zu den vier Tönen). Dazwischen einmal irgendwo versteckt, Frage im Text: „Hast du den Schatten gefunden?“ Zeiten der Töne in `TOENE`.
- Weitere Schalter im `film.js`: `SCHLUSS=AUS+.02` (Untertitel enden vor dem Schattenmann), `TITELBILD={zeilen:[…]}` (Schrift aufs Titelbild).
- Ton: `signatur(…,licht_aus=True)` lässt die Melodie beim Klick abbrechen und spielt dann die vier Töne genau zu den Augen. `ton/einstellungen.sh` stellt Lautstärken nur für einen Film ein. `ton/stimme_bauen.py` von Petrow hebt leise Wörter von selbst an, `plan_bauen.py` kann zwei Sprecher und findet die Satzkanten selbst.
- Verstehen prüfen, ohne zu hören: `animation/einrichten.sh <ordner>` holt eine Spracherkennung, damit die Aufnahme und den fertigen Film abschreiben lassen.
- Nichts Wichtiges zwischen y 628 und 717 (600er-Maß), dort liegen die Untertitel, und nicht unter dem Schild bei y 183. Formulare und Schilder im Bild also höher oder tiefer setzen.
- Ausgeben mit `RATE=13M werkzeuge/ausgeben.sh …`, sonst wird der Film wegen des Filmkorns über 160 MB groß (so rund 64 MB). Rechnen in voller Größe: rund 8 Minuten für 39 Sekunden.
- Bei Regen `S.post.dof=0`, sonst wird er körnig. Papier auf dem Tisch rund .17 über die Platte legen, es ist gewellt.
- Muster für alles: `filme/petrow/film.js`. Neue Teile dort: Bunker im Wald, Dienstplan, Weltkarte mit Flugbahn, Computer mit Spulenaugen, Raketensilo, Stempel (`stempelt`), Münze, Uhr, Schalter, Weltall, Satellit, Wolken.
- Gesichter hell genug halten (Hauptlicht um 3,5, `fill` um .5), damit man sie auch auf einem dunklen Handy erkennt.

## Neue Melodien (31.12.2026, Nutzer: „Ich würde eine andere Melodie und bisschen lauter nehmen“)
`werkzeuge/melodien.py`: vier eigene Stücke, `thriller` (höchste Spannung, **der Nutzer wollte nach dem Vergleich „mehr Spannung wenn es geht“, deshalb für neue Filme hiermit anfangen**), `marsch` (frech, schleichend), `puls` (Spannung), `walzer` (Akkordeon, Balalaika). Alle stoppen hart vor der Stille, setzen mit der Auflösung neu ein, machen nach dem letzten Satz „dum-dum“ und enden mit den vier Tönen des Kanals zu den Augen. Muster: `filme/petrow/ton/melodie.py`, Lautstärke in `ton/einstellungen.sh` (rund 4 dB lauter als vorher, `MELODIE_PLATZ` macht beim Sprechen nur den Bereich der Stimme frei). Beim Thriller tickt die Uhr immer schneller, die Töne klettern, `hiebe=[…]` setzt tiefe Schläge auf die Schnitte, in der Stille bleiben nur Ohrenpfeifen und Herzschlag. Tiefe Töne brauchen Obertöne, sonst hört man sie auf dem Handy nicht: Kurve immer auch ab 220 Hz messen. Lautstärke, die dem Nutzer gefällt: mit `MELODIE=-15 MELODIE_LEISER=5.5 MELODIE_PLATZ=12` anfangen (er hat zweimal um mehr gebeten). Die vier Töne am Schluss bleiben.

## Erkennungsmelodie (Nutzer, 30.12.2026: „eine deutlichere Melodie, die man mehr hört und durchgängig ist und vor allem wiedererkennbar, also Signature“)
**In jedem neuen Film dieselbe Melodie**, nicht pro Film eine neue (das ersetzt den Rat in `LIES_MICH_ZUERST.md`). `werkzeuge/signatur.py`: die feste Melodie des Kanals (Anfang D A Gis F auf „Schat-ten-fak-ten“, aus `gemeinsam/erkennung.py`) in ruhiger Fassung, passt sich der Filmlänge an und endet mit den vier Tönen. Muster: `filme/kirk/ton/melodie.py`. Lautstärke in `mischen.py` (`MELODIE=-22`, beim Sprechen 4,5 dB leiser).

## Echte bekannte Personen
Der Nutzer möchte sie am Gesicht erkennen. Muster `KI` in `filme/kirk/film.js`: Kopfform verbreitern, Haar aus Strähnen, Augen und Brauen versetzen, dazu Kleidung und Umgebung wie an dem Tag und ein Namensschild. Gezeichnete Figur, keine Karikatur.

## Neu durch den Napoleon-Film (30.12.2026)
In `filme/napoleon/film.js` zum Mitnehmen: Zweispitz `zweispitz()` und Tschako `tschako()` (über `hatM` aufsetzen), Napoleon `NA`, König Ludwig `LU`, Marschall Ney `NE`, britischer Offizier `CA`, Soldaten `SOL` (blau) und `ENG` (rot), Gewehr mit Zielhaltung `gewehr` und `zielt`, Berglandschaft `tal`, Strand `strand` (auch düster), Meer bei Tag `meer`, Liegestuhl, Segelschiff, Käfig, Thron, Kutsche, Schlachtfeld `feld`, Urteilsblatt mit Stempel `blatt`.
Der Nutzer (30.12.2026) glaubt, dass Filme mit Mord gebremst werden, und will vorerst Themen ohne Mord, mit schwarzem Humor.

## Oben frei halten (im Kino-Look schon eingebaut)
**Oben muss frei bleiben (Nutzer, 30.12.2026, mit Bild aus der App: „oben am Rand darf auch nichts sein“):** kein Titel und kein Schild über y 270. Dort liegt in der App die Leiste „Community, Gefolgt, Shop, Für dich“ mit der Lupe (im Film etwa y 180 bis 250). Die alten Filme bleiben, wie sie sind.
Nur wichtig, falls noch einmal ein Film ohne `KINO` gebaut wird:
- Schilder: `src/overlay.js`, `c.translate(540,192-…)` auf etwa y 320 setzen (zeichnet für alle Filme, deshalb den Wert je Film einstellbar machen).
- Titel im Film: `titles(S,…)` von y 103 und 163 auf etwa y 170 und 230 (600er-Maß). Beim Titelbild ebenfalls nichts über y 150.
- Köpfe und Hüte darunter: etwa ab y 215 statt y 135 (600er-Maß), Figuren also tiefer oder kleiner.
- Auf dem Handy des Nutzers wird der Film außerdem links und rechts um je rund 50 Bildpunkte (von 1080) abgeschnitten: Schrift nicht näher als 90 an den linken Rand.
