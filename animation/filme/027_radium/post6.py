# Hausstil fertig machen: Leuchten, Schnitt, Zoomstöße, große bewegte Untertitel. post6.py <Schnitt.json> <Zielordner> <Worte.json> [Bild,Bild,…]
import sys, json, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from scipy.ndimage import gaussian_filter as gf
from multiprocessing import Pool
S, Z, UT = json.load(open(sys.argv[1])), sys.argv[2], json.load(open(sys.argv[3])); W, H, FPS = 1080, 1920, 24; TTF = os.environ['SCHRIFT']; C, SP = {}, {}
def F(g): g = int(g); C.setdefault(g, ImageFont.truetype(TTF, g)); return C[g]
yy, xx = np.mgrid[0:H, 0:W]; rand = (1 - .42 * np.clip((((xx / W - .5) / .75) ** 2 + ((yy / H - .47) / .72) ** 2) - .22, 0, 1))[..., None].astype(np.float32)
GR, GO, RO, WE, ST_ = (70, 255, 150), (255, 200, 60), (255, 62, 48), (255, 255, 255), (178, 190, 205)
# Schlagwörter: Farbe, Wirkung
KEY = {'leuchtet': (GR, 'neon'), 'dunkeln': (GR, 'neon'), 'um': (RO, 'wucht'), '1917': (GO, 'wucht'), 'uhren': (GO, 'ticken'), 'spitz': (GO, 'stich'), 'mund': (RO, 'puls'), 'hundertmal': (GO, 'echo'), 'harmlos': (RO, 'stempel'), 'spaß': (GO, 'huepf'), 'zähne': (GR, 'neon'), 'radium': (GR, 'strahl'), 'knochen': (GR, 'puls'), 'blei': (ST_, 'fall'), 'todkranke': (RO, 'zittern'), 'gericht': (GO, 'wucht'), 'zahlen': (GO, 'huepf'), 'strahlen': (GR, 'strahl')}
rein = lambda w: w.strip('.,:!?').lower()
def wortbild(s, gr, c, key):       # Wort mit Kontur, Verlauf und Leuchten auf durchsichtigem Grund
    k = (s, int(gr), c, key)
    if k in SP: return SP[k]
    f = F(gr); ra = 90 if key else 26; b = int(f.getlength(s)) + 2 * ra; h = int(gr * 1.15) + 2 * ra; m = Image.new('L', (b, h)); ImageDraw.Draw(m).text((b / 2, h / 2), s, font=f, fill=255, anchor='mm'); o = Image.new('L', (b, h)); sw = max(7, int(gr * .075)); ImageDraw.Draw(o).text((b / 2, h / 2), s, font=f, fill=255, anchor='mm', stroke_width=sw, stroke_fill=255)
    M, O = np.asarray(m, np.float32) / 255, np.asarray(o, np.float32) / 255; col = np.array(c, np.float32) / 255; v = np.linspace(0, 1, h)[:, None, None]; u = np.clip((v - ra / h) / (1 - 2 * ra / h), 0, 1); fa = np.clip(col * (1.0 - .26 * u) + (1 - u) ** 1.5 * .55, 0, 1) if key else np.ones((h, 1, 3)) * col; dunkel = np.array([.012, .02, .02]); rgb = dunkel * (1 - M[..., None]) + fa * M[..., None]; a = O
    if key: gl = np.clip(gf(M, 9) * .75 + gf(M, 28) * .95, 0, 1); rgb = np.where(a[..., None] > .01, rgb, col); a2 = np.maximum(a, gl * .85); rgb = rgb * (a / np.maximum(a2, 1e-4))[..., None] + col * (1 - a / np.maximum(a2, 1e-4))[..., None]; a = a2
    else: a = np.maximum(a, gf(O, 8) * .55); rgb = np.where(O[..., None] > .02, rgb, dunkel)
    SP[k] = Image.fromarray((np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)]) * 255).astype(np.uint8), 'RGBA'); return SP[k]
def setz(im, w, x, y, z=1., rot=0., al=1., zy=None):
    b, h = max(2, round(w.width * z)), max(2, round(w.height * (zy or z))); q = w.resize((b, h), Image.BILINEAR)
    if abs(rot) > .05: q = q.rotate(rot, Image.BICUBIC, expand=True)
    if al < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v * al)))
    im.paste(q, (round(x - q.width / 2), round(y - q.height / 2)), q)
def feder(u, k=7., w=22.): return 1 - math.exp(-u * k) * math.cos(u * w) if u > 0 else 0.       # schießt über und federt aus
# Eigene Plätze: steht das Wort schon im Bild, liegt der Untertitel genau darauf oder fällt weg (weg = bis zu dieser Sekunde); bei Mund und Zähnen steht der Text oben
ORT = {'1917': dict(weg=6.05), 'mund': dict(oben=150), 'spaß': dict(oben=140, hoch=385), 'zähne': dict(oben=150), 'radium': dict(klein=265, key=1100, eine=True), 'blei': dict(klein=640, key=850), 'harmlos': dict(klein=735, key=980, weg=99)}
def legen(g):       # Zeilen: Schlagwort allein und groß, der Rest klein daneben/darüber
    L, z = [], []
    for w in g:
        if rein(w[0]) in KEY: (z and L.append((z, False))); L.append(([w], True)); z = []
        else:
            z.append(w)
            if w[3]: L.append((z, False)); z = []
    z and L.append((z, False)); A = []
    for z, key in L:
        t = [w[0].strip('.,:!?').upper() if key else w[0] for w in z]; gr = 250 if key else 94
        while sum(F(gr).getlength(s) for s in t) + F(gr).getlength(' ') * 1.35 * (len(t) - 1) > (690 if key else 740): gr -= 2
        A.append([z, t, key, gr])
    ho = [a[3] * (.98 if a[2] else 1.10) for a in A]; mx = next((ORT[rein(w[0])].get('hoch', 430) for w in g if rein(w[0]) in ORT), 430)
    if sum(ho) > mx: f = mx / sum(ho); A = [[*a[:3], int(a[3] * f)] for a in A]; ho = [h * f for h in ho]
    o = next((ORT[rein(w[0])] for w in g if rein(w[0]) in ORT), {}); y = o['oben'] if 'oben' in o else 1322 - sum(ho); P = []; ks = [a for a in A if not a[2]]
    if 'klein' in o and len(ks) > 1: z, t = sum((a[0] for a in ks), []), sum((a[1] for a in ks), []); gr = 94
    if 'klein' in o and len(ks) > 1:
        while sum(F(gr).getlength(s) for s in t) + F(gr).getlength(' ') * 1.35 * (len(t) - 1) > 830: gr -= 2
        A = [[z, t, False, gr]] + [a for a in A if a[2]]; ho = [a[3] for a in A]
    for (z, t, key, gr), h in zip(A, ho):
        br = [F(gr).getlength(s) for s in t]; le = F(gr).getlength(' ') * 1.35; x = 505 - (sum(br) + le * (len(t) - 1)) / 2
        for w, s, b in zip(z, t, br): P.append((s, w[1], x + b / 2, (o['key'] if key else o['klein']) if 'klein' in o else y + h / 2, gr, key, rein(w[0]))); x += b + le
        y += h
    return P
LG = [legen(g) for g in UT]
def text(im, t):
    an = [k for k, g in enumerate(UT) if g[0][1] - .05 <= t]
    for a, e, s in S['klein']:
        if a <= t < e: setz(im, wortbild(s, 50, WE, False), 540, 225, al=min(1, (e - t) * 6))
    for k, (a, e, s) in enumerate(S['gross']):
        if a <= t < e: u = t - a; setz(im, wortbild(s, 250 + 22 * k, GO, True), 520, 500, .55 + .45 * feder(u + .02, 14, 30), (-1) ** k * (5 - 4 * min(1, u * 8)))
    if not an or t >= S['ende'] + .25: return
    n = an[-1]; ende = UT[n + 1][0][1] - .05 if n + 1 < len(UT) else S['ende'] + .25; aus = min(1, max(0, (ende - t) / .07))
    for q, (s, a, x, y, gr, key, r) in enumerate(LG[n]):
        u = t - a + .05
        if u < 0: continue
        if not key: z = 1.45 - .45 * min(1, u / .10) + .05 * math.sin(min(1, u / .22) * math.pi); setz(im, wortbild(s, gr, WE, False), x, y + 16 * (1 - min(1, u / .10)), z, (1 if q % 2 else -1) * 3.5 * (1 - min(1, u / .14)), min(1, u / .05) * aus); continue
        if t < ORT.get(r, {}).get('weg', 0): continue
        c, art = KEY[r]; w = wortbild(s, gr, c, True); z, rot, dx, dy, al = 1., 0., 0., 0., 1.
        if art == 'neon': al = [.25, 1, .35, .15, 1, .55, 1][min(6, int(u * 24))] if u < .30 else .94 + .06 * math.sin(t * 40); z = 1.02 + .03 * math.sin(u * 6); (u < .29) and setz(im, wortbild(s, gr, (24, 70, 50), True), x, y, 1.)
        if art == 'wucht': z = 1 + 2.1 * max(0, 1 - u / .12) ** 2 + .10 * math.exp(-max(0, u - .12) * 9) * math.cos(u * 40); rot = -7 * max(0, 1 - u / .12); al = min(1, u / .06); dx = 12 * math.exp(-max(0, u - .12) * 9) * math.sin(u * 90) * (u > .12)
        if art == 'ticken': z = .6 + .4 * feder(u, 13, 26); rot = (4 if int(u * 6) % 2 else -4) * (1 - .4 * math.exp(-((u * 6) % 1) * 6))
        if art == 'stich': z = 1; dx = -420 * max(0, 1 - u / .10) ** 2; al = min(1, u / .05); rot = -3 * math.exp(-u * 8) * math.cos(u * 50)
        if art == 'puls': z = (.5 + .5 * feder(u, 12, 24)) * (1 + .07 * max(0, math.sin(u * 9)) ** 3)
        if art == 'huepf': z = .3 + .7 * feder(u, 9, 20); rot = 7 * math.exp(-u * 5) * math.sin(u * 22)
        if art == 'zittern': z = .7 + .3 * feder(u, 14, 24); dx, dy = 5 * math.sin(t * 97), 4 * math.cos(t * 83); rot = 1.2 * math.sin(t * 61)
        if art == 'fall': f = min(1, u / .13); dy = -620 * (1 - f * f); z = 1; al = min(1, u / .04); q_ = math.exp(-max(0, u - .13) * 10) * (u > .13); dy += 14 * q_ * math.cos(u * 45)
        if art == 'echo':
            for j in (2, 1): uj = u - .10 - j * .07; uj > 0 and setz(im, w, x, y - gr * j * .92 * min(1, uj / .12), 1 - .07 * j, 0, (.55, .25)[j - 1] * aus)
            z = .5 + .5 * feder(u, 14, 26)
        if art == 'stempel': z = 1 + 1.9 * max(0, 1 - u / .10) ** 2; rot = 4; al = min(1, u / .05)
        if art == 'strahl':
            z = (.6 + .4 * feder(u, 12, 24)) * (1 + .025 * math.sin(t * 14)); la = Image.new('RGBA', (900, 700)); d = ImageDraw.Draw(la); f = min(1, u / .25)
            for j in range(22): w_ = j * 2 * math.pi / 22 + t * .5; r1 = 190; r2 = r1 + (90 + 110 * (.5 + .5 * math.sin(t * 9 + j * 2.4))) * f; b_ = .035; d.polygon([(450 + 1.45 * r1 * math.cos(w_), 350 + .62 * r1 * math.sin(w_)), (450 + 1.45 * r2 * math.cos(w_ - b_), 350 + .72 * r2 * math.sin(w_ - b_)), (450 + 1.45 * r2 * math.cos(w_ + b_), 350 + .72 * r2 * math.sin(w_ + b_))], fill=(*c, int(120 * f)))
            la = la.filter(ImageFilter.GaussianBlur(5)); setz(im, la, x, y, .92, 0, aus)
        setz(im, w, x + dx, y + dy, z, rot, al * aus)
        if art == 'stempel':
            b, h = F(gr).getlength(s) + 70, gr * 1.02; ra = Image.new('RGBA', (int(b + 60), int(h + 60))); d = ImageDraw.Draw(ra); d.rounded_rectangle((20, 20, b + 40, h + 40), 18, outline=(6, 8, 8, 255), width=22); d.rounded_rectangle((24, 24, b + 36, h + 36), 15, outline=(*c, 255), width=11); setz(im, ra, x + dx, y + dy, z, rot, al * aus)
def bild(q):
    im = Image.open(q).convert('RGB').resize((W, H), Image.LANCZOS); im = im.filter(ImageFilter.UnsharpMask(2.2, 70, 2)); kl = np.asarray(im.resize((W // 4, H // 4), Image.BOX), np.float32) / 255; h = np.clip(kl - .55, 0, 1); g = sum(a * gf(h, (s, s, 0)) for a, s in ((.55, 3.5), (.8, 13), (.7, 34))); g = np.asarray(Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
    b = np.asarray(im, np.float32) / 255; b = 1 - (1 - b) * (1 - g * .85); m = b.mean(2, keepdims=True); b = np.clip(m + (b - m) * 1.14, 0, 1); b = b + .12 * (b * b * (3 - 2 * b) - b) * 2; return Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8))
def bewegt(im, t, i):
    a = max(c for c in S['schnitte'] if c <= i) / FPS; z = 1.03 + .085 * math.exp(-(t - a) * 10); dx = dy = 0
    for q, k in S['stoesse']:
        if 0 <= t - q < .5: u = math.exp(-(t - q) * 9) * k; z += .05 * u; dx += 26 * u * math.sin((t - q) * 95); dy += 34 * u * math.cos((t - q) * 83)
    return im.transform((W, H), Image.AFFINE, (1 / z, 0, W / 2 * (1 - 1 / z) + dx / z, 0, 1 / z, H / 2 * (1 - 1 / z) + dy / z), Image.BICUBIC)
def eins(i):
    if os.path.exists(f'{Z}/{i:04d}.png'): return
    r = np.random.default_rng(i); t = i / FPS; im = bewegt(bild(S['bilder'][i]), t, i); b = np.asarray(im, np.float32) / 255; b = b * rand + gf(r.normal(0, 1, (H, W)).astype(np.float32), .8)[..., None] * .012; im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); text(im, t); im.save(f'{Z}/{i:04d}.png', compress_level=1)
if __name__ == '__main__':
    os.makedirs(Z, exist_ok=True); L = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(len(S['bilder']))
    with Pool(int(os.environ.get('KERNE', 4))) as p: p.map(eins, L, chunksize=4)
