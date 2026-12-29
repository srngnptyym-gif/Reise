# Figuren des Henker-Films: ein Bausatz für alle. Körper + schlichter Kittel + Beinlinge + Schuhe + Kragen + Kopfbedeckung, Gesichter schwarz.
# Achsen wie immer: x = links der Person, y hoch, z vorn (Dezimeter). Jede Figur bekommt eine Folge von Haltungen; gibt es dazu gerechneten Stoff ($LAGER/henker_<rolle>.pkl), wird er benutzt.
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HE, HE + '/../../028_pestdoktor/echt', HE + '/../../014_ripper/echt', HE + '/../../027_radium/echt', HE + '/../../../drei_d']
import doktor as DK; from doktor import *; from scipy.spatial import cKDTree
HE = os.path.dirname(os.path.abspath(__file__)); BLUTROT = (.50, .010, .008); KOERPER_ = {}
KIND = {'macrodetails/caucasian-male-child': 1, 'macrodetails/universal-male-child-averagemuscle-averageweight': 1.}
def koerper(n):
    if n not in KOERPER_: KOERPER_[n] = Koerper(dict(mann=MANN_, chef=CHEF, kind=KIND)[n])
    return KOERPER_[n]
# ---- Schnitte
def kittel(k, unten=5.0, weite=.13):       # Rockteil bis zum Knie, rundum geschlossen
    y1 = k.v[[a for q in k.f['helper-skirt'] for a, _ in q], 1].max(); le = max(y1 - unten, 1.)
    def form(p): u = np.clip((y1 - p[:, 1]) / le, 0, 1); a = np.arctan2(p[:, 0], p[:, 2]); f = 1 + .05 * u * np.sin(a * 9 + .6) + weite * u; return np.stack([p[:, 0] * f, p[:, 1], (p[:, 2] - .1) * f * (1 + .06 * u) + .1], -1)
    r = Kleid(k, 'helper-skirt', lambda c: c[1] > unten, lambda p: .06 + .12 * weich((y1 - .6 - p[:, 1]) / 1.6), 2, form, 'schoss'); lo = r.p[:, 1].min(); saum(r, lambda p: p[:, 1] < lo + .8, [0, 1, 0], lo + .25)
    r.rand(lambda p: p[:, 1] > y1 - 1.05, 3); r.art = dict(masse=1.0, zug=34, scher=14, biege=1.4, guete=8, luft=.2); r.halt = np.maximum(r.halt, .16 * np.clip((9.0 - r.p[:, 1]) / 3., 0, 1)); return r
def schnitt(k, art): a = oberteil(k); a.art['masse'] = .5; return [a, kittel(k, *art.get('rock', (5.0, .13)))]
# ---- Haut
def rothaut(k, name, haut=((.46, .27, .19), (.37, .195, .135)), handschuh=False, aermel=None):       # Hand, die von den Fingerspitzen her rot werden kann. Gibt (Material, Regler): 0 = normal, 1.3 = ganz rot
    m = mat(name, Roughness=.52, Subsurface_Weight=.0 if handschuh else .10, Subsurface_Scale=.03, Specular_IOR_Level=.35); n = N(m); co = n('Attribute', attribute_name='ruhe').outputs[1]; w = n('Attribute', attribute_name='weg').outputs[2]; kn = n('Attribute', attribute_name='rot').outputs[2]
    fl = n('TexNoise', co, Scale=5., Detail=5., Roughness=.6); f = n.misch(n.rampe(fl, (.35, (0, 0, 0)), (.68, (1, 1, 1))), *haut)
    if not handschuh: f = n.misch(n.rechne('MULTIPLY', kn, .4), f, (.55, .19, .14))
    v = n('Value'); v.outputs[0].default_value = 0.; no = n('TexNoise', co, Scale=3.4, Detail=5., Roughness=.65); d = n.rechne('SUBTRACT', n.rechne('ADD', v, n.rechne('MULTIPLY', n.rechne('SUBTRACT', no, .5), .55)), w); an = n.rampe(d, (.0, (0, 0, 0)), (.07, (1, 1, 1))); r = n.misch(fl, tuple(x * .72 for x in BLUTROT), tuple(x * 1.25 for x in BLUTROT)); f = n.misch(an, f, r); em = n.rechne('MULTIPLY', an, .10)
    if aermel is not None: am = n.rechne('GREATER_THAN', w, 1.72); f = n.misch(am, f, tuple(aermel)); em = n.rechne('MULTIPLY', em, n.rechne('SUBTRACT', 1., am)); n.v(n.rechne('ADD', .52, n.rechne('MULTIPLY', am, .40)), n.b.inputs['Roughness']); n.v(n.rechne('MULTIPLY', n.rechne('SUBTRACT', 1., am), .10), n.b.inputs['Subsurface Weight'])       # weiter oben am Arm ist die Haut Stoff: rutscht der Ärmel hoch, sieht man keinen nackten Ellbogen
    n.v(f, n.b.inputs['Base Color'])
    n.b.inputs['Emission Color'].default_value = (.62, .008, .006, 1); n.v(em, n.b.inputs['Emission Strength']); fa = n('TexNoise', co, Scale=26., Detail=5., Roughness=.7); b = n('Bump', Strength=.30, Distance=.012); n.v(fa, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); return m, v.outputs[0]
def schwarz(): return mat('gesicht', Base_Color=(.0008, .0008, .001, 1), Roughness=1., Specular_IOR_Level=0.)
# ---- Kopfbedeckungen: jede gibt [(Punkte, Vierecke, Material)] in Ruhelage, sitzt am Kopfknochen
def kopfmass(k, tief=.62):
    v = k.v[:k.nk]; y0 = v[:, 1].max(); q = v[(v[:, 1] > y0 - tief - .10) & (v[:, 1] < y0 - tief + .10) & (np.abs(v[:, 0]) < 1.1)]; return y0, np.abs(q[:, 0]).max(), (q[:, 2].max() - q[:, 2].min()) / 2, (q[:, 2].max() + q[:, 2].min()) / 2
def ringe(prof, n=84, welle=0., saat=0):       # Profil (Radiusfaktor, Höhe) -> weiche Drehform mit Unregelmäßigkeit
    r_ = np.random.default_rng(saat); ph = r_.uniform(0, 6.3, 4); A = np.linspace(0, 2 * math.pi, n, False); V = []
    for x, z in prof:
        for a in A: w = welle * max(0, x - 1.02) * (math.sin(3 * a + ph[0]) + .7 * math.sin(5 * a + ph[1]) + .45 * math.sin(9 * a + ph[2])); V.append([x * (1 + .4 * w) * math.sin(a), z + .55 * w, x * (1 + .4 * w) * math.cos(a)])
    return np.array(V), [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(len(prof) - 1) for j in range(n)]
def auf_kopf(k, V, tief=.62, kipp=(0, 0, 0), luft=.05): y0, bx, bz, mz = kopfmass(k, tief); return (V * [bx + luft, 1, bz + luft]) @ eul(kipp).T + [0, y0 - tief, mz]
def barett(k, m, band_, breit=1.55, hoch=.50, kipp=(-6, 0, 9), feder_=None, saat=1):       # flaches weites Barett
    P = [(1.00, -.10), (1.035, .0), (1.03, .16), (1.12, .24), (breit * .92, .26), (breit, .38), (breit * .97, .52), (breit * .78, hoch + .24), (breit * .5, hoch + .36), (breit * .25, hoch + .40), (.001, hoch + .41)]; V, F = ringe(P, 96, .20, saat); y0 = k.v[:k.nk, 1].max(); R = [(auf_kopf(k, V, .66, kipp), F, m)]
    V, F = ringe([(1.03, -.11), (1.075, -.08), (1.075, .12), (1.03, .15)], 72); R.append((auf_kopf(k, V, .66, kipp), F, band_))
    if feder_ is not None:       # Straußenfeder: weicher Bogen von vorn links nach hinten
        q = auf_kopf(k, np.array([[.95, .16, .55]]), .66, kipp)[0]; n = 46; T = np.linspace(0, 1, n); C = np.stack([q[0] + .45 * np.sin(T * 2.2) + .25 * T, q[1] + 1.35 * np.sin(T * 2.3) ** .9 * (1 - .35 * T), q[2] - 2.5 * T], 1); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); r_ = np.random.default_rng(3); V, F = [], []
        for i in range(n):
            b = .46 * math.sin(math.pi * min(1, .12 + T[i] * .92)) ** .7; s_ = ein(np.cross(T_[i], [0, 1, 0])); u = np.cross(s_, T_[i])
            for v in (-1, 1):
                for _ in range(3): a = C[i] + T_[i] * r_.uniform(-.03, .03); w = r_.uniform(.8, 1.15) * b; g = a + v * s_ * w * .8 - u * w * .30 + T_[i] * .30 * w; e = a + v * s_ * w * 1.12 - u * w * .62 + T_[i] * .55 * w; d = T_[i] * .016; j = len(V); V += [a - d, a + d, g + d, g - d, e]; F += [[j, j + 1, j + 2, j + 3], [j + 3, j + 2, j + 4]]
        R.append((np.array(V), F, feder_)); r = np.linspace(.035, .008, n); X = [];
        for c, t, q_ in zip(C, T_, r): x = ein(np.cross(t, [.1, .3, .9])); y = np.cross(t, x); X += [c + q_ * (x * math.cos(a) + y * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 6, False)]
        R.append((np.array(X), [[i * 6 + j, i * 6 + (j + 1) % 6, (i + 1) * 6 + (j + 1) % 6, (i + 1) * 6 + j] for i in range(n - 1) for j in range(6)], feder_))
    return R
def filzhut(k, m, band_, krempe=1.62, hoch=.95, kipp=(-5, 0, 4), saat=2):       # Bauernhut mit weicher Krempe
    P = [(.99, -.06), (1.03, -.02), (1.3, -.03), (krempe, .02), (krempe + .03, .05), (krempe, .08), (1.3, .05), (1.07, .10), (1.04, .30), (1.0, .62), (.90, hoch - .10), (.62, hoch), (.3, hoch - .03), (.001, hoch - .05)]; V, F = ringe(P, 96, .16, saat); V2, F2 = ringe([(1.075, .09), (1.085, .11), (1.065, .26), (1.05, .28)], 72); return [(auf_kopf(k, V, .60, kipp), F, m), (auf_kopf(k, V2, .60, kipp), F2, band_)]
def kappe(k, m, hoch=.62, rand=.10):       # enge Mütze, umgeschlagener Rand
    P = [(1.0, -.04), (1.07, .0), (1.09, .12), (1.06, .22), (1.02, .25), (1.01, .34), (.93, hoch - .06), (.70, hoch + .10), (.36, hoch + .18), (.001, hoch + .20)]; V, F = ringe(P, 72, .05, 5); return [(auf_kopf(k, V, .60, (-7, 0, 0)), F, m)]
class Kragen:       # Schulterkragen: Ringe um den Hals, liegen auf der Jacke (aus dem Pestdoktor), auf Wunsch mit Pelz oder Kette
    def __init__(s, k, a, m, innen=.62, aussen=1.62, na=84, nr=14, hoch=1.05, dick=.07, pelz=None, saat=3):
        s.k, s.a = k, a; c = k.kopf('neck01'); bv = BVHTree.FromPolygons([tuple(p) for p in a.p], [tuple(f) for f in a.F]); V = np.zeros((nr, na, 3)); A = np.linspace(0, 2 * math.pi, na, False); g = float(k.v[:k.nk, 1].max()) / 17.48
        for i, w in enumerate(A):
            R = np.linspace(innen, aussen + .22 * abs(math.sin(w)) ** 2 + .10 * max(0, math.cos(w)), nr) * g; y = c[1] + hoch * g
            for j, r_ in enumerate(R):
                x, z = r_ * math.sin(w), c[2] + .12 + r_ * math.cos(w) * .96; h = bv.ray_cast(Vector((x, c[1] + 4, z)), Vector((0, -1, 0)))[0]; y = min(y, h[1] + .15) if h is not None and j > 1 else (c[1] + (hoch - .05) * g if j == 0 else c[1] + (hoch - .5) * g if j == 1 else y - .12); V[j, i] = x, y, z
        V[:, :, 1] = gaussian_filter(V[:, :, 1], (.8, 2.5), mode=('nearest', 'wrap')); V[-1, :, 1] -= .05; P = V.reshape(-1, 3); w = k.W[:k.nk][cKDTree(k.v[:k.nk]).query(P, 60)[1].ravel()]
        s.W = (sp.diags([1 / 60] * len(P)) @ sp.kron(sp.eye(len(P)), np.ones((1, 60))) @ w).tocsr(); s.P = P; s.n = (nr, na); s.F = [[j * na + i, (j + 1) * na + i, (j + 1) * na + (i + 1) % na, j * na + (i + 1) % na] for j in range(nr - 1) for i in range(na)]; s.o = netz('kragen', B(P), s.F, m); merke(s.o, B(P)); q = s.o.modifiers.new('dick', 'SOLIDIFY'); q.thickness = dick; q.offset = 1; sub(s.o, 1); s.obj = [s.o]; s.pelz = None
        if pelz:       # kurzes dichtes Haar
            r = np.random.default_rng(saat); z = pelz.get('zahl', 9000); L = pelz.get('lang', .34); j = np.sqrt(r.uniform(.04, 1, z)) * (nr - 1.001); i = r.uniform(0, na, z); s.pj, s.pi = j, i; s.pr = r.normal(0, 1, (z, 3)); s.pl = L * r.uniform(.6, 1.1, z); s.pelz = haare('pelz', np.zeros((z, 5, 3)), haarfarbe(pelz.get('farbe', (.30, .19, .10)), .5), pelz.get('dick', .012), .3); s.obj.append(s.pelz)
        s.kette = None
    def kette_an(s, m, reihe=-3, zahl=44, r=.085):       # Kugelkette auf dem Kragen
        s.kr, s.kz, s.krad = reihe % s.n[0], zahl, r; u = np.linspace(0, 2 * math.pi, 10, False); w = np.linspace(0, math.pi, 7); s.ku = np.array([[math.sin(b) * math.cos(a), math.cos(b), math.sin(b) * math.sin(a)] for b in w for a in u]) * r; f = [[i * 10 + j, i * 10 + (j + 1) % 10, (i + 1) * 10 + (j + 1) % 10, (i + 1) * 10 + j] for i in range(6) for j in range(10)]; s.kette = netz('kette', np.zeros((zahl * 70, 3)), [[a + 70 * z for a in q] for z in range(zahl) for q in f], m); s.obj.append(s.kette)
    def stelle(s, M, E):
        p = s.k.beuge(M, s.P, s.W); bv = BVHTree.FromPolygons([tuple(q) for q in np.asarray(E, float)], [tuple(f) for f in s.a.F]); nr, na = s.n; d = np.zeros(len(p)); N_ = np.zeros((len(p), 3))
        for j, q in enumerate(p): o, n, _, _ = bv.find_nearest(Vector(tuple(q)), 1.2); N_[j] = n if o is not None else (0, 1, 0); d[j] = max(0, .09 - (q - np.array(o)) @ np.array(n)) if o is not None else 0
        D = d.reshape(nr, na); D = np.maximum(gaussian_filter(maximum_filter(D, (3, 7), mode=('nearest', 'wrap')), (1., 2.6), mode=('nearest', 'wrap')), 0); D[:2] = 0; Nn = gaussian_filter(N_.reshape(nr, na, 3), (1., 3., 0), mode=('nearest', 'wrap', 'nearest')); Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True) + 1e-9; Q = p.reshape(nr, na, 3) + Nn * D[..., None]; s.o.data.vertices.foreach_set('co', B(Q.reshape(-1, 3)).astype(np.float32).ravel()); s.o.data.update()
        if s.pelz is not None:
            j0 = s.pj.astype(int); i0 = s.pi.astype(int); u, v = (s.pj - j0)[:, None], (s.pi - i0)[:, None]; g = lambda X: (X[j0, i0 % na] * (1 - v) + X[j0, (i0 + 1) % na] * v) * (1 - u) + (X[j0 + 1, i0 % na] * (1 - v) + X[j0 + 1, (i0 + 1) % na] * v) * u; w = g(Q); n = g(Nn); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; ab = g(np.concatenate([Q[1:] - Q[:-1], Q[-1:] - Q[-2:-1]])); ab /= np.linalg.norm(ab, axis=1, keepdims=True) + 1e-9; r0 = ein(n * 1.) if False else n
            ri = r0 * .85 + ab * .45 + .34 * s.pr; ri /= np.linalg.norm(ri, axis=1, keepdims=True); t = np.linspace(0, 1, 5)[None, :, None]; X = w[:, None] + n[:, None] * .04 + s.pl[:, None, None] * (ri[:, None] * t + (ab * .5 + np.array([0, -.35, 0]))[:, None] * t ** 2 * .6); s.pelz.data.points.foreach_set('position', B(X.reshape(-1, 3)).astype(np.float32).ravel()); s.pelz.data.update_tag()
        if s.kette is not None:
            i = np.linspace(0, na, s.kz, False); a = i.astype(int); u = (i - a)[:, None]; c = Q[s.kr, a % na] * (1 - u) + Q[s.kr, (a + 1) % na] * u + (Nn[s.kr, a % na]) * (s.krad + .10); s.kette.data.vertices.foreach_set('co', B((c[:, None] + s.ku[None]).reshape(-1, 3)).astype(np.float32).ravel()); s.kette.data.update()
# ---- die Rollen
def brokat(m, gold=(.60, .33, .055), p=1.75, q=2.3):       # goldenes Rankenmuster auf dem Mantel des Markgrafen
    n = N(m); co = n('SeparateXYZ', n('Attribute', attribute_name='ruhe').outputs[1]); u = n.rechne('ADD', co.outputs[0], n.rechne('MULTIPLY', co.outputs[1], .45)); alt = n.b.inputs['Base Color'].links[0].from_socket; M = None
    for v in (0., .5):
        a, b = [n.rechne('SUBTRACT', n.rechne('FRACT', n.rechne('ADD', n.rechne('DIVIDE', x, d), v)), .5) for x, d in ((u, p), (co.outputs[2], q))]; b = n.rechne('MULTIPLY', b, q / p); r = n.rechne('SQRT', n.rechne('ADD', n.rechne('MULTIPLY', a, a), n.rechne('MULTIPLY', b, b))); w = n.rechne('ARCTAN2', b, a); bl = lambda k, ph, s: n.rechne('MULTIPLY', n.rechne('COSINE', n.rechne('ADD', n.rechne('MULTIPLY', w, k), ph)), s)
        f1 = n.rechne('LESS_THAN', n.rechne('ABSOLUTE', n.rechne('SUBTRACT', r, n.rechne('ADD', .205, bl(4, 0, .075)))), .021); f2 = n.rechne('LESS_THAN', r, n.rechne('ADD', .085, bl(6, .4, .035))); f3 = n.rechne('LESS_THAN', n.rechne('ABSOLUTE', n.rechne('SUBTRACT', r, n.rechne('ADD', .345, bl(4, math.pi, .055)))), .013)
        for f in (f1, f2, f3): M = f if M is None else n.rechne('MAXIMUM', M, f)
    n.v(n.misch(M, alt, gold), n.b.inputs['Base Color']); n.v(n.rechne('MULTIPLY', M, .55), n.b.inputs['Metallic']); n.v(n.rechne('SUBTRACT', .92, n.rechne('MULTIPLY', M, .50)), n.b.inputs['Roughness']); return m
def tuch(n, c1, c2, **w): return gewebe(n, c1, c2, **{**dict(faden=95, rau=.92, sheen=.08, dreck=.45), **w})[0]
F_ = dict(henker=((.0036, .0036, .0040), (.0080, .0078, .0084)), vater=((.300, .150, .022), (.420, .230, .045)), herr=((.050, .010, .085), (.085, .020, .135)), leinen=((.40, .36, .28), (.52, .47, .38)), grau=((.130, .120, .105), (.190, .175, .155)), moos=((.045, .085, .030), (.075, .130, .050)), rost=((.200, .070, .025), (.290, .110, .042)), blau=((.020, .060, .120), (.036, .095, .180)), braun=((.036, .026, .018), (.062, .046, .032)))
ART = dict(
    franz=dict(k='mann', stoff='henker', rock=(4.6, .14), hut='barett', kragen=1, guertel=1),
    vater=dict(k='mann', stoff='vater', rock=(5.4, .16), hut='filz', kragen=0, guertel=1, haar=(.050, .030, .016)),
    markgraf=dict(k='chef', stoff='herr', rock=(3.6, .16), hut='feder', kragen=2, guertel=0),
    nachbar=dict(k='mann', stoff='leinen', rock=(5.4, .14), hut=None, kragen=0, guertel=1, haar=(.035, .020, .012)),
    gefangen=dict(k='mann', stoff='grau', rock=(5.0, .12), hut=None, kragen=0, guertel=0, haar=(.03, .02, .012)),
    kind=dict(k='kind', stoff='vater', rock=(3.6, .16), hut='kappe', kragen=0, guertel=0),
    verletzt=dict(k='mann', stoff='moos', rock=(5.2, .14), hut=None, kragen=0, guertel=1, haar=(.035, .020, .012)), baecker=dict(k='mann', stoff='leinen', rock=(5.0, .14), hut='kappe', kragen=0, guertel=1),
    a=dict(k='mann', stoff='moos', rock=(5.0, .14), hut='kappe', kragen=0, guertel=1), b=dict(k='mann', stoff='braun', rock=(4.4, .14), hut='filz', kragen=1, guertel=0), c=dict(k='chef', stoff='rost', rock=(4.6, .14), hut='kappe', kragen=0, guertel=1), d=dict(k='mann', stoff='blau', rock=(5.2, .14), hut='barett', kragen=0, guertel=1))
class Figur:
    """art: Name aus ART; posen: Liste von Haltungen je Bild; rolle: Name des gerechneten Stoffs (falls vorhanden); rot: (rechts, links) Regler der roten Hand"""
    def __init__(s, art, posen, rolle=None, haende='haut', leicht=False):
        A = s.A = ART[art]; k = s.k = koerper(A['k']); s.t = schnitt(k, A); f = f'{LAGER}/henker_{rolle}.pkl'; s.gerechnet = bool(rolle) and os.path.exists(f) and not os.environ.get('OHNESTOFF')
        if s.gerechnet: s.M, s.E = pickle.load(open(f, 'rb'))
        else: s.M = np.stack([k.pose(p) for p in posen]); s.E = None
        s.n = len(s.M); m = tuch('stoff_' + art, *F_[A['stoff']]); m = brokat(m) if art == 'markgraf' else m; s.m = m; y0 = k.kopf('root')[1]; le = leder('guertel_' + art, (.028, .015, .008), (.05, .028, .016), .5); s.obj, s.L = [], []
        for t in s.t: o = netz(t.name, B(t.p), t.F, m); merke(o, B(t.p)); q = o.modifiers.new('g', 'SMOOTH'); q.iterations = 2; q.factor = .4; q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .05; q.offset = 1; (leicht or sub(o, 1)); s.obj.append(o); s.L.append(('stoff', o, t))
        if A['guertel']: P, Fg = band(s.t[0], y0 + 1.0, .36, .20)[:2]; h = Haftung(P, s.t[0].p, s.t[0].F); o = netz('guertel', B(P), Fg, le); merke(o, B(P)); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .05; q.offset = 1; sub(o, 1); s.obj.append(o); s.L.append(('haft', o, h))
        s.regler = {}
        for q, v in (('R', -1), ('L', 1)):
            wahl = hand_kopf(k, 99.); w_ = k.kopf('wrist.' + q); fi = k.hand[q][0]; lang = max((k.b[f'finger3-3.{q}'][2] - w_) @ fi, .1)
            if haende == 'schwarz': hm = schwarz()
            else: hm, s.regler[q] = rothaut(k, 'hand' + q + art, aermel=np.mean(F_[A['stoff']], 0) * .8)
            o, ix = koerper_teil(k, 'hand' + q, lambda c, x: c[0] * v > 0 and wahl(c, x), hm); p = k.v[ix]; W = k.W[ix]; at = lambda n, w: o.data.attributes.new(n, 'FLOAT', 'POINT').data.foreach_set('value', np.asarray(w, np.float32)); at('weg', 1 - (p - w_) @ fi / lang); at('rot', np.asarray(W[:, [i for b, i in k.nr.items() if b.startswith('finger') and b[8] in '23']].sum(1)).ravel()); s.obj.append(o); s.L.append(('haut', o, (p, W)))
        n1 = k.kopf('neck01')[1]; o, ix = koerper_teil(k, 'kopf', lambda c, x: c[1] > n1 - .9 and abs(c[0]) < 1.3, schwarz()); s.obj.append(o); s.L.append(('haut', o, (k.v[ix], k.W[ix]))); s.kopf_o = o
        h = hose(k) if A['k'] != 'kind' else Kleid(k, 'helper-tights', lambda c: .5 < c[1] < 6.5 and abs(c[0]) < 2.4, .08, 2, name='hose'); o = netz('hose', B(h.p), h.F, tuch('bein_' + art, *[tuple(x * .55 for x in c) for c in F_['braun' if A['stoff'] != 'henker' else 'henker']])); merke(o, B(h.p)); s.obj.append(o); s.L.append(('haut', o, (h.p, h.W)))
        for o, P, b in schuhe(k, mat('schuh', Base_Color=(.014, .010, .008, 1), Roughness=.35, Coat_Weight=.3)): s.obj.append(o); s.L.append(('starr', o, (P, b)))
        # Kopf
        H = A['hut']; fz = lambda n, c1, c2: gewebe(n, c1, c2, faden=.01, rau=.94, sheen=.3, dreck=.3)[0]; T = []
        if H == 'barett': T = barett(k, fz('barett_' + art, *F_[A['stoff']]), le, 1.66, .50, (-7, 0, 12))
        elif H == 'feder': T = barett(k, fz('barett_' + art, (.030, .006, .010), (.055, .012, .018)), metall((.62, .42, .14), .3, name='goldband'), 1.85, .52, (-10, 0, 8), mat('straussfeder', Base_Color=(.72, .66, .56, 1), Roughness=.8, Sheen_Weight=.4, Subsurface_Weight=.1), 4)
        elif H == 'filz': T = filzhut(k, fz('hut_' + art, (.060, .040, .022), (.10, .068, .040)) if art == 'vater' else fz('hut_' + art, (.022, .018, .014), (.040, .032, .025)), le)
        elif H == 'kappe': T = kappe(k, fz('kappe_' + art, (.10, .060, .034), (.15, .092, .055)) if art == 'kind' else fz('kappe_' + art, *F_['leinen']) if art == 'baecker' else fz('kappe_' + art, *[tuple(x * .8 for x in c) for c in F_['grau' if art == 'a' else 'braun']]))
        for V, F, m_ in T: o = netz('hut', B(V), F, m_, True); merke(o, B(V)); sub(o, 1) if len(F[0]) == 4 and m_.name[:5] != 'strau' else None; s.obj.append(o); s.L.append(('starr', o, (V, 'head')))
        s.haar = None
        if A.get('haar') and not H and not leicht: h_ = struppig(anlegen(k, bob(k, n=2600, je=9, pony=False, kurz=True, farbe=A['haar']), .16), .06); s.haar = (h_['p'], haare('haar', B(h_['p']), haarfarbe(h_['farbe'], .4), h_['dicke'] * 1.4, .35)); s.obj.append(s.haar[1])
        s.kragen = None
        if A['kragen'] == 1: s.kragen = Kragen(k, s.t[0], m)
        elif A['kragen'] == 2: s.kragen = Kragen(k, s.t[0], fz('pelzgrund', (.10, .06, .03), (.16, .10, .05)), .66, 1.95, pelz=dict(zahl=15000, farbe=(.17, .085, .035), lang=.36)); s.kragen.kette_an(metall((.80, .52, .16), .22, name='gold'), -2, 46, .10)
        else: s.kragen = Kragen(k, s.t[0], m, .60, 1.02, hoch=.72)       # kleiner Stehkragen schließt den Halsausschnitt
        s.obj += s.kragen.obj; s.i = -1
    def bild(s, i):
        x = float(np.clip(i, 0, s.n - 1)); a = int(x); b = min(a + 1, s.n - 1); u = x - a; mi = (lambda L: L[a] * (1 - u) + L[b] * u) if u > 1e-3 else (lambda L: L[a]); s.stelle(mi(s.M), [mi(e) for e in s.E] if s.E is not None else None); return s.mi
    def stelle(s, M, E=None):
        k = s.k; s.mi = M; E = E or [k.beuge(M, t.p, t.W) for t in s.t]; j = 0
        for typ, o, d in s.L:
            if typ == 'stoff': V = E[j]; j += 1
            elif typ == 'haft': V = d(np.asarray(E[0], float))
            elif typ == 'haut': V = k.beuge(M, *d)
            else: V = k.starr(M, d[1], d[0])
            o.data.vertices.foreach_set('co', B(V).astype(np.float32).ravel()); o.data.update()
        if s.haar: s.haar[1].data.points.foreach_set('position', B(k.starr(M, 'head', s.haar[0].reshape(-1, 3))).astype(np.float32).ravel()); s.haar[1].data.update_tag()
        s.kragen.stelle(M, E[0])
    def welt(s, b, p): return B(s.k.starr(s.mi, b, np.asarray(p, float)[None]))[0]
    def kopf(s): return s.welt('head', s.k.kopf('head') + [0, .55, .4])
    def hand(s, q='R'): return s.welt('wrist.' + q, s.k.kopf('wrist.' + q) + s.k.hand[q][0] * .7)
    def roete(s, r=None, l=None):
        if r is not None: s.regler['R'].default_value = r
        if l is not None: s.regler['L'].default_value = l
