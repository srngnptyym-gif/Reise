# Schattenfakten: 3D-Baukasten

Du bist Claude und hilfst dem Besitzer des TikTok-Kanals **Schattenfakten**. In diesem Paket steckt alles, womit die letzten beiden 3D-Filme (Titanic und Rasputin) entstanden sind: Figuren, Kulissen, Gegenstände, Kamera, Licht, Untertitel, Ton. Damit baust du neue Filme im selben Stil.

**Lies zuerst `BAUPLAN.md`.** Dort stehen Aufbau, Humor, Sprache, Erkennungszeichen und Grenzen des Kanals. Diese Datei hier erklärt nur die Technik.
**Schau dir dann die Bilder in `bilder/` an**, bevor du etwas baust: `figuren.jpg`, `dinge_und_kulissen.jpg`, `modelle_3d.jpg`, `vorbild_titanic.jpg`, `vorbild_rasputin.jpg`.

Mit dem Nutzer sprichst du Deutsch: kurz, fürs Handy, ohne Fachwörter.

## 1. Was liegt wo

| Ordner | Inhalt |
|---|---|
| `bilder/` | Zeichnungen: alle Figuren, Gesichter, Gegenstände, Kulissen, dazu Bilder aus beiden Filmen |
| `modelle/` | 41 echte 3D-Dateien (`.glb`) für Blender, Unity oder jede 3D-Ansicht. Für neue Filme brauchst du sie **nicht**, der Film baut die Figuren direkt aus `src/` |
| `src/` | der Baukasten: `core.js` (Bild, Licht, Formen, Schrift), `chars.js` (Figuren), `cast.js` (fertige Rollen), `sets.js` (Meer, Schiffe, Funkraum), `sets2.js` (Palast, Keller, Gericht, Kino, Gegenstände), `helfer.js` (Einstellungen, Titel, Schilder, Wackeln), `overlay.js` (Untertitel, Schilder oben, Übergänge), `tl.js` (Wortzeiten) |
| `filme/vorlage/` | kleiner Film mit 5 Einstellungen, gut kommentiert. **Hier anfangen** |
| `filme/rasputin/` | der ganze Film, 40 s, 29 Einstellungen, mit Stimmen, Melodie und Geräuschen. Das beste Muster |
| `filme/titanic/` | der ganze Film, 69 s, 35 Einstellungen, nur Bild. Muster für Meer, Schiffe, Rauch, Funkraum |
| `filme/modellbogen/` | erzeugt die Bögen in `bilder/` |
| `werkzeuge/` | bauen, Probebilder, rendern, prüfen, Stimme schneiden, Ton mischen, ausgeben |
| `schrift/` | Barlow Condensed (freie Lizenz, siehe `schrift/OFL.txt`) |

## 2. Einrichten

Gebraucht werden Node ab 18, Playwright mit Chromium, ffmpeg und Python mit `numpy scipy soundfile pillow`. Eine Grafikkarte ist nicht nötig.

```bash
node werkzeuge/bauen.js vorlage                                # geht auf Linux (x64) sofort, node_modules liegt bei
npm install                                                    # nur falls bauen.js nicht läuft
npm i -g playwright && npx playwright install chromium         # nur falls Playwright fehlt
pip install numpy scipy soundfile pillow                       # nur falls etwas fehlt
```

Selbsttest: `werkzeuge/bogen.sh vorlage 300 /tmp/test 1.2 4.4 5.7 7.4 9.7`, dann `/tmp/test/alle.jpg` ansehen. Es muss aussehen wie `bilder/vorlage.jpg`.

Wenn du keine Programme ausführen kannst (reiner Chat), sag das dem Nutzer ehrlich. Dann kannst du Drehbuch, Stimmen und Zeiten liefern, und den Film baut ein Claude mit Programmumgebung (zum Beispiel Claude Code).

## 3. So entsteht ein neuer Film

1. **Thema und Drehbuch** nach `BAUPLAN.md`: Satz, Bild, was passiert. Fakten mit Quelle prüfen. Auf ein Ja warten.
2. **Film anlegen:** `werkzeuge/neuer_film.sh meinfilm`, Sätze in `filme/meinfilm/text.txt` eintragen (`N:` Erzähler, `F:` Figur).
3. **Schon ohne Stimme bauen:** `python3 werkzeuge/zeiten_schaetzen.py meinfilm 40` schreibt geschätzte Wortzeiten in `tl.json`.
4. **Stimmen** mit ElevenLabs aufnehmen (Abschnitt 4). Danach ersetzt `stimme.py` die geschätzten Zeiten durch echte. Weil alles an `W(satz,wort)` hängt, rutscht der ganze Film von selbst an die richtige Stelle.
5. **Einstellungen bauen** in `filme/meinfilm/film.js` (Abschnitt 5). Nach jeder Änderung: `node werkzeuge/bauen.js meinfilm`, dann Probebilder.
6. **Dem Nutzer wenige Probebilder zeigen**, erst nach dem Ja alles fertig machen.
7. **Ton:** `ton/melodie.py` und `ton/geraeusche.py` schreiben, dann `werkzeuge/ton.sh meinfilm`.
8. **Klein rendern und prüfen:** `node werkzeuge/rendern.js meinfilm 270 /tmp/klein` und `python3 werkzeuge/pruefen.py /tmp/klein`.
9. **Groß rendern:** `node werkzeuge/rendern.js meinfilm 1080 /tmp/gross` im Hintergrund. Mit 4 Kernen dauerten 40 Sekunden Film rund 16 Minuten. Nach einem Abbruch denselben Befehl noch einmal starten, er macht weiter. Einzelne Einstellungen neu: betroffene Bilder löschen, dann `NUR=7,8 node werkzeuge/rendern.js …`
10. **Ausgeben:** `werkzeuge/ausgeben.sh meinfilm /tmp/gross ziel/Meinfilm` macht die zwei Fassungen mit und ohne Melodie.
11. **Titelbild:** `node werkzeuge/bild.js meinfilm 1080 ziel titelbild` (Szene `EXTRA.titelbild` im Film).

Liste aller Einstellungen mit Zeiten: `node werkzeuge/bild.js meinfilm liste`. Einzelbild: `node werkzeuge/bild.js meinfilm 540 /tmp/b 12.4 s7@.5`. `s7@.5` heißt Einstellung 7, Mitte. Viele auf einmal: `werkzeuge/bogen.sh`.

## 4. Stimmen

Erzähler ist die Stimme „Schattenfakten“ (siehe `BAUPLAN.md`). Aufnahme in **Tempo 1,0**, das Tempo 1,14 macht `stimme.py`. Kosten vorher nennen, nur eine Aufnahme. Je Sprecher eine Datei, am besten mit Zeitangaben anfordern. Gibt die Verbindung keine Zeiten zurück, die fertige Aufnahme durch die Spracherkennung von ElevenLabs schicken, die liefert Wörter mit Zeiten.

In `filme/meinfilm/ton/` liegen dann:
- die Aufnahmen, zum Beispiel `erzaehler.mp3`
- `zeiten.json`: `{"erzaehler":[{"wort":"Rasputins","von":0.0,"bis":0.71}, …]}`. Aus den Antworten von ElevenLabs macht das `python3 werkzeuge/zeiten_aus_elevenlabs.py meinfilm erzaehler=antwort.json`
- `plan.json` (Muster in `filme/rasputin/ton/`): Gesamtlänge, Tempo, Sprecher und `saetze` als `["erzaehler", Anzahl Wörter, {"pause": 0.5}]`. Sätze ohne `pause` bekommen eine Pause, die sich so anpasst, dass die Gesamtlänge genau stimmt. Vor einer Pointe eine feste Pause von 0,3 bis 0,5 s setzen, nach dem letzten Wort rund 0,9 s

`python3 werkzeuge/stimme.py meinfilm` schneidet zu, kürzt Pausen und schreibt `ton/stimme.wav` und `tl.json`. Die Endzeiten in `zeiten.json` dürfen ungenau sein, geschnitten wird nach dem echten Ton.

## 5. Eine Einstellung bauen

```js
shot('kuchen', ()=>W(3,0)-.1, S=>{                 // Name, Anfang (Sekunde), Szene. Ende = Anfang der nächsten
  cellarL(S); const o=cellar(S);                   // Licht, Kulisse
  const c=seat(S.scene, FE(), 300, 470, .95, -.4); // Figur: Hals bei x 300, y 470, Größe, Tiefe
  return (t,l,k)=>{                                // für jedes Bild: t Sekunde im Film, l Sekunde in der Einstellung, k 0 bis 1
    orb(S,{ax:lerp(-.12,.05,k), ay:.03, zoom:lerp(1,1.1,k)}); o.upd(t); sit(c,t);
    c.setArm('L',SHL,[-2.5,-2,.7],[-1.6,-2.8,1.8]);
    c.head.rotation.set(0,.1*Math.sin(t*2),0);
    c.setFace({lid:-.4,brow:.1,mouth:'smile',blink:c.live(t,.5)});
  }});
```

**Maße.** Das Bild ist 600 breit und 1067 hoch gedacht. `Q(x,y,z)` macht daraus einen Punkt im Raum, z zeigt zum Zuschauer. Bei z = 0 ist 1 Bildpunkt = 0,018 Einheiten. Mal 1,8 ergibt die echten 1080 × 1920.
**Freier Bereich** (wegen der TikTok-Knöpfe), in 600er-Maß: Wichtiges zwischen y 150 und 750, nicht rechts von x 508. Untertitel liegen bei y 585 bis 745, dort nichts Wichtiges hinstellen. Schilder oben liegen bei y 107, Köpfe also ab etwa y 135.

**Zeit.** `W(satz,wort)` Anfang, `WE(satz,wort)` Ende eines Wortes, gezählt ab 0, `-1` ist das letzte. `TOT()` Gesamtlänge, `say(satz,t)` Mundöffnung nach Lautstärke.
**Verläufe.** `ss(a,b,t)` weich von 0 nach 1, `lerp(a,b,k)`, `outBack(k)` mit Überschwung, `pop(t,start,dauer)` Aufploppen, `clamp(k)`, `noise(x,y)` ruhiges Zittern.
**Kamera.** `orb(S,{ax,ay,zoom,roll,tx,ty})` kreist um die Bildmitte. In jeder Einstellung bewegen: ax um 0,15 bis 0,25, zoom um 0,05 bis 0,15.
**Bild am Schluss.** `S.post.sat` (0 = schwarzweiß), `S.post.red` (Rot bleibt trotzdem), `S.post.film` (alter Film), `S.post.vig`, `S.post.expo`, `S.post.tint`, `S.post.end` (0 bis 1 nach Schwarz).

### Figuren (`cast.js`)
`FE` Fürst, `RA` Rasputin, `IR` Fürstin, `ZA` Zar, `AN` Anwalt, `RI` Richter, `BU` Butler, `ST` Studiochef, `FU` Funker, `F2` zweiter Funker, `RE` Reeder, `KA` Kapitän, `LA` und `LB` Ausguck, dazu `extra(0)` bis `extra(4)` Statisten aus `helfer.js`. Aufruf `FE()`, mit Beinen `FE({long:1})`. Jede Rolle lässt sich abwandeln: `FE({color:'#7a1f1f',hair:'wave'})`.

**Neue Figur:** `makeChar({…})` aus `chars.js`:
- Kleidung `outfit`: `uniform suit tux robe gown dress`, Farben `color dark lapel armD legs`, `tie`, `bowC`, `trim`, `belt`, `epau`, `sash`, `medals`, `cross`, `cuff`
- Haare `hair`: `part slick fringe center wave bald short crop`, `hairC`, `curls:1`, `long2:1`, `wig:1` (Anwalt) oder `2` (Richter)
- Gesicht: `skin`, `noseS:[b,h,t]`, `noseC`, `beard:1` mit `beardC`, `beardL`, `moust` `handlebar` oder `bushy`, `moustC`, `glasses` `gold` oder `dark`, `lash:1`, `lipC`, `earr`, `iris`, `browC`, `browT`, `blush`
- Kopf: `hat` `captain` oder `cap`, `phones:1`

Jede Figur soll man sofort an Farbe, Kleidung und einem Gegenstand erkennen.

**Arme:** `c.setArm('L', SHL, ellbogen, hand, {hr:[x,y,z]})`. Maße im Körper der Figur: Hals = 0/0/0, Kopf bis +4,4, Hüfte etwa −3,4, z nach vorn. Ellbogen meist um `[∓2.5,-2,.7]`. Hand an einen Punkt im Raum legen: `armW(c,'R',SHR,ellbogen,punkt)`.
**Gesicht:** `c.setFace({…})`

| Wert | Bedeutung |
|---|---|
| `lid` | Lider: −1 aufgerissen, −.4 normal, 0 überheblich, .3 fast zu |
| `tilt` | Lidneigung: minus wütend, plus herablassend |
| `brow`, `lift`, `thick` | Brauen: minus böse, plus traurig; Höhe; Dicke |
| `gx`, `gy` | Blickrichtung −1 bis 1 |
| `mouth` | `flat smile smirk frown sad open` |
| `open`, `mw`, `my` | Mundöffnung 0 bis 1, Breite um .35, Höhe |
| `blink` | `c.live(t,zufallszahl)` blinzelt von selbst |

Acht fertige Gesichter stehen in `filme/modellbogen/film.js` (Liste `GES`) und auf `bilder/figuren.jpg`.

### Kulissen und Gegenstände
Drei Sorten, bitte nicht verwechseln:
1. **bekommt `S.scene`** und stellt sich selbst hin: `panelWall stoneWall arch shelves desk cloth witnessBox palace lamp room nest sky sea snow papers rays equalizer`
2. **bekommt `S`:** `studio roomK cellarL cellar spot label titles confetti wallShadow orb shake`
3. **gibt ein Teil zurück**, das du selbst setzt mit `S.scene.add(teil)` und `teil.position.copy(Q(x,y,z))`: `curtain seatBack smoke waves titanic californian berg floe shard` und alle Gegenstände

Hat ein Teil `.upd`, in jedem Bild `teil.upd(…)` aufrufen. Welche Werte hineinkommen, zeigen die beiden fertigen Filme (nach dem Namen suchen).

- **Drinnen:** `panelWall` Holzwand mit Tapete, `stoneWall` und `arch` Gewölbe, `shelves` Bücherwand, `curtain` Vorhang, `seatBack` Kinosessel, `desk(S.scene,y)` Tisch, `cloth(S.scene,y)` Tischtuch, `witnessBox` Zeugenstand, `room` Funkraum, `cellar(S)` ganzer Keller mit Leuchtern
- **Draußen:** `palace lamp sky sea snow smoke berg floe shard titanic californian`, `nest` Ausguck. Kamera übers Wasser `seaCam(S.cam,{…})`, Platz auf dem Wasser `seaPos(x,y,…)`. Muster: `filme/titanic/film.js`
- **Gegenstände:** `tart plate stand pistol vial samovar candle sconce book popcorn kernel phone clock porthole gauge key bell`
- **Schrift im Bild:** `flipSign(vorn,hinten)` Wendeschild, `note([[text,y,größe],…],{head})` Zettel, `stamp(text,breite)` Stempel, `label(S,name,zusatz)` Namensschild, `card` Karte, `markX` rotes Kreuz, `text3D` freie Buchstaben
- **Hintergrund:** `rays(S.scene,{c1,c2})` Strahlen, `equalizer`, `waves` Funkwellen, `confetti`, `spot` Lichtfleck
- **Schatten, der die Wahrheit zeigt:** `wallShadow(S,{…})` zeigt den Schatten einer *zweiten*, unsichtbaren Figur mit anderer Haltung. Muster: `court1` in `filme/rasputin/film.js`
- **Licht:** `studio(S,{key,fill,rim,kc,fc,gc,env})`, fertig gemischt `roomK(S)` (warmer Raum), `cellarL(S)` (Keller)
- **Eigene Teile:** `M(form, material, ort)`, Formen `rbox cyl sph caps tube loft`, `mat(farbe,{r,m,e,ei,cloth})`, `goldM()`, `wood()`, `glow()`. Runde Kanten, matte Flächen, kräftige Farben

### Titel, Schilder, Untertitel, Übergänge
- `titles(S,[{s:'TEXT',y:103,fit:420},{s:'WAHRE GESCHICHTE',y:163,fit:330,color:TR}])` für die ersten 3 Sekunden
- `PILLS=[P('einstellung','LINKS','RECHTS')]` zweiteiliges Schild oben. Texte dürfen Funktionen von t sein (laufender Zähler)
- `CAPS=autoCaps([Schlüsselwörter],{Zahlwort:'Ziffer'})` baut die Untertitel aus den Wortzeiten. Höchstens zwei Zeilen, Schlüsselwörter groß und rot. Von Hand geht es auch, siehe Rasputin: `[satz,[[wort,'TEXT',1]],[zweite Zeile]]`
- `CUTS=()=>[['whip',at('name')],…]`: `whip` Schwenk, `flash` Blitz, `fade` über Schwarz. Alles andere harter Schnitt. Nicht zu viele

## 6. Ton
`klang.py` erzeugt alles selbst, es gibt keine fremden Aufnahmen und damit keine Rechteprobleme.
- **Melodie:** `piano celesta pizz strings`, dazu `hall` und `reverb`. Für jeden Film eine **neue** eigene Melodie, die zum Thema passt. Taktlänge so wählen, dass wichtige Schnitte auf einen Takt fallen
- **Geräusche:** `sweep thump stamp click paper pop ting rumble swish crowd clap wind projector`, mit `room()` klingt es nach Raum. Zeiten immer über `W(satz,wort)` oder die Einstellung
- `mischen.py` bringt alles auf −14 LUFS, senkt die Melodie beim Sprechen und zeigt für jedes Wort den Abstand zu allem anderen
- **Erzählerfilme: in `ton/einstellungen.sh` `export SENKEN_HALTEN=1.1` setzen.** Sonst springen Musik und Geräusche in jeder kurzen Sprechpause hoch, der Nutzer hörte das als Stottern (035 Mauerfall). Stimme nicht mit `atempo` schneller machen, siehe `filme/035_mauerfall_tor/STAND.md`

## 7. Lehren aus den letzten Filmen
- Der Titel muss fast 3 Sekunden stehen. Liegt der erste Schnitt früher, lieber eine durchgehende Kamerafahrt daraus machen.
- Zoomt die Kamera nah heran, verschwinden Titel hinter der Szene. Abhilfe: `S.hudk=.6`. Titel sollen keinen Schatten werfen (`castShadow=false`).
- Fliegt ein Stempel dicht an einem Licht vorbei, blitzt ein Bild lang alles weiß. Stempel nah an der Fläche starten und nur über die Größe einfliegen lassen.
- Geworfenes (Popcorn, Geld) darf nie Gesichter verdecken: tief oder seitlich werfen.
- Das untere Bilddrittel nicht leer lassen: Tisch, Beine, Boden, Vorhang.
- Bodenflächen nicht vor Geländer oder Möbel ragen lassen.
- Matte Flächen und runde Kanten, sonst flimmern helle Kanten bei Bewegung.
- `pruefen.py` meldet Aufblitzen auch bei gewolltem Wackeln (`shake`). Solche Stellen kurz ansehen, dann ist es gut.
- Nach dem Rendern immer Bilder aus dem ganzen Film ansehen, nicht nur Zahlen prüfen.
- Kein Blut, keine Verletzungen, keine verbotenen Zeichen, kein Kanalname auf dem Titelbild.

## 8. Eigene Modelle ausgeben
Neue Figur in `src/modelle.js` eintragen, dann `node werkzeuge/modelle_ausgeben.js figur_neu`. Die `.glb`-Dateien haben eine feste Haltung und kein bewegliches Skelett. Kerzenschein und ähnliche Lichteffekte fehlen darin.
