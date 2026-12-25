# Morgenfilm am 26.12.2026: Ritter mit Pferd und Lanze

Dieser Film ist fest bestellt, auch wenn im Themenplan andere Themen offen sind. Fertig gegen 8:00.

## Was der Nutzer will (seine Worte, 25. und 26.12.2026)
- „Nein du sollst ein ernstes Thema aus dem Mittelalter nehmen irgendwas mit Kämpfen. Nimm einfach ein extremst ernstes und schlimmes Thema und mach bei Sekunde 5 ungefähr den Bass. Mach aber jetzt eine andere Melodie“
- „Nein mach was mit rittern oder so wie die sich aufschlitzen weil die Kämpfe so schlimm waren. Irgendwie dass wo die mit Pferd und Lanze auf einander rennen und sich dann aufschlitzen. Mach morgen um 8:00“
- Abgelehnt: die lustige Fassung (Erfurter Latrinensturz, Schwein, toter Papst) und Dracula 1462.
- Länge: vorher sagte er für das Mittelalter 30 Sekunden, für Alcatraz 40. Also rund 40 s, `"kurz": 1`.

## Muss drin sein
- Bild 0: zwei Ritter galoppieren mit eingelegter Lanze aufeinander zu, Visier und Lanzenspitze riesig. Aufprall genau auf dem Drop bei 5,0 s.
- Durchgehend Kampf, durchgehend ernst: Lanzen splittern, Pferde stürzen, dann Schwert, Streitaxt, Streithammer, Dolch durch den Sehschlitz.
- Hart zeigen, aber ohne Blutfontänen und offene Wunden (TikTok sperrt das sonst): Schlag, Funken, zerbeulter Helm, Schatten, leeres Pferd. Beim Sterben `{ tanz: 0 }` und Musik `trauer`.

## Vorschlag (Fakten noch NICHT geprüft, morgens zuerst suchen)
- Turnier von Neuss 1241: sehr viele Ritter (oft genannt: über 60) sterben bei einem Turnier, also bei einem „Spiel“. Anfang z. B.: „Das ist kein Krieg. Das ist ein Spiel.“ → Aufprall, Bass → „Über 60 Ritter sterben an einem Tag.“
- Dazu Belege, wie die Kämpfe wirklich waren: Skelett von Richard III. (Bosworth 1485, viele Wunden am Schädel), Massengräber von Towton 1461 und Visby 1361.
- Trägt Neuss die Prüfung nicht: Richard III., der mit der Lanze auf seinen Gegner losreitet und als letzter englischer König in der Schlacht stirbt.

## Neue Melodie (fertig, liegt beim Nutzer zum Anhören)
- Nutzer am 26.12.2026 nachts: „Ja genau lasse die ganze Zeit die Musik spielen. Gib mir die Melodie jetzt schonmal dann schaue ich“. Seine Rückmeldung in dieser Sitzung vor dem Bauen beachten.
- Die Musik läuft vom ersten bis zum letzten Bild durch: in `pausen.json` **kein** `"stille"`. Vor dem Drop wird sie nur leiser.
- „Dies irae“, Totengesang aus dem 13. Jahrhundert, gemeinfrei ([Hymnary](https://www.hymnary.org/tune/dies_irae_plainsong), [CPDL](https://www.cpdl.org/wiki/index.php/Dies_Irae_(Gregorian_chant))), dazu ein neu geschriebener Gegenteil, Männerchor, Glocke und Galopp.
- Benutzen: in `klang_szenen.py` `exec(open("../../gemeinsam/dies_irae.py").read())`, dann `dies_irae(11 * TB, teile, w - T0)` in Musikzeit, danach wie in Film 008 alles um `takt0` verschieben. Hörprobe: `gemeinsam/schattenfakten-neue-melodie.m4a`.
- Beim Schicken fragen, ob die neue Melodie ab jetzt überall laufen soll.
