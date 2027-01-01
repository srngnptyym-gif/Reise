# 034 Mauerfall in der Ich-Sicht, fast stumm (Nr. 032 im Themenplan)

**Fertig und geliefert am 01.01.2027, erster fast stummer Film** (Test des Nutzers, Posten am selben Tag um 18 Uhr). 29,5 Sekunden, 11 Einstellungen, 1080×1920, 24 Bilder je Sekunde, im Henker-Stil. Drehbuch, Freigabe und Fakten: `DREHBUCH.md`. Text zum Posten: `beschreibung.txt`.

**Stimmen:** 87 Credits, `ton/chef.mp3` und `ton/menge.mp3`. **Nicht neu aufnehmen.** Beim Bau kamen keine Kosten dazu.

**Schattenmann:** ganze Figur, steht bei Sekunde 21,2 bis 22,4 links von der Mitte zwischen den Laufenden und blinzelt einmal. Nach der Umarmung ist er weg. Am Schluss das feste Lichtaus.

**Farbe:** Rot gehört dem Schlagbaum. Ist er offen, werden Schilder und Untertitel golden (`FARBE` in `film34.js`). Menge ruft weiß, der Chef spricht kursiv und rot.

**Aufbau:** `ton/plan.py` (Schnitt und Stimmen von Hand gesetzt, kein Erzähler), `bau34.py` (lädt `bau33` und `szenen33` aus dem Pompeji-Ordner mit dem Schnittplan dieses Films; Schlagbaum, Leute, Menge, Häuschen, Brücke), `szenen34.py` (Einstellungen), `auflagen.js` (Schilder, Stempel, Schallwellen, Sprechblase), `spuren.py`, `worte.py`, `film34.js`, `ton/stimme_bauen.py` (ein Rufer wird zur Menge, der Chef zum Telefon), `ton/melodie.py` (Thriller bis zur Stille, dann eigene helle Musik), `ton/geraeusche.py`, `film_bauen.sh`, `titelbild.py`.

**Neu bauen:** `drei_d/werkzeug/umgebung.sh <Ordner>` laden, zusätzlich `pip install Hershey-Fonts soundfile`. `ton/plan.py`, `bogen34.sh <Ordner> 234 <Szene:Sek>` für Proben, `szenen34.py <Ordner>/roh 720 1 <Szene>:alle` viermal nebeneinander mit `KERNE=1`, die 30 Bilder `roh/aus` aus dem alten Baukasten (Petrow, ab Sekunde 38,172), `worte.py`, `spuren.py`, `ton/ton34.sh <Ordner>`, `film_bauen.sh <Ordner>`.

**Geprüft:** 708 Bilder, größte Sprünge nur beim Krachen, beim Stempel und bei den Kopfdrehungen, keine doppelten Bilder vor dem Schluss, Lautheit -14 LUFS, Spitze unter -1 dB. Die Spracherkennung versteht im ganzen Film jeden Satz; „Tor auf!“ einzeln herausgeschnitten verhört sie. Ton nur gemessen, nicht gehört. Rechenzeit mit vier Rechnern rund 65 Minuten.

**Für die nächsten Filme**
- **Große Menge:** `Masse` friert jede Jacke in jeder Haltung einmal ein und stellt sie oft hin, `Laeufer` macht daraus eine Laufschleife. Rund 150 Leute kosten so kaum mehr Rechenzeit als zehn. Ohne Feinunterteilung einfrieren, sonst reicht der Speicher nicht für vier Rechner (rund 3 GB je Rechner).
- Wiederverwenden: `Schlagbaum` (biegt sich, reißt, geht hoch), `grenze` (Straße mit Mietshäusern, Häuschen mit Fenster und Telefonbrett, Stahlbrücke), `telefon34`, `ausweis`, `splitter`, `am_baum` (Hände an einer dicken Stange), `menschen_vorn`, `Buerger` (Jacke, Jeans, Strickmütze); im Ton `masse` (Gemurmel), `jubel`, `krach`, `knarz`.
- Dreht sich der Blick, muss sich der eigene Körper mitdrehen (Arme hängen), sonst ragt der Ärmel ins Bild.
- Läufer nie näher als 5 dm an der Kamera vorbei, sonst ist das Bild kurz einfarbig. Ihre Bahnen weichen vor uns aus.
- Rechnen mehrere Rechner an einer Szene, darf nichts vom vorigen Bild abhängen (fallender Hörer: Ausgangslage aus fester Zeit holen).
