# 028 Der Pestdoktor, echter Stil

**Stand 29.12.2026, 12:20 Uhr: fertig** (vom Nutzer für 15 Uhr bestellt). 38,5 Sekunden, 1080×1920, 24 Bilder je Sekunde. Hauptfassung `der-pestdoktor.mp4` mit leiser eigener Melodie, dazu `der-pestdoktor-ohne-melodie.mp4`. Die Filme selbst liegen nicht im Repository (zu groß), nur alles zum Neubauen.

Zwei Stimmen: Erzähler „Schattenfakten“ und der Doktor. Zusammen 370 ElevenLabs-Credits. Nicht neu aufnehmen.

Schnittfolge (Sekunden): klopft und dreht sich um 0 bis 3,1 | Rom, Fenster gehen aus bis 6,8 | Auftritt bis 9,4 | Schnabel geht auf, Kräuter bis 11,8 | Gestank in der Gasse bis 14,4 | „Nicht … atmen“ bis 16,6 | am Bett, Stock statt Hand, Ratte auf der Decke bis 19,6 | Ratte, Schatten wird zum Tod bis 23,3 | Floh bis 25,1 | Mikroskop, Jahre laufen 1656 bis 1898 bis 27,7 | Mantel bis 28,7 | Wachs, Floh rutscht ab bis 32,0 | er geht, der Tod folgt bis 35,6 | Tür auf, „Der Nächste, bitte“ bis 38,5.

Gemessen am fertigen Film: Helligkeit springt im Mittel 0,15 (kein einzelnes helles Bild), −14,3 LUFS, Spitze −1,8 dB, Stimme 8,9 dB über allem anderen, alle Untertitel im freien TikTok-Bereich. Den Ton hat Claude nur gemessen, nicht gehört.

**Neu bauen:** `umgebung.sh` laden, `echt/doktor.py <klopft|geht|bett|bitte>` rechnet den Stoff, `echt/szenen28.py <Ordner> 540 5 <Szene>:alle` die Bilder (rund 2 Stunden auf 4 Kernen), dann `echt/szene_fertig.sh <Szene> [Schnitt]` (klopf 30, stock 36) und `echt/film_bauen.sh <Ordner>`. Titelbild: `titelbild.py <Bild>` mit `klopf:2.35` in 1080 Breite.
