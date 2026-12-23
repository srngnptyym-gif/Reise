# Schattenfakten: so entsteht jeden Tag ein Animationsfilm

Der TikTok-Kanal heißt **Schattenfakten**. Seit dem 22.12.2026 ist der ganze Kanal im Animationsstil des Films `monalisa/`. Der alte Stil mit ChatGPT-Bildern (`schattenfakten/` auf einem anderen Branch) wird nicht mehr verwendet. Dieses Dokument gilt für jeden Film. Stand und Themen: `THEMENPLAN.md`.

## Wünsche des Nutzers
- Jeden Tag um 8 Uhr ein Film. Die Themen sucht Claude aus: düstere, finstere, spannende Fakten der Geschichte, auch „Was wäre, wenn …“ und Geschichten wie die vom Mann, der die Mona Lisa gestohlen hat.
- **Themen, die jeder kennt** und über die viele mehr wissen wollen, wie die Mona Lisa oder die Weltkriege. Nichts Nischiges. Prüffrage und Liste: `THEMENPLAN.md`.
- Länge **60 bis 80 Sekunden**.
- Der Text am Anfang sagt sofort, worum es geht und dass es echt ist: „Wie die Mona Lisa 1911 geklaut wurde“.
- Zu jedem Film gehören **Titelbild und Caption**.
- Sonst alles wie im Mona-Lisa-Film: flache 2D-Figuren mit dunkler Kontur, Schnitt etwa alle 1,5 bis 2,5 Sekunden, Untertitel Wort für Wort, Marken oben, trockener Humor am Rand.
- Stimme immer „Schattenfakten“ in ElevenLabs (Modell Eleven v4), **Grundton tief und ruhig, leichtes Schwanken ist erlaubt**, so wie im Mona-Lisa-Film. Nicht so stark wie im Eiffelturm-Film (Nutzer am 23.12.2026: „Nicht diese hohe schnelle Stimme“, danach zu den anderen Videos: „Da kann die Stimme ein wenig schwanken aber nicht so stark wie jetzt“). Kein `[urgently]`, kein `[excited]`: Damit sprang die Stimme fast eine Oktave nach oben. 
- **Musik:** Ab dem Titanic-Film ist die Fassung **mit eigener Musik** vorerst die Hauptfassung (Nutzer am 23.12.2026: „ich denke du hast da eigene Musik die du da gut verwenden kannst im Video“). Sie muss das Video von Anfang bis Ende tragen und zu Thema, Zeit und Ort passen. Die Fassung **ohne Musik** kommt weiter mit, falls er in TikTok „Matryoshka“ darüberlegt; Sounds aus der TikTok-Bibliothek enden dort nach 60 Sekunden. Keine Fassung mit Musik erst ab der Minute, das hat er für die täglichen Filme abgelehnt.

## Credits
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
7. **Ton:** `klang_szenen.py`. Zu jeder sichtbaren Bewegung ein Geräusch, Musik passend zu Zeit und Ort (Bausteine in `gemeinsam/klang.py`, für dunkle Stellen `finster` und `schreck`). `node ../../bau/bild.js bilder 4 nur-zeiten`, dann `$PY ../../bau/ton.py ton/mischung.wav spuren` (Ordner `spuren` vorher anlegen).
8. **Rendern:** `node ../../bau/bild.js bilder 4` (rund 2 Minuten, währenddessen Ton bauen), dann `bash ../../bau/film.sh bilder ton/mischung.wav <name>.mp4` und dasselbe mit `ton/mischung-ohne-musik.wav` nach `<name>-ohne-musik.mp4`. Einzelne Teile neu: `nur=2`.
9. **Prüfen:** `$PY ../../bau/pruefen.py $MODELL <film>` muss bei beiden Fassungen `ALLES OK` melden. Danach Einzelbilder aus dem fertigen Film ansehen, etwa eins pro Sekunde.
10. **Schicken** (`SendUserFile`): Film mit Musik (zuerst), Film ohne Musik, `titelbild.png`. In der Nachricht: Caption zum Kopieren (auch in `beschreibung.txt`), Kosten der Aufnahme, unsichere Fakten, Quellenlinks. Kurz, auf Deutsch, für das Handy.
11. **Sichern:** Stand in `THEMENPLAN.md` eintragen, bei weniger als sieben offenen Themen neue ergänzen, committen und pushen. MP4 und WAV bleiben draußen (`.gitignore`).

## Erzählweise
- **Erster Satz und erstes Bild = Thema.** Der Aufmacher (`aufmacher(...)`) steht ab Bild 0: zwei kurze Zeilen mit Fall und Jahr. Der gesprochene erste Satz sagt dasselbe in anderen Worten.
- **Der Anfang läuft wie im Mona-Lisa-Film, nur schneller.** Der Nutzer hat ihn gelobt („behalte das bei“), wollte ihn danach aber kürzer und spannender, „dass man nicht abschaltet“. Dort begann der erste Satz nach der Vorstellung bei 15,6 Sekunden, jetzt **Ziel 8 bis 9, spätestens 10**. Das sind höchstens 20 gesprochene Wörter bis dahin:
  1. **Opener**, 0 bis 2 s: Hauptfigur oder Hauptgegenstand groß im Bild, mitten in der Tat, dazu der Aufmacher. **Höchstens sechs Wörter**, erstes Wort nach 0,15 s: „Dieser Mann klaut die Mona Lisa.“
  2. **Stärkster Fakt**, 2 bis 4 s, höchstens sieben Wörter. Er stellt eine Frage in den Kopf oder klingt unmöglich: „Und einen ganzen Tag merkt es keiner.“
  3. **Titelkarte** (`titelkarte(...)`), rund 1,1 s in der Sprechpause: die Wörter schlagen einzeln ein.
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

## Bildregeln
- Marken oben bei y 208, Aufmacher bei y 350 bis 500, Untertitel bei y 1462. Dort darf kein Gesicht liegen. Rechts unten und ganz unten liegen TikTok-Knöpfe.
- Der Aufmacher läuft höchstens 2,2 Sekunden. In dieser Zeit steht sonst kein Text im Bild außer den Untertiteln.
- Titelbild mit `cover(...)`: Thema in ein bis zwei Wörtern, roter Streifen, der neugierig macht und stimmt, Motiv ohne verdecktes Gesicht, unten der Kanalname. Zwischen y 1540 und 1660 liegt das Namensband.
- Schluss immer mit `akteZu(...)`: Akte klappt zu, Stempel, die Hauptfigur schaut noch einmal heraus. Bei Themen mit vielen Toten schaut niemand heraus, dort liegt ein stiller Gegenstand in der Akte.

## Ordner
- `gemeinsam/`: Zeichenwerkzeug (`kern.js`), Figuren, Schauplätze, Requisiten, Marke (`marke.js`), Klänge (`klang.py`), Mischung. Was mehrere Filme brauchen, kommt hierhin. Bestehende Funktionen nicht so ändern, dass alte Filme anders aussehen.
- `vorlage/`: Startpunkt für jeden Film. `filme/`: die Filme. `bau/`: Skripte, immer aus dem Filmordner starten.
