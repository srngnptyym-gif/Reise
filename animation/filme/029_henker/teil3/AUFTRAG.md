# 029 Der Henker von Nürnberg, Teil 3: Auftrag und schneller Weg

Vom Nutzer am 29.12.2026 bestellt: „baue den dritten Teil in einem neuen Chat“. Teil 1 und 2 sind gebaut. **Ziel: unter 2 % der Wochennutzung**, Teil 1 brauchte 4 bis 5 %.

## Was der Film leisten muss
- 30 bis 40 Sekunden, Hochformat, Erzählerstimme „Schattenfakten“ (tief, ruhig), Tempo 1,14.
- Beantwortet die Frage aus Teil 2: **„Nur, wer gibt einem Henker seine Ehre zurück?“** Nicht sofort, sondern Stück für Stück. Muss auch für Leute funktionieren, die Teil 1 und 2 nicht kennen: Wer er ist, steht in den ersten Sekunden fest.
- Erster Satz packend oder mit trockenem schwarzem Humor (nie über Opfer, nie albern). Schwarzer Humor auch zwischendurch.
- „Teil 3“ steht nur auf dem Titelbild, nie im Film. Es ist der letzte Teil, also ein richtiges Ende.
- Orte, Gegenstände, Schnitt und Spannung sind wichtiger als Personen: glatte Kleidung, schwarze Gesichter, wenige einfache Gesten, keine gefalteten Hände.
- Signalfarbe Rot, die rote Hand ist das Zeichen der Ehrlosigkeit. Naheliegendes Schlussbild: Das Rot verschwindet von der Hand.

## Fakten
Belegt in `../fakten.md` und `../teil2/fakten.md`: Antrag an Kaiser Ferdinand II. und Bewilligung 1624; Henker bis 1617; Tagebuch 1573 bis 1617; nach eigener Schätzung rund 15.000 Patienten geheilt; Vater 1553 in Hof gezwungen; Henker und Kinder ehrlos.
Vor Gebrauch noch prüfen (WebSearch): Zeit nach 1617, was er dem Kaiser schrieb, Tod und Begräbnis 1634, was aus den Kindern wurde. Umstritten und tabu: Gesamtzahl der Hinrichtungen, „trank nie Alkohol“.

## Schneller Weg (so wurde Teil 2 gebaut)
1. `animation/drei_d/werkzeug/einrichten_3d.sh <Ordner>`, dann in **jedem** Befehl `source animation/drei_d/werkzeug/umgebung.sh <Ordner>`. Keine Stoffrechnung nötig.
2. Text schreiben, ein einziges Mal aufnehmen (Eleven v4, bis 700 Credits ohne Nachfrage; Teil 2: 426). Wortzeiten nach `ton/stimme_worte.json`, dann `ton/enden.py`, `ton/plan.py` (aus Teil 2 kopieren, Liste `A` anpassen).
3. `szenen3.py` nach dem Muster von `../teil2/szenen2.py`, Bausteine nur importieren:
   - `../teil2/schlicht.py`: `Puppe(art, haltung, dauer, hoch)` mit `.zeit(t)` und `.roete(rechts, links)`, `sitzend2`, `hutding`, `goldtext`, `huelle` (Seil um eine Figur), Farben `FARBE`, Rollen `ART`. Die Datei liest den Plan über `T2` aus Teil 2: dafür eine Umgebungsvariable oder ein Argument ergänzen, ohne Teil 2 zu ändern.
   - `../teil2/orte2.py`: `fluss()`, `kerker()`, `huegel()`, `rad()`, `hutwand()`, `tor()` samt gekrönter Gestalt (Szene `tor_`), `tischplatte`, `stuhl`, `becher`, `muenze`.
   - `../echt/buehne.py`: `buehne(b, p, 'hof'|'franz'|'henker'|'brot'|'dunkel')`; `../echt/dinge29.py`: Schwert, Kerze, Brot, Buch, fliegende Seiten; `steht()` und `steht_kind()` für ruhiges Stehen.
   Höchstens zwei bis drei neue Orte oder Gegenstände.
4. Je Einstellung ein bis zwei Bilder in 360 Breite rechnen, **alle zusammen auf einen Übersichtsbogen** und nur den ansehen. Meist reicht eine Korrekturrunde.
5. Rechnen: `szenen3.py <Ordner> 720 1 <Szenen…>`, vier Prozesse mit `KERNE=1`, im Hintergrund, rund 25 Bilder je Minute. Währenddessen nichts tun, das kostet nichts.
6. `drei_d/beruhigen.py` je Szene, Untertitel (`worte.py`), Ton (`ton2.py`, `melodie2.py`), `film_bauen.sh`, `../titelbild.py <Bild> 3`, alles nach dem Muster in `teil2/`.
7. Untertitel liegen zwischen 55 und 68 % der Bildhöhe: Wichtiges im Bild höher setzen (`hoch=` in `kam`). Nichts Lesbares rechts von x 915, unter y 1350 oder über y 130.

## Sparen
Große Dateien nicht ganz lesen, sondern gezielt mit `grep` und `sed -n`. Mehrere Dinge in einem Schritt erledigen. Bilder klein ansehen. Nicht dauernd nachschauen, wie weit das Rechnen ist.

## Liefern
Film mit und ohne Melodie, Titelbild, Text zum Kopieren, Credits und Prozent der Wochennutzung (Anfang und Ende vergleichen), unsichere Fakten nennen. `fakten.md` und `STAND.md` schreiben, Zeile 029 im `THEMENPLAN.md` anpassen. Nur im Ordner `teil3/` arbeiten; vor dem Hochladen den Stand des Branches holen und zusammenführen, weil Teil 2 dort noch fertig gestellt wird.
