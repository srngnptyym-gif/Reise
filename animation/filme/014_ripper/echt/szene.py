# Jack the Ripper, 5-Sekunden-Probe: eine Gasse, drei Einstellungen. szene.py <Ordner> <Breite> <Proben> gasse[:Sek,Sek…] | stand[:Bildnr,…]   (drei_d/werkzeug/umgebung.sh vorher laden)
import wer; from wer import *; from szenen import *; from orte_echt import *
HIER = os.path.dirname(os.path.abspath(__file__)); ROT = (.50, .012, .010); SEK = 4.32
def lade_():
    if os.environ.get('OHNESTOFF'): k = Koerper(MANN_); n0 = int(round(VOR * FPS)); M = np.stack([k.pose(x) for x in haltungen(k)])[n0:]; return M, [np.stack([k.beuge(m, t.p, t.W) for m in M]) for t in (oberteil(k), rockteil(k))]       # nur mitgedrehte Kleidung, um Licht und Kamera zu prüfen
    return pickle.load(open(f'{LAGER}/ripper{"_p" if PROBE else ""}.pkl', 'rb'))
def halstuch(k, m):       # rotes Halstuch: um den Hals gewickelt, zwei Lagen mit Falten
    v = k.v[:k.nk]; F = [tuple(a for a, _ in q) for q in k.f['body'] if v[q[0][0], 1] > 12 and abs(v[q[0][0], 0]) < 2.6]; bv = BVHTree.FromPolygons([tuple(p) for p in v], F); R = []; A = np.linspace(0, 2 * math.pi, 73)[:-1]; no = k.kopf('neck01'); y0 = no[1] + .10
    for y_, dy, dick, ph in ((y0 + .02, .26, .20, 0.), (y0 + .36, .22, .15, 1.7)):
        V = np.zeros((72, 13, 3))
        for i, a in enumerate(A):
            d = np.array([math.sin(a), 0, math.cos(a)]); hoch = y_ + .16 * math.cos(a + math.pi) + .03 * math.sin(3 * a + ph); c = np.array([0, hoch, no[2] + .12 - .05]); t = bv.ray_cast(Vector(tuple(c + d * 3)), Vector(tuple(-d)))[0]; r = np.linalg.norm(np.array(t) - c) if t is not None else .7
            r = min(r, 1.35)
            for j, w in enumerate(np.linspace(0, 2 * math.pi, 13)): f = 1 + .16 * math.sin(5 * a + 3 * w + ph) + .08 * math.sin(11 * a + ph); V[i, j] = c + d * (r + .05 + dick * .5 * (1 + math.cos(w)) * f) + [0, dy * math.sin(w) * (.9 + .12 * math.sin(4 * a + ph)), 0]
        P = V.reshape(-1, 3); Q = [[i * 13 + j, ((i + 1) % 72) * 13 + j, ((i + 1) % 72) * 13 + j + 1, i * 13 + j + 1] for i in range(72) for j in range(12)]; o = netz('tuch', B(P), Q, m); merke(o, B(P)); sub(o, 1); R.append((o, P, 'neck01'))
    return R
def struppig(h, a=.05, saat=4):       # Strähnen liegen nicht wie ein Helm: jede geht etwas anders, zur Spitze hin mehr
    P = h['p'].copy(); n, m = P.shape[:2]; r = np.random.default_rng(saat); u = np.linspace(0, 1, m)[None, :, None] ** 1.4; bü = r.normal(0, 1, (max(1, n // 14), 1, 3))[r.integers(0, max(1, n // 14), n)]; P += a * u * (r.normal(0, .75, (n, 1, 3)) + .8 * bü) + .28 * a * u * np.sin(np.linspace(0, 7, m)[None, :, None] + r.uniform(0, 6.3, (n, 1, 3))); d = h['dicke']; return dict(h, p=P, dicke=d * .72 if np.isscalar(d) else np.asarray(d) * .72)
def buescheln(h, zahl=170, zug=.8, heben=.05, saat=6):       # kurzes Haar in Büscheln: Nachbarn laufen zur Spitze hin zusammen, manche Büschel stehen etwas höher
    from scipy.spatial import cKDTree
    P = h['p'].copy(); n, m = P.shape[:2]; r = np.random.default_rng(saat); g = r.choice(n, zahl, replace=False); w = cKDTree(P[g, 0]).query(P[:, 0])[1]; u = np.linspace(0, 1, m)[None, :, None]; L = P[g][w]; mi = P[:, 0].mean(0); auf = P[g, 0] - mi; auf /= np.linalg.norm(auf, axis=1, keepdims=True); seit = np.cross(auf, r.normal(0, 1, (zahl, 3))); seit /= np.linalg.norm(seit, axis=1, keepdims=True)
    ziel = L + (heben * r.uniform(-.3, 1.6, (zahl, 1)) * auf + .07 * r.normal(0, 1, (zahl, 1)) * seit)[w][:, None] * u ** 1.3; P += (ziel - P) * zug * u ** .8; return dict(h, p=P)
def fest_machen(D, dz, L):       # Knöpfe und Schnallen bleiben starr: sie gehen mit dem Stoff mit, verziehen sich aber nicht
    D.starre = [(D.dz[i][0], B(np.asarray(dz[i][0], float))) for i in L]
def starr_setzen(D):
    for o, P in D.starre:
        V = np.empty(len(P) * 3, np.float32); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3).astype(float); a, b = P.mean(0), V.mean(0); U, _, Vt = np.linalg.svd((P - a).T @ (V - b)); d = np.sign(np.linalg.det(Vt.T @ U.T)); R = Vt.T @ np.diag([1, 1, d]) @ U.T; o.data.vertices.foreach_set('co', ((P - a) @ R.T + b).astype(np.float32).ravel()); o.data.update()
def lage(P, V): a, b = P.mean(0), V.mean(0); U, _, Vt = np.linalg.svd((P - a).T @ (V - b)); d = np.sign(np.linalg.det(Vt.T @ U.T)); return Vt.T @ np.diag([1, 1, d]) @ U.T, a, b
def block_setzen(D, w=.82, vor=.035):       # Halstuch mit Knoten: hängt als ein steifes Stück am Mantel, nur ein kleiner Rest folgt den Falten
    L = []
    for o, P in D.block: V = np.empty(len(P) * 3, np.float32); o.data.vertices.foreach_get('co', V); L.append(V.reshape(-1, 3).astype(float))
    R, a, b = lage(np.concatenate([P for _, P in D.block]), np.concatenate(L)); n = R @ np.array([0, -1., 0])
    for (o, P), V in zip(D.block, L): o.data.vertices.foreach_set('co', (w * ((P - a) @ R.T + b) + (1 - w) * V + n * vor).astype(np.float32).ravel()); o.data.update()
class Mann:
    def __init__(s, M, E, HB=None):
        k = s.k = Koerper(MANN_); s.HB = HB; a, r = oberteil(k), rockteil(k); n1 = k.kopf('neck01')[1]; h = lambda v: n1 + (v - 5.39)
        ma, _ = gewebe('mantel', (.020, .020, .026), (.034, .034, .042), faden=110, rau=.88, sheen=.30, dreck=.25); re, _ = gewebe('revers', (.010, .010, .013), (.016, .016, .020), faden=170, rau=.45, sheen=.35, dreck=.1); he, _ = gewebe('hemd', (.50, .48, .43), (.58, .55, .50), faden=230, rau=.8, sheen=.1, dreck=.3); tu, _ = gewebe('tuch', tuple(x * .72 for x in ROT), ROT, faden=120, rau=.75, sheen=.35, dreck=.15); ho_, _ = gewebe('hose', (.016, .015, .017), (.026, .025, .028), faden=130, rau=.9, sheen=.15, dreck=.3); hm, _ = schattenhaut(k); kn = mat('knopf', Base_Color=(.030, .026, .022, 1), Roughness=.25, Coat_Weight=.5); q = 1.35
        dz = [(*auflegen(a, [(0, -.42 * q, .42 * q, h(5.22)), (1, -.05, .05, h(3.9))], .085, 20, 34), he, 0, .02, 1)]
        for v in (-1, 1): dz.append((*auflegen(a, [(0, *sorted((v * .44 * q, v * .70 * q)), h(5.30)), (.30, *sorted((v * .32 * q, v * 1.00 * q)), h(4.80)), (.36, *sorted((v * .30 * q, v * .80 * q)), h(4.72)), (.40, *sorted((v * .28 * q, v * .94 * q)), h(4.64)), (1, *sorted((v * .02, v * .14)), h(3.80))], .12, 16, 46, .03), re, 0, .06, 1))
        dz.append((*kragen_rund(k, a, .30, .46), ma, 0, .05, 2)); dz.append((*auflegen(a, [(0, -.16, -.10, h(3.95)), (1, -.13, -.07, k.kopf('root')[1] + .7)], .09, 4, 40), re, 0, .02, 1))       # Knopfleiste
        for v in (-1, 1): dz.append((*auflegen(a, [(0, *sorted((v * .06, v * .34)), h(5.02)), (.55, *sorted((v * .10, v * .52)), h(4.55)), (1, *sorted((v * .22, v * .60)), h(4.02 if v > 0 else 4.18))], .22, 10, 26, .02), tu, 0, .05, 1))       # Enden des Halstuchs
        c = np.asarray(auflegen(a, [(0, -.1, .1, h(5.08)), (1, -.1, .1, h(4.96))], .26, 6, 6)[0]).mean(0); L_ = np.linspace(-1, 1, 9); dz.append((np.array([c + [u * .24, (.115 + .03 * math.cos(3 * u)) * math.sqrt(max(1 - u ** 4, .02)) * math.sin(w), .02 + .12 * math.sqrt(max(1 - u ** 4, .02)) * math.cos(w)] for u in L_ for w in np.linspace(0, 2 * math.pi, 14, False)]), np.array([[i * 14 + j, i * 14 + (j + 1) % 14, (i + 1) * 14 + (j + 1) % 14, (i + 1) * 14 + j] for i in range(8) for j in range(14)]), tu, 0, 0, 1))       # Knoten
        for y_ in (3.45, 2.75, 2.05, 1.35):       # Knöpfe
            for v in (.34, -.50): P, F = auflegen(a, [(0, v - .13, v + .13, h(y_) + .13), (1, v - .13, v + .13, h(y_) - .13)], .10, 9, 9); c = P.mean(0); d = P - c; l = np.maximum(np.abs(d[:, 0]), np.abs(d[:, 1])); rr = np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6); P[:, 0] = c[0] + d[:, 0] * l / rr; P[:, 1] = c[1] + d[:, 1] * l / rr; P[:, 2] += .035 * (1 - (l / .13) ** 4); dz.append((P, F, kn, 0, .03, 1))
        s.hose = hose(k); hut = zylinder(k, mat('seide', Base_Color=(.0045, .0045, .0060, 1), Roughness=.62, Specular_IOR_Level=.22, Sheen_Weight=.35), tu); s.hut = hut
        haar_ = unter_hut(k, struppig(anlegen(k, bob(k, n=3400, pony=False, kurz=True, farbe=(.026, .017, .012)), .14), .055), ZYLINDER, .13); haar_ = struppig(haar_, .022, 9); s.D = Darsteller(k, M, [(a, E[0], ma, .05), (r, E[1], ma, .05)], dz, [('haut', hand_kopf(k, n1 - .1), hm)], haar_, (hut if HB is None else []) + schuhe(k, mat('leder', Base_Color=(.012, .009, .008, 1), Roughness=.25, Coat_Weight=.5)) + halstuch(k, tu), (0, 0, 0), 0.)
        fest_machen(s.D, dz, range(len(dz) - 8, len(dz))); s.D.block = [(s.D.dz[i][0], B(np.asarray(dz[i][0], float))) for i in range(len(dz) - 11, len(dz) - 8)]
        for o_, p_, W_ in s.D.ha: o_.data.attributes['dunkel'].data.foreach_set('value', np.where((np.abs(p_[:, 0]) < 2.4) & (p_[:, 1] > 8), 1., 0.).astype(np.float32))       # Hals und Schultern sind auch Schatten, nur die Hände haben Haut
        for o_, _, _ in s.D.dz[1:4]: sm = o_.modifiers.new('steif', 'SMOOTH'); sm.factor = .5; sm.iterations = 12; o_.modifiers.move(len(o_.modifiers) - 1, 0)       # Revers und Kragen sind steifer als der Mantel
        o = netz('hose', B(s.hose.p), s.hose.F, ho_); merke(o, B(s.hose.p)); sub(o, 1); s.ho = o; s.obj = s.D.obj + [o] + [x[0] for x in hut]; s.M = M
    def bild(s, i):
        i = int(round(i)); s.D.bild(i); starr_setzen(s.D); block_setzen(s.D); M = s.D.mi; s.ho.data.vertices.foreach_set('co', B(s.k.beuge(M, s.hose.p, s.hose.W)).astype(np.float32).ravel()); s.ho.data.update()
        if s.HB is not None:
            for o, p, _ in s.hut: A = s.HB[i]; o.data.vertices.foreach_set('co', B(np.asarray(p) @ A[:, :3].T + A[:, 3]).astype(np.float32).ravel()); o.data.update()
    def welt(s, b, p): return B(s.k.starr(s.D.mi, b, np.asarray(p, float))[None] if np.asarray(p).ndim == 1 else s.k.starr(s.D.mi, b, p))[0]
def stand(b, p):       # Kleidung im neutralen Licht prüfen
    s = bereit(b, p, bel=.3); himmel(.25, 'interior'); M, E = lade_(); m = Mann(M, E); netz('bo', [(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], putz((.12, .12, .12))); licht((-9, -16, 22), (0, 0, 10), 5200, (1, .9, .8), 5); licht((12, 8, 20), (0, 0, 10), 5200, (.6, .75, 1), 4); licht((9, -14, 9), (0, 0, 9), 900, (1, 1, 1), 5); k = kamera((0, -30, 10), (0, 0, 9), 40)
    def f(i): i = int(i); j, w = i % 100, (0, 40, 90, 180)[i // 100 % 10]; nah = i >= 1000; m.bild(j); z = -float(M[j][m.k.nr['root']][2, 3]) - .3; w = math.radians(w); a = 14 if nah else 34; c = 14.6 if nah else 9.4; kam(k, (a * math.sin(w), z - a * math.cos(w), c + (1 if nah else 2)), (0, z, c), 44 if nah else 38)
    return f
# ---- Der Schatten: gleicher Mann, gleicher Mantel, aber er macht etwas anderes. Er behält den Hut auf und hebt eine Hand mit langen Fingern.
SCH_AB = 3.05
def h_schatten(t, P):       # P: Haltung des echten Manns zu dieser Zeit. Ab SCH_AB macht der Schatten nicht mehr mit
    P = dict(P); u = float(kv(t, (SCH_AB, 0), (SCH_AB + .5, 1)))
    if u <= 0: return P
    auf = float(kv(t, (3.55, 0), (4.35, 1))); z = lambda a, b, w: tuple(np.asarray(a, float) * (1 - w) + np.asarray(b, float) * w); w = P['wurzel']; P['wurzel'] = (w[0], w[1] + .02, w[2], w[3])
    for b, v in (('spine05', (0, 0, 0)), ('spine04', (3, -4, 0)), ('spine02', (6 + 4 * auf, -7, 0)), ('neck01', (6 * auf, -4, 0)), ('head', (8 * auf + 1.5 * math.sin(t * 3), -6, 0))): P[b] = z(P.get(b, (0, 0, 0)), v, u)
    g = .5 + .5 * math.sin((t - 3.6) * 4.2); P['armR'] = dict(ziel=(-2.3 - .3 * auf, 9.6 + 5.0 * auf, 2.0 + 1.9 * auf), pol=(-.4, -1, -.3), finger=tuple(ein((.05, .30 + .65 * auf, .95 - .35 * auf))), flaeche=tuple(ein((.93, -.10, .34)))); P['faustR'] = {'1': (.0, .15, .3), **{q: (.02 + .10 * g * (.6 + .15 * j), .22 + .14 * g, .34) for j, q in enumerate('2345')}}; P['spreizR'] = 6 + 11. * auf; P['daumenR'] = (-30, -35); P['clavicle.R'] = (0, 0, -5 * auf); return P
class Schatten:
    def __init__(s, P):
        k = s.k = Koerper(MANN_); s.P = [h_schatten(i / FPS, p) for i, p in enumerate(P)]; s.T = []; v0 = k.v[:k.nk].copy(); f_ = np.array([[a for a, _ in q] for q in k.f['body']]); W = k.W[:k.nk]
        s.fing = []       # je Finger: Punkte, wo sie entlang des Fingers liegen (Abschnitt, Anteil)
        for j in '12345':
            nr = [k.nr[f'finger{j}-{a}.R'] for a in '123']; w_ = np.asarray(W[:, nr].sum(1)).ravel(); ix = np.where(w_ > .3)[0]; J = np.array([k.kopf(f'finger{j}-{a}.R') for a in '123'] + [k.b[f'finger{j}-3.R'][2]]); d = np.diff(J, axis=0); l2 = (d * d).sum(1); t_ = np.clip(np.einsum('naj,aj->na', v0[ix][:, None] - J[:-1], d) / l2, 0, 1); e = np.linalg.norm(v0[ix][:, None] - J[:-1] - t_[..., None] * d, axis=2); g = e.argmin(1); s.fing.append((j, ix, g, t_[np.arange(len(ix)), g], np.minimum(1, w_[ix])))
        for n, p, F, W_ in [('sk', v0, f_, W)] + [(t.name, t.p, t.F, t.W) for t in (oberteil(k), rockteil(k), hose(k))]: o = netz('s_' + n, B(p), F, mat('schwarz', Base_Color=(0, 0, 0, 1))); s.T.append((o, p, W_))
        s.hut = zylinder(k, None, None); s.obj = [x[0] for x in s.T] + [x[0] for x in s.hut]
    def bild(s, i):
        t = i / FPS; k = s.k; M = k.pose(s.P[i]); wz = np.array([0, 0, s.P[i]['wurzel'][2]]); la = float(kv(t, (3.5, 0), (4.3, 1.25))); gr = 1 + .10 * float(kv(t, (3.4, 0), (4.6, 1)))       # die Finger wachsen, der ganze Schatten auch ein wenig
        for n, (o, p, W) in enumerate(s.T):
            q = k.beuge(M, p, W)
            if n == 0 and la > 0:       # Finger verlängern: das Fingergerüst wird länger, die Dicke bleibt und läuft spitz zu
                for j, ix, g, u, w_ in s.fing: J = np.array([k.starr(M, f'finger{j}-{a}.R', k.kopf(f'finger{j}-{a}.R')) for a in '123'] + [k.starr(M, f'finger{j}-3.R', k.b[f'finger{j}-3.R'][2])]); C = J[g] + (J[g + 1] - J[g]) * u[:, None]; z = (g + u) / 3; la_ = la * (.55 if j == '1' else 1); q[ix] = q[ix] * (1 - w_[:, None]) + w_[:, None] * (J[0] + (C - J[0]) * (1 + la_) + (q[ix] - C) * (1 - .62 * min(la, 1) * z)[:, None])
            o.data.vertices.foreach_set('co', B(wz + (q - wz) * gr).astype(np.float32).ravel()); o.data.update()
        for o, p, b in s.hut: o.data.vertices.foreach_set('co', B(wz + (k.starr(M, 'head', p) - wz) * gr).astype(np.float32).ravel()); o.data.update()
def umriss(b, p):       # nur der Schattenmann, gesehen vom Licht aus (so fällt er auf die Wand)
    s = bereit(b, p); s.view_settings.view_transform = 'Standard'; s.world.node_tree.nodes['Background'].inputs[0].default_value = (1, .6, .4, 1); k_ = Koerper(MANN_); sch = Schatten(haltungen(k_)[int(round(VOR * FPS)):]); k = kamera(WLICHT, (0, -13, 11.5), 34)
    def f(i): sch.bild(int(i)); kam(k, WLICHT, (0, -17, 17.5), 120 if os.environ.get('NAH') else 34)
    return f
def drehe_neu(vorher, grad):       # alles, was seit vorher dazukam, um die Hochachse durch den Ursprung drehen
    R = Matrix.Rotation(math.radians(grad), 4, 'Z'); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - vorher:
        if o.parent is None: o.matrix_world = R @ o.matrix_world
WLICHT = (-24, -8.0, 9.5); WR, WL = 9.5, 12.5       # Abstand der rechten und linken Hauswand von der Mitte
def gassenort():       # Häuser, Pflaster, Fenster, Tür (ohne Menschen)
    himmel(.05, 'night'); pflaster(-WL, WR, -30, 46); ho = holz((.018, .013, .010), (.040, .028, .020), .55); ei = metall((.05, .045, .04), .6, .7, 'rohr'); st = putz((.12, .11, .10)); gl = mat('scheibe', Base_Color=(.004, .005, .007, 1), Roughness=.06)
    v = set(bpy.data.objects); mauer(-48, 34, WR, 52, loch=[(-34, -26, 9, 22), (-12, -4, 9, 22)]);       # rechte Wand: x läuft hier von hinten (-48) nach vorn (34)
    for x0 in (-34, -12): quader((x0 + 4, WR + .1, 9.2), (9.4, 1.5, .7), st); quader((x0 + 4, WR, 22.6), (10.4, 1.5, 1.3), st); fenster(x0 + .4, x0 + 7.6, 9.9, 21.8, WR + .5, 2, 3, ho, .45, .5); netz('gl', [(x0, WR + .7, 9.4), (x0 + 8, WR + .7, 9.4), (x0 + 8, WR + .7, 22), (x0, WR + .7, 22)], [(0, 1, 2, 3)], gl, False)
    quader((-7, WR - 1.2, .22), (82, 1.5, .8), st, .1); rohr([(-20, WR - 1.05, 0), (-20, WR - 1.05, 44)], .42, ei); drehe_neu(v, -90)
    v = set(bpy.data.objects); mauer(-34, 48, WL, 52, loch=[(4, 11, 0, 20), (24, 32, 9, 22)]); quader((7.5, WL + .5, 10), (6.6, .6, 20), holz((.030, .010, .008), (.070, .022, .016), .55, .1, 2, 'tuer'), .08); [quader((x, WL - .1, 10), (.8, 1.5, 20.4), ho, .06) for x in (4.1, 10.9)]; quader((7.5, WL - .1, 20.5), (8.2, 1.6, 1.0), ho, .06); quader((7.5, WL - 1.0, .35), (8.4, 2.4, .9), st, .1); quader((28, WL + .1, 9.2), (9.4, 1.5, .7), st); fenster(24.4, 31.6, 9.9, 21.8, WL + .5, 2, 3, ho, .45, .5); wm, ws = licht_stoff('warm', (1, .55, .20), 1.1); netz('gl2', [(24, WL + .7, 9.4), (32, WL + .7, 9.4), (32, WL + .7, 22), (24, WL + .7, 22)], [(0, 1, 2, 3)], wm, False); quader((7, WL - 1.2, .22), (82, 1.5, .8), st, .1); drehe_neu(v, 90)
NEBEL_ = [(0, 30, 18, 60, 46, (.62, .66, .80), .09), (0, 11, 12, 50, 34, (.80, .66, .52), .11), (0, 3.5, 6, 46, 20, (.55, .64, .82), .13), (0, -13.5, 2.0, 40, 8, (.50, .60, .78), .16), (0, -10.5, 11, 40, 34, (.60, .66, .82), .10)]
def gasse(b, p):
    s = bereit(b, p, bel=1.0); gassenort()
    w, l = laterne((-8.6, 17, 0), 18.5); w.default_value = 60; l.energy = 14000
    MM, E = lade_(); k_ = Koerper(MANN_); P = haltungen(k_); n0 = int(round(VOR * FPS)); P = P[n0:]; HB = hutbahn(k_, np.stack([k_.pose(x) for x in haltungen(k_)]))[n0:]; m = Mann(MM, E, HB); sch = Schatten(P); k = kamera((0, -30, 9), (0, 0, 9), 40, 2.4)
    # Lichter: Mond von hinten oben (blau), Laterne hinter ihm (warm), ein tiefes Licht von vorn links wirft den großen Schatten auf die rechte Wand
    mond = licht((3, 26, 44), (0, -8, 9), 9000, (.42, .60, 1), 4); kante = licht((7.5, 2, 20), (0, -10, 11), 1500, (.45, .62, 1), 3); vorn = licht((-9, -27, 17), (0, -11, 11), 900, (1, .80, .60), 4); wand = spot(WLICHT, (WR, -14.0, 17), 40000, (1, .60, .32), 52, .16, 1.)
    bc = bpy.data.collections.new('blocker'); wand.light_linking.blocker_collection = bc; rc = bpy.data.collections.new('ohnemann'); wand.light_linking.receiver_collection = rc
    for o in sch.obj: o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; bc.objects.link(o)
    for o in m.obj: rc.objects.link(o)
    for co_ in rc.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    for li in (mond, kante, vorn, bpy.data.objects['gas']):
        c = bpy.data.collections.new('ohne'); li.light_linking.blocker_collection = c
        for o in sch.obj: c.objects.link(o)
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    ne = [nebel((x, y, z), (g, h), c, 0, sk, name=f'n{i}') for i, (x, y, z, g, h, c, sk) in enumerate(NEBEL_)]
    def f(i):
        t = i / FPS; m.bild(i); sch.bild(i)
        for (st_, ve, o), g_, a in zip(ne, (1.25, .75, .42, .20, .75 * float(kv(t, (0, 1), (1.35, 0)))), (1.2, -1.5, 1.8, -2.0, 1.6)): st_.default_value = g_; ve[0].default_value = a * t * .5
        hk = m.welt('head', k_.kopf('head') + [0, .55, .4])
        if t < 2.0 - 1e-6: u = t / 2.0; ne[3][2].hide_render = False; ne[4][2].hide_render = t > 1.34; kam(k, np.array([2.4 - .9 * u, -30.5 + 1.2 * u, 3.4 + 1.2 * u]) + wackel(t, .05), (-.4, -6 - 2 * u, 10.6 + .9 * u), 34, hoch=.05); wand.data.energy = 26000
        elif t < 3.3 - 1e-6: u = (t - 2.0) / 1.3; ne[3][2].hide_render = ne[4][2].hide_render = True; kam(k, hk + [-4.6 + 1.0 * u, -8.6 + .5 * u, -.9 - .1 * u] + wackel(t, .02), hk + [-.35, 0, .55 + .25 * u], 34, hoch=.16); wand.data.energy = 26000
        else: u = (t - 3.3) / 1.7; ne[3][2].hide_render = ne[4][2].hide_render = True; kam(k, np.array([-10.8 + .5 * u, -27.0 + .8 * u, 8.2]) + wackel(t, .04), (6.3 + .3 * u, -13.1, 12.8 + .4 * u), 23.5, hoch=.06); wand.data.energy = 260000
    return f
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); L = list(range(round(SEK * FPS))) if w in ('', 'alle') else [int(float(x) * FPS) if n != 'stand' else int(x) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); f = globals()[n](b, p)
        for i in L:
            if w in ('', 'alle'):
                if os.path.exists(f'{o}/{i:04d}.png'): continue
                try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            t0 = time.time(); bpy.context.scene.cycles.seed = i + 1; f(i); bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
    print('FERTIG', flush=True)
