# 029 Der Henker von Nürnberg, Teil 1 (von 3)

**In Arbeit seit 29.12.2026.** 39,3 Sekunden, 24 Einstellungen, zwei Stimmen (Erzähler „Schattenfakten“, Markgraf). ElevenLabs: 443 Credits, nicht neu aufnehmen.

Der Nutzer wollte statt der leeren Bühne richtig gebaute, helle, bunte Orte (Vorbild vm.tiktok.com/ZGdVUmFtS), Gesichter bleiben schwarz. „Teil 1“ steht nur auf dem Titelbild, nicht im Film. Teil 1 endet mit einer offenen Frage. Teil 2 und 3 erst, wenn der Nutzer Teil 1 gesehen hat.

**Bausteine für Teil 2 und 3** (alles in `echt/`)
- `orte29.py`: `markt('hof'|'franz', versatz=(x, y, Grad))` (Marktplatz am Tag, Platz vor der Stadtmauer am Abend), `stube('henker'|'baecker')`, `haus(...)` für weitere Fachwerkhäuser.
- `figuren.py`: Rollen in `ART`, Farben in `F_`, rote Hand mit `roete(rechts, links)`, Goldmuster `brokat`.
- `dinge29.py`: Schwert, Seile, Galgenbalken, Käfig mit Vogel, Hackblock, Brot, Kerze, Pult, Tagebuch, fliegende Seiten.
- `bewegung29.py`, `szenen29.py`: Bewegungen und Einstellungen.

**Neu bauen:** `umgebung.sh` laden, `echt/stoff29.py <Rolle>…` (Kleidung, je Rolle rund fünf Minuten), `echt/szenen29.py <Ordner> 720 3 <Szene>:alle`, `echt/szene_fertig.sh <Szene>`, `echt/worte.py`, `echt/film_bauen.sh <Ordner>`, `titelbild.py <Bild> 1`.
