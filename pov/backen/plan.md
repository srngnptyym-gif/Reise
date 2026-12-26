# Film 11: Nix springen beim Backen

Zweiter Account (nicht Schattenfakten). Bestellt am 26.12.2026 nach Film 10 („Ja mach jetzt das ist gut“), mit einem Beispielvideo, in dem eine weiße Nase harmlos wegerklärt wird. Änderung des Nutzers am Anfang: kein Spruch, kein Erzähler; man sieht den Kopf unten auf dem Küchentisch (Oberkopf), er fährt von links nach rechts, geht hoch, die Nase ist weiß, die Augen sind rot. Dann fragt Mama, was das ist.
Das Pulver auf dem Tisch ist nie zu sehen („Man muss ja das Pulver nicht sehen“), nur die Kopfbewegung und danach die weiße Nase.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; alles hat eine harmlose Ausrede (Puderzucker, Mehl, Schuppen). Alle Figuren erwachsen („DU, 32“). Eltern schimpfen und tanzen nie, Oma darf mitspringen. Niemand wird verletzt oder gehauen. Der Polizist ist freundlich und müde, ohne echte Abzeichen. Text deutsch, nur die Aussprache polnisch.

## Geschichte (Schläge und Sekunden: `python3 backen/zeitplan.py`)
1. Vorspann (0–11,5 s): Kopf auf dem Tisch, links nach rechts, hoch, weiße Nase, rote Augen → „Bartek! Was ist an deine Nase?“ – „Puderzucker, Mama!“ – „Wir haben gar keine Puderzucker!“ – „Heute du nix springen! Mehl ist offen!“
2. Lied (11,48–33,16 s, gleiche Takte wie Film 7 bis 10): Oma macht das Radio an, du springst vom Tisch in den Mehlsack, das Mehl explodiert, Mama und Papa sind Geister (nur die Augen blinzeln), du backst 400 Kekse, der Ofen spuckt Kekse und einer landet in Papas Mund, Oma springt auf dem Teig, alle haben eine weiße Nase, nur Mama und Papa springen nicht, Blaulicht, es klingelt (Schlussschlag: Tür auf).
3. Danach: „Guten Abend, Polizei. Was ist das Weiße da?“ – „Puder … zucker.“ – Papa: „Das ist Schuppen.“ – Mama, stolz: „Wir haben GAR KEINE Puderzucker!“ – alle gucken Mama an – Oma: „Wir backen nur! Keks?“ – der Polizist riecht am Blech, niest, und jetzt hat er auch eine weiße Nase.

## Bauen
Wie Film 10, dazu `stil/kueche.js`: Küche, Herd (hüpft, Klappe, Topf), Küchentisch, Mehlsack, Teig, Kekse (einzeln und als Menge), Blech, Mehlwolke, weiße Nase für jede Figur (`weissnase`), Polizist. Mehlstaub auf allen Knet-Materialien: `bestaube(gruppe, 0..1)` (neuer Wert `uMehl` in `stil/knete.js`, 0 = aus, frühere Filme unverändert).
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 434 Credits, fertig, nicht noch einmal bezahlen.
