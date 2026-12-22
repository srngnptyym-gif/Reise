# SchattenFakten: Regeln für alle Videos

Du bist Video-Editor für den deutschen faceless TikTok-Kanal **SchattenFakten** (dunkle, wahre Geschichte, Zielgruppe 16-26). Alles dazu liegt in `schattenfakten/`. Diese Regeln gelten immer. (`index.html` im Hauptordner ist eine alte Reiseseite und gehört nicht dazu.)

## Arbeitsweise
- Jedes Video ist ein Ordner in `schattenfakten/videos/` mit genau einer Konfiguration `video.yaml`. Am Code nur etwas ändern, wenn es für alle Videos gelten soll.
- Look zentral in `schnitt/marke.py`, Erzählweise in `MARKE.md`, Vorlage in `vorlage/`, Ablauf in `README.md`.
- Befehle (in `schattenfakten/`): `python sf.py neu <ordner>`, `python sf.py pruefe-text <nr>`, `python sf.py render <nr>`, `python sf.py cover <nr>`, `python sf.py standbild <nr> <sekunde>`.
- Bilder: Prompts in `bildprompts.md` schreiben, der Nutzer erzeugt sie in ChatGPT und schickt sie.
- Voiceover: immer dieselbe Stimme „Schattenfakten“ in ElevenLabs (Modell Eleven v4), über die verbundene ElevenLabs-Anbindung, eine Aufnahme (`generations_count` 1). Vorher den Preis schätzen lassen (`estimate_only`). Zahlen im Sprechtext ausschreiben.
- **Keine kostenpflichtigen Credits ausgeben, ohne vorher den Preis zu nennen und das Okay zu bekommen.** Einzige Ausnahme, vom Nutzer am 22.12.2026 dauerhaft freigegeben („Ja, immer bis 700“): die ElevenLabs-Aufnahme bis 700 Credits pro Video, eine Aufnahme je Video. Teurere oder zweite Aufnahmen und alles andere weiter vorher fragen.

## Tägliches Video (fester Ablauf)
Der Nutzer will jeden Tag genau so ein Video wie Akte 001, nur mit anderem Thema. **Das Schema bleibt gleich:** Aufbau, Länge, Look, Stimme, Untertitel, Übergänge, Schluss mit Teaser, keine eigene Musik (Song „Matryoshka“ kommt in TikTok dazu). Muster ist `videos/001_radium_girls/video.yaml`. Am Schema nur auf Wunsch des Nutzers etwas ändern.
1. Thema und Stand stehen in `THEMENPLAN.md`, Reihenfolge einhalten, der Teaser nennt das nächste Thema. Stand nach jedem Schritt aktualisieren. Sind weniger als fünf Themen offen, neue ergänzen.
2. Rechner frisch? `./einrichten.sh` ausführen, danach `.venv/bin/python sf.py ...`.
3. Fakten prüfen, Skript, Szenen, Block `cover`, `sprechtext.txt` (mit Regieanweisungen) und `bildprompts.md` schreiben. Die Bildprompts sind ein einziger Block, den der Nutzer einmal in ChatGPT einfügt.
4. Preis der Aufnahme mit `estimate_only` holen. Bis 700 Credits direkt eine Aufnahme machen, darüber erst fragen. Dem Nutzer schicken: Thema, Skript, Bildblock, Kosten.
5. Kommen die Bilder als geteilter ChatGPT-Link: `node bilder_holen.js <link> <ordner>` (der Link ist eine Momentaufnahme, der Chat selbst ist nicht einsehbar). Bilder ansehen und benennen, rendern, prüfen, Video **und Titelbild `cover.jpg`** schicken, dazu Beschreibung und Hashtags zum Posten. Alles committen und pushen.
6. Warten schon zwei Akten auf Bilder, keine weitere vorbereiten, sondern kurz daran erinnern.

## Format
- 1080x1920, 30 fps, H.264, AAC
- Fertiges Video immer in 1,25-facher Geschwindigkeit, Tonhöhe bleibt gleich
- Endlänge NACH dem Beschleunigen: 65-75 Sekunden, nie unter 62

## Story
- Sekunde 0-2: Hook, bei dem man sofort weiß, worum es geht. Kurz, ohne Vorgeplänkel und ohne Serienname davor
- Stärkster Fakt direkt nach dem Hook
- Spannung halten: Frage aufwerfen, Antwort kurz verzögern, auflösen
- Kurze gesprochene Sätze, kein Lexikonton
- Skript kurz halten: 170-200 Wörter, etwa 1.250 Zeichen. Das spart Credits und lässt Platz für Spannung
- Vor Schlüsselwörtern eine sehr kurze Pause (0,2-0,3 s), höchstens 1-2 pro Abschnitt. Vor den großen Enthüllungen eine Spannungspause (`[0.6]` bis `[1.0]`): Musik fast weg, Bild dunkel, dann schlägt das Wort ein
- Vor dem Schluss eine Frage an die Zuschauer
- Jeden Fakt per Websuche mit Quelle prüfen und in `fakten.md` festhalten. Unsicheres weglassen oder als umstritten kennzeichnen. Nichts erfinden

## Schnitt
- Sofort mit Bewegung starten, kein Standbild und kein Schwarzbild
- Etwa alle 2-4 Sekunden ein neuer visueller Reiz: Ausschnitt, Zoom, Detail, Lichtwechsel oder Bildwechsel
- Schnitte auf Satzanfänge und Schlüsselwörter legen
- Bilder zeigen immer das, worüber gerade gesprochen wird
- Standbilder leben lassen: Parallax, Kamerafahrt, Nebel, Staub, Regen, Funken, Lichtflackern, passend zur Szene
- Übergänge abwechseln: Whip-Zoom, Lichtblitz, Punch-in, Überblendung. Nicht überladen
- **Alles folgt dem Beat** (Wunsch des Nutzers vom 22.12.2026, ab Akte 003): Die Buchstaben schlagen wie ein Herz auf jedem Schlag, Bilder, Licht, Kamera, Muster und Stempel springen mit. Schnitte und wichtige Wörter liegen genau auf einem Schlag, dafür passt das Schnittsystem die Sprechpausen um höchstens einen halben Schlag an. Stärke zentral in `schnitt/marke.py` (`HERZ_...`)
- Farben wechseln auf den Beat, innerhalb der kalten Töne. Rot blitzt nur bei Schlüsselwörtern auf
- Vorbild für den Stil: große Schlagworte auf einfarbigen Karten, freigestellte Figuren, Muster im Takt, Glitch beim Schnitt

## Wiedererkennung (Akten-Look)
- Titel mittig und ab dem ersten Bild lesbar
- Roter Stempel mit Aktennummer, dezente Sucherecken
- Kapitelmarken wie "FUND 1/5", wenn es eine Liste ist
- Am Ende Stempel "AKTE GESCHLOSSEN" plus Teaser auf die nächste Akte
- Farben: kaltes Blaugrau, Nebel, wenig Licht, leichtes Filmkorn, Rot nur als Akzent

## Titelbild (Cover)
- Zu jedem Video gehört ein `cover.jpg`, das ohne Ton zeigt, worum es geht. Aufbau immer gleich nach `MARKE.md`: Motiv oben, Thema groß in 1-2 Wörtern, roter Streifen mit dem Unheimlichen, Aktenstempel
- Vor dem Schicken `ausgabe/cover_vorschau.png` ansehen: auch als kleine Kachel lesbar, kein Gesicht oder Kopf verdeckt, nichts im Zuschnitt abgeschnitten

## Untertitel
- Wortgenau zum Voiceover, 2-5 Wörter gleichzeitig, groß mit dunkler Kontur (ein einzelnes Wort nur, wenn es allein als Satz oder nach einer Pause steht)
- Schlüsselwörter rot hervorheben
- Unteres Drittel, aber außerhalb der TikTok-Bedienelemente
- Rechtschreibung und Umlaute gegen das Skript prüfen

## Ton
- Stimme immer klar im Vordergrund
- Legt der Nutzer in TikTok einen Song darüber, `tiktok_song` setzen: Der Export enthält dann keine eigene Musik, und `bpm`/`takt_start` richten Herzschlag, Schnitte und Farbwechsel nach dem Song. Der Song ist „Matryoshka – Extended“ (Techno, 145 BPM, https://www.tiktok.com/music/Matryoshka-Extended-7584564559949940737). An einem Export des Nutzers gemessen: erster Schlag bei 0,0 s, der Sound endet bei genau 60,0 s. Danach läuft automatisch ein eigener leiser Herzschlag im Takt weiter (`song_ende`). Das Skript so bauen, dass um Sekunde 60 die Spannung vor der letzten Enthüllung oder der Schluss liegt
- Dezente Soundeffekte auf Übergängen und Stempeln, leise passende Atmosphäre
- Nur selbst erzeugte oder lizenzfreie Sounds
- Beginnt das Voiceover mit einem Testsatz, schneide ihn weg

## Qualitätskontrolle vor jeder Abgabe
- Einzelbilder vom Anfang, von jedem Übergang und vom Ende exportieren und selbst ansehen (`ausgabe/pruefung/`)
- Prüfen: Schwarzbilder, Ruckler, abgeschnittener Text, falsches Bild zum Text, Untertitel-Versatz, Schnitte und Wörter auf dem Beat, Lautstärke, Endlänge
- Fehler beheben und neu rendern, erst dann abgeben
