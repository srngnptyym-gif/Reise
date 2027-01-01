# 035 Mauerfall mit Erzähler und Gittertor (zweite Fassung von 034)

**Warum:** Der Nutzer fand die fast stumme Fassung nicht gut: „Ne das ist nicht gut mit wenig Stimme … mehr erzählt … spannender Aufbau … es droht dass das Tor kaputt geht“ (01.01.2027). Drehbuch: `DREHBUCH.md`, freigegeben mit „Ja“ (813 Credits). Text zum Posten: `beschreibung.txt`.

**Lehre:** Fast stumm kommt bei ihm nicht an. Erzähler, langsam steigende Gefahr (Anzeige SCHRAUBEN 4, 3, 2, 1) und eine klare Wahl A oder B.

**Stimmen (nicht neu aufnehmen):** `ton/erzaehler.mp3` (787 Credits), `ton/angst.mp3` (26), dazu `chef.mp3` und `menge.mp3` aus 034.

**Film:** 59,3 Sekunden, 17 Einstellungen. Schattenmann: Sekunde 16 bis 19 in der Gasse hinter dem Tor, blinzelt einmal. Festes Lichtaus am Schluss.

**Aufbau:** `ton/plan.py` (Sätze, Pausen, Schnitt), `bau35.py` (lädt `bau34` und `szenen34`; `Tor`, `Regen`, `nebel`, `Turm`, `fernseher`, `Zulauf` = Menge, die nach und nach ankommt, `druckkurve` = Druck über den ganzen Film), `szenen35.py`, `auflagen.js`, `worte.py`, `spuren.py`, `film35.js`, Ton in `ton/`. Neu bauen wie in `../034_mauerfall/STAND.md`, mit `bogen35.sh`, `szenen35.py`, `ton/ton35.sh`.

**Geprüft (01.01.2027):** 1423 Bilder, Sprünge nur an Schnitten und Stößen, doppelte Bilder nur im Lichtaus, -14,0 LUFS mit und ohne Musik, Spitze -0,9/-0,8 dB, Spracherkennung versteht Erzähler und Chef. Nicht geprüft: selbst gehört hat den Ton niemand außer dem Nutzer. Fakten nur über Websuche.

**Lehre:** In `strom` liefen zwei Läufer durcheinander hindurch (22 und 25). Vor dem Rechnen Abstände der Läufer durchrechnen (unter 1,9 dm nahe an der Kamera = einen ausblenden).

**„Manchmal stottert der Ton“ (Nutzer, 01.01.2027):** Zwei Ursachen behoben. 1. Musik und Geräusche wurden beim Sprechen 14 bis 24 dB leiser und sprangen in jeder kurzen Pause wieder hoch (72 Wechsel, jetzt 3): `SENKEN_HALTEN=1.1` in `ton/einstellungen.sh`. 2. `atempo` ließ die Stimme zittern: `ton/erzaehler_schnell.flac` ist jetzt grundfrequenztreu beschleunigt (praat-parselmouth, overlap-add). Dazu Knarzen weicher. Ob es für ihn weg ist, muss er bestätigen.
