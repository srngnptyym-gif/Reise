# Schattenfakten: so entstehen jeden Tag die Animationsfilme

Der TikTok-Kanal heißt **Schattenfakten**. Seit dem 22.12.2026 ist der ganze Kanal im Animationsstil des Films `monalisa/`. Der alte Stil mit ChatGPT-Bildern (`schattenfakten/` auf einem anderen Branch) wird nicht mehr verwendet. Dieses Dokument gilt für jeden Film. Stand und Themen: `THEMENPLAN.md`.

**Neuer 3D-Look (Gesichter im Schatten):** vollständig beschrieben in `drei_d/LOOK.md`, Vorbild `drei_d/look/look.jpg`. Nutzer am 28.12.2026: „speichere den Look … dass du den nächsten Film in dieser Art gestalten kannst“. Neue Filme erst wieder, wenn er es sagt („Mach nichts erstmal“).

## Wünsche des Nutzers
- Zwei Filme am Tag, gegen 8 und gegen 13 Uhr (seit 25.12.2026, vorher einer um 8 Uhr). Testwoche bis 31.12.: alle Filme im **Kino-Format** (Abschnitt unten), danach anhand der TikTok-Statistik entscheiden. Die Themen sucht Claude aus: düstere, finstere, spannende Fakten der Geschichte, auch „Was wäre, wenn …“ und Geschichten wie die vom Mann, der die Mona Lisa gestohlen hat.
- **Themen, die jeder kennt** und über die viele mehr wissen wollen, wie die Mona Lisa oder die Weltkriege. Nichts Nischiges. Prüffrage und Liste: `THEMENPLAN.md`.
- Länge **60 bis 80 Sekunden**. Kürzer nur, wenn der Nutzer es für einen Film ausdrücklich so bestellt (z. B. Alcatraz, rund 40 s): dann `"kurz": 1` in `pausen.json`.
- Der Text am Anfang sagt sofort, worum es geht und dass es echt ist: „Wie die Mona Lisa 1911 geklaut wurde“.
- Zu jedem Film gehören **Titelbild und Caption**.
- Sonst alles wie im Mona-Lisa-Film: flache 2D-Figuren mit dunkler Kontur, Schnitt etwa alle 1,5 bis 2,5 Sekunden, Untertitel Wort für Wort, Marken oben, trockener Humor am Rand.
- Stimme immer „Schattenfakten“ in ElevenLabs (Modell Eleven v4), **Grundton tief und ruhig, leichtes Schwanken ist erlaubt**, so wie im Mona-Lisa-Film. Nicht so stark wie im Eiffelturm-Film (Nutzer am 23.12.2026: „Nicht diese hohe schnelle Stimme“, danach zu den anderen Videos: „Da kann die Stimme ein wenig schwanken aber nicht so stark wie jetzt“). Kein `[urgently]`, kein `[excited]`: Damit sprang die Stimme fast eine Oktave nach oben. 
- **Musik: ab jetzt Techno, und es wird getanzt.** Nutzer am 23.12.2026: „Mach Ab jetzt Techno rein in deine Videos also als Musik so bisschen Techno, kannst auch ruhig mit den Buchstaben oder Charakteren bisschen arbeiten dass die dazu tanzen oder Ähnliches einfach ein bisschen technomässig irgendwas machen“. Gilt für jeden Film, wie es geht: Abschnitt „Techno und Tanzen“. Die Musik ist selbst berechnet und trägt das Video von Anfang bis Ende.
- **In jedem Film dieselbe Musik, als Erkennungszeichen.** Nutzer am 23.12.2026 abends: „mach eine einheitliche technomusik bei deinen Videos als signature quasi dass jeder mich schnell wiedererkennt … Quasi wie ein Wasserzeichen als Musik“. Das ist `gemeinsam/erkennung.py`: Tempo, Tonart, Vier-Ton-Melodie und Klänge sind fest. Nicht pro Film neu komponieren, nichts daran ändern, solange er es nicht wünscht. Alles andere bleibt wie bisher („so weiter machst wie bis jetzt mit allem“).
- **Anfang der Musik: Melodie, dann leise, dann Drop, dann dieselbe Melodie mit Beat.** Nutzer in der Nacht zum 24.12.2026: „Mach für morgen am Anfang so eine Melodie quasi rein dass das Intro mit so einer anfangsmeldodie die dann zum Beat drop wird wo dann richtiger Techno Beat kommt der dann bleibt für den Rest des Videos“. Und zu einem Beispielvideo: „Da ist eine Melodie dann der Drop und dann wird die Melodie mit einem Technobeat gespielt“. Dort nachgemessen: 136 Schläge pro Minute, 5,3 s Melodie allein, Drop genau auf der Orts- und Jahrestafel, danach dieselbe Melodie von vorn mit durchgehendem Beat. Nur den Aufbau übernehmen, nie die fremde Melodie. Zum fertigen Film vom 24.12.2026: „Kannst du die Musik vor dem Drop nicht pitchen sondern leise machen und dann kommt der Drop. Also Melodie, dann leise dann Drop“. Also vor dem Drop nichts hochziehen, kein Anschwellen, auch nicht als Geräusch (`ansteig` nicht vor die Titelkarte setzen). Zum Beat: „Mach den Beat noch bisschen härter“. Das ist die Bassdrum `sf_kick`, ihre Härte liegt zwischen 130 und 3200 Hz, damit man sie auch am Handylautsprecher hört.
- Sein Beispiel für Videos, die gerade gut laufen (23.12.2026): gezeichnete Figuren, eine wahre Geschichte, 85 Sekunden, rund alle zwei Sekunden ein neues Bild, zwei kurze Untertitelzeilen mit farbigen Schlüsselwörtern. Das bestätigt den Stil hier; Figuren, Bilder und Text von dort nicht nachmachen.
- Die Fassung **mit eigener Musik** ist die Hauptfassung. Die Fassung **ohne Musik** kommt weiter mit, falls er in TikTok „Matryoshka“ darüberlegt; Sounds aus der TikTok-Bibliothek enden dort nach 60 Sekunden. Keine Fassung mit Musik erst ab der Minute, das hat er für die täglichen Filme abgelehnt.

### Mehrteiler: Teile gehen nahtlos ineinander über (Nutzer, 29.12.2026, nach „Der Henker von Nürnberg“)
„Die Übergänge von den Teilen müssen schon flüssig sein. Also da wo der erste Teil endet sollte der zweite beginnen. Trotzdem mit einem Cliffhanger.“
- Teil 2 beginnt genau in dem Moment, in dem Teil 1 aufhört: gleicher Ort, gleiches Bild, gleiche Lage der Figuren, die Handlung läuft weiter. Kein Neuanfang mit anderem Ort oder Zeitsprung.
- Jeder Teil außer dem letzten bricht mitten in einer spannenden Lage ab. Der nächste Teil löst sie auf, aber nicht im ersten Satz.
- Trotzdem muss jeder Teil allein verständlich sein: Wer er ist und worum es geht, fällt nebenbei in den ersten Sekunden, ohne „Im letzten Teil“.
- Darum alle Drehbücher eines Mehrteilers **zusammen** schreiben, bevor Teil 1 gebaut wird. Das letzte Bild eines Teils ist zugleich das erste des nächsten: einmal bauen, zweimal nutzen.
- So war es beim Henker nicht: Teil 1 endet beim Tagebuch, Teil 2 beginnt am Esstisch; Teil 2 endet am Tor, Teil 3 beginnt beim Arzt.

## Credits
- **Plan seit dem 01.01.2027 (Nutzer: „auf Schatten 3 Videos am Tag und ein anderes“):** auf Schattenfakten täglich drei Filme, **alle mit Erzähler**. Der andere Account bekommt höchstens 120 Credits am Tag. **Fast stumm ist abgelehnt** (Nutzer am 01.01.2027 zur ersten Mauerfall-Fassung: „Ne das ist nicht gut mit wenig Stimme … mehr erzählt … spannender Aufbau … es droht dass das Tor kaputt geht“). Also in jedem Film erzählen, die Gefahr Schritt für Schritt steigen lassen und am Ende eine klare Wahl A oder B stellen; Vorbild `filme/035_mauerfall_tor`. Testwochenende 2. und 3. Januar mit je drei Filmen, dabei nicht sparen; er will alle Credits bis zum 22.01.2027, 13 Uhr, aufbrauchen. Stand 01.01.2027 abends: 7.337 Credits im ersten Account. Ein Film mit Erzähler kostet je nach Länge rund 560 (Pompeji, 36 s: 562) bis 810 Credits (Mauerfall, 59 s: 813), denn seit dem 01.01. kostet ein Zeichen 1 Credit statt einem halben. Für drei am Tag bis zum 22. Januar reicht das nicht. Die Stimme „Schattenfakten“ gibt es nur im ersten Account.
- **Zweiter ElevenLabs-Account (am 01.01.2027 angebunden):** erreichbar über `curl https://api.elevenlabs.io/v1/…`, der Schlüssel wird von der Umgebung selbst eingesetzt (nie danach fragen, nie einen Kopf mitschicken). Kostenlos prüfen: `v1/user/subscription`, `v1/voices`. Stand 01.01.2027: **Gratis-Tarif**, 0 von 10.000 verbraucht. Gratis heißt: nicht für Videos, mit denen Geld verdient wird, und „elevenlabs.io“ muss in den Titel. Darum **nichts daraus in einen Film nehmen, solange `tier` auf `free` steht**. Der Account darf das Angebot „Starter, erster Monat“ nutzen (`is_eligible_for_starter_promo`), Entscheidung beim Nutzer.
- **Halber Preis:** Das Modell `eleven_v4_turbo` kostet einen halben Credit je Zeichen und kann Deutsch. Klang noch nicht mit `eleven_v4` verglichen.
- **Claude-Woche:** Ein Film braucht rund 2 bis 3 %. Den Stand kann man auslesen: `list_events` der eigenen Sitzung mit `kinds: ["rate_limit_event"]`, dort `seven_day.utilization`. Neue Woche immer montags 16 Uhr deutscher Zeit.
- Die Sprachaufnahme ist bis **700 Credits pro Film** dauerhaft freigegeben, **eine** Aufnahme pro Film. Vorher `estimate_only`.
- Teurer, zweite Aufnahme oder irgendetwas anderes Kostenpflichtiges: erst den Preis nennen und auf das Ja des Nutzers warten.
- Reicht das Guthaben nicht (`account_get_usage`), nichts aufnehmen, sondern Bescheid sagen. Skript, Fakten und Szenen trotzdem vorbereiten.

## Ein Film, Schritt für Schritt
Werkzeuge einmal je Rechner: `animation/einrichten.sh <scratchpad>/werkzeug` (gibt `PY` und `MODELL` aus). Playwright und Chromium sind vorinstalliert.

1. **Thema:** nächstes offenes aus `THEMENPLAN.md`. `bau/neu.sh 003_kurzname`, danach im Ordner `filme/003_kurzname` arbeiten.
2. **Fakten:** jede Aussage per Websuche prüfen, am besten mit zwei Quellen, und mit Link in `fakten.md` eintragen. Umstrittenes im Text kennzeichnen („Manche sagen …“) oder weglassen. Nichts erfinden. Hält das Thema nicht, das nächste nehmen.
3. **Skript:** `sprechtext.txt` (mit Regie wie `[serious]`, `[softly]`, `[curious]`, `…` für Pausen) und derselbe Text satzweise in `skript.json` (`id`, `t`, gelbe Schlüsselwörter `k`). Richtwert **125 bis 150 Wörter, höchstens 1.000 Zeichen**, das sind rund 500 Credits und 65 bis 75 Sekunden. Zahlen ausschreiben.
4. **Aufnahme:** Stimme mit `creative_list_voices` suchen („Schattenfakten“), `eleven_v4`, `generations_count` 1. Ergebnis nach `ton/stimme.mp3` laden.
5. **Wortzeiten:** `$PY ../../bau/ausrichten.py $MODELL` (alle Wörter sollten gefunden werden), dann `$PY ../../bau/stimme.py`: Es muss `STIMME OK` melden, sonst dem Nutzer sagen, welche Sätze ausreißen, und nicht einfach neu aufnehmen (kostet). Pausen in `pausen.json`, dann `$PY ../../bau/zeit.py`. Das Skript bricht ab, wenn der Film nicht 60 bis 80 Sekunden lang ist.
6. **Bilder:** `js/szenen.js`, 30 bis 40 Szenen, dazu `titel.txt` und `js/titelbild.js`. Muster für Dichte und Witz: `monalisa/js/szenen.js`. Eigene Figuren und Schauplätze für das Thema zeichnen, nicht den Louvre wiederverwenden. Kontrolle: `node ../../bau/standbilder.js pruefung/s <zeiten>`, **jede Szene ansehen** und korrigieren. `node ../../bau/titelbild.js titelbild.png` ebenfalls ansehen.
7. **Ton:** `klang_szenen.py`. Zu jeder sichtbaren Bewegung ein Geräusch, Musik ist immer die Erkennungsmusik: `erkennung(titel, akte, teile)`, pro Film wird nur eingeteilt, wo welcher Teil läuft (Abschnitt „Techno und Tanzen“). `node ../../bau/bild.js bilder 4 nur-zeiten`, dann `$PY ../../bau/ton.py ton/mischung.wav spuren` (Ordner `spuren` vorher anlegen) und `$PY ../../bau/abstand.py`: Die Stimme muss gut über der Musik liegen, insgesamt mindestens 7,5 / 8,5 dB.
8. **Rendern:** `node ../../bau/bild.js bilder 4` (rund 2 Minuten, währenddessen Ton bauen), dann `bash ../../bau/film.sh bilder ton/mischung.wav <name>.mp4` und dasselbe mit `ton/mischung-ohne-musik.wav` nach `<name>-ohne-musik.mp4`. Einzelne Teile neu: `nur=2`.
9. **Prüfen:** `$PY ../../bau/pruefen.py $MODELL <film>` muss bei beiden Fassungen `ALLES OK` melden. Danach Einzelbilder aus dem fertigen Film ansehen, etwa eins pro Sekunde.
10. **Schicken** (`SendUserFile`): Film mit Musik (zuerst), Film ohne Musik, `titelbild.png`. In der Nachricht: Caption zum Kopieren (auch in `beschreibung.txt`), Kosten der Aufnahme, unsichere Fakten, Quellenlinks. Kurz, auf Deutsch, für das Handy.
11. **Sichern:** Stand in `THEMENPLAN.md` eintragen, bei weniger als sieben offenen Themen neue ergänzen, committen und pushen. MP4 und WAV bleiben draußen (`.gitignore`).

## Erzählweise
- **Erster Satz und erstes Bild = Thema.** Der Aufmacher (`aufmacher(...)`) steht ab Bild 0: zwei kurze Zeilen mit Fall und Jahr. Der gesprochene erste Satz sagt dasselbe in anderen Worten.
- **Der Anfang läuft wie im Mona-Lisa-Film, nur schneller.** Der Nutzer hat ihn gelobt („behalte das bei“), wollte ihn danach aber kürzer und spannender, „dass man nicht abschaltet“. Dort begann der erste Satz nach der Vorstellung bei 15,6 Sekunden, jetzt **Ziel 8 bis 9, spätestens 10**. Das sind höchstens 20 gesprochene Wörter bis dahin:
  1. **Opener**, 0 bis 2 s: Hauptfigur oder Hauptgegenstand groß im Bild, mitten in der Tat, dazu der Aufmacher. **Höchstens sechs Wörter**, erstes Wort nach 0,15 s: „Dieser Mann klaut die Mona Lisa.“
  2. **Stärkster Fakt**, 2 bis 4 s, höchstens sieben Wörter. Er stellt eine Frage in den Kopf oder klingt unmöglich: „Und einen ganzen Tag merkt es keiner.“
  3. **Titelkarte** (`titelkarte(...)`), 1,3 bis 1,8 s in der Sprechpause, genau hier liegt der Drop der Musik: die Wörter schlagen einzeln ein.
  4. **Ort und Zeit**, höchstens 2 s und ein bis zwei Bilder: „Paris. Der Louvre ist zu.“ Das Jahr steht schon im Aufmacher und in der Marke, gesprochen kostet es über eine Sekunde. Kein Wetter, keine Wochentage, wenn sie nichts bedeuten.
  5. **Hauptfigur** mit `namensschild(...)`, höchstens fünf Wörter mit Spannung: „Vincenzo Peruggia ist trotzdem drin.“
  Dann sofort Handlung. Gibt es keine einzelne Hauptfigur, übernimmt der Gegenstand diese Rolle (das Schiff, die Stadt).
  Das Tempo entsteht durch **kurze Sätze und schnelle Bilder**, nicht durch eine schnelle Stimme: Der Opener wird so tief gesprochen wie der Rest, Regie `[serious]`. `tempo` in `pausen.json` bleibt leer oder höchstens bei 1.05. Als `handlung` steht dort der erste Satz nach der Vorstellung; `zeit.py` bricht ab, wenn er später als 10 Sekunden kommt.
  Vor der Aufnahme drei Opener schreiben und den nehmen, bei dem man am dringendsten wissen will, wie es weitergeht.
- Nach dem Einstieg: Es kippt, dann die Auflösung, eine Frage an die Zuschauer, „Akte geschlossen.“
- Höchstens zehn Wörter pro Satz, Gegenwart, konkret statt groß. Alle zehn Sekunden ein „Doch“ oder eine Frage.
- **„Was wäre, wenn“:** Marke `{ art: 'WAS WÄRE, WENN' }` statt „WAHRE GESCHICHTE“, Aufmacher zum Beispiel „WAS WÄRE, WENN / DER STURM VON 1859 HEUTE KÄME“. Immer von einem echten, belegten Ereignis ausgehen. Was wirklich war und was gedacht ist, muss man beim Zuschauen unterscheiden können.
- Düster, aber mit Respekt: keine Witze über Opfer, kein Blut, keine gezeigten Verletzungen. Lustig sind Behörden, Täter und Zufälle, nicht die Toten. Selbsttötung ist kein Thema.
- **Weltkriege und Diktatur:** keine Hakenkreuze, SS-Runen oder andere verbotene Zeichen, auch nicht angedeutet; Uniformen ohne Abzeichen. Hitler nur als Schatten oder von hinten. Nichts verherrlichen, nichts verharmlosen, Opfer nie als Pointe. Zahlen zu Toten nur mit guter Quelle.
- Echte Personen sind gezeichnete Figuren, keine Karikaturen nach Foto. Keine Logos und keine echten Zeitungsnamen.

## Techno und Tanzen
- **Tempo:** `"bpm"` in `pausen.json`, **immer 136**, das gehört zur Erkennungsmusik. `zeit.py` legt damit jeden Satz auf einen halben Schlag, `film.js` jeden Schnitt. Ohne `bpm` läuft ein Film wie früher, ohne Tanzen.
- **Tanzt von selbst:** Buchstaben von Aufmacher, Titelkarte und Untertiteln hüpfen auf die Bassdrum, Schlüsselwörter höher. Alle Köpfe nicken, das Bild pulsiert leicht, in Szenen mit `sonne(...)` läuft unten ein Klangpegel. Hüte und Kopfhörer als `aufKopf: () => hut(g)` an `person` geben, sonst nicken sie nicht mit.
- **Extra, in jedem Film an mindestens drei Stellen:** Figuren tanzen lassen mit `person(g, { ...tanzt('pump'), ... })` (Fäuste), `'seit'` (Arme schwingen) oder `'hoch'` (Hände oben), große Wörter mit `tanztext(...)`, Gegenstände mit `hopp()` und `wiege()`, Licht mit `laser(g)` an einer fröhlichen Stelle.
- **Muster:** `filme/003_titanic/techno/` ist die Techno-Probe des Titanic-Films (Szenen, Tempo, Einteilung der Erkennungsmusik). Der gelieferte Titanic-Film selbst bleibt, wie er war. Zum Nachbauen die drei Dateien in eine Kopie des Filmordners legen.
- **Musik:** `gemeinsam/erkennung.py`, in jedem Film dasselbe Stück. Ablauf: ab Bild 0 die Melodie allein, ohne Beat -> ab vier Schlägen vor dem Drop wird sie leise und bleibt leise -> **Drop genau auf der Titelkarte** -> dieselbe Melodie von vorn mit Techno-Beat, der bis zum Schluss bleibt -> nach dem Stempel die ersten vier Töne frei („Schat-ten-fak-ten“, D A Gis F). Das kommt alles von selbst.
- **Damit der Drop sitzt:** Titelkarte mit `{ voll: 1 }` (ganzer Schlag), sie beginnt 4 bis 6 Sekunden nach dem Start und steht 1,3 bis 1,8 s ohne Stimme. Vor dem Drop wird nur angedeutet getanzt, ab dem Drop richtig (macht `film.js` selbst). Nach „Akte geschlossen“ bleiben rund 3,6 s (`ende`). Meldet `ton.py` `ACHTUNG`, erst das beheben.
- **Einteilen:** `[(von, bis, art), ...]` lückenlos von der Titelkarte bis zur Schlussszene. `voll` = alles, `druck` = Gefahr und Flucht, `ruhig` = Beat ohne Klatschen und Bass, Melodie nur gesungen, `trauer` = Beat dumpf wie hinter einer Wand, Melodie leise gesungen. Etwa alle 8 bis 12 Sekunden wechseln, passend zur Geschichte, die ersten 8 Sekunden nach dem Drop immer `voll`. Die Melodie läuft überall durch. `einsatz` und Geräusche dürfen dazu, eigene Melodien nicht.
- **Abstand zur Stimme:** mit der Erkennungsmusik gilt in `abstand.py` gesamt mindestens 7,5 / 8,5 dB, weil Melodie und harter Beat hörbar bleiben sollen. `mischen.py` nimmt sie beim Sprechen von selbst zurück.
- **Tod, Trauer, Opfer: kein Tanzen, kein harter Beat.** Szene mit `{ tanz: 0 }` und Musik mit `trauer`. Gefahr und Angst höchstens `tanz: .3`. Niemand tanzt, während es um Tote geht, und keine echten Opfer beim Tanzen zeigen.
- Kein Flackern: höchstens drei Helligkeitswechsel pro Sekunde. Die Bassdrum darf Dinge bewegen, aber nicht das ganze Bild aufblitzen lassen.

## Bildregeln
- Marken oben bei y 208, Aufmacher bei y 350 bis 500, Untertitel bei y 1462. Dort darf kein Gesicht liegen. Rechts unten und ganz unten liegen TikTok-Knöpfe.
- Der Aufmacher läuft höchstens 2,2 Sekunden. In dieser Zeit steht sonst kein Text im Bild außer den Untertiteln.
- Titelbild mit `cover(...)`: Thema in ein bis zwei Wörtern, roter Streifen, der neugierig macht und stimmt, Motiv ohne verdecktes Gesicht. **Kein Kanalname auf dem Titelbild** (Nutzerwunsch vom 25.12.2026).
- Schluss immer mit `akteZu(...)`: Akte klappt zu, Stempel, die Hauptfigur schaut noch einmal heraus. Bei Themen mit vielen Toten schaut niemand heraus, dort liegt ein stiller Gegenstand in der Akte.

## Ordner
- `gemeinsam/`: Zeichenwerkzeug (`kern.js`), Figuren, Schauplätze, Requisiten, Marke (`marke.js`), Klänge (`klang.py`), Erkennungsmusik (`erkennung.py`), Mischung. Was mehrere Filme brauchen, kommt hierhin. Bestehende Funktionen nicht so ändern, dass alte Filme anders aussehen.
- `vorlage/`: Startpunkt für jeden Film. `filme/`: die Filme. `bau/`: Skripte, immer aus dem Filmordner starten.

## Kino-Format: Standard für alle Filme ab dem 25.12.2026

Anlass: Der Nutzer hat am 24.12.2026 drei Videos geschickt („So Videos gehen momentan aber richtig viral“; 13 Mio., 2,4 Mio. und nach wenigen Stunden 46.000 Aufrufe). Nachgemessen: Alle drei sprechen nur in den ersten 5 Sekunden (10 bis 19 Wörter), danach nur Musik mit Beat und kurze Untertitel. Nur das Prinzip übernehmen, keine Figuren, Bilder, Texte oder Melodien von dort. Wo dieser Abschnitt etwas anderes sagt als der Rest des Dokuments, gilt er.

- **Aufbau:** 0 bis 4,5 s Stimme (10 bis 14 Wörter, zwei Sätze: „1922 …“ und der Schlag), 4,5 bis 5,0 s Stille, **Drop genau bei 5,0 s** auf der Jahres- und Ortstafel (das Jahr in einem Gegenstand des Themas), danach keine Stimme mehr. Länge 62 bis 70 s. Schluss: Frage an die Zuschauer oder ein letzter Fakt, das letzte Bild führt zum ersten zurück, damit der Film von vorn weiterläuft. Kein „Akte geschlossen“ gesprochen.
- **Gemessen an Yamaguchi (Statistik des Nutzers vom 25.12.2026, 8 Stunden nach dem Hochladen, 799 Aufrufe).** Noch dabei: 63 % bei 2 s, 45 % bei 3 s, 35 % bei 6 s, 23 % bei 9 s, 16 % bei 12 s, 10 % bei 40 s, 9 % bei 60 s, 2 % bei 69 s. Schnitt 11,7 s, 17 %. Es gibt also zwei Lecks, 1 bis 3 s und 6 bis 12 s. Wer nach 12 s noch da ist, bleibt fast bis zum Schluss: Die Länge ist nicht das Problem. Daraus folgt für jeden neuen Film:
  - **Leck 1:** Der ganze erste Satz steht ab Bild 0 groß und fertig lesbar im Bild (nicht Wort für Wort, höchstens das gesprochene Wort färben), das Rätselhafte groß und nah statt einer ganzen Figur mit Landschaft. Spätestens bei 1,3 s ein neues Bild mit neuem Inhalt.
  - **Leck 2:** Nach dem Drop nicht zurückspulen und keine Vorstellung („Name, Alter, Beruf“). Die ersten drei Zeilen bringen je eine neue Überraschung, zusammen höchstens 6 s. Name und Vorgeschichte erst nach etwa 12 s, in einer Zeile nebenbei.
  - **Schluss:** Die letzte Zeile ist nach 3 s vorbei und läuft sofort ins erste Bild, kein Ausklingen.
  - Vergleichswert für die nächsten Filme: bei 3 s über 60 %, bei 12 s über 30 %. Nach jeder neuen Statistik hier nachtragen.
  - **Fünf Puppenfilme, Statistik des Nutzers vom 27.12.2026, 22:20 Uhr** (Kurven aus den Bildschirmfotos gemessen, in Prozent noch dabei):

    | Film | Länge | online seit | Aufrufe | Schnitt | ganz gesehen | 2 s | 3 s | 5 s | 8 s | 12 s | 30 s | Likes | neue Follower |
    |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
    | 010 Sarajevo | 67 s | 12 h | 800 | 16,5 s | 10,4 % | 73 | 61 | 48 | 33 | 26 | 16 | 23 | 0 |
    | 025 Richard III. | 67 s | 35 h | 838 | 13,1 s | 9,7 % | 61 | 49 | 41 | 29 | 21 | 13 | 21 | 2 |
    | 009 Tschernobyl | 67 s | 31 h | 949 | 10,3 s | 6,6 % | 61 | 44 | 34 | 21 | 16 | 10 | 40 | 2 |
    | 011 Schmetterlinge | 35 s | 7 h | 535 | 7,4 s | 7,1 % | 58 | 46 | 35 | 22 | 17 | 7 | 3 | 0 |
    | 012 Ballon | 35 s | 1,5 h | 297 | 6,8 s | 8,0 % | 51 | 37 | 31 | 21 | 15 | 6 | 8 | 0 |
    | 027 Radium Girls, gezeichnete Fassung (`radium-girls-schatten.mp4`), 28.12. | 36 s | 1,7 h | 1.855 | 4,9 s | 3,4 % | 62 | 38 | 18 | 9 | 7 | 4 | 14 | 0 |

    | 029 Henker Teil 1, 31.12. 10:00 | 41 s | 9 h | 2.879 | 20,9 s | 30,3 % | 67 | 61 | 52 | 44 | 40 | 34 | 92 | 5 |
    | 029 Henker Teil 2, 31.12. 13:00 | 35 s | 6 h | 660 | 20,0 s | 36,2 % | 69 | 62 | 55 | 50 | 47 | 40 | 15 | 1 |
    | 029 Henker Teil 3, 31.12. 16:00 | 37 s | 3 h | 530 | 19,6 s | 39,4 % | 76 | 69 | 58 | 50 | 46 | 36 | 24 | 0 |

    **Henker (Bildschirmfotos vom 31.12.2026, 18:58 Uhr): bisher bester Film.** Der Anfang ist nicht besser als bei Sarajevo (61 % bei 3 s), aber danach bleibt die Kurve fast gerade: 40 % bei 12 s statt 26 %. Beide Zielwerte (über 60 % bei 3 s, über 30 % bei 12 s) erstmals erreicht. Teil 1 kam zu 95,4 % über „Für dich“, erste Stunde 969 Aufrufe, ab 15 Uhr eine zweite Welle (264, 300, 505, 411 je Stunde). Teil 2: 60 % „Für dich“, 37,5 % Profil. Teil 3: 75 % „Für dich“, 22,9 % Profil. Also: Der Cliffhanger schickt Leute aufs Profil, aber „Für dich“ zeigt Teil 2 und 3 viel weniger (erste Stunde 357 und 364). Für viele Aufrufe lieber einzelne Filme. Der dunkle Look allein ist es nicht (Pestdoktor 784, Ripper 823), eher Thema, Hauptfigur und durchgehende Fragen. Kein einziges Mal geteilt. Ziel des Nutzers: 70.000 Aufrufe bis 18. Januar.

    Radium Girls: 75,5 % der Aufrufe (rund 1.400) kamen über die **Suche**, nur 23,3 % (rund 430) über „Für dich“. Das Thema wird also gesucht, die Fassung hält aber schlechter als alle Puppenfilme. Welche Suchwörter es waren, ist noch offen.

  - Was daraus folgt (fünf Filme, wenige Aufrufe, also Hinweise und keine Beweise): (1) **Kürzer hat nicht geholfen**, die Leute gehen in den ersten 3 Sekunden, bevor die Länge eine Rolle spielt. (2) **Bester Anfang ist Sarajevo:** eine Person groß im Bild, ein einfacher Satz über einen kleinen Fehler, sofort die riesige Folge („Dieser Fahrer bog falsch ab. Einen Monat später war Weltkrieg.“). Schlechtester ist der Ballon: kleine Figuren weit weg. (3) Zwischen 5 und 8 s, also wenn die Stimme aufhört und die Jahreszahl kommt, geht in jedem Film noch einmal rund ein Drittel der Übrigen.
- **Kosten durchgehend gesprochener Filme** (gemessen an 003 und 004: 1.100 Zeichen für 60 s Stimme, 0,5 Credits je Zeichen): 30 s rund 280, 60 s rund 550 Credits. Der Preis enthält einen Einführungsrabatt von 50 %, ohne ihn das Doppelte. Vor jeder Aufnahme mit `estimate_only` nachsehen.
- **Die ersten 5 Sekunden entscheiden.** Der Nutzer hat am 25.12.2026 gesagt, dass seine 5 Videos im Schnitt nur 5 bis 10 Sekunden angeschaut werden, bei rund 70 Sekunden Länge sind das 7 bis 14 Prozent. Zielwert: über 20 Sekunden. Deshalb:
  - **Schnell, aber sofort verständlich.** Nutzer am 25.12.2026: „man soll schon verstehen worum es geht. Nicht dass man zu verwirrt ist“. Jedes Bild zeigt genau das, was gerade gesprochen wird, die Hauptfigur ist in jedem davon zu erkennen, oben steht „WAHRE GESCHICHTE · Jahr“. Beginnt die Geschichte danach früher, sagt es die Zeile beim Drop („Drei Tage vorher in Hiroshima.“, Uhr läuft rückwärts). Muster: `filme/006_yamaguchi`, Szenen 0 bis 6. Nutzer am 25.12.2026 nach dem neuen Anfang: „Mach den nächsten Film auch mit so einem Anfang“.
  - **Der zweite Satz ist ein WTF-Moment, dann kommt der Bass.** Nutzer am 25.12.2026 zum Anfang des Attentat-Films: „der erste ist gut, dann mach sowas bisschen lustiges bzw. dass man sich denkt wtf und dann geht der Bass los“. Also: Satz 1 sagt klar, worum es geht, Satz 2 ist absurd, aber wahr, sein Bild steht in der Stille, dann der Drop. Der Witz trifft nie Opfer, nach dem Drop bleibt der Film ernst.
  - Bild 0 zeigt etwas mitten in der Bewegung (Sturz, Blitz, Flucht, etwas geht kaputt), keine Figur, die nur dasteht.
  - Der erste Satz hat höchstens fünf Wörter und ist nach 1,5 bis 2 s gesprochen.
  - Vier bis fünf Bilder bis zum Drop statt drei.
  - Der Anfang stellt eine Frage in den Kopf, die erst im letzten Drittel beantwortet wird.
  - Die Tafel beim Drop steht nur zwei Schläge (0,9 s), dann geht die Geschichte sofort weiter.
- **Untertitel: 20 bis 24 Zeilen, je 2 bis 8 Wörter, zusammen 100 bis 130.** Tutanchamun hatte 33 Zeilen und 243 Wörter, das ist doppelt so viel wie im besten Vorbild und zu viel zum Mitlesen. Ein Gedanke je Zeile, ein farbiges Wort: gelb = Name, Ort, Zahl, rot = Gefahr. Zwischendurch ganz kurze („Niemand warnte sie.“).
- **Bilder:** jede Zeile steht 2,2 bis 3,5 s und bekommt **zwei bis drei verschiedene Bilder** (`text` nur an der ersten Szene, die folgenden ohne `text`), also etwa alle 1,1 bis 1,8 s ein neues: Gesicht groß, Gegenstand groß, Karte, Röntgenbild oder Schnitt durch etwas, Zahl, Menschenmenge. Hauptmotiv zwischen y 350 und 1150, darunter wird es dunkel und dort stehen die Untertitel (y 1300).
- **Eine Hauptfigur mit Namen und Alter**, spätestens in der ersten Zeile nach der Tafel. Sie hat ein festes Merkmal (Farbe, Kleidungsstück) und kommt mindestens sechsmal vor, auch am Ende.
- **Ernst statt witzig:** keine Gags, kein Klangpegel bei schlimmen Szenen, große Nasen und Glupschaugen vermeiden (`nase` weglassen, `schock` höchstens .5). Buchstaben wippen nur noch bei den Farbwörtern, das macht `film.js`.
- **Technik:** in `pausen.json` `"kino": 1` dazu die Werte aus `filme/005_tutanchamun/pausen.json` (`bpm`, `takt0`, `frei`, `stille`, `stimme_db: 5`, `dauer`). `kino` schaltet weiche Schatten, dünnere Konturen, unscharfe Hintergründe und die ruhigen Untertitel ein; ältere Filme sehen unverändert aus (nachgeprüft).
  - Räume mit `kulisse(g, name, wand1, wand2, boden, q => {...})` zeichnen, dann wird der Hintergrund unscharf. Figuren und Gegenstände davor bleiben scharf.
  - Gesprochener Anfang: in `szenen.js` `const SATZBILD = ['*1922* öffneten sie|dieses|!*Grab.*', 'Dann starb|der|!^Erste.^'];` baut die Wörter im Takt der Stimme auf, `!` = große Zeile, `=` ganz vorn = der ganze Satz steht sofort fertig da (für den ersten Satz, ab Bild 0). Dann kein `aufmacher(...)` und keine anderen Wörter im Bild.
  - Untertitel: `text: 'Zeile eins|Zeile *zwei*'` in normaler Groß- und Kleinschreibung.
  - Muster für alles: `filme/006_yamaguchi` (erster Film in diesem Format). Der Film blendet am Ende nicht ins Schwarze, die letzte Szene (4 Schläge) zeigt noch einmal das erste Bild. In `klang_szenen.py` beginnt das Schlusslogo mit dieser letzten Szene (`w = sz(<letzte>)`).
  - **Achtung, Szenenzählung im Ton:** `sz(k)` aus `klang.py` zählt ab 1, `szenen.js` ab 0. In Film 007 kamen dadurch alle Geräusche ein Bild zu früh (am 25.12. korrigiert). In den Kino-Filmen steht deshalb oben in `klang_szenen.py` `sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])`. Vor dem Senden an einem lauten Bild nachmessen, ob Geräusch und Bild zusammen kommen (`ton/mischung-ohne-musik.wav`).
  - `klang_szenen.py` und die Funktion `akt(schläge, ...)` aus `filme/008_alcatraz` übernehmen. Dauer = 5 + Schläge × 0,44118 + 1,2.
- `pruefen.py` meldet bei diesem Format zu wenige erkannte Wörter, wenn die Musik mitläuft. Dann zusätzlich nur die ersten 4,5 Sekunden prüfen.
- Kosten: rund 45 Credits je Film statt rund 500.
- Zurück zum Format mit durchgehender Stimme: `kino` weglassen, alles andere in diesem Dokument gilt dann wie beschrieben. Weitere Schalter ohne `kino`: `eigen: 1` blendet gesprochene Untertitel in einer Szene aus, `fest: 1` lässt den Szenenanfang ungerastet.

## Puppen-Look und zwei Fassungen: Standard für ALLE Filme seit 26.12.2026

Nutzer am 26.12.2026 auf die Frage, ob auch Tschernobyl die neuen Puppenfiguren und zwei Fassungen (mit und ohne Musik) bekommen soll: „Ja mach das jetzt immer so“. Dieser Abschnitt geht vor, wo ältere Abschnitte etwas anderes sagen (Erkennungsmusik `erkennung.py`, Tanzen, Hüpfen der Buchstaben, durchgehende Stimme).

- **So anfangen:** `film.html`, `pausen.json` und den Aufbau aus `filme/011_schmetterlinge` kopieren, nicht aus der Vorlage. Bühne und Helfer (`hint`, `kam`, `akt`, `schl`, `ruck`, `kegel`, `schicht`, Staub, Qualm, Feuerfunken) liegen jetzt in `gemeinsam/puppenbuehne.js`, im Filmordner stehen nur noch eigene Schauplätze (`js/orte.js`) und Szenen (`js/szenen.js`).
- **Dinge zum Wiederverwenden:** `gemeinsam/puppendinge.js` (zeigende Hand, Uhr, Schattenriss, Feuerball, Kerze, Krawatte, Volk, Schweiß). Nach `puppenbuehne.js` laden, aber nicht bei Film 009, der hat sie im eigenen Ordner. Handschuhe: `handHaut` bei `pritter`.
- **Noch mehr Dinge:** `gemeinsam/puppenkram.js` (offener Wagen von der Seite, Lenkrad, Lampe, Pfeil, Kalender, Globus, Jahreszahl-Trommel, Mützen und Hüte, Tauben, Domino, Mohn, Anzeige). Nach `puppendinge.js` laden, nicht bei den Filmen 009 und 010. Falter, Fabrik, Zapfsäulen, Autos aus vier Jahrzehnten, Motor und Labor stehen in `filme/011_schmetterlinge/js/orte.js`.
- **Länge ab 27.12.2026: 30 bis 40 Sekunden** (Nutzer: „Mach mal 30-40 Sekunden wegen der watchtime“). Passendes Maß: 80 Schläge = 35,29 s, Schluss in der Musikpause (Schlag 76 bis 80), das letzte Bild blendet ins erste. `pausen.json`: `"dauer": 35.29, "kurz": 1`, Musik: `uhrwerk(kurz=1)`. Nach dem Drop 64 Schläge, also rund 11 Textzeilen mit 23 Bildern. Muster: `filme/012_ballon` (eigenes Thema, 29 Bilder, in rund 20 Minuten gebaut) und `filme/011_schmetterlinge_kurz` (gekürzt).
- **Bunter Stoff oder helle Muster hinter dem Untertitel:** `textgrund(g)` aus `filme/012_ballon/js/orte.js` legt einen dunklen Verlauf darunter. Seile und Stangen hinter den Köpfen zeichnen, nie davor.
- **Zum Wiederverwenden aus `filme/013_leiche/js/orte.js`:** Meer in Schichten (`see13`, zwischen den Wellen lassen sich Boote und Figuren einsetzen), Ausweis, Aktentasche mit Kette, Briefe mit Stempel, Mittelmeerkarte mit Pfeil, U-Boot, Panzer, London bei Nacht, Büro, Unterwasser, Friedhof, Figuren von hinten (`rueck13`, `ruecken13`, so werden Hitler und Churchill gezeigt). Neue Namen immer mit der Filmnummer enden lassen: Kurze Namen wie `KX` gibt es schon in älteren Dateien, dann bleibt das Bild leer (`leinwand is not defined`).
- **Zum Wiederverwenden aus `filme/022_capone/js/orte.js`:** Gerichtssaal mit Richter, Pult und Hammer, Geschworene, Geldscheine und Geldregen, Preisschild, Chicago bei Nacht, Polizisten, Lastwagen mit Fässern, Aktenschrank, Gitter, Banjo, Hände vor dem Gesicht (`armvorn22`). Im Ton: lachender Saal (`lachen`), Banjo (`zupf`). Filme mit 30 s: `"dauer": 30.0` und 68 Schläge.
- **Gesichter frei halten:** Teilchen, die vor Figuren fliegen (Falter, Blätter), im ersten Bild und auf dem Titelbild auf feste Plätze neben die Gesichter setzen, nicht zufällig verteilen.
- **Häufige Bildfehler vorher vermeiden:** Hält eine Figur etwas, die Hand nicht doppelt zeichnen (`griff: [null, 0]` und die zweite Hand genau darüber). Sitzende brauchen vorn eine Wagenseite oder einen Tisch, sonst schwebt der Rumpf. Hintergründe höchstens um 290 verschieben, sonst wird der Rand schwarz. Wichtiges endet über y 1150, darunter steht der Untertitel.
- **Menschen von heute oder aus dem 20. Jahrhundert:** `pritter(g, { wams, hose, kragen, hautHand: 1, kopf })`. `beine: 0` nur, wenn der Unterkörper hinter etwas steht, sonst endet die Figur sichtbar in der Luft.
- **Text nie hinter den TikTok-Knöpfen** (Nutzer am 26.12.2026: „nicht so weit unten und rechts Text machen“, „mach es dann ein wenig kleiner“): Untertitel stehen bei `stil: 2` seit Film 010 um y 1165 bis 1320, höchstens 800 breit und zwischen x 115 und 915, das macht `gemeinsam/film.js` von selbst. Titelkarten, Schilder, Zahlen und Beschriftungen im Bild selbst so setzen: unterhalb von y 800 nichts Lesbares rechts von x 915, nichts Lesbares unter y 1350, nichts über y 130. Prüfen: `python bau/knoepfe.py <standbild-bogen.jpg>` zeichnet die Knöpfe ein.
- **Oben muss frei bleiben (Nutzer, 30.12.2026, mit Bild aus der App: „oben am Rand darf auch nichts sein“):** kein Titel und kein Schild über y 270. Gilt für alle Filme ab dem nächsten, die fertigen werden nicht geändert.
- **Hinter dem Untertitel** (y 1165 bis 1320) keine Linien, Fahrbahnstreifen oder hellen Kanten.
- **Zeit:** ganzer Film mit 42 Bildern am 26.12.2026 in rund 20 Minuten.

Nutzer in der Nacht zum 26.12.2026 zu mehreren viralen Videos: „Mach das genau wie bei den Videos Animation Figuren und so weiter“, dazu „Mach 2 Versionen von den Film jetzt mit und ohne Musik“ und „ich verwende dann den Sound auf TikTok“.

- **Figuren:** `gemeinsam/puppen.js` (große Puppenköpfe, gemalte Augen, rote Wangen, Haarsträhnen, weiche Schatten). Eigene Figuren, nichts abgezeichnet. Muster: `filme/025_richard/js/orte.js` und `szenen.js`, je Zeile zwei Bilder.
- **`"stil": 2` in `pausen.json`** (zusammen mit `kino: 1`): weiche Überblendungen, Jahreszahl rollt wie ein Zählwerk, kleinere Untertitel, kein Pulsieren.
- **Takt:** 136 Schläge ab 0 s ohne `takt0`, Drop auf Schlag 12 (5,29 s), Pausen bei Schlag 76 bis 80 und 112 bis 120, Ende bei 152 (67,06 s). So passt der TikTok-Sound, den der Nutzer darüberlegt, ohne Verschieben.
- **Musik:** `gemeinsam/uhrwerk.py`, eigenes Stück mit gleichem Tempo und Aufbau. Die Melodie des Vorbilds ist nicht übernommen.
- **Zwei Fassungen:** erst `film.sh bilder ton/mischung.wav x-mit-musik.mp4`, dann `film.sh bilder ton/mischung-ohne-musik.wav x-ohne-musik.mp4 ton/mischung.wav 2`. Die vierte Angabe misst die Lautstärke an der Fassung mit Musik, sonst werden die Geräusche nach dem Drop viel zu laut. `pruefen.py` meldet bei der Fassung ohne Musik deshalb „Lautheit“, das ist gewollt.
- Der Kopf wird mit `pschaedel` und `marken` gezeigt, nie mit Blut oder offenen Wunden.

## Filme in echtem 3D (seit Nr. 027, Radium Girls)
- **Bauteile:** `drei_d/mensch.py`, `frau.py` (Gesicht), `karten.py` (Falten, Sommersprossen, Schädel unter der Haut), `nach.py` (Schein, Körnung, Untertitel). Szenen, Ton und Abschluss als Vorlage in `filme/027_radium/` (`szenen3d.py`, `ton3d.py`, `rechnen.sh`, `fertig.sh`).
- **Rechenzeit:** 720 x 1280 mit 8 Proben, zwei Rechner nebeneinander: Dinge rund 15 s je Bild, Gesichter 40 bis 70 s. 36 s Film brauchten 5 Stunden, also am Abend vorher starten.
- **Was echt aussieht:** Dinge ganz nah (Uhr, Farbtopf, Grab), Gesichter im Dunkeln oder mit Licht von einer Seite, Menschen von hinten. Mund fast geschlossen halten, offene Zähne im Lampenlicht wirken schnell falsch.
- **Kontrolle:** Vor dem Rechnen von jeder Szene zwei kleine Probebilder ansehen (324 breit, 6 Proben).

### Verworfen am 28.12.2026: Dingköpfe und glühende Gesichter in 3D (Nutzer: Uhr als Kopf nicht als Chef zu erkennen, Gesicht nicht gut)
Regeln in `stilsuche/STAND.md`. Vorlage: `filme/027_radium` (`szenen6.py`, `ton6.py`, `post6.py`, `schnitt6.py`, `rechnen6.sh`, `fertig6.sh`, `bau6.sh`, `titelbild6.py`).
- Etwa 30 Einstellungen in 36 Sekunden. 27 neue Szenen (rund 700 Bilder, 648 breit, 8 Proben) brauchen mit 4 Arbeitern gut 1,5 Stunden.
- Viele gleiche Figuren nur als Sammlungskopien setzen, sonst reicht der Speicher nicht.
- Untertitel: normale Wörter klein und weiß, Schlagwörter groß mit eigener Wirkung (`KEY` in `post6.py`: neon, wucht, stempel, fall, echo, puls, zittern …).
- Steht das Wort schon im Bild (Schild, Stempel, Tür), liegt der Untertitel genau darauf oder fällt weg. Zeigt das Bild Mund oder Zähne, steht der Text oben (`ORT` in `post6.py`).
- Nach Änderungen am Untertitel nur die betroffenen Bilder löschen und `bau6.sh` starten.

## Schattenfiguren als Trickfilm (verworfen am 28.12.2026: Nutzer möchte es realistischer, kein Zeichentrick)
Wunsch des Nutzers: Schattenfiguren als Markenzeichen, aber weniger realistisch, näher an den Puppenfilmen, gut animiert, ruhig zu verfolgen und trotzdem spannend; man soll sofort sehen, wer wer ist.
- **Baukasten:** `gemeinsam/schatten.js`: Figuren mit Gelenken (`frau`, `chef`, `duenn`), Haare, Hüte, Gesichter aus Licht (`m: dreh, nick, blick, zu, froh, wut, trauer, gross, mund, auf, zaehne`), Kantenlicht (`ebene`), Kamera, Lichtstrahlen, Staub, Rauch, Körnung.
- **Vorlage:** `filme/027_radium/schatten/` (`orte.js` Schauplätze, `szenen.js` Szenen, `film.js` Übergänge und Untertitel, `ton7.py`, `titel()` fürs Titelbild).
- **Bauen:** `node bilder.js film.html <ordner> 1.5,3,… 360` für Standbilder, `node rechnen.js <ordner>` für den ganzen Film (36 s, 30 Bilder je Sekunde, rund 3,5 Minuten), `film.sh <ordner> <ziel.mp4>`.
- **Regeln:** 14 Szenen in 36 Sekunden, jede 1,5 bis 4,7 s lang mit durchgehender Bewegung. Hauptfigur hat ein festes Erkennungszeichen (rote Schleife), jede Rolle eine eigene Form (Chef: dick, Zylinder, Schnauzer, Schild CHEF).
- **Markenzeichen:** Der Schatten an der Wand zeigt die Wahrheit (Tod hinter der Frau, Hörner beim Chef, Schädel über dem Farbtopf).
- **Fehler vermeiden:** Figuren ohne Beine brauchen einen Tisch davor. Wichtiges endet über y 1080, darunter steht der Untertitel. Haut immer nachtblau, Augen als Lichtform ohne Weiß und Pupille, keine Lippen.

## Echter Stil mit Schattengesichtern (seit 28.12.2026, nach der Probe bestellte der Nutzer den ganzen Film 027 so)
Wunsch des Nutzers: Dinge, Kleidung und Orte fast echt, die Menschen „mit Schatten gespielt“, damit keine Mimik nötig ist. Kein Zeichentrick,
keine Dinge als Kopf. Ein Gesicht nur in einer Nahaufnahme von rund 5 Sekunden, wenn die Geschichte es braucht (Narbe). Mehr Arbeit ist in Ordnung.
- **Gesicht = schwarzer Schatten**, Haare, Hut, Kragen und Hände sind echt. Gefühl kommt aus Händen, Schultern und Kopfhaltung.
- **Eine Signalfarbe je Film** (Radium: Grün), alles andere bleibt gedämpft. Sie zeigt, worum es geht, und steckt auch in den Schlagwörtern der Untertitel.
- **Der Schatten an der Wand sagt die Wahrheit** (Tod hinter der Frau, Hörner beim Chef, die Frauen riesig hinter dem Chef, der zahlen muss). Der Nutzer will das als Markenzeichen in jedem Film: klein und schlicht,
  nur wenn es zur Geschichte passt, nicht zu viel (höchstens drei je Film). Dafür plant er einen Satz in der Bio wie „achtet auf den Schatten“.
- **Alle ein bis zwei Sekunden eine neue Einstellung**, die Kamera steht nie still: ganz, nah auf Hände oder Ding, von unten. Eine Szene liefert so drei Bilder ohne neue Stoffrechnung.
- **Gesten** über `lebendig()` in `drei_d/leute.py`: Rumpf zuerst, Arm mit Schwung, Handgelenk schleppt nach, Finger nacheinander. Jede Figur bekommt eine kleine Handlung
  (merkt etwas, reagiert, erschrickt), die auf das gesprochene Wort fällt.
- Vorbilder (nur Machart, nie nachbauen): Simplicissimus (eine Signalfarbe, Figuren ohne Gesicht, große Schilder) und ein 3D-Erklärfilm (Kamera immer in Bewegung, große klare Gesten, Nahaufnahmen von Händen).

Ablauf: Bewegung in `rollen.py` schreiben -> `skizzen.py <Rolle> …` zeigt sie in Sekunden als graue Figur -> `rollen.py <Rolle>` rechnet den Stoff (rund 10 Minuten für 5 Sekunden, vier nebeneinander)
-> `probe.sh` für Standbilder -> `szenen.py … <Szene>:alle` mit `TEIL=i/n` -> `fertig.js` macht Schein, Körnung, Untertitel und Film. Werkzeuge: `drei_d/leute.py`, `garderobe.py`, `orte_echt.py`, `skizze.py`; Muster: `filme/027_radium/echt/`.
