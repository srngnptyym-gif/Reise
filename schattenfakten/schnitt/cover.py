"""Baut das TikTok-Cover (Titelbild) eines Videos aus dem Block "cover" in video.yaml.

TikTok zeigt im Profil nur einen Ausschnitt aus der Mitte (3:4, teils quadratisch). Stempel, Titel und
Unterzeile liegen deshalb immer im mittleren Quadrat und bleiben in jedem Zuschnitt sichtbar.
"""
import cv2
import numpy as np
import yaml
from PIL import Image, ImageDraw

from . import grafik as g
from . import marke
from .marke import B, H

FELDER = {"bild", "text", "zeile", "fokus", "zoom", "farbe", "thema", "hell"}
QUADRAT = (H - B) // 2, (H + B) // 2     # 420 bis 1500: hier muss alles Wichtige liegen
DREI_VIER = (H - B * 4 // 3) // 2, (H + B * 4 // 3) // 2
MOTIV_Y = 730                            # auf diese Höhe kommt der Fokuspunkt des Bildes
TITEL_UNTEN, ZEILE_Y = 1330, 1405
TITEL_GROESSE, TITEL_BREITE = 330, 960


def _hintergrund(c, pfad):
    b = cv2.imdecode(np.fromfile(str(pfad), np.uint8), cv2.IMREAD_COLOR)
    if b is None:
        raise SystemExit(f"Bild kann nicht gelesen werden: {pfad}")
    grau = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    lo, hi = np.percentile(grau, (1, 99.3))
    b = np.clip((b.astype(np.float32) - lo) * (240 / max(40, hi - lo)) + 4, 0, 255)
    # kräftiger als im Video, damit das Motiv auch als kleine Kachel erkennbar ist
    b = (255 * (b / 255) ** (1 / float(c.get("hell", 1.35)))).astype(np.uint8)
    h, w = b.shape[:2]
    fx, fy = c.get("fokus", [0.5, 0.45])
    z = max(B / w, H / h) * float(c.get("zoom", 1.1))
    x = np.clip(fx * w * z - B / 2, 0, w * z - B)
    y = np.clip(fy * h * z - MOTIV_Y, 0, h * z - H)
    b = cv2.warpAffine(b, np.float32([[z, 0, -x], [0, z, -y]]), (B, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    t = g.faerbe(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), g.lut(c.get("thema", "stahl")))
    e = float(c.get("farbe", 0.35))
    f = cv2.addWeighted(t, 1 - e, b, e, 0).astype(np.float32)
    # Rand abdunkeln und unter dem Titel eine dunkle Fläche schaffen
    yy, xx = np.mgrid[0:H, 0:B].astype(np.float32)
    r = np.hypot((xx - B / 2) / (B * 0.85), (yy - MOTIV_Y) / (H * 0.62))
    v = 1 - 0.6 * np.clip(r - 0.35, 0, 1) ** 1.4
    v *= 1 - 0.72 / (1 + np.exp(-(yy - 1010) / 70))
    f *= v[:, :, None]
    k = g.korn()[0].astype(np.float32) - 128
    return np.clip(f + k * 0.16, 0, 255).astype(np.uint8)


def _zeile(txt):
    """Unterzeile auf rotem Streifen, das Erkennungszeichen aller Cover."""
    gr = 78
    while g.schrift(marke.SCHRIFT_TITEL, gr).getlength(txt) > 860:
        gr -= 2
    f = g.schrift(marke.SCHRIFT_TITEL, gr)
    w, h = int(f.getlength(txt)) + 64, 104
    img = Image.new("RGBA", (w, h), (*marke.ROT, 255))
    ImageDraw.Draw(img).text((w / 2, h / 2 + 3), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")
    return g.aus_pil(img)


def baue(ordner):
    """Schreibt cover.jpg in den Videoordner und eine Vorschau der TikTok-Zuschnitte nach ausgabe/."""
    k = yaml.safe_load((ordner / "video.yaml").read_text(encoding="utf-8"))
    c = k.get("cover")
    if not c:
        raise SystemExit("In video.yaml fehlt der Block 'cover' (Muster: vorlage/video.yaml).")
    fehler = [f"unbekanntes Feld '{f}'" for f in set(c) - FELDER] + [f"Feld '{f}' fehlt" for f in ("bild", "text", "zeile") if not c.get(f)]
    if c.get("bild") and not (ordner / c["bild"]).exists():
        fehler.append(f"Bild fehlt: {c['bild']}")
    if fehler:
        raise SystemExit("Fehler im Block 'cover':\n- " + "\n- ".join(fehler))
    f = _hintergrund(c, ordner / c["bild"])
    titel = g.text(g.zeilen(c["text"].upper()), TITEL_GROESSE, marke.WEISS, rand=20, breite=TITEL_BREITE, abstand=0.8)
    th = titel[1].shape[0]
    ty = TITEL_UNTEN - th / 2 + 34
    schatten = cv2.GaussianBlur(titel[1], (0, 0), 26)
    g.lege(f, (np.zeros_like(titel[0]), schatten), B / 2, ty + 10, 0.9)
    g.lege(f, titel, B / 2, ty)
    g.lege(f, _zeile(c["zeile"].upper()), B / 2, ZEILE_Y)
    nr = k["akte"]
    st = g.stempel(f"AKTE {nr:03d}" if isinstance(nr, int) else f"AKTE {nr}", 74, marke.ROT, 7)
    sx, sy = 48 + st[1].shape[1] / 2, QUADRAT[0] + 14 + st[1].shape[0] / 2
    dunkel = np.full(st[1].shape, 150, np.uint8)
    g.lege(f, (np.zeros_like(st[0]), cv2.GaussianBlur(cv2.copyMakeBorder(dunkel[40:-40, 40:-40], 40, 40, 40, 40, cv2.BORDER_CONSTANT), (0, 0), 22)), sx, sy)
    g.lege(f, st, sx, sy)
    g.lege(f, g.ecken(), B / 2, H / 2)
    oben = np.where(titel[1].max(1) > 40)[0][0] + ty - th / 2
    if oben < sy + st[1].shape[0] / 2 - 20:
        print("Hinweis: Der Titel ist zu hoch und stößt an den Stempel. Höchstens zwei Zeilen verwenden.")
    ziel = ordner / "cover.jpg"
    Image.fromarray(f[:, :, ::-1]).save(ziel, quality=94, subsampling=0)
    # Vorschau: ganzes Cover, 3:4- und Quadrat-Zuschnitt, dazu die Kachel in echter Handygröße
    aus = ordner / "ausgabe"
    aus.mkdir(exist_ok=True)
    v = np.full((960, 1500, 3), 24, np.uint8)
    v[:, :540] = cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA)
    q = cv2.resize(f[DREI_VIER[0]:DREI_VIER[1]], (420, 560), interpolation=cv2.INTER_AREA)
    v[0:560, 580:1000] = q
    v[0:420, 1040:1460] = cv2.resize(f[QUADRAT[0]:QUADRAT[1]], (420, 420), interpolation=cv2.INTER_AREA)
    v[620:793, 580:710] = cv2.resize(q, (130, 173), interpolation=cv2.INTER_AREA)
    cv2.imencode(".png", v)[1].tofile(str(aus / "cover_vorschau.png"))
    print(f"Cover: {ziel}")
    return ziel
