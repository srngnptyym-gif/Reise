# Film 12: Nix springen im Garten

Zweiter Account (nicht Schattenfakten). Bestellt in der Nacht zum 27.12.2026: „Kommt morgen um 8:00 der nächste ähnliche Film dann. Mit patryk wieder und ‚koks‘ und so weiter“. Gebaut wie Film 11: Anfang ohne Spruch und ohne Erzähler, Kopf auf dem Tisch, weiße Nase, rote Augen, harmlose Ausrede, „nix springen“, dann das eigene Lied des Nutzers.

**Regeln:** Kein Stoff zu sehen, genannt oder genommen, weder im Film noch in Caption und Hashtags; die Ausrede ist Schnee, und dann schneit es wirklich. Alle Figuren erwachsen (Patryk ist 32, Vollbart). Eltern schimpfen und tanzen nie, Oma darf mitspringen. Niemand wird verletzt oder gehauen. Weiße Nase genau wie in Film 11 (`weissnase`), nicht mehr. Text deutsch, nur die Aussprache polnisch; der Vorsitzende spricht normales Deutsch. Blasen höchstens bis x 900 und y 1480.

## Geschichte (Schläge und Sekunden: `python3 garten/zeitplan.py`)
1. Vorspann (0–11,5 s): Kopf auf dem Gartentisch, links nach rechts; Mama ruft „Patryk!“, er schießt hoch, weiße Nase, rote Augen → „Warum ist deine Nase weiß?“ – „Das ist Schnee, Mama!“ – „Schnee?! Wir haben Juli!“ – er zittert und trommelt auf den Tisch: „Ich hab SO viel Energie!“ – hüpft auf der Stelle und zeigt auf die Hüpfburg: „Ich muss springen!“ – Mama stellt sich davor: „Heute du nix springen!“
2. Lied (11,48–33,16 s, gleiche Takte wie Film 7 bis 11): Oma macht das Radio an, du springst vom Tisch auf die Hüpfburg, höher als die Hütte, dein Kopf steckt in der Wolke (und fährt darin von links nach rechts), die Wolke platzt, es schneit im Juli, Mama und Papa sind Schneemänner, Oma fährt Ski, alle haben eine weiße Nase (auch der Gartenzwerg), nur Mama und Papa springen nicht, ein Pfiff am Tor (Schlussschlag: Tor auf).
3. Danach: „Guten Tag, Gartenverein. Was ist das Weiße hier?“ – „Schnee!“ – „Im Juli?“ – Papa mit gefrorener Wurst: „Klimawandel.“ – „Das muss ich prüfen!“ – der Vorsitzende hat den Kopf auf dem Tisch, links nach rechts, hoch, weiße Nase – „Genehmigt!“ – jetzt springt er auch – Mama: „Nix springen!“

## Rückmeldung zur ersten Fassung (27.12.2026)
„Das ergibt nicht so viel Sinn der ‚kokst‘ und die Mutter fragt direkt heute du Nix springen. Das hat keinen Sinn. Leite das anders ein mit dem springen dass es mehr passt. Aber lass das mir den Koks drin“. Deshalb die zweite Fassung: Erst will er selbst springen (der „Schnee“ macht ihn aufgedreht), dann kommt das Verbot. Der Satz „Hüpfburg ist gemietet!“ ist dafür weggefallen, alles ab dem Lied ist gleich.

## Bauen
Wie Film 11, dazu `stil/garten.js`: Garten mit Hütte, Zaun und Tor (`auf`, `schnee`), Hüpfburg (`druck`, `wackel`), Regentonne, Grill, Wolke, Schneeflocken (`fall`, `frei`), Schneemann-Verkleidung für jede Figur, Ski, Lupe, Klemmbrett, Vorsitzender, Gartenzwerg. Die Staubfarbe aus `stil/knete.js` lässt sich je Film ändern (`MEHLFARBE`; hier kühler Schnee, ohne Änderung wie bisher).
Reihenfolge wie in `bau/ABLAUF.md`. Aufnahmen: 536,5 Credits, fertig, nicht noch einmal bezahlen.

## Stand (27.12.2026)
Fertig gebaut und geprüft in der Nacht zum 27.12.2026; geschickt am 27.12.2026 um 8:00 (deutsche Zeit). Zweite Fassung mit neuem Anfang geschickt am 27.12.2026 gegen 12:00, Rückmeldung dazu offen: `garten/film-ohne-musik.mp4` (freier Platz für das eigene Lied), `garten/film.mp4` (eigene Musik), `garten/titelbild.jpg`, Text aus `beschreibung.txt`.
- Liedzeiten: Lied beginnt bei 11,48 s, Sprung bei 13,03 s, Bass bei 14,58 s, Schlussschlag bei 33,16 s, Filmende 51,9 s (155 Schläge/min, gleiche Zeiten wie Film 7 bis 11).
- Credits: 536,5 (Mama 164, Vorsitzender 137, Patryk 89 und 86,5 für die zweite Fassung, Papa 60). Eigene Musik: cis-Moll, Gummibass, Rave-Stimme und Schlittenglocken.
- Geprüft: 1556 Bilder, 51,9 s, kein Flackern, keine schwarzen Stellen, freier Platz im Lied wirklich still, −12 LUFS (mit Musik) und −14 LUFS (ohne), alle Sätze zu verstehen („Schnee!“ von Patryk klingt sehr polnisch, die Sprechblase hilft).
- Fehlen die MP4 (nicht im Git, rund 20 Minuten): `cd pov && npm install`, `bash bau/einrichten.sh <werkzeugordner>`, `aufnahme.py <werkzeugordner>` (schneidet nur, Aufnahmen liegen bezahlt in `ton/neu/`), `klang.py`, `node bau/bilder.js garten garten/bilder 4` (rund 13 Minuten), `bash bau/film.sh garten`.
