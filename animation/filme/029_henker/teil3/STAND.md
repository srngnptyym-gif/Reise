# 029 Der Henker von Nürnberg, Teil 3 (letzter Teil)

**Fertig am 29.12.2026.** 37,4 Sekunden, 19 Einstellungen, eine Stimme (Erzähler „Schattenfakten“). ElevenLabs: 338 Credits, die Wortzeiten lagen der Aufnahme kostenlos bei. Nicht neu aufnehmen.

**Aufbau:** `ton/plan.py` (Schnittplan), `szenen3.py` (Einstellungen aus den Bausteinen von Teil 2), `spuren.py` (Bildpunkte für Schilder), `auflagen.js` (Schilder, Stempel, Zettel, Zähler), `worte.py` (Untertitel), `ton3.py`, `melodie3.py`, `film_bauen.sh`.

**Neu bauen:** `umgebung.sh` laden (einmalig `pip install Hershey-Fonts` in die 3D-Umgebung), `szenen3.py <Ordner> 720 1 <Szenen>`, `drei_d/beruhigen.py` je Szene, `worte.py`, `spuren.py`, `film_bauen.sh <Bilder> <Ziel>`.

**Was geholfen hat**
- `szenen3.py` lädt `schlicht.py` aus Teil 2 mit dem Schnittplan von Teil 3, ohne Teil 2 zu ändern. So geht es für jede weitere Folge.
- Zwei Übersichtsbögen für alle Einstellungen, eine Korrekturrunde, dann rechnen (rund 900 Bilder in 40 Minuten).
- Schwert, Schrift und Gold brauchen eine ruhige dunkle Fläche dahinter: Fenster mit `fenster_x=-14` beiseite schieben.
- Bei Kamerafahrten nach hinten prüfen, wo die Köpfe am Ende stehen (über 53 % der Bildhöhe, sonst liegt die Schrift darauf).
