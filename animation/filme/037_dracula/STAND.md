# 037 Dracula: das falsche Zelt (Zweiteiler im Henker-Stil)

**Teil 1 geliefert am 02.01.2027.** Teil 2 wird gerechnet.

**Bestellt am 02.01.2027**, Auftrag: `AUFTRAG.md`. Drehbuch, Fakten und Quellen: `DREHBUCH.md`. Texte zum Posten: `texte/`. Teil 1: 41,7 s, 26 Einstellungen. Teil 2: 41,0 s, 20 Einstellungen und Lichtaus.

**Stimme (nicht neu aufnehmen):** `ton/teil1.mp3` (692 Credits), `ton/teil2.mp3` (696), je eine Aufnahme.

**Idee:** Rot gehört Dracula. Sein Schatten ist der Kino-Dracula, er selbst nicht. Derselbe Schatten wird zu zwei Jungen, Hand in Hand, und löst am Ende alles auf. Anzeige ZUM SULTAN in Schritten, in Teil 2 DRACULAS LEUTE 6 bis 0.

## Der Übergang (für jeden Mehrteiler so machen)
- **Beide Teile liegen auf einer Zeitleiste** (`ton/plan.py`, Feld `naht`): Bilder, Untertitel, Musik und Geräusche werden zusammen gerechnet und gemischt, erst `film_bauen.sh` trennt genau auf einer Bildgrenze. Darum merkt man die Naht hintereinander nicht.
- Die Einstellung `naht` läuft über den Schnitt weiter (Teil 1 endet, kurz bevor die Klinge fällt).
- Der Satz an der Naht („Ein einziger Schlag. Und | der Sultan ist tot.“) ist ein Satz aus **einer** Aufnahme, geschnitten in der Lautlücke. Er steht am Anfang der Aufnahme von Teil 2, sein erstes Stück gehört zu Teil 1.
- Teil 1 endet ohne Lichtaus. Der Titel von Teil 2 schlägt 0,1 s nach der Naht ein.

**Schattenmann:** Teil 1 bei Sekunde 16,5 bis 18,4 zwischen den Leuten hinter der linken Wache, blinzelt bei 17,6. Teil 2 ab Sekunde 15,3 vor dem Stadttor links neben dem Sultan, blinzelt bei 16,4.

**Aufbau:** `bau37.py` (Figuren, Umhang, Kopfbedeckungen, Zelte, Himmel, Wandschatten), `orte37.py` (Mengen, Pferde, Reiterei, Zelt von innen, Bett, Kartentisch, Tor, Pfahlwald, Halle), `szenen37.py` (alle Einstellungen), `auflagen.js`, `worte.py`, `spuren.py`, `film37.js`, `fertig37.js` (wie `fertig.js`, aber mit Anfangszeit), `ton/` (`worte_roh.py`, `plan.py`, `stimme_bauen.py`, `melodie.py`, `geraeusche.py`, `zeiten37.py`), `titelbild.py`.

**Neu bauen:** `drei_d/werkzeug/umgebung.sh <Ordner>` laden, dazu `pip install Hershey-Fonts soundfile praat-parselmouth`. `ton/plan.py`, `worte.py`, `spuren.py`, `ton/ton37.sh <Ordner>`. Proben: `bogen37.sh <Ordner> 270 <Szene:Sek>`. Bilder: `rechnen37.sh <Ordner>/roh 720 2 <Nachtszenen>` und `… 720 1 <alle anderen>` (verteilt auf vier Rechner). Die 30 Bilder `roh/aus` aus dem alten Baukasten (Petrow, ab Sekunde 38,172). Dann `film_bauen.sh <Ordner> 1` und `2`.

**Wiederverwenden:** `Kerl` mit `Umhang` (fällt, weht, Ärmel drücken ihn nach außen), `turban`, `filzhaube`, `vladhut`, `bart`, `schnurr`, `langhaar`; `Lager`/`lagerfeld` (Hunderte Zelte), `Volk` (stehende Menge), `Rennt37`, `Schleife` (Marschieren), `pferdnetz`, `Ross`, `Reiterei`, `reitet`; `zeltraum` mit `schlitzklappen`, `Gestalt` (jemand unter der Decke), `Decke37`; `kartentisch` mit Spielfiguren; `stadttor`, `pfahlwald`, `halle`, `thron`; `Schattenform` (weicher Wandschatten, der sich verwandelt), `dunst` (Luft in der Ferne), `WeitKragen`.

**Gelernt**
- Rote Kappe mit weißem Rand sieht nach Weihnachtsmann aus: Goldrand und Feder.
- Nachtszenen mit Feuer brauchen 2 Abtastungen, sonst krisselt der Boden. Alles andere reicht mit 1.
- Pferde feiner als .40 rechnen, sonst fehlen die dünnen Beine.
- Erst alle Bilder in 198 Breite durchrechnen (sechs Minuten), Bewegungen und Schilder ansehen, dann in 720.
