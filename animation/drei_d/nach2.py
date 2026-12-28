# Gemalter Look, Schnitt, Zoomstöße, mitlaufende Untertitel. nach2.py <Schnitt.json> <Zielordner> <Worte.json> [Bild,Bild,…]
# Schnitt.json: {"bilder": [Quelle je Filmbild], "schnitte": [Bildnummern], "stoesse": [[Zeit, Stärke]], "gross": [[a, e, Text]], "klein": [[a, e, Text]], "ende": s}
import sys, json, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as gf, uniform_filter as uf
from multiprocessing import Pool
S, Z, UT = json.load(open(sys.argv[1])), sys.argv[2], json.load(open(sys.argv[3])); W, H, FPS = 1080, 1920, 24; TTF = os.environ['SCHRIFT']; C = {}
def F(g): g = int(g); C.setdefault(g, ImageFont.truetype(TTF, g)); return C[g]
yy, xx = np.mgrid[0:H, 0:W]; rand = (1 - .40 * np.clip((((xx / W - .5) / .75) ** 2 + ((yy / H - .47) / .72) ** 2) - .22, 0, 1))[..., None].astype(np.float32)
def malen(b, r=4):       # Kuwahara: ruhige Farbflächen mit scharfen Kanten, wie mit dem Pinsel gesetzt
    g = b.mean(2); n = r + 1; m = np.stack([uf(b[..., i], n) for i in range(3)], -1); v = uf(g * g, n) - uf(g, n) ** 2; h = r // 2; best = None
    for dy, dx in ((-h, -h), (-h, h), (h, -h), (h, h)):
        mm, vv = np.roll(m, (dy, dx), (0, 1)), np.roll(v, (dy, dx), (0, 1)) + 1e-6
        w = (1 / vv ** 1.5)[..., None]; best = [mm * w, w] if best is None else [best[0] + mm * w, best[1] + w]
    return best[0] / best[1]
def bild(q):
    im = Image.open(q).convert('RGB'); im = im.resize((720, 1280), Image.LANCZOS) if im.width != 720 else im; b = np.asarray(im, np.float32) / 255
    p = malen(malen(b, 4), 4); b = b * .22 + p * .78; g = b.mean(2); e = gf(g, 1.7) - gf(g, .8); b = b * (1 - np.clip((e - .008) * 16, 0, .62))[..., None]       # dunkle Tuschelinie an Kanten
    h = np.clip(b.max(2, keepdims=True) - .62, 0, 1) / .38 * b; sch = sum(a * gf(h, (s, s, 0)) for a, s in ((.5, 7), (.5, 24), (.8, 70))); b = 1 - (1 - np.clip(b, 0, 1)) * (1 - np.clip(sch, 0, 1) * .75)
    g = b.mean(2, keepdims=True); b = np.clip(g + (b - g) * 1.22, 0, 1); b = b + .16 * (b * b * (3 - 2 * b) - b) * 2
    return Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
def bewegt(im, t, i):
    a = max(c for c in S['schnitte'] if c <= i) / FPS; z = 1.03 + .085 * math.exp(-(t - a) * 10); dx = dy = 0
    for q, k in S['stoesse']:
        if 0 <= t - q < .5: u = math.exp(-(t - q) * 9) * k; z += .05 * u; dx += 26 * u * math.sin((t - q) * 95); dy += 34 * u * math.cos((t - q) * 83)
    return im.transform((W, H), Image.AFFINE, (1 / z, 0, W / 2 * (1 - 1 / z) + dx / z, 0, 1 / z, H / 2 * (1 - 1 / z) + dy / z), Image.BICUBIC)
FA = {'*': (255, 210, 50), '^': (90, 255, 150), '': (255, 255, 255)}
def text(im, t):
    d = ImageDraw.Draw(im); an = [k for k, g in enumerate(UT) if g[0][1] - .04 <= t]
    if an and t < S['ende']:
        g = UT[an[-1]]; zl = [[]]
        for w in g:
            zl[-1].append(w)
            if w[3]: zl.append([])
        zl = [z for z in zl if z]; u = min(1, (t - g[0][1] + .04) / .10); gr = 80 * (1 + .16 * (1 - u) ** 2); y = 1242 - 47 * (len(zl) - 1); akt = max(k for k, w in enumerate(g) if w[1] - .04 <= t) if t >= g[0][1] - .04 else 0; k = 0
        while max(sum(F(gr).getlength(w[0]) for w in z) + F(gr).getlength(' ') * 1.5 * (len(z) - 1) for z in zl) > 770: gr -= 2
        for z in zl:
            br = [F(gr).getlength(w[0]) for w in z]; le = F(gr).getlength(' ') * 1.5; x = 515 - (sum(br) + le * (len(z) - 1)) / 2
            for w, b in zip(z, br):
                da = k <= akt; f = F(gr * (1.10 if k == akt else 1)); c = FA[w[2]] if da and w[2] else (255, 255, 255) if da else (178, 184, 184); d.text((x + b / 2, y), w[0], font=f, fill=c, anchor='mm', stroke_width=10, stroke_fill=(6, 8, 8)); x += b + le; k += 1
            y += 94
    for a, e, s in S['gross']:
        if a <= t < e: u = min(1, (t - a) / .10); d.text((540, 470), s, font=F(250 * (1 + .35 * (1 - u) ** 2)), fill=(255, 210, 50), anchor='mm', stroke_width=16, stroke_fill=(6, 8, 8))
    for a, e, s in S['klein']:
        if a <= t < e: d.text((540, 225), s, font=F(50), fill=(255, 255, 255), anchor='mm', stroke_width=7, stroke_fill=(6, 8, 8))
def eins(i):
    r = np.random.default_rng(i); t = i / FPS; im = bewegt(bild(S['bilder'][i]), t, i); b = np.asarray(im, np.float32) / 255; b = b * rand + gf(r.normal(0, 1, (H, W)).astype(np.float32), .8)[..., None] * .014; im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); text(im, t); im.save(f'{Z}/{i:04d}.png', compress_level=1)
if __name__ == '__main__':
    os.makedirs(Z, exist_ok=True); L = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(len(S['bilder']))
    with Pool(4) as p: p.map(eins, L, chunksize=4)
