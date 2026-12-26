# Film 11: Nix springen beim Backen

Zweiter Account (nicht Schattenfakten). Bestellt am 26.12.2026 nach Film 10 („Ja mach jetzt das ist gut“), mit einem Beispielvideo, in dem eine weiße Nase harmlos wegerklärt wird. Änderung des Nutzers am Anfang: kein Spruch, kein Erzähler; man sieht den Kopf unten auf dem Küchentisch (Oberkopf), er fährt von links nach rechts, geht hoch, die Nase ist weiß, die Augen sind rot. Dann fragt Mama, was das ist.
Das Pulver auf dem Tisch ist nie zu sehen („Man muss ja das Pulver nicht sehen“), nur die Kopfbewegung und danach die weiße Nase.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; alles hat eine harmlose Ausrede (Puderzucker, Mehl, Schuppen). Alle Figuren erwachsen (Patryk ist 32, Vollbart). Eltern schimpfen und tanzen nie, Oma darf mitspringen. Niemand wird verletzt oder gehauen. Der Polizist ist freundlich und müde, ohne echte Abzeichen. Text deutsch, nur die Aussprache polnisch.

## Geschichte (Schläge und Sekunden: `python3 backen/zeitplan.py`)
1. Vorspann (0–11,5 s): Kopf auf dem Tisch, links nach rechts, hoch, weiße Nase, rote Augen → „Patryk! Was ist an deine Nase?“ – „Puderzucker, Mama!“ – „Wir haben gar keine Puderzucker!“ – „Heute du nix springen! Mehl ist offen!“
2. Lied (11,48–33,16 s, gleiche Takte wie Film 7 bis 10): Oma macht das Radio an, du springst vom Tisch in den Mehlsack, das Mehl explodiert, Mama und Papa sind Geister (nur die Augen blinzeln), du backst 400 Kekse, der Ofen spuckt Kekse und einer landet in Papas Mund, Oma springt auf dem Teig, alle haben eine weiße Nase, nur Mama und Papa springen nicht, Blaulicht, es klingelt (Schlussschlag: Tür auf).
3. Danach: „Guten Abend, Polizei. Was ist das Weiße da?“ – „Puder … zucker.“ – Papa: „Das ist Schuppen.“ – Mama, stolz: „Wir haben GAR KEINE Puderzucker!“ – alle gucken Mama an – Oma: „Wir backen nur! Keks?“ – der Polizist riecht am Blech, niest, und jetzt hat er auch eine weiße Nase.

## Bauen
Wie Film 10, dazu `stil/kueche.js`: Küche, Herd (hüpft, Klappe, Topf), Küchentisch, Mehlsack, Teig, Kekse (einzeln und als Menge), Blech, Mehlwolke, weiße Nase für jede Figur (`weissnase`), Polizist. Mehlstaub auf allen Knet-Materialien: `bestaube(gruppe, 0..1)` (neuer Wert `uMehl` in `stil/knete.js`, 0 = aus, frühere Filme unverändert).
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 610 Credits, fertig, nicht noch einmal bezahlen.

## Stand (26.12.2026, abends)
**Zweite Fassung** nach Rückmeldung am selben Abend: Die Figur heißt ab jetzt **Patryk** (nicht mehr Bartek, gilt auch für die nächsten Filme), rund um den Kopf liegt Puderzucker auf dem Tisch (lockere Häufchen wie beim Backen, keine Linien; `puder()` in `stil/kueche.js`), das Schild „DU, 32“ ist weg, das „P“ von „Puderzucker“ ist deutlich (neue Aufnahme `ton/neu/Q.mp3`, `HART` in `aufnahme.py`; die Musik weicht 0,1 s vor jedem Satz). Mehr Puder an der Nase wurde probiert und wieder verworfen: Die Nase bleibt wie in der ersten Fassung. Alle Sprechblasen sitzen jetzt höher, weiter links und etwas kleiner, damit die TikTok-Knöpfe nichts verdecken; das Titelbild auch.
Geschickt am 26.12.2026, Rückmeldung offen. Geschickt wurden: `backen/film-ohne-musik.mp4` (freier Platz für das eigene Lied), `backen/film.mp4` (eigene Musik), `backen/titelbild.jpg`, Text aus `beschreibung.txt`.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, Schlussschlag bei 33,16 s, Filmende 52,7 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 10).
- Credits: 610 (434 für die erste Fassung, 62 für „Patryk!“, 114 für das deutliche P). Eigene Musik: b-Moll, Donk und Töpfe.
- Geprüft: 1582 Bilder, freier Platz im Lied wirklich still, alle Sätze zu verstehen („Schuppen“ und „Puder … zucker“ am besten mit Sprechblase), keine Stimme im Lied, kein Flackern.
- Fehlen die MP4 (nicht im Git, rund 20 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js backen backen/bilder 4` (rund 13 Minuten), `bash bau/film.sh backen`.
