# Zeichnet die beschriebene Tagebuchseite als Bild (unleserliche Federzeilen, eigene Linien) -> bilder/seite.png
import numpy as np, os; from PIL import Image, ImageDraw, ImageFilter
HE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(HE + '/bilder', exist_ok=True); r = np.random.default_rng(29); B, H = 1100, 1480; im = Image.new('RGB', (B, H), (255, 255, 255)); d = ImageDraw.Draw(im); y = 130
while y < H - 110:
    x = 95 + (0 if r.random() < .75 else 60); ende = B - 100 - (r.integers(100, 500) if r.random() < .25 else r.integers(0, 40)); gr = 17
    while x < ende:
        n = r.integers(3, 10); X = np.arange(n * 14) * (gr * .072) ; P = np.stack([x + X + 3.2 * np.sin(X / gr * 6.3 + 1), y - gr * (.5 + .5 * np.sin(X / gr * 6.3)) * np.repeat(r.choice([.55, .6, .65, 1.35, -.6], n, p=[.35, .25, .2, .13, .07]), 14)], 1); P[:, 1] = np.convolve(np.r_[[P[0, 1]] * 3, P[:, 1], [P[-1, 1]] * 3], np.ones(7) / 7, 'valid'); c = (62, 36, 24); [d.line([tuple(a), tuple(b)], fill=c, width=int(2 + 1.6 * (b[1] > a[1]))) for a, b in zip(P, P[1:])]; x += X[-1] + 16 + r.integers(0, 8)
    y += 58 if r.random() < .82 else 104
im.filter(ImageFilter.GaussianBlur(.6)).save(HE + '/bilder/seite.png'); print('ok')
