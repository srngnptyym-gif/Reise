"""Bausteine: Text, Stempel, Papier, Muster, Nebel, Korn. Farben kommen als RGB, gerechnet wird in BGR."""
import re
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import marke
from .marke import B, H


@lru_cache(None)
def schrift(pfad, groesse):
    return ImageFont.truetype(str(pfad), groesse)


def bgr(rgb):
    return tuple(int(c) for c in rgb[::-1])


def lut(thema):
    """Farbtabelle: Helligkeit 0-255 -> Themenfarbe."""
    t = marke.THEMEN[thema]
    p = np.array([t["dunkel"], t["mittel"], t["hell"]], np.float32)[:, ::-1]
    x = np.arange(256)
    return np.stack([np.interp(x, (0, 118, 255), p[:, i]) for i in range(3)], 1)


def faerbe(grau, tabelle):
    return cv2.LUT(cv2.merge([grau, grau, grau]), tabelle.astype(np.uint8).reshape(1, 256, 3))


def aus_pil(img):
    a = np.asarray(img.convert("RGBA"))
    return a[:, :, 2::-1].copy(), a[:, :, 3].copy()


def lege(ziel, bild, cx, cy, alpha=1.0, skala=1.0):
    """Setzt ein (BGR, Alpha)-Element subpixelgenau auf das Bild, zentriert um cx/cy."""
    farbe, a = bild
    h, w = a.shape
    bw, bh = w * skala, h * skala
    x0, y0 = int(np.floor(cx - bw / 2)), int(np.floor(cy - bh / 2))
    x1, y1 = int(np.ceil(cx + bw / 2)) + 1, int(np.ceil(cy + bh / 2)) + 1
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(ziel.shape[1], x1), min(ziel.shape[0], y1)
    if X0 >= X1 or Y0 >= Y1 or alpha <= 0:
        return
    M = np.float32([[skala, 0, cx - bw / 2 - X0], [0, skala, cy - bh / 2 - Y0]])
    f = cv2.warpAffine(farbe, M, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine(a, M, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR).astype(np.float32) * (alpha / 255)
    r = ziel[Y0:Y1, X0:X1]
    m = m[:, :, None]
    ziel[Y0:Y1, X0:X1] = (r * (1 - m) + f * m).astype(np.uint8)


def teile(text):
    """'WORT *ROT*' -> [(Wort, rot?)]"""
    return [(w.replace("*", ""), w.startswith("*")) for w in text.split()]


@lru_cache(256)
def text(zeilen, groesse, farbe, rot=marke.ROT, rand=0, randfarbe=(4, 7, 11), breite=880, pfad=marke.SCHRIFT_TITEL,
         blass=None, abstand=0.93):
    """Mehrzeiliger, mittiger Text; schrumpft, bis er in die Breite passt. blass: ab diesem Wort halb durchsichtig."""
    zeilen = [teile(z) for z in zeilen]
    while True:
        f = schrift(pfad, groesse)
        leer = f.getlength(" ")
        maß = [sum(f.getlength(w) for w, _ in z) + leer * (len(z) - 1) for z in zeilen]
        if max(maß) <= breite or groesse <= 20:
            break
        groesse -= 2
    oben, unten = f.getmetrics()
    zh = int((oben + unten) * abstand)
    p = rand + 14
    W, Ho = int(max(maß)) + 2 * p, zh * len(zeilen) + 2 * p + 8
    img = Image.new("RGBA", (W, Ho), (*randfarbe, 0))
    d = ImageDraw.Draw(img)
    if rand:  # erst alle Konturen, dann alle Füllungen
        y, n = p, 0
        for z, m in zip(zeilen, maß):
            x = (W - m) / 2
            for w, _ in z:
                d.text((x, y), w, font=f, fill=(*randfarbe, 255), stroke_width=rand, stroke_fill=(*randfarbe, 255))
                x += f.getlength(w) + leer
            y += zh
    y, n = p, 0
    for z, m in zip(zeilen, maß):
        x = (W - m) / 2
        for w, r in z:
            c = rot if r else farbe
            if blass is not None and n >= blass:
                c = tuple(int(q * 0.52 + s * 0.48) for q, s in zip(c, randfarbe))
            d.text((x, y), w, font=f, fill=(*c, 255))
            x += f.getlength(w) + leer
            n += 1
        y += zh
    return aus_pil(img)


def zeilen(txt, laenge=11):
    """Umbruch: '|' erzwingt eine neue Zeile, sonst nach Länge."""
    if "|" in txt:
        return tuple(z.strip() for z in txt.split("|"))
    aus = []
    for w in txt.split():
        if aus and len(re.sub(r"\*", "", aus[-1] + " " + w)) <= laenge:
            aus[-1] += " " + w
        else:
            aus.append(w)
    return tuple(aus)


@lru_cache(64)
def stempel(txt, groesse, farbe, winkel, unter=None):
    f = schrift(marke.SCHRIFT_AKTE, groesse)
    fu = schrift(marke.SCHRIFT_AKTE, max(14, int(groesse * 0.36)))
    x0, y0, x1, y1 = f.getbbox(txt)
    p = int(groesse * 0.38)
    zus = int(groesse * 0.5) if unter else 0
    W, Ho = x1 - x0 + 2 * p, y1 - y0 + 2 * p + zus
    img = Image.new("L", (W, Ho), 0)
    d = ImageDraw.Draw(img)
    s = max(3, groesse // 13)
    d.rounded_rectangle((s, s, W - s - 1, Ho - s - 1), radius=groesse // 7, outline=255, width=s)
    d.rounded_rectangle((s * 2.6, s * 2.6, W - s * 2.6 - 1, Ho - s * 2.6 - 1), radius=groesse // 9, outline=190, width=max(1, s // 3))
    d.text((p - x0, p - y0), txt, font=f, fill=255, stroke_width=max(1, groesse // 40), stroke_fill=255)
    if unter:
        d.text((W / 2, Ho - p * 0.72), unter, font=fu, fill=255, anchor="mm")
    m = np.asarray(img, np.float32)
    # abgenutzte Stempelfarbe
    r = np.random.default_rng(len(txt) * 31 + groesse)
    grob = cv2.resize(r.random((Ho // 9 + 2, W // 9 + 2)).astype(np.float32), (W, Ho), interpolation=cv2.INTER_CUBIC)
    fein = r.random((Ho, W)).astype(np.float32)
    m *= np.clip(0.62 + 0.6 * grob, 0, 1) * np.where(fein * 0.55 + grob * 0.45 < 0.2, 0.25, 1)
    rgba = Image.merge("RGBA", [Image.new("L", (W, Ho), c) for c in farbe] + [Image.fromarray(m.astype(np.uint8))])
    return aus_pil(rgba.rotate(winkel, expand=True, resample=Image.BICUBIC))


@lru_cache(8)
def papier(kopf, zitat, breite=640, hoehe=860, fertig=True, saat=3, offen=True):
    """Akte mit geschwärzten Zeilen und einem rot markierten Zitat (offen=False: Zitat noch geschwärzt)."""
    r = np.random.default_rng(saat)
    img = Image.new("RGBA", (breite, hoehe), (214, 222, 226, 255))
    d = ImageDraw.Draw(img)
    f = schrift(marke.SCHRIFT_AKTE, 27)
    d.text((48, 40), kopf.upper(), font=f, fill=(20, 26, 32, 255))
    d.line((48, 84, breite - 48, 84), fill=(150, 26, 30, 255), width=3)
    zf = schrift(marke.SCHRIFT_TITEL, 74)
    zz = zeilen(zitat, 17) if zitat else ()
    while zz and max(zf.getlength(z) for z in zz) > breite - 130:
        zf = schrift(marke.SCHRIFT_TITEL, zf.size - 2)
    zy = int(hoehe * 0.34)
    zh = int(zf.size * 1.12)
    if fertig:
        y = 112
        while y < hoehe - 50:
            if zz and zy - 34 < y < zy + zh * len(zz) + 12:
                y += 34
                continue
            x = 48
            while x < breite - 80:
                w = int(r.integers(36, 150))
                w = min(w, breite - 48 - x)
                c = (18, 22, 28, 255) if r.random() < 0.62 else (150, 164, 174, 255)
                d.rectangle((x, y, x + w, y + 17), fill=c)
                x += w + 12
            y += 34
    if fertig and zz:
        for i, z in enumerate(zz):
            d.rectangle((44, zy + i * zh, 64 + zf.getlength(z) + 18, zy + (i + 1) * zh - 5), fill=(*marke.ROT, 255) if offen else (18, 22, 28, 255))
            if offen:
                d.text((58, zy + i * zh + (zh - 5) / 2), z, font=zf, fill=(8, 6, 8, 255), anchor="lm")
    return aus_pil(img)


@lru_cache(1)
def karte_grund():
    """Helligkeitsverlauf für Textkarten: Lichtkegel in der Mitte."""
    y, x = np.mgrid[0:H, 0:B].astype(np.float32)
    r = np.hypot((x - B / 2) / (B * 0.72), (y - H * 0.45) / (H * 0.52))
    return np.clip(152 - 122 * np.clip(r, 0, 1) ** 1.6, 22, 160).astype(np.uint8)


def muster(art, t, geist=None):
    """Maske eines bewegten Hintergrundmusters (0-255)."""
    m = np.zeros((H, B), np.uint8)
    cx, cy = B // 2, int(H * 0.43)
    if art == "ringe":
        for i in range(9):
            r = (i * 150 + t * 170) % 1350
            cv2.circle(m, (cx, cy), int(r), 255, 5, cv2.LINE_AA)
    elif art == "streifen":
        v = (t * 150) % 132
        for x in range(-1300, B + 200, 132):
            p = np.array([[x + v, H], [x + v + 52, H], [x + v + 52 + 1110, 0], [x + v + 1110, 0]], np.int32)
            cv2.fillPoly(m, [p], 255, cv2.LINE_AA)
    elif art == "linien":
        for i in range(12):
            y = int((i * 190 + t * 120) % 2280) - 100
            cv2.line(m, (0, y), (B, y), 255, 7, cv2.LINE_AA)
    elif art == "geist" and geist is not None:
        a = geist
        x = int(B / 2 - a.shape[1] / 2 + 210 - t * 190)
        y = cy - a.shape[0] // 2
        X0, X1 = max(0, x), min(B, x + a.shape[1])
        Y0, Y1 = max(0, y), min(H, y + a.shape[0])
        if X0 < X1:
            m[Y0:Y1, X0:X1] = a[Y0 - y:Y1 - y, X0 - x:X1 - x]
    return m


@lru_cache(8)
def geistertext(txt):
    w = max(teile(txt.replace("|", " ").replace("-", " ")), key=lambda q: len(q[0]))[0]
    return text((w,), 620, (255, 255, 255), breite=2400)[1]


@lru_cache(1)
def nebel_textur():
    """Kachelbare Nebelschwaden, doppelt breit."""
    r = np.random.default_rng(5)
    n = np.zeros((H // 4, B // 2), np.float32)
    for o, g in ((4, 1), (8, .55), (16, .3), (32, .14)):
        k = r.random((o * 2, o)).astype(np.float32)
        k = np.pad(k, ((0, 1), (0, 1)), mode="wrap")
        n += g * cv2.resize(k, (n.shape[1] + 8, n.shape[0] + 8), interpolation=cv2.INTER_CUBIC)[:n.shape[0], :n.shape[1]]
    n = (n - n.min()) / (n.max() - n.min())
    n = np.clip((n - 0.38) * 1.7, 0, 1)
    k = 90  # weiche Naht
    f = np.linspace(0, 1, k)[None, :]
    n[:, -k:] = n[:, -k:] * (1 - f) + n[:, :k][:, ::-1] * f
    g = cv2.resize(np.hstack([n, n[:, ::-1]]), (B * 2, H), interpolation=cv2.INTER_LINEAR)
    verlauf = np.linspace(0.25, 1, H)[:, None] ** 1.3
    return (g * verlauf * 255).astype(np.uint8)


@lru_cache(1)
def vignette():
    y, x = np.mgrid[0:H, 0:B].astype(np.float32)
    r = np.hypot((x - B / 2) / (B * 0.78), (y - H * 0.46) / (H * 0.66))
    v = 1 - 0.72 * np.clip(r - 0.35, 0, 1) ** 1.5
    # unten etwas dunkler, damit die Untertitel immer lesbar sind
    v *= 1 - 0.34 * np.exp(-((y - marke.UNTERTITEL_Y) / 210) ** 2)
    return cv2.merge([(np.clip(v, 0, 1) * 255).astype(np.uint8)] * 3)


@lru_cache(1)
def korn():
    r = np.random.default_rng(11)
    aus = []
    for _ in range(9):
        g = cv2.GaussianBlur(r.normal(0, 1, (H, B)).astype(np.float32), (3, 3), 0.7)
        g = np.clip(128 + g / g.std() * 26, 0, 255).astype(np.uint8)
        aus.append(cv2.merge([g, g, g]))
    return aus


@lru_cache(1)
def ecken():
    """Dezente Sucherecken."""
    img = Image.new("RGBA", (B, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    l, r, o, u, n = 46, B - 46, 150, H - 330, 62
    for x, y, sx, sy in ((l, o, 1, 1), (r, o, -1, 1), (l, u, 1, -1), (r, u, -1, -1)):
        d.line((x, y, x + sx * n, y), fill=(225, 235, 240, 150), width=4)
        d.line((x, y, x, y + sy * n), fill=(225, 235, 240, 150), width=4)
    return aus_pil(img)
