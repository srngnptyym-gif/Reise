# Satellitenkarte selbst gebaut: freies Gelände (AWS Terrain Tiles), Farben aus NASA Blue Marble, Grenzen Natural Earth / US Census.
# karte.py <Datenordner>  baut dort global.png, ost.png (Ostküste), nj.png (New Jersey) und die Flaggenmaske
import sys, json, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
D = sys.argv[1]; Image.MAX_IMAGE_PIXELS = None
my = lambda la, z: (1 - np.log(np.tan(np.radians(la)) + 1 / np.cos(np.radians(la))) / math.pi) / 2 * 2 ** z * 256
def gelaende(ord_, z, lo0, lo1, la0, la1, w):       # Höhe in Metern, gleichmäßig in Grad
    import glob, os
    k = [tuple(map(int, os.path.basename(p)[:-4].split('_'))) for p in glob.glob(f'{D}/{ord_}/*.png')]; x0, y0 = min(a for a, _ in k), min(b for _, b in k); x1, y1 = max(a for a, _ in k), max(b for _, b in k); M = np.zeros(((y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256), np.float32)
    for a, b in k: t = np.asarray(Image.open(f'{D}/{ord_}/{a}_{b}.png').convert('RGB'), np.float32); M[(b - y0) * 256:(b - y0 + 1) * 256, (a - x0) * 256:(a - x0 + 1) * 256] = t[..., 0] * 256 + t[..., 1] + t[..., 2] / 256 - 32768
    h = round(w * (la1 - la0) / (lo1 - lo0)); la = np.linspace(la1, la0, h); lo = np.linspace(lo0, lo1, w); yy = my(la, z) - y0 * 256; xx = (lo + 180) / 360 * 2 ** z * 256 - x0 * 256; out = np.zeros((h, w), np.float32)
    for i in range(0, h, 512): out[i:i + 512] = mc(M, np.meshgrid(yy[i:i + 512], xx, indexing='ij'), order=1, mode='nearest')
    return out
def topo(p, obj):       # TopoJSON -> {name: [Ringe]}
    t = json.load(open(p)); s, tr = t['transform']['scale'], t['transform']['translate']; A = [np.cumsum(np.array(a), 0) * s + tr for a in t['arcs']]; ring = lambda r: np.concatenate([(A[i] if i >= 0 else A[~i][::-1]) for i in r]); O = {}
    for g in t['objects'][obj]['geometries']: q = g.get('arcs', []); q = [q] if g['type'] == 'Polygon' else q; O[g.get('properties', {}).get('name', g.get('id'))] = [ring(r) for p_ in q for r in p_]
    return O
def fuelle(ringe, lo0, lo1, la0, la1, w, h, linie=0):
    f = 1; im = Image.new('L', (w * f, h * f)); d = ImageDraw.Draw(im)
    for r in ringe:
        p = [((x - lo0) / (lo1 - lo0) * w * f, (la1 - y) / (la1 - la0) * h * f) for x, y in r]
        if len(p) > 2: d.line(p + p[:1], fill=255, width=linie) if linie else d.polygon(p, fill=255)
    return np.asarray(im, np.float32) / 255
def male(H, land, blau, pxm):       # Satellitenlook: Schattierung, Wald und Feld, Türkis im Flachwasser
    s = 1 / pxm; gy, gx = np.gradient(gf(H, .8)); ub = np.where(land > .5, 9., 1.6) * s; nx, ny = -gx * ub, -gy * ub; l = 1 / np.sqrt(nx * nx + ny * ny + 1); sch = np.clip((-.62 * nx * -1 * -1 + .62 * ny * -1 + .72) * l / .72, .25, 1.7)
    tief = np.clip(-H, 0, 6000); a = np.exp(-tief / 14)[..., None]; b = np.exp(-tief / 160)[..., None]; c = np.clip(tief / 5200, 0, 1)[..., None]; meer = np.array([.012, .055, .155]) * (1 - .55 * c) + b * np.array([.0, .050, .070]) + a * np.array([.05, .20, .19]); meer = meer * (.65 + .35 * sch[..., None])
    r = np.random.default_rng(1); ra = gf(r.normal(0, 1, H.shape).astype(np.float32), 1.2) * 3.4 + gf(r.normal(0, 1, H.shape).astype(np.float32), 5) * 14; la_ = blau * (1 + .13 * ra[..., None]) * sch[..., None]
    m = gf(land, .7)[..., None]; return np.clip(la_ * m + meer * (1 - m), 0, 1)
if __name__ == '__main__':
    bm = np.asarray(Image.open(f'{D}/tg/package/example/img/earth-blue-marble.jpg').convert('RGB'), np.float32) / 255
    def blau(lo0, lo1, la0, la1, w, h): y, x = np.meshgrid((90 - np.linspace(la1, la0, h)) / 180 * 2048, (np.linspace(lo0, lo1, w) + 180) / 360 * 4096, indexing='ij'); return np.stack([mc(gf(bm[..., i], .8), [y, x], order=1) for i in range(3)], -1).astype(np.float32)
    ne = json.load(open(f'{D}/ne.json')); LAND = []; USA = []
    for f in ne['features']:
        g = f['geometry']; P = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]; R = [np.array(r) for p in P for r in p[:1]]; LAND += R
        if f['properties'].get('ADM0_A3') == 'USA': USA += R
    st = topo(f'{D}/ua/package/states-10m.json', 'states'); np.save(f'{D}/nj_rand.npy', max(st['New Jersey'], key=len))
    for name, ord_, z, box, w in (('ost', 'k8', 8, (-98, -56, 22, 45.5), 6144), ('nj', 'k10', 10, (-76.4, -72.6, 38.8, 41.9), 2600)):
        lo0, lo1, la0, la1 = box; H = gelaende(ord_, z, lo0, lo1, la0, la1, w); h = H.shape[0]; land = fuelle(LAND, *box, w, h); land = np.maximum(land * 1., 0); H = np.where(land > .5, np.maximum(H, .5), np.minimum(H, -.5)); b = blau(*box, w, h); b = b * np.array([1.02, 1.12, .98]) * .95 + .012; im = male(H, land, b, (lo1 - lo0) * 111000 * .77 / w); Image.fromarray((im * 255).astype(np.uint8)).save(f'{D}/{name}.png')
        fl = fuelle(USA, *box, w, h); nj = fuelle(st['New Jersey'], *box, w, h); ra = fuelle(LAND, *box, w, h, 3 if name == 'ost' else 5); njr = fuelle(st['New Jersey'], *box, w, h, 4 if name == 'ost' else 9); Image.fromarray((np.stack([gf(fl, .8), gf(nj, .8), np.maximum(gf(ra, 1.) * .0, gf(njr, 1.2) * 1.3).clip(0, 1)], -1) * 255).astype(np.uint8)).save(f'{D}/{name}_maske.png'); print(name, im.shape)
