# Nachbearbeitung: Schein um helle Stellen, Körnung, Rand abdunkeln, Untertitel. nach.py <Bilderordner> <Zielordner> <Texte.json> <fps> [Bildnummer]
import sys, json, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as gf
from multiprocessing import Pool
Q, Z, TX, FPS = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])), float(sys.argv[4]); W, H = 1080, 1920
F = ImageFont.truetype(os.environ.get('SCHRIFT'), 78) if os.environ.get('SCHRIFT') else None
yy, xx = np.mgrid[0:H, 0:W]; rand = 1 - .34 * np.clip((((xx / W - .5) / .75) ** 2 + ((yy / H - .47) / .72) ** 2) - .25, 0, 1)
def text(b, t):
    for a, e, z, *m in TX:       # m: eigene Höhe und Größe
        if not a <= t < e: continue
        u = min(1, (t - a) / .12); s = 1 + .10 * (1 - u) ** 2; f = F.font_variant(size=int((m[1] if m else 78) * s)); d = ImageDraw.Draw(b); zl = z.split('|'); y = m[0] if m else 1242 - 46 * (len(zl) - 1)
        for q in zl:
            wo = q.split(' '); rein = lambda x: x.replace('*', '').replace('^', ''); br = [d.textlength(rein(x), font=f) for x in wo]; le = d.textlength(' ', font=f); x = 515 - (sum(br) + le * (len(wo) - 1)) / 2
            for x_, b_ in zip(wo, br):
                c = (255, 214, 64) if '*' in x_ else (90, 255, 150) if '^' in x_ else (255, 255, 255); d.text((x, y), rein(x_), font=f, fill=c, anchor='lm', stroke_width=9, stroke_fill=(8, 8, 10)); x += b_ + le
            y += 92
def eins(n):
    i = int(n[:4]); r = np.random.default_rng(i); im = Image.open(f'{Q}/{n}').convert('RGB'); k = im.width / W; b = np.asarray(im, np.float32) / 255
    h = np.clip(b.max(2, keepdims=True) - .62, 0, 1) / .38 * b; sch = sum(g * gf(h, (s * k, s * k, 0)) for g, s in ((.55, 10), (.55, 34), (.8, 100))); b = 1 - (1 - b) * (1 - np.clip(sch, 0, 1) * .75)
    b = np.asarray(Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32) / 255; b = b + .35 * (b - gf(b, (1.6, 1.6, 0)))
    ko = gf(r.normal(0, 1, (H, W)), .7)[..., None] * .030; b = b * rand[..., None] + ko * (.35 + b.mean(2, keepdims=True)) * (1.25 - b.mean(2, keepdims=True)); im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); text(im, i / FPS); im.save(f'{Z}/{n}', compress_level=1)
if __name__ == '__main__':
    os.makedirs(Z, exist_ok=True); L = sorted(x for x in os.listdir(Q) if x.endswith('.png')); L = [f'{int(sys.argv[5]):04d}.png'] if len(sys.argv) > 5 else L
    with Pool(4) as p: p.map(eins, L)
