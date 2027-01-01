# 033 Pompeji in der Ich-Sicht (Nr. 016 im Themenplan)

**Fertig und geliefert am 01.01.2027, erster Film in der Ich-Sicht.** 35,8 Sekunden, 16 Einstellungen, 1080×1920, 24 Bilder je Sekunde, im Henker-Stil. Drehbuch, Wunsch des Nutzers und Fakten: `DREHBUCH.md`. Text zum Posten: `beschreibung.txt`.

**Stimme:** Erzähler 500 Credits, Gehilfe „Wally“ (`aHb0rsWUX1Fsr1L8EX7f`) 62 Credits, eleven_v4, je eine Aufnahme. **Nicht neu aufnehmen.** Seit dem 01.01.2027 kostet ein Zeichen 1 Credit statt einem halben.

**Schattenmann:** ganze Figur, steht bei Sekunde 22 bis 23 links zwischen den fliehenden Leuten und blinzelt einmal (Wunsch des Nutzers: zwischen Sekunde 15 und 25, wegen der Wiedergabezeit). Am Schluss das feste Lichtaus.

**Aufbau:** `ton/plan_bauen.py` (Sätze mit Pausen), `ton/plan.py` (Schnittplan), `bau33.py` (Figuren, Dinge, Orte), `szenen33.py` (Einstellungen), `auflagen.js` (Schilder, Zähler, Jahre), `spuren.py`, `worte.py`, `film33.js` (Titel geht mit dem Knall), `ton/ton33.sh`, `film_bauen.sh`, `titelbild.py`.

**Neu bauen:** `drei_d/werkzeug/umgebung.sh <Ordner>` laden, zusätzlich `pip install Hershey-Fonts soundfile`. `bogen33.sh <Ordner> 324 <Szene:Sek>` für Proben, `szenen33.py <Ordner>/roh 720 1 <Szene>:alle` viermal nebeneinander mit `KERNE=1` (rund 830 Bilder in 50 Minuten), die 30 Bilder `roh/aus` aus dem alten Baukasten (Petrow, ab Sekunde 38,172), `worte.py`, `spuren.py`, `ton/ton33.sh <Ordner>`, `film_bauen.sh <Ordner>`.

**Für die nächsten Filme in der Ich-Sicht**
- `Ich(haltung)` ist die eigene Figur ohne Kopf, `augen(k, x, y, blick, nick)` die Kamera als Augen, `ichhaltung` und `welt_` rechnen „rechts, voraus, hoch“ um. Der Blick dreht sich in unter .3 Sekunden, das wirkt wie ein Schnitt.
- Die Hand höchstens 5 dm von der Schulter: `reicht()` begrenzt das, sonst verschwindet der Arm.
- Hände brauchen Abstand zur Kamera (rund 3 dm) und stehen am besten zwischen 40 und 65 % der Bildhöhe.
- Wiederverwenden: `strasse` (römische Straße, Häuser frei wählbar), `backstube`, `ofen`, `eisentuer`, `vesuv`, `pinie` (Ausbruchswolke), `Steine` (fallende Steine), `Himmel.dunkel(u)` (Tag wird Nacht), `kissen_auf`, `rennt`, `laib`, `grabung`.
- Kein schwarzes Bild stehen lassen: Vor 1862 laufen die Jahre als große Zahl durch.

**Geprüft:** 859 Bilder, kein Aufblitzen, keine doppelten Bilder vor dem Schluss, Lautheit -14 LUFS, Spitze unter -1 dB. Die Spracherkennung versteht jeden Satz, auch mit nachgestelltem Handylautsprecher. Ton nur gemessen, nicht gehört.

**Fehler, die beim Ansehen in voller Größe auffielen:** schwarze Ecken am Brotrand (Kerbe tiefer als der nächste Ring) und zwei Ofensteine genau auf derselben Fläche. Deshalb immer ein Bild je Szene in voller Größe ansehen, bevor alles gerechnet wird.
