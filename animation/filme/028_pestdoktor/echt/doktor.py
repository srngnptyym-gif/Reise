# Der Pestdoktor: gewachster Mantel, Lederhaube, Schnabelmaske mit runden Gläsern, breiter Hut, Handschuhe, Stock. Achsen wie immer: x = links der Person, y hoch, z vorn (Dezimeter)
# doktor.py rechnet den Stoff einer Bewegung: doktor.py <klopft|geht|bett|bitte>  -> $LAGER/pest_<name>.pkl   (vorher drei_d/werkzeug/umgebung.sh laden)
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HE, HE + '/../../014_ripper/echt', HE + '/../../027_radium/echt', HE + '/../../../drei_d']
import wer; from wer import *; from szene import *; from scipy.ndimage import gaussian_filter, maximum_filter
HE = os.path.dirname(os.path.abspath(__file__)); GIFT = (.55, .85, .06)
GRIFF_L = {'1': (0., 0., 1.29), '2': (.33, .33, 1.23), '3': .69, '4': .72, '5': .69}; GRIFF_D = (75, 15); STOCK_R, OBEN, UNTEN = .115, 1.55, 10.55       # Stock: Radius, vom Griff bis zum Knauf, vom Griff bis zur Spitze
def arm_am_stock(g, d, v, pol=(-1, -.55, -.6)):       # Hand am Stock: g = Griffmitte, d = Richtung zum Knauf, v = wohin die Hand zeigt (wird senkrecht zu d gemacht)
    d = ein(d); v = ein(np.asarray(v, float) - d * (np.asarray(v, float) @ d)); f = .469 * d + .883 * v; p = np.cross(d, v); return dict(ziel=tuple(np.asarray(g, float) - .90 * f - .40 * p), pol=pol, finger=tuple(f), flaeche=tuple(p))
def stocklage(k, M): w = M[k.nr['wrist.R']]; R = w[:, :3]; o = R @ k.kopf('wrist.R') + w[:, 3]; f, p = R @ k.hand['R'][0], R @ k.hand['R'][1]; d = ein(.469 * f + .883 * np.cross(f, p)); return o + .90 * f + .40 * p, d       # Griffmitte und Richtung zum Knauf
# ---- Kleidung
SAUM = .95
def robe(k, unten=1.55):       # geschlossener Mantel ab der Taille, bis fast zum Boden
    y1 = k.v[[a for q in k.f['helper-skirt'] for a, _ in q], 1].max()
    def form(p): u = np.clip((y1 - p[:, 1]) / 8.5, 0, 1); a = np.arctan2(p[:, 0], p[:, 2]); f = 1 + .055 * u * np.sin(a * 11 + .6) + .16 * u; return np.stack([p[:, 0] * f, p[:, 1], (p[:, 2] - .1) * f * (1 + .10 * u) + .1], -1)
    r = Kleid(k, 'helper-skirt', lambda c: c[1] > unten, lambda p: .06 + .14 * weich((y1 - .6 - p[:, 1]) / 1.6), 2, form, 'schoss'); lo = r.p[:, 1].min(); saum(r, lambda p: p[:, 1] < lo + .8, [0, 1, 0], lo + .25); y_ = r.p[:, 1]; r.p[:, 1] = np.where(y_ < y1 - 1.2, y1 - 1.2 - (y1 - 1.2 - y_) * (y1 - 1.2 - SAUM) / (y1 - 1.2 - y_.min()), y_)       # bis knapp über die Füße verlängert
    r.rand(lambda p: p[:, 1] > y1 - 1.05, 3); r.art = dict(masse=1.5, zug=34, scher=14, biege=1.8, guete=9, luft=.05); r.halt = np.maximum(r.halt, .22 * np.clip((9.0 - r.p[:, 1]) / 4., 0, 1)); return r
def haubenform(k, ab=.085, na=88, nb=46):       # Lederhaube um Kopf und Hals: Strahlen auf den Kopf, Nase und Ohren weich überbrückt. Gibt (Punkte, Vierecke, Gitter)
    v = k.v[:k.nk]; n1 = k.kopf('neck01')[1]; top = v[:, 1].max(); bv = BVHTree.FromPolygons([tuple(p) for p in v], [tuple(a for a, _ in q) for q in k.f['body'] if v[q[0][0], 1] > n1 - 1.6 and abs(v[q[0][0], 0]) < 2.2]); zk = k.kopf('head')[2]; A = np.linspace(0, 2 * math.pi, na, False); W = np.linspace(-1, 1, nb); mitte = np.array([0, top - 1.05, zk + .20]); R = np.zeros((nb, na)); C = np.zeros((nb, 3)); D = np.zeros((nb, na, 3)); n_h = 26
    for j in range(nb):       # unten Hals: waagerechte Strahlen; oben Kugel
        if j < nb - n_h: u = j / (nb - n_h); C[j] = np.array([0, (n1 + .12) * (1 - u) + mitte[1] * u, (k.kopf('neck01')[2] + .10) * (1 - u) + mitte[2] * u]); el = 0.
        else: C[j] = mitte; el = (j - nb + n_h) / (n_h - 1) * math.pi / 2 * .985
        for i, a in enumerate(A): d = np.array([math.sin(a) * math.cos(el), math.sin(el), math.cos(a) * math.cos(el)]); D[j, i] = d; h = bv.ray_cast(Vector(tuple(C[j] + d * 4)), Vector(tuple(-d)))[0]; R[j, i] = (np.array(h) - C[j]) @ d if h is not None else 1.0
    R = np.minimum(R, 1.75); Z = maximum_filter(R, (5, 5), mode=('nearest', 'wrap')); Z = np.maximum(gaussian_filter(Z, (2.2, 2.6), mode=('nearest', 'wrap')), gaussian_filter(R, (1., 1.), mode=('nearest', 'wrap'))) + ab; P = C[:, None] + D * Z[..., None]; F = [[j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i] for j in range(nb - 1) for i in range(na)]; F.append([(nb - 1) * na + i for i in range(na)]); return P.reshape(-1, 3), F, P
SCHN_L = 2.75
def schnabelform(k, n=44, m=40, auf=0.):       # Schnabel: setzt breit im Gesicht an, läuft gebogen spitz zu. auf: innen (kleiner) für die Füllung
    v = k.v[:k.nk]; au = (k.kopf('eye.L') + k.kopf('eye.R')) / 2; z0 = v[(np.abs(v[:, 0]) < .3) & (np.abs(v[:, 1] - au[1] + .5) < .4), 2].max(); c0 = np.array([0, au[1] - .66, z0 - .42]); V = np.zeros((n, m, 3)); X = np.zeros((n, 3))
    for i in range(n):
        u = i / (n - 1); q = max(1 - u, 0); w = (.66 * q ** .92 + .05 * (1 - u ** 8)) * (1 - auf); h = (.68 * q ** .80 + .055 * (1 - u ** 8)) * (1 - auf); X[i] = c0 + [0, .10 * math.sin(math.pi * u) - .62 * u ** 2.1, .30 * 0 + SCHN_L * (u - .05 * math.sin(math.pi * u))]
        for j in range(m): a = 2 * math.pi * j / m; s, c = math.sin(a), math.cos(a); V[i, j] = X[i] + [w * np.sign(s) * abs(s) ** .92, h * (c if c > 0 else c * .86) * (1 + .05 * max(c, 0) ** 8), 0]
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; F.append([(n - 1) * m + j for j in range(m)][::-1]); return V, F, X
def leder(name, c1, c2, rau=.48, narbe=1., glanz=.12):       # Leder: Poren, Falten, abgewetzte hellere Stellen
    m = mat(name, Roughness=rau, Specular_IOR_Level=.45, Coat_Weight=glanz, Coat_Roughness=.25); n = N(m); co = n('Attribute', attribute_name='ruhe').outputs[1]; g = n('TexNoise', co, Scale=1.3, Detail=6., Roughness=.62); f = n('TexNoise', co, Scale=7., Detail=5., Roughness=.7, Distortion=.6); vo = n('TexVoronoi', co, Scale=26., feature='DISTANCE_TO_EDGE'); po = n.rechne('MULTIPLY', n.rampe(vo.outputs[0], (.0, (1, 1, 1)), (.09, (0, 0, 0))), fern(n, .04))
    q = n.misch(n.rampe(g, (.34, (0, 0, 0)), (.68, (1, 1, 1))), c1, c2); q = n.misch(n.rechne('MULTIPLY', n.rampe(f, (.52, (0, 0, 0)), (.80, (1, 1, 1))), .55), q, tuple(x * .40 for x in c1)); q = n.misch(n.rechne('MULTIPLY', po, .45), q, tuple(x * .35 for x in c1)); n.v(q, n.b.inputs['Base Color']); n.v(n.rampe(f, (.3, (rau * .85,) * 3), (.75, (min(1, rau * 1.3),) * 3)), n.b.inputs['Roughness'])
    b = n('Bump', Strength=.35 * narbe, Distance=.03); n.v(f, b.inputs['Height']); b2 = n('Bump', Strength=.35 * narbe, Distance=.010); n.v(n.rechne('SUBTRACT', 1., po), b2.inputs['Height']); n.v(b.outputs[0], b2.inputs['Normal']); n.v(b2.outputs[0], n.b.inputs['Normal']); return m
def ringform(c, n_, r, d, k_=40, m=10, hoch=1.):       # Wulst um c mit Achse n_, Ringradius r, Dicke d
    n_ = ein(n_); x = ein(np.cross([0, 1, 0], n_)); y = np.cross(n_, x); V = [c + (r + d * math.cos(b)) * (x * math.cos(a) + y * math.sin(a)) + n_ * d * hoch * math.sin(b) for a in np.linspace(0, 2 * math.pi, k_, False) for b in np.linspace(0, 2 * math.pi, m, False)]; return np.array(V), [[i * m + j, ((i + 1) % k_) * m + j, ((i + 1) % k_) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(k_) for j in range(m)]
def kuppe(c, n_, r, h, k_=32, m=8): n_ = ein(n_); x = ein(np.cross([0, 1, 0], n_)); y = np.cross(n_, x); V = [c + r * math.sin(w) * (x * math.cos(a) + y * math.sin(a)) + n_ * h * math.cos(w) for w in np.linspace(1e-3, math.pi / 2, m) for a in np.linspace(0, 2 * math.pi, k_, False)]; return np.array(V), [[i * k_ + j, (i + 1) * k_ + j, (i + 1) * k_ + (j + 1) % k_, i * k_ + (j + 1) % k_] for i in range(m - 1) for j in range(k_)]
def zusammen(L): V, F, n = [], [], 0; [(V.append(v), F.extend([[a + sum(len(q) for q in V[:-1]) for a in f] for f in fs])) for v, fs in L]; return np.concatenate(V), F
def tropfen(p, q, r, m=8): p, q = np.asarray(p, float), np.asarray(q, float); a = ein(q - p); x = ein(np.cross(a, [.3, .5, .8])); y = np.cross(a, x); V = [p + (q - p) * u + r * s * (x * math.cos(w) + y * math.sin(w)) for u, s in ((-.05, .3), (.0, .8), (.25, 1.), (.75, 1.), (1., .8), (1.05, .3)) for w in np.linspace(0, 2 * math.pi, m, False)]; return np.array(V), [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(5) for j in range(m)]       # Nahtstich
class Maske:       # alles am Kopf; stelle(M) bringt es in die Haltung
    def __init__(s, k):
        s.k = k; s.T = []; ha = s.ha = leder('haube', (.030, .021, .015), (.052, .036, .024), .50); sc = s.sc = leder('schnabel', (.190, .128, .074), (.330, .238, .146), .42, 1.2, .22); s.me = metall((.52, .36, .15), .28, name='messing'); fa = mat('naht', Base_Color=(.32, .25, .16, 1), Roughness=.8); s.gl = mat('augenglas', Base_Color=(.004, .005, .004, 1), Roughness=.045, Specular_IOR_Level=.9, Coat_Weight=1., Coat_Roughness=.02); lo = mat('loch', Base_Color=(.002, .002, .002, 1), Roughness=1.)
        P, F, G = haubenform(k); bv = s.bv = BVHTree.FromPolygons([tuple(p) for p in P], [tuple(q) for q in F]); from scipy.spatial import cKDTree
        w = k.W[:k.nk][cKDTree(k.v[:k.nk]).query(P, 6)[1].ravel()]; W = sp.diags([1 / 6] * len(P)) @ sp.kron(sp.eye(len(P)), np.ones((1, 6))) @ w; s.dazu('haube', P, F, ha, W.tocsr())
        V, Fs, X = schnabelform(k); s.V, s.X = V, X; s.dazu('schnabel', V.reshape(-1, 3), Fs, sc); n, m = V.shape[:2]
        # Wulst am Ansatz, Nähte oben und seitlich, Luftlöcher
        au = s.auf(V, 5, .02); L = []; ri = V[5] + (V[5] - X[5]) * .035; x = np.vstack([ri, ri[:1]]); L_ = []
        for a, b in zip(x[:-1], x[1:]): L_.append(tropfen(a, b, .042))
        s.dazu('wulst', *zusammen(L_), ha)
        for j, d in ((0, .0), (10, .0), (30, .0)):
            for i in range(7, n - 5): a, b = s.punkt(i + .12, j), s.punkt(i + .72, j); aus = (V[i, j] - X[i]); aus = ein(aus) * .014; q = np.array([0, .035, 0]) if j else np.array([.035, 0, 0]); L.append(tropfen(a + aus - q, b + aus + q, .013, 6))
        s.dazu('naht', *zusammen(L), fa); L = [kuppe(s.punkt(30 + 2.2 * a, j) + ein(V[31, j] - X[31]) * .002, V[31, j] - X[31], .026, .008, 12, 3) for j in (6, 34) for a in range(4)]; s.dazu('luft', *zusammen(L), lo)
        for q in 'LR':       # runde Gläser in Messing
            v = 1 if q == 'L' else -1; e = k.kopf('eye.' + q); d = ein([.50 * v, .04, .86]); o = np.array([e[0] * 1.42, e[1] + .06, e[2]]); h = bv.ray_cast(Vector(tuple(o + d * 3)), Vector(tuple(-d)))[0]; c = np.array(h) + d * .10; L = [ringform(c, d, .315, .058, 48, 12, 1.6), ringform(c - d * .09, d, .365, .060, 48, 10, 1.8)]; s.dazu('brille', *zusammen(L), s.me); s.dazu('glas', *kuppe(c + d * .03, d, .290, .11), s.gl); s.dazu('niet', *zusammen([kuppe(c + (rot(d, a) @ ein(np.cross([0, 1, 0], d))) * .395 - d * .03, d, .028, .03, 10, 4) for a in range(0, 360, 45)]), s.me)
        s.hut(k)
    def punkt(s, i, j): a = int(i); u = i - a; b = min(a + 1, len(s.V) - 1); return s.V[a, j] * (1 - u) + s.V[b, j] * u
    def auf(s, V, i, d): return V[i] + d
    def dazu(s, name, P, F, m, W=None): o = netz(name, B(P), F, m); merke(o, B(P)); sub(o, 1); s.T.append((o, P, W)); return o
    def hut(s, k):       # flacher breiter Hut, sitzt auf der Haube
        P = s.T[0][1]; y0 = P[:, 1].max(); q = P[(P[:, 1] > y0 - .58) & (P[:, 1] < y0 - .40)]; bx, bz = np.abs(q[:, 0]).max() + .02, (q[:, 2].max() - q[:, 2].min()) / 2 + .02; mz = (q[:, 2].max() + q[:, 2].min()) / 2; r = (bx + bz) / 2; n = 96; fi, _ = gewebe('filz', (.010, .009, .008), (.022, .019, .016), faden=0.01, rau=.92, sheen=.35, dreck=.4); bd = leder('hutband', (.030, .018, .010), (.05, .032, .02), .45); w = eul((-3, 0, 2))
        def bau(prof): return np.array([[x * math.cos(a) * bx / r, z + (.055 * math.sin(3 * a + .7) + .045 * math.sin(5 * a + 2)) * max(0, x / r - 1.05) * .9 - .10 * max(0, x / r - 1.) * abs(math.sin(a)) + .10 * max(0, x / r - 1.) * math.cos(a) ** 2, x * math.sin(a) * bz / r] for x, z in prof for a in np.linspace(0, 2 * math.pi, n, False)]) @ w.T + [0, y0 - .52, mz]
        for prof, m in (([(r * .99, -.04), (r * 1.01, .0), (r * 1.3, -.04), (r * 1.8, -.10), (r * 2.22, -.10), (r * 2.26, -.07), (r * 2.22, -.04), (r * 1.8, -.03), (r * 1.3, .03), (r * 1.06, .10), (r * 1.03, .3), (r * 1.0, .62), (r * .93, .84), (r * .74, .97), (r * .4, 1.02), (.001, 1.02)], fi), ([(r * 1.075, .10), (r * 1.085, .12), (r * 1.06, .34), (r * 1.045, .36)], bd)): s.dazu('hut', bau(prof), [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(len(prof) - 1) for j in range(n)], m)
    def stelle(s, M):
        for o, p, W in s.T: q = s.k.starr(M, 'head', p) if W is None else s.k.beuge(M, p, W); o.data.vertices.foreach_set('co', B(q).astype(np.float32).ravel()); o.data.update()
def stock_bauen():       # Gehstock als ein Teil, Ursprung = Griffmitte, z = zum Knauf
    e = bpy.data.objects.new('stock', None); bpy.context.scene.collection.objects.link(e); ho = holz((.050, .026, .012), (.125, .070, .034), .38, .35, 2, 'stockholz'); me = metall((.52, .36, .15), .26, name='knauf'); r = STOCK_R; r_ = np.random.default_rng(2); pr = [(.0001, -UNTEN), (r * .55, -UNTEN + .02)] + [(r * (.62 + .38 * u) * (1 + .05 * math.sin(u * 23) * r_.uniform(.5, 1)), -UNTEN + .1 + (UNTEN + OBEN - .35) * u) for u in np.linspace(0, 1, 34)] + [(.0001, OBEN - .22)]
    T = [dreh('stab', pr, ho, 20), dreh('zwinge', [(r * .50, -UNTEN - .02), (r * .74, -UNTEN), (r * .76, -UNTEN + .5), (r * .70, -UNTEN + .52)], me, 20), dreh('knauf', [(r * .9, OBEN - .42), (r * 1.18, OBEN - .40), (r * 1.18, OBEN - .30), (r * .95, OBEN - .26), (r * 1.3, OBEN - .20), (r * 1.62, OBEN - .06), (r * 1.70, OBEN + .06), (r * 1.45, OBEN + .20), (r * .8, OBEN + .29), (.0001, OBEN + .31)], me, 28)]
    for o in T: o.parent = e
    return e, T
def achsen(d): z = ein(d); x = ein(np.cross(z, [.31, .17, .93])); return x, np.cross(z, x), z
class Doktor:
    def __init__(s, name, ohne=False):
        k = s.k = Koerper(MANN_); a, r = oberteil(k), robe(k); s.a, s.r = a, r
        if ohne or os.environ.get('OHNESTOFF'): M = np.stack([k.pose(p) for p in BEW[name]()]); E = [np.stack([k.beuge(m, t.p, t.W) for m in M]) for t in (a, r)]
        else: M, E = pickle.load(open(f'{LAGER}/pest_{name}.pkl', 'rb'))
        n1 = k.kopf('neck01')[1]; y0 = k.kopf('root')[1]; h = lambda v: n1 + (v - 5.39); wa, _ = gewebe('wachstuch', (.0095, .0090, .0085), (.021, .019, .016), faden=90, rau=.55, sheen=.08, dreck=.55, glanz=.28); s.wa = wa; le = leder('handschuh', (.040, .022, .012), (.075, .044, .024), .46); s.le = le; wa.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .5
        dz = [(*band(a, y0 + 1.05, .34, .10), le, 0, .05, 1)]       # schlicht: nur ein Gürtel; die Haube läuft in einen glatten Schulterkragen aus (Gugel)
        s.D = Darsteller(k, M, [(a, E[0], wa, .05), (r, E[1], wa, .05)], dz, [('hand', hand_kopf(k, 99.), le)], None, schuhe(k, mat('stiefel', Base_Color=(.014, .010, .008, 1), Roughness=.30, Coat_Weight=.4)), (0, 0, 0), 0.); s.D.ha[0][0].modifiers.new('dick', 'DISPLACE').strength = .012; s.D.ha[0][0].modifiers['dick'].mid_level = 0
        s.hose = hose(k); s.ho = netz('hose', B(s.hose.p), s.hose.F, mat('strumpf', Base_Color=(.010, .009, .008, 1), Roughness=.9)); sub(s.ho, 1); s.m = Maske(k); s.E0 = E[0]; s.gugel_bauen(wa); s.e, s.sT = stock_bauen(); s.M = M; s.obj = s.D.obj + [s.ho, s.go] + [x[0] for x in s.m.T] + s.sT; s.n = len(M)
    def gugel_bauen(s, m, na=96, nr=16):       # glatter Schulterkragen: Ringe um den Hals, liegen auf dem Mantel, Gewichte vom Körper weich verteilt
        k = s.k; c = k.kopf('neck01'); bv = BVHTree.FromPolygons([tuple(p) for p in s.a.p], [tuple(f) for f in s.a.F]); V = np.zeros((nr, na, 3)); A = np.linspace(0, 2 * math.pi, na, False)
        for i, a in enumerate(A):
            R = np.linspace(.62, 1.62 + .22 * abs(math.sin(a)) ** 2 + .10 * max(0, math.cos(a)), nr); y = c[1] + 1.05
            for j, r_ in enumerate(R):
                x, z = r_ * math.sin(a), c[2] + .12 + r_ * math.cos(a) * .96; h = bv.ray_cast(Vector((x, c[1] + 4, z)), Vector((0, -1, 0)))[0]; y = min(y, h[1] + .15) if h is not None and j > 1 else (c[1] + 1.0 if j == 0 else c[1] + .55 if j == 1 else y - .12); V[j, i] = x, y, z
        V[:, :, 1] = gaussian_filter(V[:, :, 1], (.8, 2.5), mode=('nearest', 'wrap')); V[-1, :, 1] -= .05; from scipy.spatial import cKDTree
        P = V.reshape(-1, 3); w = k.W[:k.nk][cKDTree(k.v[:k.nk]).query(P, 60)[1].ravel()]; s.gW = (sp.diags([1 / 60] * len(P)) @ sp.kron(sp.eye(len(P)), np.ones((1, 60))) @ w).tocsr(); s.gP = P; s.gn = (nr, na); F = [[j * na + i, (j + 1) * na + i, (j + 1) * na + (i + 1) % na, j * na + (i + 1) % na] for j in range(nr - 1) for i in range(na)]; s.go = netz('gugel', B(P), F, m); merke(s.go, B(P)); q = s.go.modifiers.new('dick', 'SOLIDIFY'); q.thickness = .07; q.offset = 1; sub(s.go, 1)
    def gugel(s, i, M):       # mit dem Körper beugen, dann überall über den Mantel heben und glätten
        p = s.k.beuge(M, s.gP, s.gW); bv = BVHTree.FromPolygons([tuple(q) for q in s.E0[i].astype(float)], [tuple(f) for f in s.a.F]); nr, na = s.gn; d = np.zeros(len(p)); N_ = np.zeros((len(p), 3))
        for j, q in enumerate(p): o, n, _, _ = bv.find_nearest(Vector(tuple(q)), 1.2); N_[j] = n if o is not None else (0, 1, 0); d[j] = max(0, .09 - (q - np.array(o)) @ np.array(n)) if o is not None else 0
        D = d.reshape(nr, na); D = np.maximum(gaussian_filter(maximum_filter(D, (3, 7), mode=('nearest', 'wrap')), (1., 2.6), mode=('nearest', 'wrap')), 0); D[:2] = 0; Nn = gaussian_filter(N_.reshape(nr, na, 3), (1., 3., 0), mode=('nearest', 'wrap', 'nearest')); Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True) + 1e-9; q = p.reshape(nr, na, 3) + Nn * D[..., None]; s.go.data.vertices.foreach_set('co', B(q.reshape(-1, 3)).astype(np.float32).ravel()); s.go.data.update()
    def bild(s, i):
        i = int(np.clip(round(i), 0, s.n - 1)); s.D.bild(i); M = s.D.mi; s.m.stelle(M); s.gugel(i, M); s.ho.data.vertices.foreach_set('co', B(s.k.beuge(M, s.hose.p, s.hose.W)).astype(np.float32).ravel()); s.ho.data.update(); g, d = stocklage(s.k, M); s.griff = B(g[None])[0]; dB = B(d[None])[0]; x, y, z = achsen(dB); s.e.matrix_world = Matrix([[x[j], y[j], z[j], s.griff[j]] for j in range(3)] + [[0, 0, 0, 1]]); s.spitze = s.griff - z * UNTEN; s.knauf = s.griff + z * OBEN; return M
    def welt(s, b, p): return B(s.k.starr(s.D.mi, b, np.asarray(p, float)[None]))[0]
    def kopf(s): return s.welt('head', s.k.kopf('head') + [0, .55, .4])
from bewegung import *
if __name__ == '__main__':
    n = sys.argv[1]; k = Koerper(MANN_); M, E = simuliere(k, [oberteil(k), robe(k)], VORLAUF.get(n, lambda P: P)(BEW[n]()), f'{LAGER}/pest_{n}_tmp', vor=30, ruhe=10, sprich=True, reibung=REIB_, hindernis=HINDER.get(n)); pickle.dump((M, [e.astype(np.float32) for e in E]), open(f'{LAGER}/pest_{n}.pkl', 'wb')); print(n, 'fertig', [e.shape for e in E], flush=True)
