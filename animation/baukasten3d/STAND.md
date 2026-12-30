# 3D-Baukasten (vom Nutzer am 29.12.2026 geschickt): Stil von Titanic und Rasputin

Zuerst `LIES_MICH_ZUERST.md` lesen. **Der Nutzer findet diesen Stil am besten**, für neue Filme hiermit anfangen. Ein Film mit 40 Sekunden rechnet in rund 20 Minuten.

Nicht im Repository: `node_modules` (einmal `npm install` hier im Ordner) und die 3D-Dateien aus `modelle/` (für Filme nicht nötig).

Neu dazugekommen beim Kirk-Film: Kleidung `outfit:'shirt'` (Pullover, mit `hood:1` Kapuze), Mützenfarbe `hatC`, in `filme/kirk/film.js` Campus in Lebensgröße und im Kleinen mit 1.500 Leuten, Mikrofon, Zelt, Stuhl, Gerichtssaal, Hammer, Kalender, Stadion, Zelle, Treppenhaus, Fernseher. Ernste Gesichter: `blush:.12`, kleine Nase.
`filme/kirk/ton/stimme_bauen.py` baut Stimme und Wortzeiten aus `schnitt.json` (Schnittplan wie bei den Henker-Filmen).

## Erkennungsmelodie (Nutzer, 30.12.2026: „eine deutlichere Melodie, die man mehr hört und durchgängig ist und vor allem wiedererkennbar, also Signature“)
**In jedem neuen Film dieselbe Melodie**, nicht pro Film eine neue (das ersetzt den Rat in `LIES_MICH_ZUERST.md`). `werkzeuge/signatur.py`: die feste Melodie des Kanals (Anfang D A Gis F auf „Schat-ten-fak-ten“, aus `gemeinsam/erkennung.py`) in ruhiger Fassung, passt sich der Filmlänge an und endet mit den vier Tönen. Muster: `filme/kirk/ton/melodie.py`. Lautstärke in `mischen.py` (`MELODIE=-22`, beim Sprechen 4,5 dB leiser).

## Echte bekannte Personen
Der Nutzer möchte sie am Gesicht erkennen. Muster `KI` in `filme/kirk/film.js`: Kopfform verbreitern, Haar aus Strähnen, Augen und Brauen versetzen, dazu Kleidung und Umgebung wie an dem Tag und ein Namensschild. Gezeichnete Figur, keine Karikatur.

## Neu durch den Napoleon-Film (30.12.2026)
In `filme/napoleon/film.js` zum Mitnehmen: Zweispitz `zweispitz()` und Tschako `tschako()` (über `hatM` aufsetzen), Napoleon `NA`, König Ludwig `LU`, Marschall Ney `NE`, britischer Offizier `CA`, Soldaten `SOL` (blau) und `ENG` (rot), Gewehr mit Zielhaltung `gewehr` und `zielt`, Berglandschaft `tal`, Strand `strand` (auch düster), Meer bei Tag `meer`, Liegestuhl, Segelschiff, Käfig, Thron, Kutsche, Schlachtfeld `feld`, Urteilsblatt mit Stempel `blatt`.
Der Nutzer (30.12.2026) glaubt, dass Filme mit Mord gebremst werden, und will vorerst Themen ohne Mord, mit schwarzem Humor.
