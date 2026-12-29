# Ratte und Floh, aus Formeln gebaut (Abstandsfeld -> Netz), mit Fell und Borsten. Schnauze nach -y, z hoch. Ratte in Dezimetern (Körper 2,3 lang), Floh 1 lang (wird passend skaliert)
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HE + '/../../../drei_d']
from orte_echt import *; from dino import kapsel, netz_aus; from dino import weich as wv; from scipy.spatial import cKDTree
def aussen(v, f):       # Vierecke/Dreiecke so drehen, dass die Flächen nach außen zeigen
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; return f if (a * np.cross(b, c)).sum() > 0 else f[:, ::-1]
def ell(P, c, r): r = np.array(r, float); q = (P - np.array(c)) / r; l = np.linalg.norm(q, axis=-1); return (l - 1) * r.min()
def rattenform(P):
    S = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); d = ell(P, (0, .42, .56), (.44, .62, .47)); d = wv(d, kapsel(P, (0, .20, .50), (0, -.45, .47), .40, .31, (1, 1, 1.02)), .14); d = wv(d, kapsel(P, (0, -.45, .50), (0, -.80, .56), .29, .235), .12)
    d = wv(d, kapsel(P, (0, -.80, .575), (0, -1.04, .52), .225, .165, (.95, 1, 1)), .08); d = wv(d, kapsel(P, (0, -1.02, .505), (0, -1.36, .415), .145, .062), .07); d = wv(d, ell(S, (.085, -1.20, .435), (.075, .11, .075)), .05)       # Kopf, Schnauze, Schnurrhaarkissen
    d = wv(d, kapsel(S, (.25, .55, .46), (.34, .26, .20), .27, .12), .07); d = wv(d, kapsel(S, (.34, .30, .16), (.36, .66, .085), .085, .055), .05); d = wv(d, kapsel(S, (.36, .66, .065), (.39, .20, .045), .055, .042), .03)       # Hinterbein und langer Fuß
    d = wv(d, kapsel(S, (.21, -.40, .36), (.24, -.36, .20), .125, .070), .06); d = wv(d, kapsel(S, (.24, -.36, .20), (.225, -.52, .06), .062, .040), .03); d = wv(d, kapsel(S, (.225, -.52, .045), (.235, -.64, .035), .038, .030), .02)
    for i, a in enumerate((-.055, -.02, .02, .055)): d = wv(d, kapsel(S, (.235 + a * .6, -.63, .032), (.235 + a * 1.5, -.75 + abs(a) * .8, .022), .020, .013), .012); d = wv(d, kapsel(S, (.39 + a * .6, .20, .035), (.39 + a * 1.5, .07 + abs(a) * .9, .022), .022, .014), .012)
    return d
def rohrnetz(P, r, m=10):       # Schlauch entlang von Punkten mit eigenem Radius
    P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; x = np.cross(T, [.13, .21, .97]); x /= np.linalg.norm(x, axis=1, keepdims=True) + 1e-9; y = np.cross(T, x); a = np.linspace(0, 2 * math.pi, m, False); r = np.broadcast_to(r, len(P)); return (P[:, None] + r[:, None, None] * (x[:, None] * np.cos(a)[None, :, None] + y[:, None] * np.sin(a)[None, :, None])).reshape(-1, 3)
rohrflaechen = lambda n, m=10: [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(n - 1) for j in range(m)]
class Ratte:
    def __init__(s, fell=42000, saat=3, cache=None):
        c = f"{os.environ.get('LAGER', '/tmp')}/ratte.npz"
        if os.path.exists(c): z = np.load(c); s.v, s.f = z['v'], z['f']
        else: s.v, s.f = netz_aus(rattenform, (-.62, -1.55, -.03), (.62, 1.25, 1.16), .022); np.savez(c, v=s.v, f=s.f)
        s.f = aussen(s.v, s.f)
        r = np.random.default_rng(saat); haut = mat('rattenhaut', Base_Color=(.030, .020, .015, 1), Roughness=.6); rosa = mat('rosa', Base_Color=(.42, .20, .16, 1), Roughness=.45, Subsurface_Weight=.4, Subsurface_Scale=.04); s.o = netz('ratte', s.v, s.f, haut); s.o.data.materials.append(rosa); v = s.v
        mi = v[s.f].mean(1); nackt = ((mi[:, 2] < .10) & (np.abs(mi[:, 0]) > .15)) | (mi[:, 1] < -1.385); s.o.data.polygons.foreach_set('material_index', nackt.astype(np.int32)); s.o.data.update(); tail = mat('schwanz', Base_Color=(.20, .105, .085, 1), Roughness=.55, Subsurface_Weight=.2, Subsurface_Scale=.03); n = N(tail); w = n('TexWave', n('Attribute', attribute_name='laenge').outputs[2], Scale=1.) if False else None
        # Fell: Haare liegen nach hinten an, im Gesicht kurz
        a, b, c_ = v[s.f[:, 0]], v[s.f[:, 1]], v[s.f[:, 2]]; no = np.cross(b - a, c_ - a); fl = np.linalg.norm(no, axis=1); no = no / (fl[:, None] + 1e-12); g = fl * ((mi[:, 2] > .12) | (np.abs(mi[:, 0]) < .15)) * (mi[:, 1] > -1.36); i = r.choice(len(s.f), fell, p=g / g.sum()); u = r.random((fell, 2)); u = np.where((u.sum(1) > 1)[:, None], 1 - u, u); p = a[i] + (b - a)[i] * u[:, :1] + (c_ - a)[i] * u[:, 1:]; nn = no[i]
        hinten = np.stack([0 * p[:, 0], np.full(fell, 1.), np.full(fell, -.28)], 1) + r.normal(0, .16, (fell, 3)); ta = hinten - nn * (hinten * nn).sum(1, keepdims=True); ta /= np.linalg.norm(ta, axis=1, keepdims=True) + 1e-9; l = np.interp(p[:, 1], (-1.4, -1.15, -.85, -.4, .3, 1.), (.022, .035, .075, .13, .17, .16)) * r.uniform(.7, 1.25, fell) * np.interp(p[:, 2], (.1, .3), (.45, 1.)); t = np.linspace(0, 1, 5); s.h = p[:, None] + (l[:, None] * t)[..., None] * (nn[:, None] * (.52 - .30 * t[None, :, None]) + ta[:, None] * (.60 + .30 * t[None, :, None]))
        s.ho = haare('fell', s.h, haarfarbe((.060, .040, .026), .42), .0062, .25); ba = 26; wh = []       # Schnurrhaare
        for q in (-1, 1):
            for k in range(ba // 2): e = np.array([q * (.10 + .02 * r.random()), -1.23 + .10 * r.random(), .44 + .06 * r.random()]); d = ein([q * 1., r.uniform(-.5, .25), r.uniform(-.25, .45)]); L_ = r.uniform(.35, .62); wh.append([e + d * L_ * x + np.array([0, .10, -.10]) * x * x * L_ for x in np.linspace(0, 1, 5)])
        s.w = np.array(wh); s.wo = haare('schnurr', s.w, haarfarbe((.45, .40, .34), .35), .0036, .3); s.t = []
        for q in (-1, 1):       # Ohren: dünne Schalen
            V = []; c0 = np.array([.165 * q, -.76, .73]); ax = ein([.62 * q, -.42, .55]); up = ein(np.array([.34 * q, .10, 1.]) - ax * (np.array([.34 * q, .10, 1.]) @ ax)); si = np.cross(ax, up)
            for i_, ra in enumerate(np.linspace(.0, 1, 7)):
                for a_ in np.linspace(0, 2 * math.pi, 28, False): V.append(c0 + up * (.13 + .165 * ra * math.cos(a_)) + si * .125 * ra * math.sin(a_) + ax * (-.055 * (1 - ra ** 2)))
            F = [[i_ * 28 + j, i_ * 28 + (j + 1) % 28, (i_ + 1) * 28 + (j + 1) % 28, (i_ + 1) * 28 + j] for i_ in range(6) for j in range(28)]; o = netz('ohr', V, F, mat('ohr', Base_Color=(.20, .10, .085, 1), Roughness=.6, Subsurface_Weight=.5, Subsurface_Scale=.06)); k = o.modifiers.new('d', 'SOLIDIFY'); k.thickness = .014; sub(o, 1); s.t.append((o, np.array(V)))
        for q in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=.047, location=(0, 0, 0)); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(mat('auge', Base_Color=(.003, .002, .002, 1), Roughness=.04, Coat_Weight=1.)); V = np.array([x.co[:] for x in o.data.vertices]) + [.150 * q, -.985, .615]; s.t.append((o, V))
        s.sn = 46; s.so = netz('schwanz', rohrnetz(s.schwanz(0.), s.sr(), 12), rohrflaechen(s.sn, 12), tail); s.obj = [s.o, s.ho, s.wo, s.so] + [x[0] for x in s.t]; [setattr(o, 'parent', None) for o in s.obj]
    def sr(s): return np.interp(np.linspace(0, 1, s.sn), (0, .08, 1), (.085, .062, .010)) * (1 + .05 * np.sin(np.arange(s.sn) * 2.4))
    def schwanz(s, t, hoch=0., we=.10): u = np.linspace(0, 1, s.sn); x = (.22 * np.sin(u * 4.2 + .6) + we * np.sin(u * 5 - t * 3.2)) * u ** .8; z = np.maximum(.045 + .40 * np.exp(-u * 6.5) + hoch * u, .02); return np.stack([x, .92 + 2.15 * u, z], 1)
    def form(s, p, t, lauf=0., takt=6.5, kopf=(0, 0, 0)):       # Verformung: Atmen, Schnüffeln, Kopf drehen (nicken, drehen, kippen), Laufen
        p = np.array(p, float); y, z = p[..., 1].copy(), p[..., 2].copy(); at = .012 * math.sin(t * 9.); b = np.exp(-((y - .25) / .45) ** 2) * np.clip(z / .4, 0, 1); p[..., 0] *= 1 + at * b; p[..., 2] += at * .4 * b * np.clip((z - .3) / .4, 0, 1)
        if lauf:       # Trab: Beine schwingen gegengleich, Rücken wippt
            ph = t * takt * 2 * math.pi; se = np.sign(p[..., 0]); vorn = y < -.05; be = np.clip((.36 - z) / .30, 0, 1) * (np.abs(p[..., 0]) > .12); f = np.where(vorn, 1, -1) * se * np.sin(ph); p[..., 1] += lauf * .20 * f * be; p[..., 2] += lauf * be * .085 * np.clip(np.where(vorn, 1, -1) * se * np.cos(ph), 0, 1); p[..., 2] += lauf * (1 - be) * .035 * math.sin(2 * ph) + lauf * .02
        w = weich((-y - .52) / .40); n = 1.2 * math.sin(t * 21) * (.5 + .5 * math.sin(t * 2.3)); R = np.array(Matrix.Rotation(math.radians(kopf[1]), 3, 'Z') @ Matrix.Rotation(math.radians(kopf[0] + n), 3, 'X') @ Matrix.Rotation(math.radians(kopf[2]), 3, 'Y')); c = np.array([0, -.55, .50]); return p + (((p - c) @ R.T + c) - p) * w[..., None]
    def stelle(s, t, ort=(0, 0, 0), dreh=0., lauf=0., kopf=(0, 0, 0), gr=1., hoch=0.):       # dreh: Grad um die Hochachse; 0 = läuft nach -y
        R = np.array(Matrix.Rotation(math.radians(dreh), 3, 'Z')); g = lambda p: (p * gr) @ R.T + np.array(ort); s.o.data.vertices.foreach_set('co', g(s.form(s.v, t, lauf, kopf=kopf)).astype(np.float32).ravel()); s.o.data.update(); s.so.data.vertices.foreach_set('co', g(rohrnetz(s.schwanz(t, hoch), s.sr(), 12)).astype(np.float32).ravel()); s.so.data.update()
        for o, p in s.t: o.data.vertices.foreach_set('co', g(s.form(p, t, lauf, kopf=kopf)).astype(np.float32).ravel()); o.data.update()
        for o, p in ((s.ho, s.h), (s.wo, s.w)): o.data.points.foreach_set('position', g(s.form(p.reshape(-1, 3), t, lauf, kopf=kopf)).astype(np.float32).ravel()); o.data.update_tag()
        s.kopfort = g(s.form(np.array([[0, -1.0, .58]]), t, lauf, kopf=kopf))[0]
# ---- Floh: seitlich flach, Panzerringe, starke Hinterbeine
def flohform(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; u = np.clip((y + .50) / 1.0, 0, 1); mz = .02 + .10 * np.sin(u * math.pi * .9); h = np.interp(u, (0, .06, .16, .30, .55, .80, .93, 1), (.055, .115, .150, .185, .250, .235, .150, .05)); b = h * .52; ri = (u * 10.5) % 1.; k = np.where((u > .16) & (u < .97), .055 * (ri - .35), 0); q = np.hypot(x / (b * (1 + k)), (z - mz) / (h * (1 + k))); d = (q - 1) * b * .8; return np.maximum(d, np.maximum(-.50 - y, y - .50))
BEINE = (dict(a=(.055, -.30, -.075), l=(.10, .15, .13, .11), w0=-20), dict(a=(.065, -.17, -.095), l=(.12, .18, .17, .13), w0=8), dict(a=(.075, -.02, -.115), l=(.17, .29, .29, .22), w0=42))
class Floh:
    def __init__(s, gr=1., farbe=((.075, .020, .006), (.230, .075, .020))):
        c = f"{os.environ.get('LAGER', '/tmp')}/floh.npz"
        if os.path.exists(c): z = np.load(c); s.v, f = z['v'], z['f']
        else: s.v, f = netz_aus(flohform, (-.22, -.56, -.26), (.22, .56, .42), .0085); np.savez(c, v=s.v, f=f)
        f = aussen(s.v, f)
        m = mat('chitin', Roughness=.24, Coat_Weight=.8, Coat_Roughness=.10, Subsurface_Weight=.30, Subsurface_Scale=.05); n = N(m); g = n('Attribute', attribute_name='ruhe').outputs[1]; t = n('TexNoise', g, Scale=6., Detail=5.); y = n('SeparateXYZ', g).outputs[1]; ri = n.rechne('FRACT', n.rechne('MULTIPLY', n.rechne('ADD', y, .5), 10.5)); q = n.misch(n.rampe(t, (.3, (0, 0, 0)), (.7, (1, 1, 1))), *farbe); q = n.misch(n.rampe(ri, (.0, (0, 0, 0)), (.80, (0, 0, 0)), (.97, (1, 1, 1))), q, tuple(x * .25 for x in farbe[0])); n.v(q, n.b.inputs['Base Color']); s.m = m; s.gr = gr; r = np.random.default_rng(8)
        s.o = netz('floh', s.v, f, m); s.o.data.attributes.new('ruhe', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', s.v.astype(np.float32).ravel()); no = np.empty(len(s.v) * 3, np.float32); s.o.data.vertices.foreach_get('normal', no); no = no.reshape(-1, 3); B_ = []       # Borsten: an jedem Ringrand, nach hinten
        for k in range(2, 11):
            yk = -.50 + k / 10.5; i = np.where(np.abs(s.v[:, 1] - yk) < .010)[0]; w = np.arctan2(s.v[i, 0], s.v[i, 2] - .08)
            for a in np.linspace(-2.6, 2.6, 13): j = i[np.abs(w - a).argmin()]; p = s.v[j]; d = ein(no[j] * .42 + np.array([0, 1., 0])); L_ = .085 * r.uniform(.8, 1.2); B_.append([p + d * L_ * x + np.array([0, .01, -.012]) * x * x for x in np.linspace(0, 1, 4)])
        for a in np.linspace(-1.2, 1.2, 9): B_.append([np.array([.045 * math.sin(a) * 1.3, -.36, .02 - .13 * math.cos(a) * 1.0]) + np.array([.02 * math.sin(a), .05, -.02]) * x for x in np.linspace(0, 1, 4)])       # Stachelkamm am Kopf
        s.b = np.array(B_); s.bo = haare('borsten', s.b * gr, haarfarbe((.020, .008, .004), .3), .0045 * gr, .2); s.bn = []
        for q in (-1, 1):
            for i, d in enumerate(BEINE): o = netz('bein', rohrnetz(np.zeros((21, 3)) + np.arange(21)[:, None] * .01, .02, 10), rohrflaechen(21, 10), m); sub(o, 1); s.bn.append((o, q, i))
        for q in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=.021, location=(0, 0, 0)); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(mat('flohauge', Base_Color=(.004, .003, .003, 1), Roughness=.08, Coat_Weight=1.)); s.bn.append((o, q, np.array([x.co[:] for x in o.data.vertices]) + [q * .072, -.385, .055]))
        s.ru = netz('ruessel', rohrnetz([(0, -.46, -.03), (0, -.475, -.10), (0, -.46, -.19)], [.020, .014, .006], 8), rohrflaechen(3, 8), m); s.rv = rohrnetz([(0, -.46, -.03), (0, -.475, -.10), (0, -.46, -.19)], [.020, .014, .006], 8); s.obj = [s.o, s.bo, s.ru] + [x[0] for x in s.bn]
    def beinpunkte(s, q, i, st, mit=False):       # st: 0 geduckt, 1 gestreckt; dazu kleine Bewegung. Hüfte, Knie hoch, Schienbein runter, Fuß
        d = BEINE[i]; a = np.array(d['a']) * [q, 1, 1]; l = d['l']; tief = a + [-.03 * q, 0, .07]; w = math.radians(d['w0']); nach = np.array([0, math.sin(w), 0]); aus = .32 if i < 2 else .22; e1 = a + ein(np.array([q * aus, nach[1] * .5, -.75])) * l[0]; hoch = np.array([q * .42, -.45 + nach[1] * .3 + st * .75, .95 - 1.5 * st]) if i == 2 else np.array([q * .75, nach[1] * .9 - .15, .55 - .6 * st]); e2 = e1 + ein(hoch) * l[1]; e3 = e2 + ein(np.array([q * .28, .55 + nach[1] * .5 if i == 2 else nach[1] * .8, -.95 + .1 * st])) * l[2]; e4 = e3 + ein(np.array([q * .25, (.75 if i == 2 else -.25 + nach[1]), -.18])) * l[3]; return np.array([a, e1, e2, e3, e4]) if not mit else np.array([tief, a, e1, e2, e3, e4])
    def stelle(s, t, A=np.eye(3), ort=(0, 0, 0), st=0., zappel=0.):       # A: Drehung (3x3), ort: Körpermitte
        g = lambda p: (p * s.gr) @ np.asarray(A).T + np.array(ort); s.o.data.vertices.foreach_set('co', g(s.v).astype(np.float32).ravel()); s.o.data.update(); s.ru.data.vertices.foreach_set('co', g(s.rv).astype(np.float32).ravel()); s.ru.data.update(); s.bo.data.points.foreach_set('position', g(s.b.reshape(-1, 3)).astype(np.float32).ravel()); s.bo.data.update_tag()
        for o, q, i in s.bn:
            if not np.isscalar(i): o.data.vertices.foreach_set('co', g(i).astype(np.float32).ravel()); o.data.update(); continue
            P = s.beinpunkte(q, i, st if np.isscalar(st) else st[i]); a0 = P[0] + [-.035 * q, 0, .08]; ph = t * 7 + i * 2.1 + (q > 0) * math.pi; P[2:] += np.array([0, .5, .35]) * zappel * .10 * math.sin(ph) * np.array([[.4], [.8], [1.]]); P[3:] += np.array([0, 0, 1.]) * zappel * .05 * max(0, math.cos(ph)); u = np.linspace(0, 4, 21); k = np.minimum(u.astype(int), 3); W = P[k] + (P[k + 1] - P[k]) * (u - k)[:, None]; W[0] = a0; di = {0: (.040, .046, .024, .014, .006), 1: (.045, .052, .028, .016, .006), 2: (.062, .074, .036, .020, .007)}[i]; r = np.interp(u, (0, .3, 1, 1.45, 2, 2.4, 3, 4), (.004, di[0], di[0] * .75, di[1], di[2], di[2] * 1.05, di[3], di[4])); o.data.vertices.foreach_set('co', g(rohrnetz(W, r, 10)).astype(np.float32).ravel()); o.data.update()
def boden_floh(s): return min(s.beinpunkte(1, i, 0.)[4][2] for i in range(3))
if __name__ == '__main__':       # tiere.py <Ziel.jpg>
    from mensch import *; s = szene(480, 360, 24); s.view_settings.look = 'AgX - Medium High Contrast'; himmel(.5, 'interior'); netz('bo', [(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], putz((.12, .12, .12))); licht((-4, -5, 7), (0, 0, .5), 260, (1, .9, .8), 2); licht((5, 4, 5), (0, 0, .5), 260, (.6, .75, 1), 2); from PIL import Image; L = []; s['pixel'] = .001; w = sys.argv[2] if len(sys.argv) > 2 else 'rf'
    k = kamera((0, 0, 1), (0, 0, 0), 60)
    if 'r' in w:
        R = Ratte()
        for p, kw in (((-5.2, -3.6, 1.7), {}), ((-1.6, -5.2, 1.2), dict(kopf=(-12, 18, 0))), ((-5.5, .5, 1.4), dict(lauf=1.))): R.stelle(.33, **kw); k.location = p; ziel_auf(k, (0, .3, .45)); k.data.lens = 50; s.render.filepath = sys.argv[1] + '_t.png'; bpy.ops.render.render(write_still=True); L.append(Image.open(s.render.filepath).convert('RGB'))
        [setattr(o, 'hide_render', True) for o in R.obj]
    if 'f' in w:
        F = Floh(); h = -boden_floh(F)
        for p, kw in (((-2.4, -.6, .55), {}), ((-1.5, -1.8, .9), dict(zappel=1.)), ((-2.6, .2, .8), dict(st=1.))): F.stelle(.3, np.eye(3), (0, 0, h + .02 + (.25 if 'st' in kw else 0)), **kw); k.location = p; ziel_auf(k, (0, 0, .30)); k.data.lens = 44; s.render.filepath = sys.argv[1] + '_t.png'; bpy.ops.render.render(write_still=True); L.append(Image.open(s.render.filepath).convert('RGB'))
    n = 3; g = Image.new('RGB', (480 * n, 360 * ((len(L) + n - 1) // n))); [g.paste(b, (i % n * 480, i // n * 360)) for i, b in enumerate(L)]; g.save(sys.argv[1], quality=90)
