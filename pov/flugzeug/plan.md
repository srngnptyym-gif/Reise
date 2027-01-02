# Film 18: Nix springen im Flugzeug

Zweiter Account (nicht Schattenfakten). Erster Film der täglichen Reihe, bestellt am 01.01.2027: „Ab jetzt jeden Morgen um 10 Uhr das nächste Video denk dran am Anfang wieder das schniefen als Sound zu machen“. Gebaut wie Film 14 bis 17: rund 36 Sekunden, Stimmen nur im Vorspann, dann läuft das Lied des Nutzers bis zum Ende, die Geschichte geht stumm mit Schrift weiter. Verschickt wird nur `film-ohne-musik.mp4`; die Fassung mit eigener Musik gibt es nur zum Prüfen.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Kaffeeweißer, die Dose wird gezeigt. Kein Absturz, niemand hat Angst, das Flugzeug hüpft wie ein Spielzeug. Erfundene Fluglinie („Pierogi Air“), keine echte Marke. Alle Figuren erwachsen. Eltern schimpfen und springen nie, Oma darf. Weiße Nase genau wie in Film 11 (`weissnase`). Text deutsch, nur die Aussprache polnisch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 flugzeug/zeitplan.py`)
1. Vorspann (0–11,5 s), im Flugzeug: Kopf auf dem Klapptisch, links nach rechts, man hört ihn schniefen; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist nur Kaffeeweißer! Für den Kaffee!“ – Mama hebt seinen Becher: „Du trinkst doch TEE!“ – auf dem Sitz: „Ich bin SO wach! Ich muss springen!“ – „Nix springen! Wir fliegen!“
2. Lied (ab 11,48 s bis zum Ende, gleiche Takte wie Film 7 bis 17): das Schild „Bitte nicht springen“, „Wir sind in 10.000 Metern“, 3, 2, 1, du springst; das Flugzeug springt mit, von Wolke zu Wolke; drinnen schweben alle; Papa schläft am Gurt wie ein Ballon: „Sind wir schon DA?“; Mama am Hörer: „Hier spricht MAMA! HINSETZEN!“; der Servierwagen rollt; Oma liegt im Gepäckfach: „War BILLIGER!“; der Nachbar mit Schlafmaske: „Ich wollte nur RUHE!“; etwas zu hoch (Mond); gelandet am Strand; alle springen auf Mamas Liege: „Das ist MEINE Liege!“
3. Schluss (33,2–36,3 s, nur Schrift): Mama mit Koffer: „Urlaub ist VORBEI!“ – der Rückflug, der Kopf fällt auf den Klapptisch – „Alles von vorn“. Das letzte Bild geht nahtlos ins erste über, der Film läuft als Schleife.

## Bauen
Wie Film 17, dazu `stil/flugzeug.js`: Kabine mit Sitzreihen, Gepäckfächern und Fenstern (`kabine`), Schild, Klapptisch, Kaffeeweißer, Teebecher, Hörer, Servierwagen, offenes Gepäckfach, Flugzeug (`flieger`), Himmel, Weltraum, Strand, Schwimmring, Koffer, Gurt. In `szenen.js`: `sitzt`, `fliegt`, `schwebt`, `nur`, `anfang` (erstes Bild, am Ende noch einmal für die Schleife).
Der Klapptisch ist absichtlich dunkelblau, auf einem hellen Tisch sieht man die weißen Häufchen nicht.
Schniefen (`klang.py`): `sauger` ab Sekunde 0, zwei lange `schnief` unter dem Kopf (vor Mamas Ruf), einer beim Hochkommen zwischen „Patryk!“ und „Warum“.
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 111 Credits, fertig, nicht noch einmal bezahlen.
