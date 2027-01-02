# 036 Flug 19 im Bermudadreieck, in der Ich-Sicht (Nr. 021 im Themenplan)

**Bestellt** in der Nacht zum 02.01.2027 für 9 Uhr, Thema freigestellt, Auftrag: `AUFTRAG.md`. Drehbuch, Fakten und Quellen: `DREHBUCH.md`. Text zum Posten: `beschreibung.txt`. 50,6 Sekunden, 13 Einstellungen und Lichtaus.

**Stimmen (nicht neu aufnehmen):** `ton/erzaehler.mp3` (562 Credits), `ton/funk.mp3` (138), zusammen 700, eine Aufnahme.

**Idee:** Roter Gegenstand ist dein Kompass. Das rote W oben heißt nach Hause, unten heißt weg vom Land. Die Himmelsrichtung stimmt in jeder Szene mit Sonne und Nacht überein (Westen = -y). Anzeige SPRIT 4, 3, 2, 1, dann LICHTER 4 bis 0. Auflösung: Kompass auf der Karte, das W zeigt auf Florida.

**Schattenmann:** ganze Figur, Sekunde 14,5 bis 17,8 rechts zwischen den Piloten auf dem Flugplatz, blinzelt bei 16,2. Am Schluss das feste Lichtaus.

**Aufbau:** `ton/plan.py` (Sätze, Pausen, Schnitt), `bau36.py` (lädt `bau33` und `szenen33` mit dem Plan dieses Films), `szenen36.py`, `auflagen.js`, `worte.py`, `spuren.py`, `film36.js`, `ton/stimme_bauen.py`, `ton/geraeusche.py`, `ton/melodie.py`, `titelbild.py`.

**Neu bauen:** `drei_d/werkzeug/umgebung.sh <Ordner>` laden, dazu `pip install Hershey-Fonts soundfile praat-parselmouth`. `ton/plan.py`, Proben mit `bogen36.sh <Ordner> 360 <Szene:Sek>` (rechnet mit 1 Abtastung), dann viermal nebeneinander `KERNE=1 szenen36.py <Ordner>/roh 720 2 <alle Szenen>`, die 30 Bilder `roh/aus` aus dem alten Baukasten (Petrow, ab Sekunde 38,172), `worte.py`, `spuren.py`, `ton/ton36.sh <Ordner>`, `film_bauen.sh <Ordner>`.

**Wiederverwenden:** `flugzeug`/`Flieger` (Avenger mit Propellerkreis, Fahrwerk, Lichtern), `Cockpit` (neigt sich mit uns, `setze(kurs, roll, nick)`), `Flug` (Cockpit, Himmel, Meer, Staffel, Wolken zusammen), `Meer` (Wellen je Bild neu, Farbe je Tageszeit), `himmel36` mit TAG, SPAET, GOLD, DAEMMER, NACHT, MORGEN, `Kompass`, `Tankuhr`, `Pilot` (Schwimmweste, Lederhaube, Brille), `flugplatz`, `palme`, `staffelei`, `Seekarte`, `Regen36`.

**Gelernt**
- `szenen36.py … 720 1` oder `2`, nie 5: Fünf Abtastungen rechnen viermal so lange. Die Proben laufen immer mit 1.
- Kamera sieht ohne `clip_end` nur 1000 dm weit, dann fehlen Horizont und Sonne.
- Durchsichtiges (Propeller, Regen, Schleier) als reiner Transparent-Stoff (`klar_`, `schein_`) statt mit Alpha, dazu `min_transparent_bounces` hoch, sonst schwarze Punkte.
- Wasser in der Ferne nicht spiegeln lassen (rauscht), sondern Himmelsfarbe nach Blickwinkel beimischen (`glanz`).
- Kompassbuchstaben bleiben aufrecht, obwohl die Scheibe sich dreht: so liest man das W immer.

**Geprüft (02.01.2027):** 1214 Bilder, Sprünge nur an Schnitten, Kopfdrehungen und drei schwachen Blitzen, doppelte Bilder nur im Lichtaus, -14,0 LUFS mit und ohne Musik, Spitze unter -1 dB. Die Spracherkennung versteht in beiden Fassungen jeden Satz. Leiseste Stelle gegen die Musik: „ab.“ bei 38 s (1,5 dB). Nicht geprüft: gehört hat den Ton niemand. Fakten nur über Websuche.

**Rechenzeit:** vier Rechner nebeneinander, 1184 Bilder in 75 Minuten.
