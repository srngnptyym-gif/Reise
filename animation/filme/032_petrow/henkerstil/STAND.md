# 032 Atomalarm 1983 (Petrow), Fassung im Henker-Stil

**Fertig und geliefert am 31.12.2026.** 39,4 Sekunden, 27 Einstellungen, 1080×1920, 24 Bilder je Sekunde. Posten: 1. Januar 2027, 10 Uhr (macht der Nutzer). Die alte Fassung (`../`, `../../../baukasten3d/filme/petrow`) ist unverändert. Stimme von dort übernommen, keine neuen Kosten.

**Schattenmann (Wunsch des Nutzers, 31.12.2026):** „einen richtigen Schattenmann also von Kopf bis Fuß … so zwischen Menschen … Dass man ihn wirklich findet oder sucht“. Er steht bei Sekunde 4 bis 6 vor dem Bunker zwischen den Leuten, alle sehen zu Petrow, er sieht uns an und blinzelt einmal. Für weitere Filme: `SchattenFigur` in `bau32.py`. Am Schluss das feste Lichtaus mit den vier Tönen (Bilder aus dem alten Baukasten).

**Aufbau:** `ton/plan.py` (Schnittplan aus den alten Wortzeiten), `bau32.py` (Figuren, Dinge, Orte), `szenen32.py` (Einstellungen), `auflagen.js` (Schilder, Stempel, Zähler), `spuren.py`, `worte.py` (Untertitel), `film32.js` (Kopie vom Henker, Titel tiefer), `ton/ton32.sh` (Ton in einer Kopie), `film_bauen.sh`, `titelbild.py`.

**Neu bauen:** `drei_d/werkzeug/umgebung.sh <Ordner>` laden, zusätzlich `pip install Hershey-Fonts soundfile`. `bogen32.sh <Ordner> 324 <Szene:Sek>` für Proben, `szenen32.py <Ordner>/roh 720 1 <Szenen>` viermal nebeneinander mit `KERNE=1` (rund 900 Bilder in 20 Minuten), die 30 Bilder `roh/aus` aus dem alten Film (`window.frame` im Baukasten, letzte Einstellung), `worte.py`, `spuren.py`, `ton/ton32.sh <Ordner>`, `film_bauen.sh <Ordner>`.

**Zum Wiederverwenden:** `Mann` (Uniform mit Hemd, Schlips, Schirmmütze), `zentrale(...)` (Kontrollraum, Karte, Uhr, Schränke und Wandfarbe frei wählbar), `gelaende` (Wiese mit Bunker), `Karte`, `telefon`/`hoerer`/`Schnur`, `mikrofon`, `formular`, `rakete`, `Lampe`, `gehen` (schlichter Gang), Schattenform, die sich verwandelt (`umriss_rakete` zu `umriss_wolke`).

**Was geholfen hat**
- Helle Räume brauchen weniger Belichtung (`bel=-.62`), sonst wird Rot zu Rosa. Rote Lampen nur schwach leuchten lassen.
- Jacke unter dem Hemdkragen weglassen, sonst sticht sie durch.
- Laufende Rechner benutzen den Code vom Start: nach einer Änderung die Szene löschen und neu rechnen.
- Wichtige Schrift im Bild (Dienstplan) über y 1000 halten, sonst liegt der Untertitel darauf.

**Geprüft:** keine doppelten Bilder und kein schwarzes Bild vor dem Schluss, kein Aufblitzen in der Messung, Lautheit -14 LUFS, Spitze unter -1 dB. Stimme im Schnitt 8 dB vor der Musik, bei den leisesten Wörtern nur 2,6 dB. Ton nur gemessen, nicht gehört. Die Leute vor dem Bunker, die Namen auf dem Dienstplan und der Lieferschein sind erfundene Ausschmückung.
