# 037 Dracula: das falsche Zelt (Zweiteiler im Henker-Stil)

**Beide Teile geliefert am 02.01.2027**, je mit und ohne Musik, Titelbild (`titelbild-teil-1.png`, `titelbild-teil-2.png`) und Text zum Posten. **Rückmeldung des Nutzers:** „Ja das ist sehr gut“, aber Teil 1 soll nicht mitten im Satz enden, sondern mit einem Hinweis auf Teil 2. Darum zweite Fassung am selben Tag: Teil 1 endet mit „Ein einziger Schlag. Ob er zuschlägt, erfährst du in Teil 2.“, Teil 2 beginnt noch einmal mit „Ein einziger Schlag. Und der Sultan ist tot.“

Die Texte zum Posten wollte er kürzer: eine Zeile zum Anlocken, eine Zeile „Wahre Geschichte“, eine Frage, fünf Hashtags.

**Gemessen:** zweite Fassung: Lautheit -13,9 und -14,2 LUFS, Spitze -0,7 und -1,2 dB, kleinster Abstand eines Wortes zu Musik und Geräuschen 3,7 dB. Die Spracherkennung liest beide Teile mit Musik vollständig, auch den neuen Satz. Der nachträglich aufgenommene Satz liegt etwas tiefer (95 statt 107 Hz) und wurde sanft dunkler gemacht, weil er heller klang. Gehört hat den Ton hier niemand. **Ehrlich gesagt wurde:** Schritte, Szene am Bett und im Saal sind nachgestellt, Zahl der Toten ist umstritten.

**Bestellt am 02.01.2027**, Auftrag: `AUFTRAG.md`. Drehbuch, Fakten und Quellen: `DREHBUCH.md`. Texte zum Posten: `texte/`. Teil 1: 44,6 s, 27 Einstellungen. Teil 2: 42,6 s, 20 Einstellungen und Lichtaus.

**Stimme (nicht neu aufnehmen):** `ton/teil1.mp3` (692 Credits), `ton/teil2.mp3` (696), `ton/teil1b.mp3` (der Satz mit Teil 2, 52 Credits, vom Nutzer ausdrücklich erlaubt), je eine Aufnahme. Zusammen 1.440.

**Idee:** Rot gehört Dracula. Sein Schatten ist der Kino-Dracula, er selbst nicht. Derselbe Schatten wird zu zwei Jungen, Hand in Hand, und löst am Ende alles auf. Anzeige ZUM SULTAN in Schritten, in Teil 2 DRACULAS LEUTE 6 bis 0.

## Der Übergang (für jeden Mehrteiler so machen)
- **Beide Teile liegen auf einer Zeitleiste** (`ton/plan.py`, Feld `naht`): Bilder, Untertitel, Musik und Geräusche werden zusammen gerechnet und gemischt, erst `film_bauen.sh` trennt genau auf einer Bildgrenze. Darum merkt man die Naht hintereinander nicht.
- **Nie mitten im Satz enden** (Wunsch des Nutzers). Teil 1 endet mit einem ganzen Satz und dem Hinweis auf Teil 2, im letzten Augenblick saust die Klinge los. Teil 2 wiederholt den letzten Satz davor („Ein einziger Schlag.“) im selben Bild und löst dann auf. So versteht man Teil 2 auch allein.
- Umgesetzt am Ende von `ton/plan.py`: Ab „Ein einziger Schlag.“ rückt alles um ganze Bilder nach hinten (`versatz`). Neue Einstellung `warte` (nah an Dracula), `naht2` ist `naht` ab Bild 30, die Bilder werden nur kopiert.
- Musik und Herzschlag wachsen bis zum Ende von Teil 1 und setzen in Teil 2 schon gespannt wieder ein (`schwell(…, ab)` in `ton/melodie.py`).
- Teil 1 endet ohne Lichtaus. Der Titel steht in beiden Teilen schon im ersten Bild.

**Schattenmann:** Teil 1 bei Sekunde 16,5 bis 18,4 zwischen den Leuten hinter der linken Wache, blinzelt bei 17,6. Teil 2 ab Sekunde 16,9 vor dem Stadttor links neben dem Sultan, blinzelt bei 18,0.

**Aufbau:** `bau37.py` (Figuren, Umhang, Kopfbedeckungen, Zelte, Himmel, Wandschatten), `orte37.py` (Mengen, Pferde, Reiterei, Zelt von innen, Bett, Kartentisch, Tor, Pfahlwald, Halle), `szenen37.py` (alle Einstellungen), `auflagen.js`, `worte.py`, `spuren.py`, `film37.js`, `fertig37.js` (wie `fertig.js`, aber mit Anfangszeit), `ton/` (`worte_roh.py`, `plan.py`, `stimme_bauen.py`, `melodie.py`, `geraeusche.py`, `zeiten37.py`), `titelbild.py`.

**Neu bauen:** `drei_d/werkzeug/umgebung.sh <Ordner>` laden, dazu `pip install Hershey-Fonts soundfile praat-parselmouth`. `ton/plan.py`, `worte.py`, `spuren.py`, `ton/ton37.sh <Ordner>`. Proben: `bogen37.sh <Ordner> 270 <Szene:Sek>`. Bilder: `rechnen37.sh <Ordner>/roh 720 2 <Nachtszenen>` und `… 720 1 <alle anderen>` (verteilt auf vier Rechner). Die 30 Bilder `roh/aus` aus dem alten Baukasten (Petrow, ab Sekunde 38,172). Dann `film_bauen.sh <Ordner> 1` und `2`.

**Wiederverwenden:** `Kerl` mit `Umhang` (fällt, weht, Ärmel drücken ihn nach außen), `turban`, `filzhaube`, `vladhut`, `bart`, `schnurr`, `langhaar`; `Lager`/`lagerfeld` (Hunderte Zelte), `Volk` (stehende Menge), `Rennt37`, `Schleife` (Marschieren), `pferdnetz`, `Ross`, `Reiterei`, `reitet`; `zeltraum` mit `schlitzklappen`, `Gestalt` (jemand unter der Decke), `Decke37`; `kartentisch` mit Spielfiguren; `stadttor`, `pfahlwald`, `halle`, `thron`; `Schattenform` (weicher Wandschatten, der sich verwandelt), `dunst` (Luft in der Ferne), `WeitKragen`.

**Gelernt**
- Rote Kappe mit weißem Rand sieht nach Weihnachtsmann aus: Goldrand und Feder.
- Nachtszenen mit Feuer brauchen 2 Abtastungen, sonst krisselt der Boden. Alles andere reicht mit 1.
- Pferde feiner als .40 rechnen, sonst fehlen die dünnen Beine.
- Erst alle Bilder in 198 Breite durchrechnen (sechs Minuten), Bewegungen und Schilder ansehen, dann in 720.
- Schattenjungen dürfen keinen ausgestellten Rock und keine Haarkerbe haben, sonst sehen sie wie Mädchen aus. Die Hände beider Kinder müssen auf gleicher Höhe liegen (`u_kind(…, hoch)`).
- Leise Wörter: `platz()` und `_LEISE` in `ton/zeiten37.py` nehmen Musik und Geräusche nur dort und nur im Bereich der Stimme zurück.
- Prüfen: `pruefe37.py <Film> <film1.json>` (Bildzahl, Sprünge, Lautheit), `naht37.py <fertig-Ordner>` (Bild und Ton an der Naht).
- Spracherkennung: Der Download in `einrichten.sh` kann abbrechen, dann ist `encoder.int8.weights` zu klein (richtig sind rund 611 MB). Mit `curl -C -` fortsetzen.
- Nach einer Änderung an der Naht das **erste Bild von Teil 2 einzeln ansehen**: Dort stand noch ein Untertitel aus Teil 1.
- Große Wörter vor dem roten Umhang weiß setzen (`r` = 2 in `worte.py`), Rot auf Rot liest man nicht.
- Aufnahmen herunterladen: `elevenlabsusercontent.com` ist hier gesperrt, die zweite mitgelieferte Adresse (`fallback_download_url`) geht.
