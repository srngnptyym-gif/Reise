# Stand: Radium Girls in 3D (vom Nutzer bestellt 27.12.2026, 23:20, für 28.12. 8:00)
Wunsch: beste, realistischste Animation, darf nicht komisch aussehen, 30 bis 40 s, durchgehend gesprochen (max. 1000 Credits), Falten und Poren in die Gesichter. Nutzung läuft vielleicht aus, füllt sich 28.12. 16:00 auf.
Plan (Bilder): 1 Gesicht leuchtet im Dunkeln, 2 näher, Lächeln weg, 3 Uhr mit Pinsel (Makro), 4 Licht aus, Uhren leuchten, 5 Pinsel an den Lippen (Makro), 6 Farbtopf, 7 Zähne angemalt, 8 Knochen glühen in ihr, 9 Bleibehälter mit Zange, 10 fünf Frauen von hinten vor dem Gerichtsfenster, 11 Grab bei Nacht mit grünem Schein.
Bauteile: ../../drei_d/{mensch,frau}.py (Umgebung: Scratchpad b3d/env, MakeHuman-Klon /home/user/makehumancommunity/makehuman, beides nur im Container; neu: pip install bpy==5.3.1 scikit-image fonttools)
Schritte: alle erledigt, geschickt am 28.12.2026. Zum Nachbessern: Szene in szenen3d.py ändern, szenen/sX.mp4 löschen, ./rechnen.sh <Ordner> 720 8 sX, dann ./fertig.sh <Ordner>.

## Zweite Fassung (28.12.2026, Wunsch: weniger realistisch, mehr Szenen und Wechsel, spannender)
Neuer Stil: `szenen4.py` (30 Schnitte, STIL=1 in frau.py: große Augen, dicke Strähnen), `ton4.py`, `../../drei_d/nach2.py` (gemalt, Tuschelinien, Zoomstöße, mitlaufende Untertitel), `schnitt4.py`.
Ablauf: `./rechnen4.sh <Ordner> 648 6 <Szenen>` (überspringt szenen4/*.mp4), dann `./fertig4.sh <Ordner> <alter Ordner>` -> radium-girls-neu.mp4. Danach ansehen, neues Titelbild, schicken. Stimme bleibt, 0 Credits.
