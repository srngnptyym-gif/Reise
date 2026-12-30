# Ritterfilm: Richard III., Bosworth 22. August 1485 (ersetzt den alten Entwurf mit Dies irae)

Bestellt für den 26.12.2026, 8:00 Uhr. Extrem ernst und schlimm, Ritter mit Pferd und Lanze, Musik läuft die ganze Zeit, Bass bei etwa Sekunde 5. Figuren im Look der Vorbilder (gemeinsam/puppen.js), eigene Figuren.
**Zwei Versionen liefern: mit Musik (uhrwerk.py) und ohne Musik (Stimme und Geräusche).** Der Nutzer nimmt die Version ohne Musik und legt auf TikTok den Sound „Radium Girls“ darüber. Deshalb Schnitte genau auf 136 BPM ab 0 s, Drop auf Schlag 12 (5,29 s), Länge 67,06 s.

Fertig: Stimme (53 Credits, nicht noch einmal aufnehmen), js/zeit.js, js/orte.js (Schauplätze, Teilchen, Mitkämpfer), "stil": 2 in film.js (weiche Überblendung `ein: 'weich'`, Zählwerk-Jahr, kleinere Untertitel; SATZENDE = Filmzeit, bis wann der gesprochene Satz steht).
Offen: js/szenen.js (`akt(Schläge, {...}, Bild)` ab 0, `fest` nicht nötig), titelbild.js (ohne Kanalname), klang_szenen.py, Rendern, Prüfen, fakten.md, beschreibung.txt, titel.txt.

SATZBILD: `=!*1485*|griff dieser|König an.` und `Sie schlugen ihm den|!^Schädel^|ein.` Stimme 0,03–2,54 und 2,94–4,43 s, Satzende bei Schlag 10,5.

| Schläge | Untertitel | Bilder |
|---|---|---|
| 0–12 | (Stimme) | 0 König von vorn mit Lanze und gekröntem Helm, galoppiert auf uns zu; 2,5 von der Seite; 4,5 zwei Reiter prallen mit Lanzen zusammen; 6,5 Waffen über dem Kopf des Königs; 8,5 Schädel glüht rot; 10,5 leise: Krone fällt durchs Dunkel |
| 12–16 | keiner | Krone landet auf vier Schilden 1 4 8 5, leuchten auf den Schlägen, „BOSWORTH, ENGLAND“ |
| 16–24 | *Richard III.* war seit zwei Jahren, König von England. | Halle, König mit Krone; Hände setzen die Krone auf |
| 24–31 | *Henry Tudor* wollte ihm, den Thron nehmen. | Tudor an der Küste mit Schiff; beide Köpfe, Krone in der Mitte |
| 31–38 | Dann sah Richard ihn, fast *allein* auf dem Feld. | König späht vom Hügel; Tudor klein in der Ferne |
| 38–45 | Er senkte die *Lanze*, und ritt los. | Visier klappt zu; Galopp |
| 45–52 | Den Bannerträger, ^tötete^ er sofort. | Lanze auf Bannerträger zu; Banner fällt in den Schlamm |
| 52–59 | Einen *riesigen* Ritter, warf er vom Pferd. | Riese vor dem König; Riese fällt, Splitter |
| 59–66 | Nur noch ein paar *Meter*, bis zum Sieg. | König schlägt sich durch; Tudor erschrickt |
| 66–71 | Ein drittes Heer hatte, bis dahin nur *zugesehen*. | rote Reihen auf dem Hügel (Stanley) |
| 71–76 | Jetzt griff es an., Und zwar ^Richard.^ | rote Reiter auf uns zu; König dreht den Kopf |
| 76–80 | Sein Pferd versank, im *Schlamm*. | Pferd sinkt ein (Musikpause) |
| 80–87 | Man bot ihm ein Pferd zur *Flucht*., Er lehnte ab. | Knappe mit Pferd; König schüttelt den Kopf |
| 87–94 | Zu Fuß kämpfte er weiter, ^bis zum Schluss.^ | Schwertkampf gegen drei; Schattenrisse vor Abendhimmel |
| 94–100 | Dann verlor er, seinen *Helm*. | Helm fliegt weg; Helm und Krone im Schlamm |
| 100–112 | Neun Hiebe trafen, seinen ^Schädel^. | Röntgenbild, je Schlag eine leuchtende Linie, 9 Stück, große Zahl |
| 112–120 | Der letzte König Englands, der in einer *Schlacht* fiel. | leise: Schwert und Schild auf leerem Feld; Krone im Dornbusch |
| 120–127 | Danach war sein Grab, *500 Jahre* verschollen. | Mönche an der Grabplatte; Jahre laufen 1485 bis 2012 |
| 127–135 | Bis man 2012 einen, *Parkplatz* aufriss. | Bagger auf dem Parkplatz; Graben mit Gerippe, krumme Wirbelsäule |
| 135–144 | Fast genau über ihm stand, ein *R* auf dem Boden. | weißes R auf Asphalt; Querschnitt: R oben, Gerippe unten |
| 144–152 | Seine Knochen zeigen bis heute, ^jeden Hieb^. | Schädel im Labor; Schädel geht in das Gesicht des Königs über (Anschluss an Bild 0) |

Kein Blut, keine gezeigten Wunden, höchstens drei Helligkeitswechsel je Sekunde.

Vor dem Fertigstellen kurz prüfen: gekrönt 6. Juli 1483, letzter englischer König, der in einer Schlacht fiel, Stanley (hielt sich zurück, griff dann Richard an), Pferd im Sumpf (Molinet), Cheyne „riesig“.
Schon geprüft: 11 Wunden, davon 9 am Schädel, Helm verloren oder abgenommen, zwei wohl tödliche Hiebe unten am Schädel ([National Geographic](https://www.nationalgeographic.com/animals/article/140917-richard-cause-death-helmet-forensic-science), [Smithsonian](https://www.smithsonianmag.com/smart-news/richard-iii-suffered-severe-head-wounds-battle-180952736/)); Bannerträger William Brandon getötet, John Cheyne vom Pferd geworfen, bis auf wenige Meter an Tudor heran ([Bosworth](https://www.wikipedia.org/wiki/Bosworth_Field), [World History](https://www.worldhistory.org/Battle_of_Bosworth/)); Pferd zur Flucht abgelehnt laut Vergil, der 20 Jahre später schrieb ([LEMDO](https://lemdo.uvic.ca/qme/emdTTR3_Vergil.html)); gefunden 2012 unter einem Parkplatz in Leicester, das „R“ stand fast genau darüber ([Universität Leicester](https://le.ac.uk/richard-iii/grey-friars), [ITV](https://itv.com/news/central/2022-08-24/richard-iii-10-years-since-leicester-car-park-historic-discovery)).
