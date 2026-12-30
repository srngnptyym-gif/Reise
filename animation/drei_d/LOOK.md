# Der Schattenfakten-Look in 3D („echter Stil“): so sieht er aus, so wird er gebaut

**Vorgabe des Nutzers seit 29.12.2026, geht allem Folgenden vor (ab Henker Teil 2, für alle Filme):**
- Personen schlicht: Man erkennt, dass es Personen sind und wer sie sind, mehr nicht. Gesicht schwarz, klare Farbe je Person, ein Erkennungszeichen (Hut, Mantel, rote Hand).
- Stoff glatt: kein feines Gewebe, keine kleinen Flecken, kein Fell. Haare als glatte Form statt einzelner Strähnen, am einfachsten eine Kopfbedeckung. Feine Fasern flackern und kosten Rechenzeit.
- Hände einfach: hängen lassen oder eine klare Geste, nichts falten. Kleidung nur dort rechnen, wo man die Bewegung sieht.
- Der Aufwand geht in Orte, Gegenstände, Schnitt, Verständlichkeit und Spannung. Schwarzer Humor gehört in jeden Film, nie über Opfer und nie albern.
- Tempo: „Es soll mehr passieren ohne dass irgendwas buggt.“ Je Satz ein Ereignis, Bildwechsel etwa alle 1,6 bis 2 Sekunden. Schilder, Zettel mit Haken, Stempel und Zähler liegen flach über dem gerechneten Bild und kosten fast nichts: Bausteine in `filme/029_henker/teil2/` (`auflagen.js`, `spuren.py`).

Gespeichert am 28.12.2026 auf Wunsch des Nutzers („speichere den Look, bzw. die Physik und so von den Körpern und wie die aussehen, wie die sich bewegen und die Texturen und alles andere … dass du den nächsten Film in dieser Art gestalten kannst“). Vorbild: **`look/look.jpg`** ansehen, bevor etwas gebaut wird. Erster Film damit: `../filme/027_radium/echt/`.

## 1. Der Look in einem Absatz
Kleidung, Dinge und Orte sehen fast echt aus, **das Gesicht bleibt tiefschwarzer Schatten** (passend zum Namen Schattenfakten). Mimik gibt es nicht, alles erzählen Hände, Haltung und Licht. Dunkle, warme oder blaue Räume, **eine einzige Signalfarbe** je Film (Radium: Grün `#52ffa0`), die auch das Erkennungszeichen der Hauptfigur (Schleife, Hutband) und die Schlüsselwörter im Untertitel trägt. Der **Schatten an der Wand verrät die Wahrheit** (Tod hinter der Frau, Hörner am Chef), höchstens dreimal je Film und nur, wenn es Sinn ergibt.
Nicht gewünscht: Dinge als Köpfe, glühende Schädel, Zeichentrick, sichtbare Gesichter (nur kurz und nah, wenn die Geschichte es braucht, z. B. eine Narbe).

**Ziel in den Worten des Nutzers (28.12.2026, nachts):** „ein von dieser Art animiertes Video, welches die Gesichter schwarz hat und mit den Schatten ein wenig gespielt wird. Die Physik sollte aber realistisch sein, also Hände und Gestik realitätsnah, Gegenstände genauso. Und die Kleidung sollte auch Physik haben. Die Texturen sollten auch stimmen, sodass nichts ineinander steckt oder buggt.“

### Was der Film Radium Girls gelehrt hat
**Bleibt so:** schwarze Gesichter, der Schatten mit der Wahrheit, die Uhr (gefiel dem Nutzer von Anfang an), eine Signalfarbe, echte Orte.
**Muss besser werden:**
1. **Alles ist fest.** Tisch, Topf, Glas, andere Menschen und der eigene Körper sind Hindernisse für Hände **und** Stoff. Beim ersten Film wurden erst nur die Hände gemessen; am 28.12. nachgemessen: in allen Tischszenen sanken Ärmel 9 bis 44 mm in die Platte, der Bauch steckte in der Tischkante. Mit Tisch als Hindernis und Kante vor dem Bauch blieben im Versuch 3 bis 5 mm am Ärmel und 0 mm am Bauch (Chef beim Vorbeugen noch 12 mm: Kante weiter nach vorn oder weniger beugen).
2. **Der Unterarm selbst muss über der Platte liegen** (er sank 12 bis 35 mm ein, Stoff kann das nicht retten): Ellbogen höher, Handgelenk mindestens .35 über der Platte.
3. **Gewicht zeigen.** Wer etwas hebt, spannt erst an, dann hebt es sich. Wer etwas ablegt, lässt erst los, wenn es liegt. Dinge fallen mit 98 dm/s², kippen über ihre Kante und bleiben liegen.
4. **Eine Geste je Gedanke.** Groß und klar, auf das betonte Wort, dann Ruhe. Beide Hände haben immer etwas zu tun oder liegen auf.
5. **Man muss sofort sehen, wer das ist** (Chef: Zylinder, Zigarre, Schreibtisch, Schild) und was gerade passiert.
6. **Weniger Bauteile, dafür fehlerfrei.** Viele Fehler kamen aus zu vielen Figuren und Dingen auf einmal. Lieber zwei Figuren und fünf Dinge, die stimmen.
7. **Erst messen, dann ansehen, dann rechnen.** Bis auf das Flackern wären die Fehler, die der Nutzer fand, in einem großen Standbild zu sehen gewesen; Flackern sieht man nur im bewegten Film (`flimmer.py`).

## 2. Bausteine (alles selbst gebaut, Körper von MakeHuman, CC0)
| Datei | Wofür |
|---|---|
| `mensch.py` | Grundlagen: Materialien (`mat`, `N`), Kamera, Licht, `szene()`, `fern()` = Muster in der Ferne ausblenden |
| `leute.py` | `Koerper` (Skelett, `pose`), Stoff (`Kleid`, `simuliere`), **Bewegung (`lebendig`)**, `Haftung` |
| `garderobe.py` | `gewebe`, `schattenhaut`, Haare (`bob`, `dutt`), `bluse`, `rock`, `kragen_rund`, `schuhe`, `zylinder`, `unter_hut`, `anlegen`, `Darsteller` |
| `orte_echt.py` | `mauer`, `pflaster`, `laterne`, `fenster`, `dielen`, `holz`, `metall`, `klarglas`, `putz`, `nebel` |
| `greifen.py` | Hände fassen Dinge wirklich an (`Hand.schliesse`, `fasse`, `daumen_suche`), Messung `tiefe` in Millimetern |
| `beruhigen.py` | nimmt am Ende das Flimmern aus den Bildern |
| `werkzeug/` | `einrichten_3d.sh`, `umgebung.sh`, `stoffe.sh`, `helfer.sh`, `flimmer.py`, `paar.py`, `beispiel.py`, Schrift |
| `../filme/027_radium/echt/szenen.py`, `szenen2.py` | fertige Figuren und Orte zum Übernehmen: `Rolle` (Frau 1917), `chef`, `glocke`, `tod`, `Pinsel`, `geldstoff`, Werkstatt, Straße, Büro, Gericht, Labor, Friedhof |
| `../filme/027_radium/echt/rollen.py` | Bewegungen zum Übernehmen: stehen und staunen, malen, reden, lachen, gehen, Hammer schlagen, Geld schieben, Messgerät halten; `anzug` |
| `../filme/014_ripper/echt/wer.py`, `szene.py` | Mann im Gehrock mit Zylinder und Halstuch, Gang mit festen Fußplätzen, Hut ziehen und Verbeugung, Backsteingasse im Nebel, **Schatten mit eigenem Willen** (`Schatten`, `h_schatten`, Klauenfinger) |
| `../filme/027_radium/echt/film.js`, `fertig.js`, `film.json` | Schein, Randabdunkelung, Untertitel, Schnitt |

Maße in **Dezimetern**. Figur-Achsen: x = links der Person, y hoch, z vorn. Blender: `(x, -z, y)`. 24 Bilder je Sekunde.

## 3. Körper und Bewegung
- Haltungen werden als Funktion der Zeit geschrieben: `h(t)` gibt ein `dict` mit `wurzel`, Wirbeln (`spine05…neck01`, `head` = nicken, drehen, kippen), `armL/armR = dict(ziel=Handgelenk, pol=Ellbogenrichtung, finger, flaeche)`, `beinL/R`, `faustL/R` (je Finger oder je Glied), `spreizL/R`, `daumenL/R`. Schlüsselbilder mit `kv(t, (Zeit, Wert), …)`.
- Danach **immer** `lebendig(h, dauer)`. Sie rechnet gedämpfte Federn: Rumpf 2,0 Hz (Dämpfung .80), Kopf 2,6 Hz (.62, holt leicht aus), Arm 3,0 Hz (.60, holt aus und schwingt über), Handgelenk schleppt nach (2,6 Hz), Finger 4,0 Hz, vom Zeigefinger bis zum kleinen Finger 0 bis 0,1 s später, Spitzen zuletzt. Die Schulter geht mit, sobald die Hand über Brusthöhe kommt.
  - `ruhig=('armR',)`: Arm bleibt fast genau auf der Bahn (Malen, Schreiben). `exakt=('armL', 'faustL')`: bleibt ganz genau (Hand hält etwas fest oder liegt auf).
- Niemand steht starr: kleines Schwanken mit `sw(t, Periode 2,6 bis 5 s, .5 bis 1,2 Grad)` in Brust, Kopf und Hüfte, jede Figur mit anderer Phase.
- Sitzende: `runter` −3,2 (Frau), −4,1 (dicker Mann); Tischhöhe `TISCH = 7.6`. Gang: Schritt .66 s, 6,2 dm/s, Fuß 60 % Stand und 40 % Schwung, schwerer Gang mit hängendem Kopf.
- Große, klare Gesten auf das betonte Wort legen (Hand hebt sich 0,2 bis 0,4 s vorher), Kopf nickt auf Silben.
- **Hände:** Handgelenk so setzen, dass die Handfläche das Ding berührt, dann mit `fasse()` schließen. Zwei Finger halten einen Stift (`PINSEL_F`), eine liegende Hand berührt mit allen Fingern (`UHR_F`). Die andere Hand nie frei in der Luft vergessen.

## 4. Kleidung (echte Stoffrechnung)
- Bluse: Masse .18, Zug 12, Biegung .25, Schrumpf −.03. Jackett: Masse .42, Zug 40, Scherung 16, Biegung 5, Güte 9. Rock mit 17 und 29 Falten je Umlauf.
- Vorlauf 30 Bilder aus der Ruhehaltung, 12 Bilder Ruhe, dann die Handlung. Ränder (Bund, Ärmelsaum, Halsausschnitt) sind festgehalten.
- Kragen, Schürze, Revers, Krawatte und Knoten werden mit `Haftung` an den Stoff geheftet und machen jede Falte mit. Krawatte zusätzlich glätten (`SMOOTH`, 14 Runden), sonst wird sie wulstig.
- **Haltung geändert heißt Stoff neu rechnen**, auch bei Änderungen nur an den Fingern. Bekannte Dauer 5 bis 13 Minuten je Rolle, wenn vier nebeneinander laufen.

## 5. Kopf, Haare, Hüte
- Gesicht: `schattenhaut` (Hände echte Haut, zum Hals hin fließend in Schwarz .0016, rau .92). Kein Streiflicht ins Gesicht.
- Haare höchstens .20 vom Kopf (`HAAR_DICK`). Schleife **auf** die Haaroberfläche setzen, alle Punkte außerhalb. Unter jeden Hut `unter_hut(...)`, kurzes Haar mit `anlegen(...)`. Brille oder Monokel: Lage aus der Gesichtsform rechnen (Strahl auf Braue und Wange), nicht schätzen.
- Prüfen: Kopf groß von vier Seiten ansehen.

## 6. Oberflächen
- Stoff `gewebe`: zwei nahe Farben, große Farbwolken, etwas Schmutz, Fadenmuster (faden 110 bis 240), Glanzschicht `sheen` .1 bis .4.
- Holz: Jahresringe und Poren, kein verwischtes Rauschen; Metall: fast gleichmäßige Rauheit (.18 bis .45); Glas: `klarglas()` (dünn, am Rand grünlich), nicht das eingebaute brechende Glas. Klötze, Ziegel und Bretter mit überall gleich breiter runder Kante, große Flächen eben.
- **Jedes feine Muster mit `fern()` ausblenden**, sobald es kleiner als etwa vier Bildpunkte wird. Leuchtpunkte nie kleiner als ein Bildpunkt (`weite_px`).
- Jedes Ding hat einen Grund im Bild: Fenster mit Rahmen statt Loch, Uhren einzeln liegend, Geld mit eigenem Fantasieschein, nichts steckt ineinander.

## 7. Licht und Kamera
- Farbwelt AgX „Medium High Contrast“, Belichtung .4 bis .75 über dem Grund. Ein Hauptlicht mit klarem Grund (Fenster, Laterne, Lampe, Tür), dazu sehr schwaches blaues Umgebungslicht (`himmel(.05)`) und ein Randlicht, das die Figur vom Grund löst.
- Lichtwechsel sind Ereignisse: Licht geht aus, dann leuchtet die Signalfarbe. **Wechsel erst nach oder deutlich vor dem Schnitt**, nie genau darauf, sonst blitzt ein einzelnes Bild. Kein Pulsieren schneller als etwa einmal je Sekunde und nie stärker als 2 %.
- Schattenbilder: unsichtbarer Umriss mit `nur_schatten(o, licht)`.
- Brennweite 35 bis 85 mm, Kamera nie ganz still: langsame Fahrt plus `wackel(t, .03)`. Neuer Blickwinkel alle 1 bis 3 s, höchstens drei Schnitte je Sekunde, ruhig genug zum Mitkommen.

## 8. Nachbearbeitung und Text
- `film.js`: weicher Schein, Randabdunkelung, Korn nur `.06` (mehr flimmert). Untertitel mittig bei x 515, Unterkante y 1300, ein großes Wort in Signalfarbe (150 px), Rest weiß (70 px).
- Lesbares nie rechts von x 915 unterhalb y 800, nie unter y 1350, nie über y 270 (TikTok-Knöpfe, oben die Leiste „Für dich“). Schrift im Bild (Schilder) muss über den Untertiteln liegen, sonst Szene mit dem sechsten Wert in `film.json` größer ziehen.

## 9. Ablauf für einen neuen Film
1. `werkzeug/einrichten_3d.sh <Arbeitsordner>`, dann `source werkzeug/umgebung.sh <Arbeitsordner>`. Zum Ausprobieren: `$PY3D werkzeug/beispiel.py <Bild.png>`.
2. Neuer Ordner `filme/NNN_name/echt/` mit eigener `rollen.py` und `szenen.py`. Aus 027 übernehmen, nicht neu erfinden: `sys.path` um `filme/027_radium/echt` ergänzen und einführen, was passt.
3. Text, Stimme und Wortzeiten zuerst (siehe `../ABLAUF.md`), dann Gesten auf die Wörter legen.
4. **Griffe prüfen, bevor Stoff gerechnet wird** (`pruef_griffe.py` als Muster: alles unter 5 mm). Tisch, Glas und andere Körper als Hindernis mitgeben: `simuliere(..., hindernis=[tischkasten(kante, unten, oben)])`. Nach dem Rechnen `werkzeug/tisch_pruefen.py <Kante> <Unterseite> <Oberseite> <Rolle…>`: Arme unter 6 mm, Rumpf 0. Dann Stoffe: vier Reihen `stoffe.sh` nebeneinander.
5. Standbilder: `probe.sh <Ordner> 300 7 <Szene:Sek,Sek>`, drei bis vier Szenen nebeneinander. Jede Einstellung **mindestens einmal groß** (540 breit, Ausschnitt vergrößert) ansehen: Hände, Kopf, Rand der Kleidung, Kontakt mit dem Tisch.
6. Erst wenn alles stimmt: `helfer.sh` viermal starten. 540×960 bei 7 Strahlen, etwa 7 s je Bild mit vier Helfern, 36 s Film = rund 100 Minuten. Während des Rechnens nichts anderes Schweres laufen lassen.
7. `beruhigen.py <Szene> <Ziel>` für jede Szene, mit `flimmer.py szene …` vergleichen. An zwei alten Szenen gemessen: Flimmern 2,61 → 1,52 und 2,01 → 1,12, keine Schlieren in schnellen Bewegungen.
8. `fertig.js`, Ton dazu, `flimmer.py film <mp4>`: kein einzelnes helles Bild, dann die üblichen Prüfungen aus `../ABLAUF.md`.

## 10. Was schiefging und nicht wieder passieren darf
| Fehler (vom Nutzer gesehen oder beim Prüfen gefunden) | Gegenmittel |
|---|---|
| Hände steckten im Topf, in Uhren, im Griff | Messung mit `greifen.py`, nie nach Augenmaß |
| Arm der Freundin ging durch die andere Frau | andere Figur als `('netz', …)`-Körper mitmessen; Hand nach `lebendig` genau aufsetzen (`haften`) |
| Ärmel und Bauch steckten im Tisch (erst beim Nachmessen gefunden) | Tisch als Hindernis, Kante vor den Bauch, Unterarm höher, `tisch_pruefen.py` |
| Schleife und Hut im Kopf | auf die Haaroberfläche setzen, `unter_hut` |
| Muster ergaben keinen Sinn, Bretter wirkten rund | eigene Holz-, Glas-, Metallstoffe, gleich breite Kanten |
| Film flackerte | Licht nicht auf den Schnitt legen, `fern()`, eigener Startwert je Bild (`cycles.seed = i + 1`), `beruhigen.py`, wenig Korn |
| Monokel steckte in der Braue, Krawattenknoten wanderte mit dem Kiefer | Lage aus der Form rechnen, Kleidungsteile an den Stoff heften statt an Knochen |
| Absturz beim Kantenrunden (`to_mesh`, `WEIGHTED_NORMAL`) | `new_from_object`, große Flächen flach schalten |

## Was die Probe Jack the Ripper gelehrt hat (29.12.2026)
- **Griff an dünnen Dingen:** Handgelenk, Finger und Daumen zusammen suchen lassen (`014_ripper/echt/griff_hut.py`), nicht die Hand vorgeben und dann die Finger schließen. Bewertet werden Abstand, Lage der Kuppen und der Knick im Handgelenk (unter 22 Grad).
- **Vorschau ohne Stoff zuerst:** `vorschau.py` zeigt die ganze Bewegung in 4 Sekunden von vorn und der Seite und misst jede Berührung. Erst wenn das stimmt, den Stoff rechnen.
- **Lange Mäntel und Röcke:** `simuliere(..., reibung=1.5)`, `luft=.15`, `biege=.9`, Schoß nach unten weiter schneiden. Mit den alten Werten kletterte der Saum beim Gehen hoch wie eine Pumphose.
- **Säume gerade ziehen** mit `saum()`; Revers und Kragen bekommen ein eigenes Glätten (steifer als der Mantel).
- **Hals und Schultern** sind immer Schatten, nur Hände haben Hautfarbe. Sonst blitzt am Kragen Haut durch.
- **Licht für den Wandschatten** weit weg stellen (24 dm), dann bleibt der Schatten klar und passt ins Bild. Erst den Umriss allein ansehen (`szene.py … umriss:Sek`).
- **Nahaufnahme:** Gesicht über die Untertitel legen (`hoch=.16`).

## Was der ganze Film Jack the Ripper gelehrt hat (29.12.2026)
- **Mantel:** schwerer Stoff statt leichter (`masse=1.5, zug=34, scher=14, biege=1.5, guete=9, luft=.05`, Reibung .1) und eine leichte Führung am unteren Rand (`r.halt` bis .25). Saum beim Gehen jetzt 2,8 bis 3,8 dm statt bis 4,9.
- **Kurze Haare:** `buescheln(struppig(anlegen(bob(...))))` aus `014_ripper/echt/szene.py`. Ohne Büschel sieht kurzes Haar nach dem Entrauschen wie eine Kappe aus.
- **Knöpfe und Schnallen** mit `fest_machen`/`starr_setzen` starr halten, sonst verzieht der Stoff sie.
- **Feder in der Hand:** `feder.py` sucht den Griff; der Halter liegt über der Daumenbeuge und neigt sich zur rechten Schulter. Schreibbahn und Handbewegung kommen aus derselben Linie, die Tinte wächst an der Spitze.
- **Keine geballten Fäuste nah zeigen:** Mit diesem Handskelett steht der Daumen immer steif ab, auch nach langer Suche. Besser locker gekrümmte Hände (`ZU` in `reporter.py`: Finger .45/.55/.40, Daumen .0/.15/.30, `daumen=(18, 0)`, 22 mm Luft zwischen den Händen). Finger dürfen nach der Stoffrechnung noch geändert werden, Arme nicht.
- **Zufall je Szene festlegen, sonst flackert der Boden:** Rechnen mehrere Helfer an einer Szene, muss `orte_echt.zz` vor jeder Szene auf denselben Anfang gesetzt werden (steht in `szenen14.py` unten). Sonst legt jeder Helfer Pflaster und Ziegel anders und der Boden springt von Bild zu Bild. Prüfen: Phasenkorrelation des Bodens zwischen Nachbarbildern, unter .2 ist ein Sprung.
- **Halstuch als steifer Block:** Enden und Knoten mit `block_setzen` führen, sonst kräuseln sie sich, wenn der Arm hochgeht.
- **Schatten an schräg gesehener Wand:** mit `breiter()` in die Breite ziehen und die Figur kleiner machen, sonst ist der Zylinder nicht zu erkennen.
- **5 Proben reichen:** nach dem Beruhigen kaum unruhiger als 7 (2,36 gegen 2,25), spart fast ein Drittel Rechenzeit.
- **Gegenstände mit echter Physik:** Münzen mit Starrkörpern (`muenzen.py`); der Ton nimmt die Aufschläge aus derselben Datei.
- **Schatten mit Eigenleben:** zweite Figur nur im Wandlicht. Wechsel (Zylinder wächst) nur am Schatten zeigen, der Mensch davor bleibt gewöhnlich.
- **Zwischenbilder:** nur für fast stehende Einstellungen (`halb0`, dann `zwischen.py`). An echten Bildern geprüft: bei gehenden Figuren und fallenden Dingen entstehen doppelte Laternen und zerrissene Säume, dort jedes Bild rechnen. `zwischen.py` warnt bei nassem Pflaster zu oft; dort vergrößert ansehen, meist sind die Zwischenbilder gut.
- **Ton:** feste Verstärkung statt `loudnorm`, sonst werden Pausen so laut wie die Stimme.
- **Bildausschnitt:** Schrift im Bild (Brief, Unterschrift) über y 800 legen, Untertitel liegen bei 1050 bis 1300.

## Was der Pestdoktor gelehrt hat (29.12.2026)
Wunsch des Nutzers: Figuren und Orte schlichter halten, nur die wichtigen Dinge ganz genau, dafür mehr Mühe in Schnitt und Spannung.
- **Maske statt Gesicht:** Haube (`haubenform`, Strahlen auf den Kopf, geglättet), Schnabel (`schnabelform`) und Hut sind starre Teile am Kopfknochen. Das kann nicht zerknittern und braucht keine Mimik; der schiefe Kopf wie bei einem Vogel reicht als Ausdruck.
- **Schulterkragen nicht an den Stoff kleben,** er zerknittert beim Drehen. Besser Ringe um den Hals mit weich verteilten Körpergewichten, die danach über den Mantel gehoben werden (`Doktor.gugel`).
- **Stock führt die Hand:** erst Lage des Stocks festlegen, daraus die Hand (`arm_am_stock`). Beim Gehen steht die Spitze fest auf dem Boden (`stockspitze`). Gemessen: Hand liegt überall 2,6 mm vor dem Holz.
- **Bettdecke als Höhenfläche** (`decke.py`) statt Stoffrechnung: Falten aus Wellen, Delle unter der Stockspitze, nichts kann durchstecken.
- **Tiere aus Abstandsfeldern** (`tiere.py`): Ratte mit Fell, Floh mit Panzerringen; beide lassen sich in jedem Film wieder benutzen. Flächen müssen nach außen zeigen (`aussen`), sonst wächst das Fell nach innen.
- **Eine Bewegung, mehrere Einstellungen:** `geht` liefert den Auftritt, die Stiefel neben der Ratte, den schwingenden Mantel und den Abgang. So gibt es 16 Einstellungen aus vier Stoffrechnungen.
- **Aufschneiden:** `aufschneiden()` macht ein Material auf der Kameraseite durchsichtig, der Rand glimmt. Gut, um Verstecktes zu zeigen.
- **Wichtiges über die Untertitel legen:** Sitzt das Tier am Boden, das ganze Bild mit `hoch=.2` nach oben schieben.
- **Todesschatten an schräger Wand:** eigenes Licht, in dem nur die Todesfigur steht, 1,65-mal breiter, 13 dm vor der Hauptfigur.

## Test „Schlichte Bühne“ (29.12.2026, `stilsuche/schlicht`)
Vorschlag des Nutzers: 3D-Figuren behalten, Orte viel schlichter, mehr Handlung, Dreiteiler zu je 30 bis 40 s. Noch nicht als neuer Stil beschlossen.
- Bühne: eine Hohlkehle in einer Farbe, ein harter Scheinwerfer, dazu nur die Dinge, die der Satz braucht (Tür, Ratte). Die Figur ist sofort zu erkennen.
- Gemessen je Bild (540 breit, ein Prozess auf 4 Kernen): Gasse 7,5 bis 9,9 s, Bühne mit gleichen Einstellungen 6,2 bis 8,6 s, Bühne mit 3 Proben und `denoising_prefilter='FAST'`, `denoising_quality='BALANCED'` 2,9 s. Der größte Gewinn kommt also vom Entrauschen und den Proben, nicht vom Weglassen; die ruhigen Flächen machen 3 Proben aber erst brauchbar. Flackern in Bewegung noch nicht geprüft.
