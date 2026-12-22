"""Zeichnet die Platzhalterbilder für den Testclip. Keine echten Motive, kostet nichts."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

Z = Path(__file__).parent / "bilder"
W, H = 1024, 1536
r = np.random.default_rng(1)


def person(d, x, y, g, farbe):
    """Silhouette mit Dutt und Kleid, Fußpunkt x/y, Größe g."""
    k = g * 0.085
    d.ellipse((x - k * .82, y - g, x + k * .82, y - g + 2.1 * k), fill=farbe)
    d.ellipse((x - k * .5, y - g - k * .7, x + k * .5, y - g + k * .3), fill=farbe)
    d.rectangle((x - k * .3, y - g + 1.8 * k, x + k * .3, y - g + 2.7 * k), fill=farbe)
    d.polygon([(x - k * 1.45, y - g + 2.9 * k), (x - k * .4, y - g + 2.4 * k), (x + k * .4, y - g + 2.4 * k), (x + k * 1.45, y - g + 2.9 * k),
               (x + k * 1.6, y - g * .5), (x + k * 1.05, y - g * .5), (x + k * 2.2, y), (x - k * 2.2, y), (x - k * 1.05, y - g * .5), (x - k * 1.6, y - g * .5)], fill=farbe)


def halle():
    b = Image.new("RGB", (W, H), (14, 20, 26))
    d = ImageDraw.Draw(b)
    d.polygon([(0, 1130), (W, 1130), (W, H), (0, H)], fill=(24, 32, 38))
    for i in range(4):
        x = 60 + i * 245
        d.rectangle((x, 170, x + 170, 640), fill=(92, 112, 124))
        for q in range(1, 3):
            d.line((x + q * 57, 170, x + q * 57, 640), fill=(18, 25, 31), width=9)
        for q in range(1, 5):
            d.line((x, 170 + q * 94, x + 170, 170 + q * 94), fill=(18, 25, 31), width=9)
    for x in range(-200, W + 300, 190):
        d.line((W / 2 + (x - W / 2) * .5, 1130, x + (x - W / 2) * 1.4, H), fill=(15, 21, 26), width=5)
    b = b.filter(ImageFilter.GaussianBlur(5))
    schein = Image.new("RGB", (W, H))
    s = ImageDraw.Draw(schein)
    orte = [(225, 1290, 720), (800, 1300, 740), (515, 1420, 960)]
    for x, y, g in orte:
        person(s, x, y, g, (190, 235, 240))
    weit = schein.filter(ImageFilter.GaussianBlur(58))
    nah = schein.filter(ImageFilter.GaussianBlur(15))
    a = np.asarray(b, np.float32) + np.asarray(weit, np.float32) * .85 + np.asarray(nah, np.float32) * .75
    b = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(b)
    for x, y, g in orte:
        person(d, x, y, g * .985, (17, 27, 33))
    b.save(Z / "01_frauen.jpg", quality=90)


def uhr():
    b = Image.new("RGB", (W, H), (9, 13, 17))
    s = Image.new("RGB", (W, H))
    d, e = ImageDraw.Draw(b), ImageDraw.Draw(s)
    cx, cy, R = W // 2, 720, 420
    d.ellipse((cx - R - 60, cy - R - 60, cx + R + 60, cy + R + 60), fill=(58, 70, 78))
    d.ellipse((cx - R - 25, cy - R - 25, cx + R + 25, cy + R + 25), fill=(24, 31, 37))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(12, 17, 21))
    f = 0
    for i in range(60):
        w = i * np.pi / 30
        a, c = (R - 95, 17) if i % 5 == 0 else (R - 42, 5)
        x0, y0, x1, y1 = cx + np.sin(w) * a, cy - np.cos(w) * a, cx + np.sin(w) * (R - 24), cy - np.cos(w) * (R - 24)
        e.line((x0, y0, x1, y1), fill=(170, 255, 225), width=c)
    for w, l, c in ((-1.05, 230, 24), (0.62, 335, 15)):
        e.line((cx, cy, cx + np.sin(w) * l, cy - np.cos(w) * l), fill=(170, 255, 225), width=c)
    e.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(170, 255, 225))
    # Pinsel mit leuchtender Spitze
    d.line((W + 30, 1500, 742, 1010), fill=(74, 66, 60), width=40)
    d.polygon([(752, 1050), (786, 1018), (668, 906)], fill=(96, 86, 78))
    e.polygon([(700, 960), (716, 945), (664, 900)], fill=(190, 255, 235))
    a = np.asarray(b, np.float32) + sum(np.asarray(s.filter(ImageFilter.GaussianBlur(q)), np.float32) * g for q, g in ((1, 1), (14, 1.1), (60, 1.3)))
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(Z / "02_zifferblatt.jpg", quality=90)


def figur():
    m = Image.new("L", (W, H), 0)
    person(ImageDraw.Draw(m), 512, 2350, 2160, 255)
    m = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, max(0, (v - 100) * 5)))
    a = np.asarray(m, np.float32) / 255
    weit = np.asarray(m.filter(ImageFilter.GaussianBlur(60)), np.float32) / 255
    kante = np.asarray(m.filter(ImageFilter.GaussianBlur(20)), np.float32) / 255
    x = np.linspace(1, 0.25, W)[None, :]
    hell = 14 + 215 * np.clip(1.02 - kante, 0, 1) ** 1.3 * x + 60 * np.clip(1 - weit, 0, 1) * x + r.normal(0, 3, (H, W))
    g = np.clip(hell, 0, 255).astype(np.uint8)
    Image.fromarray(np.dstack([g, g, g, (a * 255).astype(np.uint8)])).save(Z / "03_figur.png", optimize=True)


if __name__ == "__main__":
    Z.mkdir(exist_ok=True)
    halle(), uhr(), figur()
