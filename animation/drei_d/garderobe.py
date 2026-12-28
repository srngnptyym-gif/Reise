# Kleidung, Haare und Stoffe für die Menschen aus leute.py. Darsteller = Körper + gerechnete Kleidung + Haare, bild(i) stellt ihn auf Bild i.
from leute import *
import pickle
rng = np.random.default_rng(11)
def merke(o, p, name='ruhe'):       # Ruhelage für die Stoffmuster; 'viel' = wo der Leuchtstaub dicht sitzt (Saum, Ärmel, Hände)
    q = np.asarray(p, np.float32); z = q[:, 2]; v = .45 + 1.0 * weich((5.5 - z) / 2.6) + .75 * weich((np.abs(q[:, 0]) - 2.2) / 1.2) + .35 * weich((z - 9.) / 1.) * weich((12.6 - z) / 1.); o.data.attributes.new('viel', 'FLOAT', 'POINT').data.foreach_set('value', v.astype(np.float32)) if 'viel' not in o.data.attributes else None; o.data.attributes.new(name, 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', np.asarray(p, np.float32).ravel())
def gewebe(name, c1, c2, faden=70., rau=.85, sheen=.4, dreck=.35, koerper=0., glut=0, muster=None, glanz=0.):       # Stoff mit Fäden, ungleicher Farbe, etwas Schmutz; glut: Leuchtstaub möglich
    m = mat(name, Roughness=rau, Sheen_Weight=sheen, Sheen_Roughness=.45, Specular_IOR_Level=.25, Coat_Weight=glanz, Coat_Roughness=.35); n = N(m); co = n('Attribute', attribute_name='ruhe').outputs[1]; gr = n('TexNoise', co, Scale=.9, Detail=6., Roughness=.62); fe = n('TexNoise', co, Scale=9., Detail=5., Roughness=.7)
    f = n.misch(n.rampe(gr, (.34, (0, 0, 0)), (.68, (1, 1, 1))), c1, c2); f = n.misch(n.rechne('MULTIPLY', n.rampe(fe, (.45, (0, 0, 0)), (.8, (1, 1, 1))), dreck), f, tuple(x * .45 for x in c1))
    x = n('SeparateXYZ', co); wa = lambda a, s: n.rechne('SINE', n.rechne('MULTIPLY', a, s * 6.283)); w1, w2 = wa(n.rechne('ADD', x.outputs[0], x.outputs[2]), faden / 6.283 * 2), wa(x.outputs[1], faden / 6.283 * 2); we = n.rechne('MULTIPLY', n.rechne('MULTIPLY', w1, w2), fern(n, math.pi / faden, 4., 9.))
    if muster == 'streif': st = n.rampe(n.rechne('ABSOLUTE', wa(n.rechne('ADD', x.outputs[0], n.rechne('MULTIPLY', x.outputs[2], .35)), 1.1)), (.0, (1, 1, 1)), (.045, (0, 0, 0))); f = n.misch(n.rechne('MULTIPLY', st, .5), f, (.32, .31, .29))
    if muster == 'karo': s1, s2 = [n.rampe(wa(x.outputs[i], .8), (.45, (0, 0, 0)), (.55, (1, 1, 1))) for i in (0, 1)]; f = n.misch(n.rechne('MULTIPLY', n.rechne('ADD', s1, s2), .28), f, tuple(q * .35 for q in c1))
    n.v(f, n.b.inputs['Base Color']); b0 = n('Bump', Strength=.22, Distance=.02); n.v(fe, b0.inputs['Height']); b = n('Bump', Strength=.35, Distance=.006); n.v(we, b.inputs['Height']); n.v(b0.outputs[0], b.inputs['Normal']); n.v(b.outputs[0], n.b.inputs['Normal'])
    if koerper: n.b.inputs['Subsurface Weight'].default_value = koerper; n.b.inputs['Subsurface Scale'].default_value = .05
    m['w'] = None; w = None
    if glut: w = staub_an(n, co, glut)
    return m, w
GLUT = (.015, 1., .46)
def staub_an(n, co, dichte=1., maske=None):       # feiner Leuchtstaub in drei Größen, der Wert macht ihn an
    w = n('Value'); w.outputs[0].default_value = 0; S = None; px = weite_px(n)       # Punkte nie kleiner als ein Bildpunkt, sonst blinken sie beim Bewegen
    for sk, r, wahl, st in ((34., .11, .50, .9), (15., .075, .42, 2.0), (6., .040, .5, 3.2)):
        vo = n('TexVoronoi', co, Scale=sk, feature='F1'); z = n('SeparateColor', vo.outputs[1]); ra = n.rechne('MINIMUM', n.rechne('MAXIMUM', n.rechne('MULTIPLY', px, sk * 1.25), r * 2.2), .46); p = n.rechne('POWER', n.rechne('SUBTRACT', 1., n.rechne('DIVIDE', vo.outputs[0], ra), clamp=True), 1.3); p = n.rechne('MULTIPLY', p, n.rechne('POWER', n.rechne('DIVIDE', r * 2.2, ra), 1.7)); p = n.rechne('MULTIPLY', p, n.rampe(z.outputs[0], (1 - wahl * dichte, (0, 0, 0)), (1., (st,) * 3))); S = p if S is None else n.rechne('ADD', S, p)
    wo = n('TexNoise', co, Scale=1.3, Detail=7., Roughness=.72); fl = n.rampe(wo, (.50, (0, 0, 0)), (.86, (1, 1, 1))); S = n.rechne('ADD', n.rechne('MULTIPLY', S, n.rampe(wo, (.34, (.10,) * 3), (.66, (1, 1, 1)))), n.rechne('MULTIPLY', fl, .035)); hz = n('Attribute', attribute_name='viel').outputs[2]; S = n.rechne('MULTIPLY', S, hz)
    if maske is not None: S = n.rechne('MULTIPLY', S, maske)
    n.b.inputs['Emission Color'].default_value = (*GLUT, 1); n.v(n.rechne('MULTIPLY', S, w), n.b.inputs['Emission Strength']); return w
def schattenhaut(k):       # Hände wie echte Haut, zum Kopf hin wird der Mensch zum Schatten
    m = mat('haut', Roughness=.5, Subsurface_Weight=.35, Subsurface_Scale=.05, Specular_IOR_Level=.4); n = N(m); n.b.inputs['Subsurface Radius'].default_value = (1, .32, .16); co = n('Attribute', attribute_name='ruhe').outputs[1]; d = n('Attribute', attribute_name='dunkel').outputs[2]; kn = n('Attribute', attribute_name='rot').outputs[2]
    fl = n('TexNoise', co, Scale=5., Detail=6., Roughness=.6); f = n.misch(n.rampe(fl, (.35, (0, 0, 0)), (.68, (1, 1, 1))), (.60, .36, .26), (.52, .28, .20)); f = n.misch(n.rechne('MULTIPLY', kn, .5), f, (.55, .19, .14)); f = n.misch(d, f, (.0016, .0016, .002)); n.v(f, n.b.inputs['Base Color'])
    n.v(n.misch(d, (.5, .5, .5), (.92, .92, .92)), n.b.inputs['Roughness']); n.v(n.rechne('MULTIPLY', n.rechne('SUBTRACT', 1., d), .4), n.b.inputs['Specular IOR Level']); n.v(n.rechne('MULTIPLY', n.rechne('SUBTRACT', 1., d), .35), n.b.inputs['Subsurface Weight'])
    fa = n('TexNoise', co, Scale=30., Detail=6., Roughness=.7); b = n('Bump', Strength=.35, Distance=.012); n.v(fa, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); w = staub_an(n, co, 1.2, n.rechne('SUBTRACT', 1., d)); return m, w

def koerper_teil(k, name, wahl, m, sub_=1):       # sichtbarer Teil des Körpers; gibt (Objekt, Punktnummern)
    q = [[a for a, _ in x] for x in k.f['body']]; q = [x for x in q if wahl(k.v[x].mean(0), x)]; ix = np.array(sorted({a for x in q for a in x})); nr = {a: i for i, a in enumerate(ix)}; o = netz(name, B(k.v[ix]), [[nr[a] for a in x] for x in q], m); merke(o, B(k.v[ix])); sub(o, sub_); return o, ix
def bob(k, laenge=6.28, n=1700, je=12, dicke=.0052, farbe=(.030, .013, .007), pony=True, kurz=False, welle=0.):       # Haare: fallen von der Kopfhaut über den Kopf. Maße wie im Kopf von frau.py (y ab Körpermitte)
    y0 = k.v[:k.nk, 1].max() - 7.86; v = k.v[:k.nk] - [0, y0, 0]; f = [[a for a, _ in p] for p in k.f['body']]; tri = np.array([t for q in f for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])) if len(q) == 4 and v[q[0], 1] > 5.6]); c = v[tri].mean(1); bv = BVHTree.FromPolygons([tuple(p) for p in v], [q for q in f if v[q[0], 1] > 4.6])
    zs = c[:, 2]; li = np.interp(zs, [-.6, .1, .35, .62, .95, 1.15, 1.3], [6.45, 6.55, 6.95, 7.12, 7.36, 7.46, 7.5]); ok = (c[:, 1] > li) & ~((np.abs(c[:, 0]) > .77) & (c[:, 1] < 7.05) & (zs > -.05)); tri = tri[ok]; fl = np.linalg.norm(np.cross(v[tri[:, 1]] - v[tri[:, 0]], v[tri[:, 2]] - v[tri[:, 0]]), axis=1); w = tri[rng.choice(len(tri), n, p=fl / fl.sum())]; r = rng.random((n, 2)); r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r)
    wz = v[w[:, 0]] * (1 - r.sum(1))[:, None] + v[w[:, 1]] * r[:, :1] + v[w[:, 2]] * r[:, 1:]; kr = np.array([.0, 7.9, .05]); p = 13; S = np.zeros((n, p, 3))
    for i in range(n):
        x = wz[i].copy(); ho, no, _, _ = bv.find_nearest(Vector(x)); no = np.array(no); ra = x - kr; ra[1] = 0; ra = ein(ra); az = abs(math.degrees(math.atan2(x[0], x[2] - .25))); po = (weich((58 - az) / 8) * (x[1] > 7.3)) if pony else 0.; end = (laenge + 1.0 * po + rng.normal(0, .045) + .12 * weich((az - 120) / 40)); off = (.05 + .15 * rng.random() ** .8) * (1 - .45 * po) * (.5 if kurz else 1); d = no * .5 + ra * .8; pf = [x.copy()]; la = 0
        for j in range(90):
            d = d * .72 + np.array([0, -1, 0]) * .30 + ra * .10 * max(0, 1 - j / 14); d = ein(d); x = x + d * .05; la += .05; ho, no, _, _ = bv.find_nearest(Vector(x)); ho, no = np.array(ho), np.array(no); sd = (x - ho) @ no; o = off * min(1, la / .22)
            if sd < o: x = x + no * (o - sd); d = d - no * min(0, d @ no) * .9
            if x[1] < 6.75 and po < .5: x[[0, 2]] += -(x[[0, 2]] - np.array([0, .45])) * .010 * (6.75 - x[1]) / .5
            pf.append(x.copy())
            if x[1] < end or (kurz and la > .32): break
        pf = np.array(pf); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pf, axis=0), axis=1))]; t = np.linspace(0, u[-1], p); S[i] = np.stack([np.interp(t, u, pf[:, a]) for a in range(3)], -1)
    return straehnen(S, je, dicke, farbe, y0, welle)
def straehnen(S, je, dicke, farbe, y0, welle=0.):
    K = np.repeat(S, je, 0); m, p = len(K), S.shape[1]; u = np.linspace(0, 1, p)[None, :, None]; kr = np.sin(u * rng.uniform(3, 9, (m, 1, 1)) + rng.uniform(0, 6, (m, 1, 1))) * rng.normal(0, .010, (m, 1, 3)); K = K + rng.normal(0, .032, (m, 1, 3)) * (1 - .45 * u) + rng.normal(0, .02, (m, 1, 3)) * u + kr * u
    if welle: K = K + np.sin(K[:, :, 1:2] * 9 + K[:, :, :1] * 2) * welle * u
    lo = rng.random(m) < .025; K[lo] += rng.normal(0, .07, (lo.sum(), 1, 3)) * u ** 1.5; K[:, :, 1] += y0; return dict(p=K, dicke=dicke, farbe=farbe)
def dutt(k, n=1500, je=11, farbe=(.05, .018, .008), dicke=.0055):       # hochgesteckt: alle Strähnen nach hinten oben, dort ein Knoten
    y0 = k.v[:k.nk, 1].max() - 7.86; h = bob(k, n=n, je=1, pony=False); W = h['p'][:, 0] - [0, y0, 0]; v = k.v[:k.nk] - [0, y0, 0]; f = [[a for a, _ in p] for p in k.f['body']]; bv = BVHTree.FromPolygons([tuple(p) for p in v], [q for q in f if v[q[0], 1] > 4.6]); z = np.array([0, 7.62, -.62]); S = np.zeros((n, 13, 3))
    for i in range(n):
        a = W[i]
        for j, u in enumerate(np.linspace(0, 1, 13)):
            x = a + (z - a) * u; ho, no, _, _ = bv.find_nearest(Vector(x)); ho, no = np.array(ho), np.array(no); o = (.03 + .17 * math.sin(math.pi * min(1, u * 1.1)) ** .8) * (.75 + .25 * (i % 7) / 7); sd = (x - ho) @ no; S[i, j] = x if u > .97 else ho + no * max(o, sd * .3)
    Kn = np.zeros((420, 13, 3))
    for i in range(420): th = np.linspace(0, 2.2, 13) * math.pi + rng.uniform(0, 6.3); ph = rng.uniform(-1.1, 1.1); ro = .42 * math.cos(ph) * (1 + .03 * np.sin(th * 3)); ax = eul((rng.normal(0, 14), rng.normal(0, 14), 0)); Kn[i] = np.stack([ro * np.cos(th), ro * np.sin(th) * .9, .34 * math.sin(ph) + .05 * np.sin(th)], -1) @ ax.T + z + [0, .12, -.18]
    return straehnen(np.concatenate([S, Kn]), je, dicke, farbe, y0)

class Darsteller:
    """k: Körper; M: Knochen je Bild; stoffe: [(Kleid, Folge, Material, Dicke)]; dazu: [(Punkte, Vierecke, Material, Kleidnummer, Dicke, Feinheit)] wird angeheftet; haut: [(Name, Auswahl, Material)]; haar: dict; starr: [(Objekte mit Punkten, Knochen)]"""
    def __init__(s, k, M, stoffe, dazu=(), haut=(), haar=None, starr=(), ort=(0, 0, 0), dreh=0.):
        s.k, s.M, s.ort, s.R = k, M, np.asarray(ort, float), rot((0, 1, 0), dreh); s.st, s.dz, s.ha, s.obj = [], [], [], []
        for t, folge, m, d in stoffe:
            o = netz(t.name, B(t.p), t.F, m); merke(o, B(t.p)); q = o.modifiers.new('g', 'SMOOTH'); q.iterations = 2; q.factor = .4; q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = d; q.offset = 1; sub(o, 1); s.st.append((o, folge, t)); s.obj.append(o)
        for p, F, m, i, d, fein in dazu:
            h = Haftung(p, stoffe[i][0].p, stoffe[i][0].F); o = netz('dazu', B(p), F, m); merke(o, B(p)); 
            if d: q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = d; q.offset = 1
            if fein: sub(o, fein)
            s.dz.append((o, h, i)); s.obj.append(o)
        for name, wahl, m in haut:
            o, ix = koerper_teil(k, name, wahl, m); p = k.v[ix]; y0 = k.v[:k.nk, 1].max(); attr = lambda n_, w: o.data.attributes.new(n_, 'FLOAT', 'POINT').data.foreach_set('value', np.asarray(w, np.float32)); mitte = np.abs(p[:, 0]) < 1.2
            attr('dunkel', np.where(mitte & (p[:, 1] > 8), weich((p[:, 1] - (y0 - 2.75)) / .55), 0.)); W = k.W[ix]; fi = np.asarray(W[:, [i for b, i in k.nr.items() if b.startswith('finger') and b[8] in '23']].sum(1)).ravel(); attr('rot', fi); s.ha.append((o, p, W)); s.obj.append(o)
        s.haar = None
        if haar: s.haar = (haar['p'], haare('haar', B(haar['p']), haarfarbe(haar['farbe'], .28), haar['dicke'], .35)); s.obj.append(s.haar[1])
        s.starr = []
        for o, p, b in starr: s.starr.append((o, p, b)); s.obj.append(o)
    def ganz(s, p): return B(np.asarray(p) @ s.R.T + s.ort)
    def bild(s, i):
        x = float(np.clip(i, 0, len(s.M) - 1)); a = int(x); b = min(a + 1, len(s.M) - 1); u = x - a; mi = (lambda L: L[a] * (1 - u) + L[b] * u) if u > 1e-3 else (lambda L: L[a]); M = s.mi = mi(s.M)       # i darf zwischen zwei Bildern liegen (Zeitlupe)
        for o, folge, t in s.st: o.data.vertices.foreach_set('co', s.ganz(mi(folge)).astype(np.float32).ravel()); o.data.update()
        for o, h, j in s.dz: o.data.vertices.foreach_set('co', s.ganz(h(mi(s.st[j][1]))).astype(np.float32).ravel()); o.data.update()
        for o, p, W in s.ha: o.data.vertices.foreach_set('co', s.ganz(s.k.beuge(M, p, W)).astype(np.float32).ravel()); o.data.update()
        if s.haar: q = s.haar[0]; s.haar[1].data.points.foreach_set('position', s.ganz(s.k.starr(M, 'head', q.reshape(-1, 3))).astype(np.float32).ravel()); s.haar[1].data.update_tag()
        for o, p, b in s.starr: o.data.vertices.foreach_set('co', s.ganz(s.k.starr(M, b, p)).astype(np.float32).ravel()); o.data.update()
# ---- Schnitte
def hand_kopf(k, ausschnitt=13.6): h = {k.nr[b] for b in k.b if b.startswith(('finger', 'wrist', 'metacarpal'))}; top = np.asarray(k.W.argmax(1)).ravel(); return lambda c, x: (c[1] > ausschnitt and abs(c[0]) < 1.3) or any(top[a] in h for a in x) or (abs(c[0]) > 3.2 and c[1] > 8.2)
def bluse(k, aermel=4.2, weite=.10, puff=.20, name='bluse'):
    t = k.kopf('neck01'); y0 = k.kopf('root')[1]; wahl = lambda c: (c[1] > y0 + 1.0 or abs(c[0]) > 2.3) and c[1] > y0 + .6 and abs(c[0]) < aermel and not (c[1] > t[1] + .28 + .25 * abs(c[0]) and abs(c[0]) < .85 and c[2] <= .3) and not (c[2] > .3 and c[1] > t[1] - .12 + .3 * abs(c[0]) and abs(c[0]) < .85)
    ab = lambda p: weite + puff * weich((np.abs(p[:, 0]) - 1.7) / .7) * weich((aermel - .15 - np.abs(p[:, 0])) / .5) + .10 * weich((y0 + 3.2 - p[:, 1]) / 1.4) * (np.abs(p[:, 0]) < 1.9)
    b = Kleid(k, 'helper-tights', wahl, ab, 2, name=name); b.rand(lambda p: p[:, 1] < y0 + 1.6, 1).rand(lambda p: np.abs(p[:, 0]) > aermel - .6, 1).rand(lambda p: (p[:, 1] > t[1] - .8) & (np.abs(p[:, 0]) < 1.2), 1); b.art = dict(masse=.18, zug=12, biege=.25, scher=4, schrumpf=-.03); return b
def rock(k, unten=3.0, name='rock', weite=1.0):
    y1 = k.v[[a for q in k.f['helper-skirt'] for a, _ in q], 1].max(); 
    def form(p): u = weich((y1 - p[:, 1]) / 5.5); a = np.arctan2(p[:, 0], p[:, 2]); f = 1 + (.10 * np.sin(a * 17) + .05 * np.sin(a * 29 + 1)) * np.minimum(1, .25 + u * 1.2) * .55; return np.stack([p[:, 0] * f * weite, p[:, 1], (p[:, 2] - .1) * f * (1 + .15 * u) * weite + .1], -1)
    r = Kleid(k, 'helper-skirt', lambda c: c[1] > unten, .13, 2, form, name); r.rand(lambda p: p[:, 1] > y1 - .8, 2); r.art = dict(masse=.30, zug=15, biege=.6, scher=5, luft=2.); return r
def gitter(V): a, b = V.shape[:2]; return V.reshape(-1, 3), np.array([[i * b + j, i * b + j + 1, (i + 1) * b + j + 1, (i + 1) * b + j] for i in range(a - 1) for j in range(b - 1)])
def auflegen(t, pts, d, nx=10, ny=24, hoch=0.):       # Stoffstück vorn auf ein Kleid gelegt: pts = (Anteil, links, rechts, Höhe)
    bv = BVHTree.FromPolygons([tuple(p) for p in t.p], [tuple(int(i) for i in q) for q in t.F]); V = np.zeros((ny, nx, 3))
    for j in range(ny):
        u = j / (ny - 1); l, r, y = [np.interp(u, [a[0] for a in pts], [a[i] for a in pts]) for i in (1, 2, 3)]
        for i in range(nx): x = l + (r - l) * i / (nx - 1); h = bv.ray_cast(Vector((x, y, 8)), Vector((0, 0, -1)))[0]; V[j, i] = (x, y, (h.z if h else V[j - 1, i, 2]) + d + hoch * math.sin(math.pi * i / (nx - 1)))
    for _ in range(3): V[1:-1, :, 2] = (V[:-2, :, 2] + 2 * V[1:-1, :, 2] + V[2:, :, 2]) / 4; V[:, 1:-1, 2] = (V[:, :-2, 2] + 2 * V[:, 1:-1, 2] + V[:, 2:, 2]) / 4
    return gitter(V)
def kragen_rund(k, t, weite=.42, tief=.62):       # Bubikragen: beginnt über dem Rand des Halsausschnitts, fällt nach außen und liegt überall auf dem Stoff auf
    n1 = k.kopf('neck01')[1]; bv = BVHTree.FromPolygons([tuple(q) for q in np.r_[t.p, k.v[:k.nk]]], [tuple(int(i) for i in q) for q in t.F] + [tuple(a + len(t.p) for a, _ in q) for q in k.f['body']]); na, nb = 96, 9; V = np.zeros((na, nb, 3)); A = np.linspace(-math.pi * .985, math.pi * .985, na); c = np.array([0, 0, .12])
    p = t.p[(t.p[:, 1] > n1 - 1.) & (np.hypot(t.p[:, 0], t.p[:, 2] - .12) < 1.05)] - c; w = np.arctan2(p[:, 0], -p[:, 2]); ra = np.hypot(p[:, 0], p[:, 2]); ho, we = np.zeros(na), np.zeros(na)
    for i, a in enumerate(A): s = np.abs((w - a + math.pi) % (2 * math.pi) - math.pi) < .20; j = np.argsort(p[s, 1])[-4:]; ho[i] = p[s, 1][j].max(); we[i] = ra[s][j].mean()
    gl = lambda x: np.convolve(np.r_[x[0], x[0], x[0], x[0], x, x[-1], x[-1], x[-1], x[-1]], np.hanning(11)[1:-1] / np.hanning(11).sum(), 'valid'); ho, we = gl(gl(ho)), gl(gl(we))
    for i, a in enumerate(A):
        ri = np.array([math.sin(a), 0, -math.cos(a)])
        for j in range(nb): u = max(j - 1, 0) / (nb - 2); x = c + ri * (we[i] + (.0 if j == 0 else .07 + weite * u)); h = bv.ray_cast(Vector((x[0], ho[i] + .35, x[2])), Vector((0, -1, 0)))[0]; so = ho[i] + (.02 if j == 0 else .035) - (.12 + .52 * weite) * u ** 1.3; y = so if h is None or h[1] < so - .30 or j < 2 else min(h[1] + .05 + .03 * math.sin(u * math.pi), ho[i] + .05); V[i, j] = [x[0], y, x[2]]
    for r in range(5):
        W = V.copy(); W[1:-1] = (V[:-2] + 2 * V[1:-1] + V[2:]) / 4; W[:, 1:-1] = (W[:, :-2] + 2 * W[:, 1:-1] + W[:, 2:]) / 4; V[:, 2:] = W[:, 2:]
        for i in range(na):
            for j in range(1, nb): h, no, _, _ = bv.find_nearest(Vector(V[i, j])); s = (V[i, j] - np.array(h)) @ np.array(no); V[i, j] = V[i, j] + np.array(no) * (.055 - s) if -.6 < s < .055 else V[i, j]
    return gitter(V)
def band(t, y, h, d=.05, n=96, z0=.12):       # Bund oder Gürtel rund um ein Kleid
    bv = BVHTree.FromPolygons([tuple(p) for p in t.p], [tuple(int(i) for i in q) for q in t.F]); V = np.zeros((n + 1, 4, 3))
    for i, a in enumerate(np.linspace(0, 2 * math.pi, n + 1)):
        ri = Vector((math.sin(a), 0, math.cos(a)))
        for j in range(4): o = Vector((0, y - h / 2 + h * j / 3, z0)) + ri * 4; q = bv.ray_cast(o, -ri)[0]; V[i, j] = np.array(q if q else o - ri * 2.6) + np.array(ri) * d
    for _ in range(4): V[1:-1] = (V[:-2] + 2 * V[1:-1] + V[2:]) / 4; V[0] = V[-1] = (V[1] + V[-2]) / 2
    return gitter(V)
def schuhe(k, m, absatz=.45):       # Lederschuhe um die Füße herum gebaut; gibt starre Teile für Darsteller
    R = []; top = k.W[:k.nk]; v = k.v[:k.nk]
    for q in 'LR':
        i = np.asarray(top[:, [n for b, n in k.nr.items() if b.endswith('.' + q) and b.startswith(('foot', 'toe'))]].sum(1)).ravel() > .5; p = v[i]; x0 = p[:, 0].mean(); z0, z1 = p[:, 2].min() - .10, p[:, 2].max() + .16; n, r = 26, 20; V = np.zeros((n, r + 1, 3))
        for a, u in enumerate(np.linspace(0, 1, n)):
            z = z0 + (z1 - z0) * u; s = np.abs(p[:, 2] - np.clip(z, z0 + .3, z1 - .45)) < .28; b = (p[s, 0].max() - p[s, 0].min()) / 2 + .07; c = (p[s, 0].max() + p[s, 0].min()) / 2; h = min(p[s, 1].max(), 1.0) + .06; e = math.sqrt(max(0, 1 - (max(0, abs(u - .5) - .36) / .14) ** 2)); b *= .55 + .45 * e if u < .5 else e ** .8 + .001; h = h * (e ** .7 if u > .5 else .75 + .25 * e)
            for j, w in enumerate(np.linspace(0, math.pi, r + 1)): V[a, j] = (c + b * np.sign(math.cos(w)) * abs(math.cos(w)) ** .7, .02 + h * abs(math.sin(w)) ** .75, z)
        P, F = gitter(V); o = netz('schuh', B(P), F, m); sub(o, 1); R.append((o, P, 'foot.' + q))
    return R
def kopf_huelle(k, ohren=True):
    v = k.v[:k.nk]; y = v[:, 1].max(); s = (v[:, 1] > y - .9) & (v[:, 1] < y - .6); bx = np.abs(v[s, 0]).max() + .015; F = [tuple(a for a, _ in q) for q in k.f['body'] if v[q[0][0], 1] > y - 3.]; return BVHTree.FromPolygons([tuple(p) for p in v], F if ohren else [q for q in F if max(abs(v[a, 0]) for a in q) < bx or v[q[0], 1] < y - 2.])
GLOCKE = dict(wink=(7, 0, 3), luft=.17, innen=[(-.66, 1.30), (-.54, 1.27), (-.36, 1.09), (-.20, 1.02), (.15, 1.01), (.55, .96), (.90, .79), (1.10, .44), (1.15, .001)])       # Innenform der Hüte: Höhe, Halbmesser (in Kopfweiten)
ZYLINDER = dict(wink=(-7, 0, 3), luft=.08, innen=[(-.12, .97), (1.2, .95), (3., .95)])
def anlegen(k, h, hoch=.09):       # kurzes Haar liegt am Kopf an, statt abzustehen
    bv = kopf_huelle(k, False); P = h['p'].reshape(-1, 3).copy()
    for i in range(len(P)): ho, no, _, _ = bv.find_nearest(Vector(P[i])); ho, no = np.array(ho), np.array(no); x = (P[i] - ho) @ no; P[i] = ho + no * (hoch * (1 - math.exp(-max(x, .006) / hoch)))
    return dict(h, p=P.reshape(h['p'].shape))
def unter_hut(k, h, hut, nah=.045):       # Haare, die unter dem Hut liegen, bleiben innerhalb der Hutform und flach am Kopf: nichts sticht durch
    v = k.v[:k.nk]; y0 = v[:, 1].max(); s = (v[:, 1] > y0 - .75) & (v[:, 1] < y0 - .55); mi = np.array([0, y0 - .72, (v[s, 2].max() + v[s, 2].min()) / 2]); bx, bz = np.abs(v[s, 0]).max() + hut['luft'] - .01, (v[s, 2].max() - v[s, 2].min()) / 2 + hut['luft']; r = (bx + bz) / 2; w = eul(hut['wink']); bv = kopf_huelle(k); P = h['p'].reshape(-1, 3).copy(); ho_, in_ = np.array(hut['innen']).T
    for i in np.where(((P - mi) @ w)[:, 1] > -.25)[0]:
        ho, no, _, _ = bv.find_nearest(Vector(P[i])); ho, no = np.array(ho), np.array(no); d = (P[i] - ho) @ no; P[i] = ho + no * min(max(d, .008), nah)
    L = (P - mi) @ w; q = np.hypot(L[:, 0] * r / bx, L[:, 2] * r / bz); g = np.interp(L[:, 1], ho_, in_) * r - .05; f = np.where((L[:, 1] > ho_[0]) & (q > g), g / np.maximum(q, 1e-6), 1.); L[:, [0, 2]] *= f[:, None]; return dict(h, p=(L @ w.T + mi).reshape(h['p'].shape))
def zylinder(k, m, mb, h=2.3, krempe=1.62):       # Zylinder, sitzt auf dem Kopf
    y0 = k.v[:k.nk, 1].max(); K = v = k.v[:k.nk]; s = (v[:, 1] > y0 - .75) & (v[:, 1] < y0 - .55); bx, bz = np.abs(v[s, 0]).max() + .08, (v[s, 2].max() - v[s, 2].min()) / 2 + .08; mz = (v[s, 2].max() + v[s, 2].min()) / 2; r = (bx + bz) / 2; R = []; n = 72
    for prof, mm in (([(r * .98, -.05), (r * 1.0, .02), (r * 1.25, -.03), (r * krempe * .96, .10), (r * krempe, .16), (r * krempe * .985, .20), (r * 1.25, .06), (r * 1.03, .10), (r * .99, .5), (r * .97, 1.2), (r * 1.02, h * .8), (r * 1.09, h - .10), (r * 1.05, h), (r * .6, h + .03), (.001, h + .02)], m), ([(r * 1.035, .11), (r * 1.03, .12), (r * 1.015, .58), (r * .99, .60)], mb)):
        P = np.array([(q * math.cos(a) * bx / r, z + .13 * math.cos(a) ** 2 * (q > r * 1.1), q * math.sin(a) * bz / r) for q, z in prof for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]); w = eul((-7, 0, 3)); P = P @ w.T + [0, y0 - .72, mz]; F = [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(len(prof) - 1) for j in range(n)]; o = netz('hut', B(P), F, mm); sub(o, 1); R.append((o, P, 'head'))
    return R
