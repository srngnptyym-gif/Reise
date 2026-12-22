"""Die Marke SchattenFakten an einer Stelle: Farben, Schriften, Maße, Regeln.

Wer den Look ändern will, ändert ihn hier. Er gilt dann für alle Videos.
"""
import os
import shutil
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SCHRIFTEN = WURZEL / "schriften"
MODELLE = Path(os.environ.get("SCHATTEN_MODELLE", WURZEL / "modelle"))

# Schriften liegen im Projekt, damit sie auf jedem Rechner gleich gefunden werden.
SCHRIFT_TITEL = SCHRIFTEN / "BebasNeue-Regular.ttf"
SCHRIFT_KLEIN = SCHRIFTEN / "Inter-ExtraBold.ttf"
SCHRIFT_AKTE = SCHRIFTEN / "SpecialElite-Regular.ttf"

# Format
B, H, FPS = 1080, 1920, 30
TEMPO = 1.25
LAENGE_ZIEL = (65.0, 75.0)
LAENGE_MIN = 62
SPANNUNGSPAUSE = 0.5   # ab dieser Länge setzt die Musik aus und das Bild wird dunkler
SATZPAUSE_MAX, ABSATZPAUSE_MAX = 0.65, 1.2   # so weit dürfen Pausen wachsen, wenn das Video sonst zu kurz wäre.0
# Beat: Der Song in TikTok ist „Matryoshka“ (Techno). Alles pulsiert wie ein Herzschlag auf diesem Tempo.
SONG_BPM = 145
SONG_ENDE = 60.0       # so lang ist der Sound in TikTok, danach übernimmt ein eigener leiser Herzschlag
HERZ_SCHRIFT = 0.055   # so weit pumpen große Schlagworte (Anteil der Größe)
HERZ_BUCHSTABE = 0.17  # so weit blähen sich die Buchstaben auf, in der Mitte am stärksten
HERZ_BILD = 0.045      # so weit springen die Bilder auf jeden Schlag
HERZ_LICHT = 0.13      # Licht auf jeden Schlag
HERZ_UNTERTITEL = 0.035

LAUTHEIT = -14.0  # LUFS, üblicher Zielwert für Social Media
SPITZE = -1.0     # dBTP

# Bereich, den die TikTok-Bedienelemente frei lassen
RAND_OBEN, RAND_UNTEN = 170, 400
RAND_LINKS, RAND_RECHTS = 70, 150
UNTERTITEL_Y = 1370          # Mitte der Untertitel, unteres Drittel
UNTERTITEL_BREITE = 780      # mittig, bleibt links von den Knöpfen
UNTERTITEL_GROESSE = 112

# Farbthemen (RGB): dunkel -> mittel -> hell; "tinte" = Schrift auf Textkarten.
# Kaltes Blaugrau ist die Grundstimmung, "signal" (Rot) nur der Akzent.
THEMEN = {
    "nebel": dict(dunkel=(8, 14, 20), mittel=(84, 112, 130), hell=(204, 218, 225), tinte=(6, 10, 14)),
    "stahl": dict(dunkel=(4, 11, 21), mittel=(30, 88, 132), hell=(150, 204, 234), tinte=(3, 8, 15)),
    "eis": dict(dunkel=(14, 24, 32), mittel=(132, 162, 176), hell=(238, 245, 248), tinte=(8, 13, 18)),
    "tiefe": dict(dunkel=(2, 5, 10), mittel=(18, 48, 74), hell=(116, 162, 190), tinte=(222, 234, 240)),
    "signal": dict(dunkel=(12, 0, 2), mittel=(190, 8, 18), hell=(255, 74, 66), tinte=(8, 2, 3)),
}
FARBWECHSEL = ["nebel", "stahl", "tiefe", "eis"]  # Reihenfolge der Beat-Farben
ROT = (232, 24, 32)
WEISS = (240, 244, 246)

UEBERGAENGE = ["glitch", "punch", "whip", "blitz", "zoom", "blende"]


def ffmpeg(name="ffmpeg"):
    """Pfad zu ffmpeg/ffprobe: Umgebungsvariable (FFMPEG/FFPROBE) oder PATH."""
    pfad = os.environ.get(name.upper()) or shutil.which(name)
    if not pfad:
        raise SystemExit(f"{name} wurde nicht gefunden. Bitte FFmpeg installieren (siehe README).")
    return pfad
