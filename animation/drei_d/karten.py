# Gesichtskarten von vorn (x -1..1, Höhe 5,6..7,9): Rot = Falten, Grün = Sommersprossen, Blau = Schädel unter der Haut
import os, tempfile, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf
W, H = 2048, 2355
P = lambda x, y: ((x + 1) / 2 * W, (7.9 - y) / 2.3 * H)
def kurve(p, n=40):
    p = np.array(p, float); t = np.linspace(0, len(p) - 1, n); q = np.stack([np.interp(t, np.arange(len(p)), p[:, i]) for i in (0, 1)], 1)
    return np.stack([gf(np.pad(q[:, i], 8, 'reflect', reflect_type='odd'), 3)[8:-8] for i in (0, 1)], 1)
def karten():       # rechnet lange, deshalb gemerkt
    p = f'{tempfile.gettempdir()}/karten_{int(os.path.getmtime(__file__))}.npy'
    if os.path.exists(p): return np.load(p)
    a = karten_neu().astype(np.float32); np.save(p[:-4] + f'_{os.getpid()}.npy', a); os.replace(p[:-4] + f'_{os.getpid()}.npy', p); return a
def karten_neu():
    r = np.random.default_rng(5); fa = np.zeros((H, W), np.float32)
    def falte(p, tief, br=5, weich=2.2):
        q = kurve(p); n = len(q); px = np.array([P(*z) for z in q]); ra = int(weich * 24 + br + 6); x0, y0 = np.maximum(px.min(0).astype(int) - ra, 0); x1, y1 = np.minimum(px.max(0).astype(int) + ra, (W, H)); im = Image.new('L', (int(x1 - x0), int(y1 - y0))); d = ImageDraw.Draw(im); px = px - (x0, y0)
        for i in range(n - 1): u = np.sin(np.pi * (i + .5) / n) ** .6; d.line([tuple(px[i]), tuple(px[i + 1])], fill=int(255 * u), width=max(1, int(br * (.4 + .6 * u))))
        a = np.asarray(im, np.float32) / 255; t = fa[y0:y1, x0:x1]; t[:] = np.maximum(t, tief * np.minimum(1, gf(a, weich) * 1.5)) + tief * .66 * gf(a, weich * 6)
    for s in (1, -1):
        z = lambda *p: [(s * (x + r.normal(0, .004)), y + r.normal(0, .004)) for x, y in p]
        for dx, dy, l in ((.13, .10, .7), (.15, .03, .9), (.14, -.05, .8), (.10, -.11, .6)): falte(z((.475, 6.85 + dy * .25), (.475 + dx * .5, 6.85 + dy * .6), (.475 + dx, 6.85 + dy)), .55 * l, 4)       # Krähenfüße
        falte(z((.17, 6.775), (.24, 6.725), (.33, 6.715), (.44, 6.765)), .5, 5); falte(z((.16, 6.74), (.25, 6.675), (.36, 6.665), (.47, 6.72)), .3, 6, 4)       # unter dem Auge
        falte(z((.18, 6.94), (.27, 6.965), (.38, 6.95), (.46, 6.90)), .4, 5)       # Lidfalte
        falte(z((.155, 6.57), (.215, 6.50), (.275, 6.42), (.305, 6.33), (.30, 6.26)), .55, 9, 9); falte(z((.268, 6.32), (.295, 6.25), (.29, 6.18)), .25, 6, 6)       # Lachfalte
        falte(z((.055, 6.97), (.048, 7.03), (.06, 7.10)), .4, 5, 3); falte(z((.06, 6.86), (.11, 6.82), (.14, 6.77)), .25, 4)
        for k in range(16): x, y = r.uniform(.2, .62), r.uniform(6.3, 6.85); falte(z((x, y), (x + r.uniform(-.05, .05), y + r.uniform(-.05, .05))), .13, 3)
    for y in (7.14, 7.22, 7.31, 7.39): falte([(x, y + .012 * np.sin(x * 9 + y * 7) - .10 * x * x + r.normal(0, .004)) for x in np.linspace(-.42, .42, 9)], .38, 6, 3)
    for y in (5.84, 5.72): falte([(x, y + .10 * x * x) for x in np.linspace(-.55, .55, 9)], .35, 8, 4)
    im = Image.new('L', (W, H)); d = ImageDraw.Draw(im)       # Sommersprossen, zur Nase hin dichter
    for _ in range(1500):
        x, y = r.normal(0, .36), r.normal(6.68, .16)
        if r.random() > np.exp(-((abs(x) - .2) / .28) ** 2) or abs(x) > .72: continue
        a, b = P(x, y); q = r.uniform(1.5, 6.5); d.ellipse([a - q, b - q * r.uniform(.7, 1), a + q, b + q], fill=int(r.uniform(50, 190)))
    for x, y, q in ((.36, 6.42, 8), (-.52, 6.55, 7)): a, b = P(x, y); d.ellipse([a - q, b - q, a + q, b + q], fill=255)
    sp = gf(np.asarray(im, np.float32) / 255, 1.6)
    im = Image.new('L', (W, H)); d = ImageDraw.Draw(im); E = lambda x, y, a, b, v: d.ellipse([*P(x - a, y + b), *P(x + a, y - b)], fill=int(255 * v)); G = lambda p, v: d.polygon([P(*q) for q in p], fill=int(255 * v)); sp_ = lambda p: p + [(-x, y) for x, y in p[::-1]]
    E(0, 7.18, .74, .76, .34); E(0, 7.24, .60, .62, .22); G(sp_([(.0, 5.93), (.22, 5.95), (.46, 6.10), (.62, 6.34), (.66, 6.72), (.56, 6.72), (.50, 6.40), (.34, 6.22), (.0, 6.20)]), .8)
    for i in range(4): G([(-.15, 5.62 + i * .085), (.15, 5.62 + i * .085), (.13, 5.675 + i * .085), (-.13, 5.675 + i * .085)], .5)
    G(sp_([(0, 6.62), (.2, 6.66), (.34, 6.60), (.33, 6.47), (0, 6.47)]), .75); E(.3, 7.05, .30, .085, .8); E(-.3, 7.05, .30, .085, .8)
    for s in (1, -1): G([(s * .2, 6.68), (s * .44, 6.70), (s * .70, 6.80), (s * .70, 6.70), (s * .50, 6.55), (s * .3, 6.52)], .95); E(s * .30, 6.86, .195, .165, .02)
    G([(-.05, 6.98), (.05, 6.98), (.09, 6.74), (-.09, 6.74)], .75); G([(0, 6.76), (.10, 6.60), (.05, 6.555), (0, 6.59), (-.05, 6.555), (-.10, 6.60)], .02)
    for i in range(-5, 6): x = i * .058; h = .02 * (abs(i) > 3); d.rounded_rectangle([*P(x - .024, 6.49 - h), *P(x + .024, 6.362 + h)], 12, fill=255); d.rounded_rectangle([*P(x - .023, 6.345 - h), *P(x + .023, 6.225 + h)], 12, fill=235)
    a = np.asarray(im, np.float32) / 255; kn = np.clip(gf(a, 10) * .8 + gf(a, 30) * .25, 0, 1); kn *= np.clip((np.linspace(7.9, 5.6, H)[:, None] - 5.68) / .3, 0, 1); kn *= .75 + .5 * gf(r.normal(0, 1, (H, W)).astype(np.float32), 14) * 14
    return np.stack([np.clip(fa, 0, 1), np.clip(sp, 0, 1), np.clip(kn, 0, 1), np.ones_like(fa)], -1)[::-1]
