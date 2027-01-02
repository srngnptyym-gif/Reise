# Flug 19 in der Ich-Sicht: Cockpit, Flugzeuge, Meer, Himmel, Flugplatz, Karte. Lädt die Bausteine von Pompeji (bau33) mit dem Schnittplan dieses Films, ohne dort etwas zu ändern.
import os, sys, types, math
P36 = os.path.dirname(os.path.abspath(__file__)); _a = os.path.abspath(P36 + '/../033_pompeji'); sys.path.insert(1, _a)
def _lade(name, tausch=()):
    m = types.ModuleType(name); m.__file__ = P36 + f'/{name}.py'; sys.modules[name] = m; q = open(f'{_a}/{name}.py').read()
    for x, y in tausch: assert x in q, x; q = q.replace(x, y)
    exec(compile(q, f'{_a}/{name}.py', 'exec'), m.__dict__); return m
_lade('bau33'); _lade('szenen33')
from bau33 import *; from bau33 import _L; from szenen33 import puls, beben, zittern, wackel; import bmesh
AB = {a: b for a, b, _ in PL2['schnitt']}; KOMPROT = (.80, .012, .008)
def dreht(t, *p): return float(kv(t, *p))
def st(p): return np.array([p[0], p[2], -p[1]])       # Blender -> Bühne
# ---- Netze sammeln: viele Teile in einem Netz mit mehreren Stoffen
class Teile:
    def __init__(s): s.V, s.F, s.M, s.m, s.k = [], [], [], [], 0
    def dazu(s, V, F, m):
        if m not in s.m: s.m.append(m)
        V = np.asarray(V, float); s.V.append(V); s.F += [[i + s.k for i in f] for f in F]; s.M += [s.m.index(m)] * len(F); s.k += len(V)
    def kasten(s, c, g, m): q = np.array([[a, b, d] for a in (-.5, .5) for b in (-.5, .5) for d in (-.5, .5)]) * g + c; s.dazu(q, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m)
    def rohr(s, P, r, m, n=8):
        A = np.array(P, float); t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); h = np.array([0, 0, 1.]) if abs(t[:, 2]).max() < .9 else np.array([.3, 1., 0]); x = np.cross(t, h); x /= np.linalg.norm(x, axis=1, keepdims=True); y = np.cross(t, x); w = np.linspace(0, 2 * math.pi, n, False); r = np.broadcast_to(np.asarray(r, float), (len(A),)); V = A[:, None] + r[:, None, None] * (x[:, None] * np.cos(w)[None, :, None] + y[:, None] * np.sin(w)[None, :, None]); q = len(A); s.dazu(V.reshape(-1, 3), [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(q - 1) for j in range(n)] + [list(range(n))[::-1], [(q - 1) * n + j for j in range(n)]], m)
    def dreh(s, prof, c, m, n=32, achse='y'):       # Drehform um die y- oder z-Achse
        V = []
        for r, z in prof:
            for a in np.linspace(0, 2 * math.pi, n, False): V.append((r * math.cos(a), z, r * math.sin(a)) if achse == 'y' else (r * math.cos(a), r * math.sin(a), z))
        s.dazu(np.array(V) + c, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(prof) - 1) for j in range(n)], m)
    def schale(s, S, m, n=40, zu=True, von=0., bis=2 * math.pi):       # Querschnitte (y, Mitte z, halbe Breite, halbe Höhe, Exponent)
        A = np.linspace(von, bis, n, endpoint=not (zu and bis - von > 6.2)); V = []
        for y, z, b, h, e in S: c, s_ = np.cos(A), np.sin(A); V += list(np.stack([b * np.sign(c) * np.abs(c) ** (2 / e), np.full(n, y), z + h * np.sign(s_) * np.abs(s_) ** (2 / e)], 1))
        g = n if zu and bis - von > 6.2 else n - 1; s.dazu(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(S) - 1) for j in range(g)], m)
    def netz(s, name, glatt_=35):
        o = netz(name, np.concatenate(s.V), s.F, None, True); [o.data.materials.append(m) for m in s.m]; o.data.polygons.foreach_set('material_index', s.M); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
        try: o.data.set_sharp_from_angle(angle=math.radians(glatt_))
        except Exception as x: print('scharf', x)
        o.data.update(); return o
# ---- das Flugzeug (TBM Avenger). Ursprung unter dem Piloten, Nase nach +y, Auge des Piloten bei (0, 1.55, 16.1)
BLAU, BLAU2, HELLB = (.030, .105, .255), (.045, .15, .33), (.30, .46, .56)
def flugstoffe(nacht=0.):
    d = 1 - .25 * nacht; f = lambda n, c, r=.48: mat(n, Base_Color=(*[x * d for x in c], 1), Roughness=r, Specular_IOR_Level=.22)
    M = dict(blau=f('fblau', BLAU), blau2=f('fblau2', BLAU2), bauch=f('fbauch', HELLB, .5), weiss=f('fweiss', (.86, .86, .82), .5), gelb=f('fgelb', (.92, .55, .04), .4), rahmen=f('frahmen', (.055, .17, .33), .45), glas=mat('fglas', Base_Color=(.03, .09, .13, 1), Roughness=.08, Specular_IOR_Level=.8, Coat_Weight=.6), motor=glatt('fmotor', (.05, .05, .055), .6), reifen=glatt('freifen', (.018, .018, .02), .8), bein=metall((.60, .62, .64), .4, name='fbein'), gruen=glattstoff('cgruen', (.24, .33, .10), .6, 0.), fahl=f('fkante', (.10, .24, .42), .5))
    b = M['blau'].node_tree.nodes['Principled BSDF']; return M
def fluegel_(T, m, mu, x0, x1, y0, y1, c0, c1, z0, z1, d0, d1, n=9, k=26, rund=True):       # Tragfläche von x0 (Wurzel) bis x1 (Spitze): Vorderkante y0/y1, Tiefe c0/c1, Höhe z0/z1, Dicke d0/d1
    U = np.concatenate([(1 - np.cos(np.linspace(0, math.pi, k // 2 + 1))) / 2, (1 + np.cos(np.linspace(0, math.pi, k // 2 + 1)))[1:-1] / 2]); oben = np.r_[np.ones(k // 2 + 1), -np.ones(k // 2 - 1)]; p = lambda u: 2.6 * (np.sqrt(np.maximum(u, 0)) * .30 - .126 * u * .30 / .30 * .35 - .10 * u ** 2 * .9 + .0) ; V = []
    th = lambda u: (1.4845 * np.sqrt(np.maximum(u, 0)) - .63 * u - 1.758 * u ** 2 + 1.4215 * u ** 3 - .5075 * u ** 4) * 2
    S = np.linspace(0, 1, n); S = np.r_[S, 1.02, 1.035] if rund else S
    for s in S:
        q = min(s, 1); e = 1 if s <= 1 else (.72 if s < 1.03 else .30); x = x0 + (x1 - x0) * s; c = (c0 + (c1 - c0) * q) * (1 if s <= 1 else .93 if s < 1.03 else .74); y = y0 + (y1 - y0) * q - ((c0 + (c1 - c0) * q) - c) / 2; d = (d0 + (d1 - d0) * q) * e; z = z0 + (z1 - z0) * q; V += list(np.stack([np.full(k, x), y - U * c, z + oben * th(U) * d / 2 * (1 - .30 * (oben < 0))], 1))
    V = np.array(V); F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(len(S) - 1) for j in range(k)]; kopf = [[(len(S) - 1) * k + j for j in range(k)]]; of = [f for f in F if oben[f[0] % k] > 0 and oben[f[1] % k] > 0]; uf = [f for f in F if f not in of]; T.dazu(V, of + kopf, m); T.dazu(V, uf, mu)
def zoll(x, y, FL):       # Oberseite der linken oder rechten Tragfläche an der Stelle x, y
    th = lambda u: (1.4845 * math.sqrt(max(u, 0)) - .63 * u - 1.758 * u ** 2 + 1.4215 * u ** 3 - .5075 * u ** 4) * 2
    for x0, x1, y0, y1, c0, c1, z0, z1, d0, d1 in FL:
        if x0 <= abs(x) <= x1: q = (abs(x) - x0) / (x1 - x0); u = ((y0 + (y1 - y0) * q) - y) / (c0 + (c1 - c0) * q); return z0 + (z1 - z0) * q + th(min(max(u, 0), 1)) * (d0 + (d1 - d0) * q) / 2
    return 0.
FL_ = ((5.5, 27, 13, 12, 31, 28, -1.0, -.6, 3.6, 2.9), (27, 82, 12, 6, 28, 15, -.6, 7.0, 2.9, 2.2))
def sternform(r, n=12):       # fünfzackiger Stern als Polarkurve mit Zwischenpunkten
    P = np.array([(q * math.sin(a), q * math.cos(a)) for i in range(10) for a, q in ((i * math.pi / 5, r if i % 2 == 0 else r * .40),)]); return np.concatenate([P[i] + (P[(i + 1) % 10] - P[i]) * np.linspace(0, 1, n, False)[:, None] for i in range(10)])
def auflage_(T, rand, f, m, c, ringe_=6):       # flache Form (Randkurve um c) auf eine gewölbte Fläche legen: f(u, v) -> Punkt im Raum
    n = len(rand); V = [f(*c)] + [f(*(np.array(c) + np.array(p) * i / ringe_)) for i in range(1, ringe_ + 1) for p in rand]; T.dazu(V, [[0, 1 + j, 1 + (j + 1) % n] for j in range(n)] + [[1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i + 1) * n + (j + 1) % n, 1 + (i + 1) * n + j] for i in range(ringe_ - 1) for j in range(n)], m)
def hoheit(T, M, f, g, c, r):       # weißer Stern im blauen Kreis mit weißen Balken (Abzeichen von 1945, kein Rot)
    kreis = np.array([(r * math.sin(a), r * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 60, False)]); ba = lambda b, h: np.array([(-b, h)] + [(x, h) for x in np.linspace(-b, b, 20)][1:] + [(b, -h)] + [(x, -h) for x in np.linspace(b, -b, 20)][1:]); auflage_(T, ba(r * 2.05, r * .36), lambda u, v: f(u, v, g * .6), M['weiss'], c); auflage_(T, kreis, lambda u, v: f(u, v, g), M['blau'], c); auflage_(T, sternform(r * .97), lambda u, v: f(u, v, g * 1.5), M['weiss'], c)
RUMPF = ((35.5, 1.5, 5.9, 6.1, 2.1), (35.3, 1.5, 6.9, 7.2, 2.1), (33.5, 1.5, 7.5, 7.9, 2.1), (29, 1.5, 7.9, 8.5, 2.2), (21.2, 1.5, 7.9, 8.9, 2.2), (21., 1.4, 7.2, 8.6, 2.3), (12, 1.3, 7.3, 10.2, 2.4), (0, 1.2, 7.3, 11.0, 2.4), (-18, 1.2, 7.1, 11.1, 2.4), (-36, 1.9, 6.4, 10.2, 2.3), (-45, 3.6, 5.5, 8.2, 2.2), (-58, 5.0, 4.3, 6.4, 2.1), (-72, 6.6, 2.9, 4.6, 2.1), (-84, 8.1, 1.4, 2.6, 2.), (-90, 8.8, .3, .8, 2.))
def seite_(y): Y = [s[0] for s in RUMPF][::-1]; return [float(np.interp(y, Y, [s[i] for s in RUMPF][::-1])) for i in (1, 2, 3)]
def flugzeug(M, zahl='28', haube=True, fahrwerk=False, name='avenger', nurfluegel=False, offen=False):       # ganzes Flugzeug als ein Netz (außer Propeller und Zahl)
    T = Teile(); m, u = M['blau'], M['bauch']
    if not nurfluegel:
        T.schale(RUMPF, m, 44); T.dreh([(.01, 36.9), (1.0, 36.7), (1.9, 35.9), (2.2, 34.6), (2.2, 33)], (0, 0, 1.5), M['weiss'], 24); T.dreh([(6.6, 34.4), (.01, 34.2)], (0, 0, 1.5), M['motor'], 30); [T.dreh([(.9, 35.2), (1.0, 34.9), (1.0, 33.8)], (4.3 * math.cos(a), 0, 1.5 + 4.3 * math.sin(a)), M['bein'], 10) for a in np.linspace(0, 2 * math.pi, 9, False)]
    else:       # unser eigenes: Nase ganz, in der Mitte oben offen (dort sitzt das Cockpit)
        T.schale([s for s in RUMPF if s[0] >= 12] + [(11.4, 1.3, 7.3, 10.3, 2.4)], m, 44); T.schale([(11.4, 1.3, 7.3, 10.3, 2.4)] + [s for s in RUMPF if -19 < s[0] < 11], m, 34, False, math.radians(146), math.radians(394)); T.schale([(-9.5, 1.2, 7.2, 11.05, 2.4)] + [s for s in RUMPF if s[0] < -10], m, 44)
        for v in (-1, 1): T.dazu([(v * x, y, z) for y in (11.6, 0, -18, -36) for x, z in ((4.95, 13.15), (5.9, 11.2), (6.55, 7.2), (6.7, 6.6))], [[i * 4 + j, i * 4 + j + 1, (i + 1) * 4 + j + 1, (i + 1) * 4 + j] for i in range(3) for j in range(3)], m)
    for v in (-1, 1):
        for x0, x1, y0, y1, c0, c1, z0, z1, d0, d1 in FL_: fluegel_(T, m, u, v * x0, v * x1, y0, y1, c0, c1, z0, z1, d0, d1, n=10, rund=x1 > 50)
        fluegel_(T, m, u, v * 1.5, v * 31, -76, -79, 15, 9, 10.2, 10.6, 1.6, .9, n=7); T.kasten((v * 27, -3, -1), (.5, 29.5, 3.6), M['blau2'])
    X = [(0, 1), (.12, 1.0), (.30, .99), (.55, .93), (.80, .80), (.95, .58), (1.0, .36)]; V = []; k = 18
    for s, h in ((0, 9.), (.25, 14.5), (.5, 20), (.75, 25.5), (.92, 29.2), (1., 30.4), (1.03, 30.8)):       # Seitenleitwerk mit runder Spitze
        vo = -68 - 10 * s - 3.5 * max(0, s - .75) * 4 * .6; hi = -92 + 1.5 * s + 4. * max(0, s - .75) * 4 * .5; d = .95 * (1 - .5 * s) * (1 if s < 1.01 else .4); a = np.linspace(0, 2 * math.pi, k, False); V += list(np.stack([d * np.sin(a), (vo + hi) / 2 + (vo - hi) / 2 * np.cos(a), np.full(k, h)], 1))
    T.dazu(V, [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(6) for j in range(k)] + [[6 * k + j for j in range(k)]], m)
    f = lambda x, y, g: (x, y, zoll(x, y, FL_) + g); [hoheit(T, M, f, .10, (v * 52, -2.), 6.2) for v in ((-1, 1) if nurfluegel else (-1,))]
    if not nurfluegel:
        for v in (-1, 1):
            def s_(y, z, g, v=v): zc, b, h = seite_(y); w = min(abs(z - zc) / h, .98); return (v * (b * (1 - w ** 2.2) ** (1 / 2.2) + g), y, z)
            hoheit(T, M, s_, .10, (-50, 5.0), 3.9)
    if haube:       # langes Glasdach mit Rahmen, dahinter der Kugelturm
        H = ((9.5, 11.6, 3.6, .6, 2.), (7.0, 11.4, 4.2, 4.6, 2.1), (3.0, 11.4, 4.5, 7.2, 2.2), (-12, 11.4, 4.5, 7.3, 2.2), (-30, 11.0, 4.4, 7.0, 2.2), (-34, 10.6, 4.3, 6.8, 2.2)); H = [h for h in H if not offen or h[0] < -5]; T.schale(H, M['glas'], 24, False, 0, math.pi)
        for y, z, b, h in ((9.4, 11.6, 3.7, .7), (6.6, 11.4, 4.25, 5.0), (3.0, 11.4, 4.6, 7.3), (-3., 11.4, 4.6, 7.35), (-9, 11.4, 4.6, 7.4), (-15, 11.35, 4.6, 7.35), (-21, 11.2, 4.55, 7.3), (-27, 11.1, 4.5, 7.15), (-33.5, 10.7, 4.4, 6.9)): (offen and -5 < y) or T.rohr([(b * math.cos(a) , y, z + h * math.sin(a) ** .92) for a in np.linspace(0, math.pi, 22)], .24, M['fahl'], 6)
        T.rohr([(0, y, 11.4 + np.interp(-y, (-9, -7, -3, 30), (.9, 4.8, 7.4, 7.2)) - .05) for y in np.linspace(3 if not offen else -9, -33, 20)], .2, M['fahl'], 6); [T.rohr([(v * 3.9, y, 15.2) for y in np.linspace(2.5 if not offen else -9, -33, 20)], .16, M['fahl'], 6) for v in (-1, 1)]
        K = [(5.6 * math.cos(a), 5.6 * math.sin(a)) for a in np.linspace(-.5, math.pi / 2 - .02, 12)]; T.dreh(K, (0, -40.5, 13.0), M['glas'], 28, 'z'); [T.rohr([(5.75 * math.sin(a) * math.cos(w), -40.5 + 5.75 * math.sin(a) * math.sin(w), 13 + 5.75 * math.cos(a)) for a in np.linspace(-1.6, 1.6, 22)], .22, M['fahl'], 6) for w in (0, math.pi / 3, 2 * math.pi / 3)]; T.rohr([(.9, -44, 15.6), (.9, -54, 16.6)], .28, M['motor'], 8)
    if fahrwerk:
        for v in (-1, 1): T.rohr([(v * 20, 5, -1), (v * 20.5, 7, -16)], .7, M['bein'], 10); T.dreh([(.01, -1.1), (2.4, -1.1), (3.7, -.7), (3.9, 0), (3.7, .7), (2.4, 1.1), (.01, 1.1)], (0, 0, 0), M['reifen'], 28); T.V[-1] = T.V[-1][:, [1, 0, 2]] * [1, 1, 1] + [v * 21.3, 7.5, -17.]; T.kasten((v * 18.6, 7, -9), (.4, 5.5, 11), m)
        T.rohr([(0, -80, 6), (0, -84, -1)], .5, M['bein'], 8)
    o = T.netz(name); return o
def zahlen(M, zahl, e):       # Nummer am Leitwerk, beide Seiten, und hinten am Rumpf
    for v in (-1, 1): o = schrift3(zahl, 7.6, M['weiss'], .04); o.rotation_euler = (math.pi / 2, 0, v * math.pi / 2); o.location = (v * .98, -82.5, 19.3); o.parent = e
class Flieger:       # ein Flugzeug der Staffel, lässt sich setzen; Propellerkreis und Lichter dazu
    _n = {}
    def __init__(s, M, zahl='28', gr=1., prop=True, licht_=0., offen=False):
        k = 'offen' if offen else 'zu'
        if k not in s._n: o = flugzeug(M, offen=offen); s._n[k] = o.data
        else: o = bpy.data.objects.new('avenger', s._n[k]); bpy.context.scene.collection.objects.link(o)
        s.e = leer('flugzeug', o); s.e.rotation_mode = 'YXZ'; zahlen(M, zahl, s.e); s.e.scale = (gr,) * 3; s.li = []
        if prop: p = propkreis(M); p.parent = s.e
        if licht_:
            for q in ((0, -91, 10), (-82, -2, 7.2), (82, -2, 7.2)): m, st_ = licht_stoff('poslicht', (1., .86, .55), licht_); o = dreh('pos', [(.0001, -1), (.8, -.6), (1, 0), (.8, .6), (.0001, 1)], m, 12, q); o.scale = (1.5,) * 3; o.parent = s.e; o.visible_shadow = False; s.li.append((st_, licht_, o))
    def setze(s, ort, kurs=90., roll=0., nick=0.): s.e.location = tuple(ort); s.e.rotation_euler = (math.radians(nick), math.radians(roll), math.radians(90 - kurs)); return s
    def licht(s, u): [(setattr(a, 'default_value', b * u), setattr(o, 'hide_render', u < .02)) for a, b, o in s.li]
_pk = {}
def klar_(name):       # durchsichtiger Stoff, der das Dahinter nur färbt (rauscht nicht)
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); tr = t.nodes.new('ShaderNodeBsdfTransparent'); tr.name = 'klar'; o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(tr.outputs[0], o.inputs[0]); return m
def schein_(name, farbe, st=1., klar=(1., 1., 1.)):       # durchsichtig und leuchtet dazu (rauscht nicht). Gibt Stoff und Stärke
    m = klar_(name); t = m.node_tree; e = t.nodes.new('ShaderNodeEmission'); e.name = 'schein'; e.inputs[0].default_value = (*farbe, 1); e.inputs[1].default_value = st; a = t.nodes.new('ShaderNodeAddShader'); t.links.new(t.nodes['klar'].outputs[0], a.inputs[0]); t.links.new(e.outputs[0], a.inputs[1]); t.links.new(a.outputs[0], t.nodes['Material Output'].inputs[0]); t.nodes['klar'].inputs[0].default_value = (*klar, 1); return m, e.inputs[1]
def propkreis(M, r=20., y=37.2, z=1.5, wir=False):       # drehender Propeller als durchscheinende Scheibe mit gelbem Rand
    k_ = 'wir' if wir else 'm'
    if k_ not in _pk or _pk.get('s') != id(bpy.context.scene.world):
        _pk.clear() if _pk.get('s') != id(bpy.context.scene.world) else None; _pk['s'] = id(bpy.context.scene.world)
        m = klar_('propkreis'); n = N.__new__(N); n.m, n.t, n.b = m, m.node_tree, None; x = n('SeparateXYZ', n('TexCoord').outputs[3]); q = n.rechne('SQRT', n.rechne('ADD', n.rechne('MULTIPLY', x.outputs[0], x.outputs[0]), n.rechne('MULTIPLY', x.outputs[2], x.outputs[2]))); g = n.rechne('GREATER_THAN', q, 18.2); w = n.rechne('ARCTAN2', x.outputs[2], x.outputs[0]); b = n.rechne('POWER', n.rechne('ADD', .5, n.rechne('MULTIPLY', n.rechne('COSINE', n.rechne('MULTIPLY', w, 3.)), .5)), 6.); d = .94 if wir else .90; c = n.misch(b, (d, d, d + .01), (d - .07, d - .06, d - .05) if wir else (d - .16, d - .15, d - .13)); n.v(n.misch(g, c, (.96, .93, .84) if wir else (1., .84, .48)), n.t.nodes['klar'].inputs[0]); _pk[k_] = m
    V = [(0, 0, 0)] + [(r * math.cos(w), 0, r * math.sin(w)) for w in np.linspace(0, 2 * math.pi, 60, False)]; o = netz('prop', V, [[0, 1 + i, 1 + (i + 1) % 60] for i in range(60)], _pk[k_], False); o.location = (0, y, z); o.visible_shadow = False; return o
# ---- Himmel: im Westen (-y) geht die Sonne unter, im Osten (+y) kommt die Nacht
SONNE = lambda h: np.array([.20 * math.cos(math.radians(h)), -math.cos(math.radians(h)) * .98, math.sin(math.radians(h))])
TAG = dict(glanz=.55, w=((.46, .76, .95), (.24, .55, .90), (.045, .24, .68)), o=((.46, .76, .95), (.24, .55, .90), (.045, .24, .68)), wolke=((1, .99, .96), (1, .99, .96)), menge=.56, h=34, amb=(.66, .80, 1.), ambst=.62, sonne=(3.6, (1, .90, .74)), ball=0, meer=((.008, .100, .190), (.012, .28, .36)), nebel=.9, schein=0.)
SPAET = dict(w=((1., .62, .26), (.95, .48, .24), (.20, .28, .58)), o=((.58, .60, .78), (.30, .42, .74), (.06, .17, .50)), wolke=((1, .80, .58), (.90, .72, .76)), menge=.54, h=9, amb=(.74, .70, .90), ambst=.50, sonne=(3.6, (1, .66, .34)), ball=1, meer=((.006, .060, .150), (.014, .20, .31)), nebel=.85, schein=.5)
GOLD = dict(w=((1., .44, .10), (.80, .24, .10), (.20, .10, .30)), o=((.30, .26, .48), (.14, .17, .42), (.03, .06, .25)), wolke=((1, .52, .26), (.42, .34, .56)), menge=.52, h=5.0, amb=(.78, .58, .72), ambst=.42, sonne=(4.2, (1, .52, .20)), ball=1, meer=((.008, .045, .125), (.03, .13, .24)), nebel=.9, schein=.55)
NACHT = dict(glanz=.75, w=((.95, .30, .10), (.20, .11, .26), (.015, .030, .12)), o=((.045, .075, .20), (.025, .045, .15), (.008, .016, .075)), wolke=((.20, .10, .20), (.045, .065, .16)), menge=.44, h=-3, amb=(.40, .55, 1.), ambst=.26, sonne=(0., (1, .5, .2)), ball=0, meer=((.0045, .020, .060), (.010, .060, .115)), nebel=.9, schein=.25)
MORGEN = dict(glanz=.65, w=((.94, .80, .68), (.58, .74, .88), (.16, .42, .74)), o=((1., .80, .58), (.80, .76, .80), (.20, .44, .74)), wolke=((1, .93, .86), (1, .90, .80)), menge=.60, h=30, amb=(.78, .84, 1.), ambst=.66, sonne=(2.8, (1, .86, .68)), ball=0, meer=((.012, .15, .22), (.03, .36, .42)), klar=800., nebel=.9, schein=0.)
DAEMMER = dict(NACHT, glanz=0, w=((1., .42, .12), (.72, .20, .13), (.16, .085, .27)), o=((.06, .09, .24), (.03, .05, .17), (.010, .018, .085)), wolke=((.90, .36, .22), (.05, .07, .17)), menge=.47, h=2.5, amb=(.62, .56, .92), ambst=.32, sonne=(3.2, (1, .44, .18)), ball=1, meer=((.006, .030, .090), (.02, .085, .16)), schein=.5)
def himmel36(Z, blitz=True):       # eigener Himmel: Verlauf nach Höhe und Himmelsrichtung, Schein um die Sonne, Wolken, Wetterleuchten
    w = bpy.context.scene.world; n = N.__new__(N); n.m, n.t, n.b = w, w.node_tree, None; bg = w.node_tree.nodes['Background']; d = n('TexCoord').outputs[0]; x = n('SeparateXYZ', d); z = x.outputs[2]; so = SONNE(Z['h']); a = n.rechne('ADD', n.rechne('MULTIPLY', x.outputs[1], -.5), .5); a = n.rampe(a, (.36, (0, 0, 0)), (.92, (1, 1, 1)))
    lauf = lambda c: n.rampe(z, (.0, c[0]), (.13, c[1]), (.52, c[2]), art='EASE'); q = n.misch(a, lauf(Z['o']), lauf(Z['w'])); no = n('TexNoise', n('Mapping', d, Scale=(1.5, 1.5, 4.6)), Scale=1.6, Detail=6., Roughness=.56); q = n.misch(n.rechne('MULTIPLY', n.rampe(no, (Z['menge'], (0, 0, 0)), (Z['menge'] + .13, (1, 1, 1))), .92), q, n.misch(a, Z['wolke'][1], Z['wolke'][0]))
    dp = n('VectorMath', d, operation='DOT_PRODUCT'); dp.inputs[1].default_value = tuple(so / np.linalg.norm(so)); g = n.rechne('ADD', n.rechne('MULTIPLY', n.rechne('POWER', n.rechne('MAXIMUM', dp.outputs[1], 0.), 60.), .75 * Z['schein']), n.rechne('MULTIPLY', n.rechne('POWER', n.rechne('MAXIMUM', dp.outputs[1], 0.), 9.), .28 * Z['schein'])); q = n.misch(1., q, n.misch(g, (0, 0, 0), (1., .62, .24)), 'ADD')
    bl = n('Value'); bl.outputs[0].default_value = 0.; wo = n.rampe(no, (Z['menge'] - .06, (.10, .10, .12)), (Z['menge'] + .22, (1, 1, 1))); q = n.misch(1., q, n.misch(bl.outputs[0], (0, 0, 0), n.misch(1., wo, (.62, .74, 1.), 'MULTIPLY')), 'ADD'); lp = n('LightPath'); se = n.rechne('MAXIMUM', lp.outputs[0], lp.outputs[3]); q = n.misch(se, Z['amb'], q); n.v(q, bg.inputs[0]); n.v(n.rechne('ADD', n.rechne('ADD', Z['ambst'], n.rechne('MULTIPLY', bl.outputs[0], .9)), n.rechne('MULTIPLY', se, 1. - Z['ambst'])), bg.inputs[1]); R = dict(blitz=bl.outputs[0], so=so)
    if Z['sonne'][0] > 0: R['sonne'] = sonne(tuple(so * 100), Z['sonne'][0], Z['sonne'][1], 1.4)
    if Z['ball']: R['ball'] = sonnenball(*(so * 30000), 1150., 12., (1., .74, .32)); R['ball'].visible_glossy = False
    return R
# ---- Meer: Ringnetz um uns herum, die Wellen werden für jedes Bild neu gerechnet
class Meer:
    def __init__(s, Z, hoch=1., tiefe=0., saat=3, wind=70., far=90000., na=480, nr=215, r0=14., schaum=1., ruhig=1.):
        s.R = r0 * (far / r0) ** np.linspace(0, 1, nr); A = np.linspace(0, 2 * math.pi, na, False); s.nr, s.na = nr, na; s.X = (s.R[:, None] * np.cos(A)).ravel(); s.Y = (s.R[:, None] * np.sin(A)).ravel(); sp = np.gradient(s.R); s.sp = np.repeat(np.maximum(sp, s.R * 2 * math.pi / na), na); r = np.random.default_rng(saat); s.W = []; s.hoch = hoch
        for i, l in enumerate(np.geomspace(34, 270, 14)): w = math.radians(wind + r.normal(0, 26)); s.W.append((2 * math.pi / l * math.cos(w), 2 * math.pi / l * math.sin(w), r.uniform(0, 6.3), math.sqrt(98 * 2 * math.pi / l) * .8, l, l * .0135 * hoch * r.uniform(.7, 1.25)))
        m = mat('meer36', Roughness=.16, Specular_IOR_Level=.55); n = N(m); wp = n('Attribute', attribute_name='welt').outputs[1]; ho = n('Attribute', attribute_name='hoehe').outputs[2]; f = n('TexNoise', wp, Scale=.085, Detail=3., Roughness=.68); f2 = n('TexNoise', wp, Scale=.012, Detail=1., Roughness=.5); t_, c_ = Z['meer']; di = n('CameraData').outputs[2]; nah = n.rechne('SUBTRACT', 1., n.rechne('MULTIPLY', di, 1 / 5200.), clamp=True); nk = n.rechne('SUBTRACT', 1., n.rechne('MULTIPLY', di, 1 / Z.get('klar', 3400.)), clamp=True); q = n.misch(n.rampe(n.rechne('ADD', ho, n.rechne('MULTIPLY', n.rechne('MULTIPLY', n.rechne('SUBTRACT', f2, .5), .7), nk)), (.28, (0, 0, 0)), (.80, (1, 1, 1))), t_, c_); 
        su = n.rechne('ADD', ho, n.rechne('MULTIPLY', n.rechne('MULTIPLY', n.rechne('SUBTRACT', f, .5), .62), nk)); sch = n.rechne('MULTIPLY', n.rampe(su, (.86 - .10 * schaum, (0, 0, 0)), (.95 - .08 * schaum, (1, 1, 1))), n.rechne('MULTIPLY', nah, .95)); q = n.misch(sch, q, (.80, .86, .88) if Z is not NACHT else (.34, .42, .55)); n.v(q, n.b.inputs['Base Color']); n.v(n.rechne('ADD', .16, n.rechne('MULTIPLY', sch, .6)), n.b.inputs['Roughness']); gl_ = Z.get('glanz'); gl_ and n.v(0., n.b.inputs['Specular IOR Level']); b = n('Bump', Distance=1.6); n.v(n.rechne('MULTIPLY', n.rechne('SUBTRACT', 1., n.rechne('MULTIPLY', di, 1 / 2600.), clamp=True), .30 * ruhig), b.inputs['Strength']); n.v(n('TexNoise', wp, Scale=.085, Detail=1., Roughness=.5), b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal'])
        nb = n.rechne('SUBTRACT', 1., n.rechne('EXPONENT', n.rechne('MULTIPLY', di, -1 / Z.get('weit', 20000.)))); nb = n.rechne('MULTIPLY', n.rechne('POWER', nb, 1.9), Z['nebel']); g = n('NewGeometry').outputs[0]; az = n.rampe(n.rechne('ADD', n.rechne('MULTIPLY', n('SeparateXYZ', n('VectorMath', g, operation='NORMALIZE')).outputs[1], -.5), .5), (.36, (0, 0, 0)), (.92, (1, 1, 1))); sb = n.b.outputs[0]
        if gl_:       # am Tag: Himmel auf dem Wasser als glatter Verlauf statt als Spiegelung (die rauscht in der Ferne)
            lw = n('LayerWeight', Blend=.5); n.v(b.outputs[0], lw.inputs['Normal']); e2 = n('Emission'); az2 = n.rampe(n.rechne('ADD', n.rechne('MULTIPLY', n('SeparateXYZ', n('VectorMath', n('NewGeometry').outputs[0], operation='NORMALIZE')).outputs[1], -.5), .5), (.36, (0, 0, 0)), (.92, (1, 1, 1))); n.v(n.misch(az2, Z['o'][0], Z['w'][0]), e2.inputs[0]); m2 = n('MixShader'); n.v(n.rechne('MULTIPLY', n.rechne('POWER', lw.outputs[1], 5.), gl_), m2.inputs[0]); n.t.links.new(sb, m2.inputs[1]); n.t.links.new(e2.outputs[0], m2.inputs[2]); sb = m2.outputs[0]
        em = n('Emission'); n.v(n.misch(az, Z['o'][0], Z['w'][0]), em.inputs[0]); mi = n('MixShader'); n.t.links.new(nb.outputs[0], mi.inputs[0]); n.t.links.new(sb, mi.inputs[1]); n.t.links.new(em.outputs[0], mi.inputs[2]); n.t.links.new(mi.outputs[0], n.t.nodes['Material Output'].inputs[0]); s.em = em
        V = np.stack([s.X, s.Y, 0 * s.X], 1); F = [[i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j] for i in range(nr - 1) for j in range(na)] + [list(range(na))[::-1]]; s.o = netz('meer', V, F, m, True); s.a = s.o.data.attributes.new('hoehe', 'FLOAT', 'POINT'); s.b = s.o.data.attributes.new('welt', 'FLOAT_VECTOR', 'POINT'); s.z = tiefe; r = np.random.default_rng(1); h = s.hoehe(r.uniform(0, 9e3, 6000), r.uniform(0, 9e3, 6000), 0.); s.q = np.percentile(h, (50, 97))
    def hoehe(s, x, y, t, sp=0.):
        h = np.zeros(np.shape(x))
        for kx, ky, p, w, l, a in s.W: q = kx * x + ky * y + p - w * t; h = h + a * np.clip(1.7 - sp * 3.8 / l, 0, 1) * (1 - 1.7 * np.abs(np.sin(q / 2)) ** 1.1)
        return h
    def setze(s, t, weg=(0., 0.), hoehe=300., ort=(0, 0), hohl=1.):       # weg: zurückgelegte Strecke in der Welt, hoehe: wie tief das Wasser unter uns liegt
        x, y = s.X + weg[0], s.Y + weg[1]; h = s.hoehe(x, y, t, s.sp) * hohl * np.clip(1.15 - s.R.repeat(s.na) / 2700, 0, 1); V = np.stack([s.X + ort[0], s.Y + ort[1], h - hoehe - (s.R.repeat(s.na) / 90000) ** 2 * 700], 1); s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.a.data.foreach_set('value', np.clip(.45 + .37 * (h / max(hohl, 1e-3) - s.q[0]) / (s.q[1] - s.q[0]), 0, 1).astype(np.float32)); s.b.data.foreach_set('vector', np.stack([x, y, 0 * x], 1).astype(np.float32).ravel()); s.o.data.update()
# ---- Wolken als weiche Haufen, oft hingestellt
def wolkenfeld(L, farbe=(.93, .93, .95), st=.18, leucht=(1., .90, .82), arten=3, rau=1.):       # L: [(x, y, z, Größe)]
    m = mat('wolke36', Base_Color=(*farbe, 1), Roughness=1., Specular_IOR_Level=0., Emission_Color=(*leucht, 1), Emission_Strength=st); A = []
    for i in range(arten): o = wolke3(0, 0, 0, 1., 40 + i, m, 13); A.append(o.data); bpy.data.objects.remove(o)
    O = []
    for i, (x, y, z, g) in enumerate(L): o = bpy.data.objects.new('wolke', A[i % arten]); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z); o.scale = (g, g * .8, g * .62); o.rotation_euler = (0, 0, i * 2.4); o.visible_shadow = False; O.append(o)
    return O, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
class Regen36:       # Regenstriche fliegen uns entgegen, nur draußen
    def __init__(s, n=150, saat=0):
        r = np.random.default_rng(saat); s.P = np.stack([r.uniform(-34, 34, n), r.uniform(0, 1, n), r.uniform(-6, 42, n)], 1); s.L = r.uniform(4, 9, n); s.w = .010 + .030 * r.random(n); m = schein_('regen36', (.60, .74, 1.), .16, (.86, .88, .90))[0]; s.n = n; s.o = netz('regen', np.zeros((4 * n, 3)), [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(n)], m, False); s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = False
    def setze(s, t, an=1.):
        y = 13 + ((s.P[:, 1] * 90 - t * 380) % 90); V = np.zeros((s.n, 4, 3)); w = (s.w * (1 + y * .05))[:, None]; h = s.L * (1 if an > .02 else 0)
        for j, (a, b) in enumerate(((-1, 0), (1, 0), (1, 1), (-1, 1))): V[:, j] = np.stack([s.P[:, 0] + a * w[:, 0], y + b * h, s.P[:, 2] + b * h * .32], 1)
        s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render = an <= .02
# ---- der rote Kompass: Scheibe mit N O S W dreht sich, oben die feste Marke. Ursprung = Mitte, schaut nach -y
class Kompass:
    def __init__(s, r=.95, glas=True, sockel=True, leucht=0.):
        ro, cr, sw_, me = lack('kompassrot', KOMPROT, .28, .12 + .3 * leucht), lack('kompassweiss', (.90, .86, .72), .5, .06 + .25 * leucht), lack('kompassschwarz', (.015, .015, .02), .5), metall((.80, .78, .72), .3, name='kompassring'); w = lambda *P: [(a * r, b * r) for a, b in P]; f = lambda o, d=0.: (setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)), o)[1]
        T = [f(dreh('kgeh', w((.0001, -.62), (.80, -.62), (1.10, -.40), (1.20, -.05), (1.20, .14), (1.14, .22), (1.02, .24), (.97, .18), (.97, .06)), ro, 72)), f(dreh('kring', w((.97, .20), (.93, .17), (.92, .08)), me, 72))]
        s.B = []; s.sch = leer('kscheibe', f(dreh('kblatt', w((.0001, .05), (.92, .05), (.92, .02)), cr, 72)))
        for i in range(36): a = i * math.pi / 18; l = .15 if i % 9 == 0 else .11 if i % 3 == 0 else .07; o = quader((0, 0, 0), ((.030 if i % 3 else .045) * r, .016 * r, l * r), sw_, 0.); o.location = ((.90 - l / 2) * r * math.sin(a), -.060 * r, (.90 - l / 2) * r * math.cos(a)); o.rotation_euler = (0, a, 0); o.parent = s.sch
        for b_, a, m, g in (('N', 0, sw_, .50), ('O', 90, sw_, .50), ('S', 180, sw_, .50), ('W', 270, ro, .74)): o = schrift3(b_, g * r, m, .012 * r); q = math.radians(a); o.location = (.52 * r * math.sin(q), -.075 * r, .52 * r * math.cos(q)); o.rotation_euler = (math.pi / 2, 0, 0); o.parent = s.sch; s.B.append(o)
        V = [(-.16, -.066, .60), (.16, -.066, .60), (.0, -.066, .88)]; o = netz('wpfeil', [(a * r, b * r, (c + .0) * r) for a, b, c in ((-.13, -.07, .76), (.13, -.07, .76), (0, -.07, .97))], [(0, 1, 2)], ro, False); o.rotation_euler = (0, math.radians(270), 0); o.parent = s.sch; T.append(s.sch)
        T.append(netz('kmarke', [(x * r, y * r, z * r) for x, y, z in ((-.10, -.20, 1.10), (.10, -.20, 1.10), (0, -.20, .84), (-.10, -.25, 1.10), (.10, -.25, 1.10), (0, -.25, .84))], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], cr, False))
        if sockel: T.append(rohr([(0, .25 * r, -1.0 * r), (0, .25 * r, -1.75 * r)], .28 * r, sw_, 16))
        if glas: g = klarglas('kglas'); T.append(f(dreh('kglas', w((.95, .17), (.70, .21), (.35, .235), (.0001, .24)), g, 48))); T[-1].visible_shadow = False
        s.e = leer('kompass', *T)
    def kurs(s, g): s.sch.rotation_euler = (0, math.radians(-g), 0); R = (Matrix.Rotation(math.radians(g), 3, 'Y') @ Matrix.Rotation(math.pi / 2, 3, 'X')).to_euler(); [setattr(o, 'rotation_euler', R) for o in s.B]       # Buchstabe oben = Flugrichtung
# ---- Tankuhr: V bis L
class Tankuhr:
    def __init__(s, r=.8):
        cr, sw_, me = lack('tankweiss', (.90, .86, .72), .5, .06), lack('tankschwarz', (.015, .015, .02), .5), metall((.62, .64, .66), .35, name='tankring'); w = lambda *P: [(a * r, b * r) for a, b in P]; f = lambda o: (setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)), o)[1]; T = [f(dreh('tring', w((.0001, 0), (1.12, 0), (1.14, .10), (1.06, .16), (.98, .12), (.96, .05)), me, 60)), f(dreh('tblatt', w((.0001, .05), (.97, .05)), cr, 60))]
        for i in range(9): a = math.radians(-60 + 15 * i); l = .20 if i % 4 == 0 else .12; o = quader((0, 0, 0), (.05 * r, .016 * r, l * r), sw_, 0.); o.location = ((.86 - l / 2) * r * math.sin(a), -.06 * r, (.86 - l / 2) * r * math.cos(a) - .12 * r); o.rotation_euler = (0, a, 0); T.append(o)
        for b_, x, z, g in (('L', -.72, -.02, .34), ('V', .72, -.02, .34), ('SPRIT', 0, -.58, .30)): o = schrift3(b_, g * r, sw_, .008); o.location = (x * r, -.065 * r, z * r); o.rotation_euler = (math.pi / 2, 0, 0); T.append(o)
        s.z = leer('tzeiger', netz('tz', [(a * r, b * r, c * r) for a, b, c in ((-.05, -.09, -.12), (.05, -.09, -.12), (.018, -.09, .72), (-.018, -.09, .72), (-.05, -.11, -.12), (.05, -.11, -.12), (.018, -.11, .72), (-.018, -.11, .72))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], sw_, False), f(dreh('tnabe', w((.10, .06), (.10, .13), (.0001, .14)), sw_, 20)), ort=(0, 0, -.12 * r)); T.append(s.z); s.e = leer('tankuhr', *T)
    def stand(s, u): s.z.rotation_euler = (0, math.radians(-60 + 120 * u), 0)       # 1 = voll
def uhrchen(x, z, r, a, me, cr, sw_, y):       # schlichtes Instrument ohne Schrift
    f = lambda o: (setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)), setattr(o, 'location', (x, y, z)), o)[2]; T = [f(dreh('ui', [(.0001, .0), (r * 1.1, .0), (r * 1.1, .10), (r, .13), (r * .97, .05), (.0001, .05)], me, 36)), f(dreh('ub', [(.0001, .055), (r * .96, .055)], cr, 36))]
    for i in range(8): q = i * math.pi / 4; o = quader((0, 0, 0), (.06, .012, .16 * r / .6), sw_, 0.); o.location = (x + .78 * r * math.sin(q), y - .065, z + .78 * r * math.cos(q)); o.rotation_euler = (0, q, 0); T.append(o)
    o = quader((0, 0, .30 * r), (.06, .02, .85 * r), sw_, 0.); e = leer('uz', o, ort=(x, y - .08, z)); e.rotation_euler = (0, a, 0); T.append(e); return T, e
KOMBI = dict(kombi=(.50, .36, .17), kombi2=(.40, .33, .16), kombi3=(.55, .43, .24), kombi4=(.34, .30, .18))
# ---- unser Cockpit: alles hängt an s.e, damit es sich mit uns neigt
GRIFF_ = np.array([.25, 5.35, 13.45]); GAS = np.array([-1.95, 5.95, 13.1]); KO = np.array([0., 7.25, 14.75]); TA = np.array([2.55, 7.50, 12.15])
class Cockpit:
    def __init__(s, nacht=0., M=None, fluegel=True, fuell=900, ks=1.):
        vor = set(bpy.data.objects); M = s.M = M or flugstoffe(nacht); T = Teile(); g, sw_ = M['gruen'], glattstoff('cschwarz', (.022, .024, .028), .75, 0.)
        bo = lambda y, b, z0, h, r=.24: T.rohr([(b * math.cos(a) * 1.0, y, z0 + h * math.sin(a) ** .85) for a in np.linspace(0, math.pi, 30)], r, g, 10); bo(8.6, 4.5, 13.0, 6.2, .26); bo(.2, 4.7, 13.0, 7.4, .28); bo(-9, 4.7, 13.0, 7.4, .28)
        for v in (-1, 1):
            T.rohr([(v * 2.75, 11.2, 13.6), (v * 2.75, 8.6, 17.9)], .17, g, 8); T.rohr([(v * 4.5, 9.0, 13.2), (v * 4.65, 0, 13.3), (v * 4.65, -14, 13.3)], .34, g, 10); T.rohr([(v * 4.5, 9.0, 13.2), (v * 2.75, 11.2, 13.5), (0, 11.5, 13.55)], .26, g, 8); T.kasten((v * 4.9, -1, 8.3), (.5, 22, 9.6), g); T.kasten((v * 4.1, 2.5, 11.3), (1.5, 9.5, 1.3), g)
            T.rohr([(v * 3.5, 8.6, 17.1), (v * 3.6, .2, 18.6), (v * 3.6, -14, 18.6)], .17, g, 8)
        T.rohr([(0, 8.6, 19.2), (0, .2, 20.4), (0, -14, 20.4)], .17, g, 8)
        V = []; k = 26       # Blende über den Instrumenten, vorn rund
        for y, z in ((11.3, 13.45), (9.5, 13.50), (8.2, 13.50), (7.45, 13.40), (7.25, 13.18), (7.45, 12.98), (7.9, 12.95)): V += [(4.5 * u, y + .55 * u * u * (y < 9), z - .30 * abs(u) ** 3) for u in np.linspace(-1, 1, k)]
        T.dazu(V, [[i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j] for i in range(6) for j in range(k - 1)], sw_); T.kasten((0, 7.95, 9.5), (9.2, .4, 7.2), glattstoff('ctafel', (.060, .085, .080), .6, 0.)); T.kasten((0, 2, 4.6), (9.8, 26, .6), glattstoff('cboden', (.07, .09, .05), .85, 0.)); T.kasten((-2.3, 7.0, 10.6), (.9, 1.6, 3.4), g); [(T.rohr([(v * 1.3, -1.5, 8.6), (v * 1.5, 1.5, 9.3), (v * 1.85, 4.2, 9.7), (v * 1.9, 5.3, 9.3), (v * 1.9, 5.8, 8.0), (v * 1.9, 5.9, 5.0)], [1.15, 1.12, 1.0, .95, .85, .7], glattstoff('chose', tuple(x * .86 for x in KOMBI['kombi'])) if v < 0 else T.m[-1], 20)) for v in (-1, 1)]; T.kasten((0, -9.3, 8.7), (9.9, .5, 9.0), g); [bo(y_, 4.65, 13.0 - .02 * (-y_ - 9), 7.4 - .012 * (-y_ - 9), .22) for y_ in (-15, -21, -27, -33)]; T.rohr([(0, -14, 20.4), (0, -33, 20.1)], .17, g, 8); [T.rohr([(v * 3.6, -14, 18.6), (v * 3.6, -33, 18.3)], .17, g, 8) for v in (-1, 1)]; [T.rohr([(v * 4.65, -14, 13.3), (v * 4.65, -34, 12.9)], .34, M['blau'], 10) for v in (-1, 1)]; s.netz_ = T.netz('cockpit'); cr, me = lack('instrweiss', (.82, .80, .68), .5, .04 + .16 * nacht), metall((.45, .47, .49), .4, name='instrring')
        s.uz = [uhrchen(x, z, r, a, me, cr, lack('instrschwarz', (.015, .015, .02), .5), 7.72)[1] for x, z, r, a in ((-3.35, 12.15, .60, .6), (-1.15, 11.9, .58, -2.1), (0, 11.95, .50, 1.9), (1.15, 11.85, .0001, 0), (-3.6, 10.6, .55, 2.6), (-2.0, 10.3, .62, -.8), (-.5, 10.2, .62, .2), (1.1, 10.3, .62, 2.2), (2.7, 10.4, .62, -1.3))]
        s.k = Kompass(.95, leucht=.6 * nacht); s.k.e.location = tuple(KO); s.k.e.rotation_euler = (math.radians(-9), 0, 0); s.k.e.scale = (ks,) * 3; s.ta = Tankuhr(.82); s.ta.e.location = tuple(TA); s.ta.e.rotation_euler = (math.radians(-22), 0, math.radians(-8))
        sb = lack('knueppel', (.03, .03, .035), .45); s.st = leer('steuer', rohr([(0, 0, -8), (0, 0, -1.0)], .17, metall((.60, .62, .64), .35, name='stange'), 12), dreh('sgriff', [(.0001, -1.1), (.22, -1.05), (.25, -.7), (.20, 0), (.24, .6), (.28, .85), (.22, 1.02), (.0001, 1.05)], sb, 24)); s.st.location = tuple(GRIFF_); gb = lack('gasgelb', (.92, .55, .04), .35); s.ga = leer('gas', rohr([(0, 0, -3.), (0, 0, -.2)], .13, metall((.60, .62, .64), .35, name='stange2'), 10), dreh('gk', [(.0001, -.42), (.30, -.36), (.42, 0), (.30, .36), (.0001, .42)], gb, 24)); s.ga.location = tuple(GAS)
        if fluegel: s.fl = flugzeug(M, haube=False, nurfluegel=True, name='unser'); s.pr = propkreis(M, wir=True)
        s.fu = licht((-1.5, -1.5, 20.5), (0, 7.5, 13.0), fuell, (1, .90, .74), 3.5); s.fu.visible_camera = s.fu.visible_glossy = False
        if nacht: s.ro = punkt((0, 5.2, 15.6), 60 * nacht, (1., .62, .34), .5); s.ro.visible_camera = s.ro.visible_glossy = False
        neu = [o for o in bpy.data.objects if o not in vor and o.parent is None]; s.e = leer('wir', *neu); s.e.rotation_mode = 'YXZ'; s.nacht = nacht
    def dazu(s, *O): [setattr(o, 'parent', s.e) for o in O]
    def setze(s, t, kurs=90., roll=0., nick=0., sprit=.75, ruettel=0., knueppel=None):       # roll positiv = rechte Fläche tief
        r = ruettel; z = np.array([.05 * math.sin(t * 47), .03 * math.sin(t * 39 + 1), .06 * math.sin(t * 53 + 2)]) * r; R = Matrix.Rotation(math.radians(90 - kurs), 3, 'Z') @ Matrix.Rotation(math.radians(nick), 3, 'X') @ Matrix.Rotation(math.radians(roll), 3, 'Y'); c = Vector((0, 1.5, 14.)); s.e.location = Vector((0, 0, 14.)) - R @ c + Vector(z); s.e.rotation_euler = R.to_euler('YXZ'); s.R = R; s.k.kurs(kurs + 1.2 * math.sin(t * 2.1) + r * .8 * math.sin(t * 9)); s.ta.stand(sprit + .006 * math.sin(t * 11)); kn = np.array(knueppel if knueppel is not None else (roll * .018, -nick * .02)); s.kn = kn; s.st.location = tuple(GRIFF_ + [kn[0], kn[1], 0]); s.st.rotation_euler = (math.radians(-kn[1] * 6), math.radians(kn[0] * 9), 0)
        for i, e in enumerate(s.uz): e.rotation_euler = (0, e.get('a0', e.rotation_euler[1]) + .05 * math.sin(t * (3 + i) + i), 0) if 'a0' in e else (e.__setitem__('a0', e.rotation_euler[1]), e.rotation_euler)[1]
    def griff(s, t): return st(GRIFF_ + [s.kn[0], s.kn[1], 0])
# ---- wir selbst und die anderen Piloten: sandfarbene Kombi, gelbe Schwimmweste, Lederhaube mit Brille
FARBE.update(KOMBI); F_.update({k: (c,) * 2 for k, c in KOMBI.items()}); LEDER = (.20, .085, .030)
for i, k_ in enumerate(KOMBI): ART[k_] = dict(k='chef' if i == 2 else 'mann', stoff=k_, rock=(8.3, .05), hut=None, kragen=0, guertel=1); HAAR[k_] = LEDER if i % 2 == 0 else (.12, .055, .025)
ART['ich36'] = dict(k='mann', stoff='kombi', rock=(7.6, .06), hut=None, kragen=0, guertel=0); FARBE['ich36'] = FARBE['kombi']
class Pilot(Puppe):
    def __init__(s, art, h, dauer=0., weste=True, brille=True, haube=True):
        super().__init__(art, h, dauer); k, t = s.k, s.t[0]; y0 = k.kopf('neck01')[1]; gr = float(k.v[:k.nk, 1].max()) / 17.48
        for o in s.obj:
            if o.name.startswith('hose'): o.data.materials[0] = glattstoff('hose_' + art, tuple(x * .86 for x in KOMBI[art]))
        if weste:       # Schwimmweste: vordere und hintere Fläche der Jacke, etwas aufgeblasen
            p = t.p; c = p[np.array([list(f)[:4] for f in t.F])].mean(1); x, y, z = c[:, 0] / gr, (c[:, 1] - y0) / gr, c[:, 2] / gr; w = (y < -.55) & (y > -4.6) & (np.abs(x) < 1.55) & (np.abs(x) > .20 + .0 * y) & (z > .15); w |= (y < -.35) & (y > -2.2) & (np.abs(x) < 1.35) & (z < .0); w |= (y > -1.0) & (y < .05) & (np.abs(x) < 1.35) & (np.abs(x) > .55); ix = [list(t.F[i]) for i in np.where(w)[0]]; id_ = sorted({int(a) for f in ix for a in f}); nr = {a: i for i, a in enumerate(id_)}; n_ = normalen(p, t.F); V = p[id_] + n_[id_] * .13 * gr; o = netz('weste', B(V), [[nr[int(a)] for a in f] for f in ix], glattstoff('weste', (.94, .52, .03), .6, .1)); merke(o, B(V)); q = o.modifiers.new('g', 'SMOOTH'); q.iterations = 8; q.factor = .5; q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .30 * gr; q.offset = 1; sub(o, 1); s.obj.append(o); s.L.append(('haft', o, Haftung(V, t.p, t.F)))
        if brille and haube:       # Brille auf der Stirn
            v = k.v[:k.nk]; yt = v[:, 1].max(); T = []
            for a in (-1, 1):
                yb = yt - .62; zf = v[(np.abs(v[:, 0] - a * .42) < .2) & (np.abs(v[:, 1] - yb) < .15), 2].max() + .24
                for r, d, m in ((.40, .0, metall((.86, .62, .22), .3, name='brillenrand')), (.31, .09, mat('brillenglas', Base_Color=(.05, .16, .20, 1), Roughness=.08, Specular_IOR_Level=.8))):
                    A = np.linspace(0, 2 * math.pi, 26, False); V = [(a * .44 + q * math.cos(w_), yb + q * math.sin(w_), zf + e - .10 * abs(q * math.cos(w_) + a * .2)) for q, e in ((r, -.16 + d), (r, .02 + d), (r * .01, .07 + d)) for w_ in A]; T.append((np.array(V), [[i * 26 + j, i * 26 + (j + 1) % 26, (i + 1) * 26 + (j + 1) % 26, (i + 1) * 26 + j] for i in range(2) for j in range(26)], m))
            V, F = ringe([(1.06, .0), (1.10, .02), (1.10, .24), (1.06, .26)], 60); T.append((auf_kopf(k, V, .78, (-8, 0, 0), .10), F, glattstoff('brillenband', (.05, .035, .025))))
            for V, F, m in T: o = netz('brille', B(V), F, m, True); merke(o, B(V)); s.obj.append(o); s.L.append(('starr', o, (V, 'head')))
def palme(x, y, h, saat=0, M={}):       # schlichte Palme: gebogener Stamm, breite Wedel
    r = np.random.default_rng(saat); st_, gr = M.get('stamm') or glattstoff('pstamm', (.36, .22, .11), .9, 0.), M.get('wedel') or glattstoff('pwedel', (.07, .30, .09), .6, .1); b = r.uniform(-.14, .14) * h; P = [(x + b * u * u, y, h * u) for u in np.linspace(0, 1, 12)]; T = Teile(); T.rohr(P, [1.25 - .5 * u for u in np.linspace(0, 1, 12)], st_, 10); c = np.array(P[-1])
    for i in range(11):
        a = i * 2 * math.pi / 11 + r.uniform(-.15, .15); l = h * r.uniform(.30, .38) + 4; V = []
        for u in np.linspace(0, 1, 9): z = l * (.42 * u - .95 * u * u) * (1.0 if i % 2 else .8); q = c + [l * u * math.cos(a) * .85, l * u * math.sin(a) * .85, z + .4]; w = .17 * l * math.sin(math.pi * min(1, .10 + .88 * u)) ** .7; n_ = np.array([-math.sin(a), math.cos(a), 0]); V += [q + n_ * w - [0, 0, .30 * w], q, q - n_ * w - [0, 0, .30 * w]]
        T.dazu(V, [[j * 3 + e, j * 3 + e + 1, (j + 1) * 3 + e + 1, (j + 1) * 3 + e] for j in range(8) for e in range(2)], gr)
    return T.netz('palme')
def flugplatz(M):       # Fort Lauderdale am Mittag: helles Betonfeld, Halle, Turm, Palmen
    B_ = Bau(); S_ = dict(wand=glatt('halle', (.86, .76, .56), .85, .06), dach=glattstoff('hdach', (.10, .36, .38), .6, 0.), tor=glattstoff('htor', (.055, .17, .28), .6, 0.), band_=glattstoff('hband', (.90, .54, .10), .6, 0.), glas=mat('hglas', Base_Color=(.05, .14, .20, 1), Roughness=.1, Specular_IOR_Level=.7), rahmen=glattstoff('hrahmen', (.88, .86, .78), .6, 0.)); A = np.linspace(0, math.pi, 30)
    for x0, c in ((-95, 'dach'), (62, 'dach')):
        B_.lage(x0, 330, 0); B_.box('wand', (0, -40, 22), (130, 80, 44)); B_.box('tor', (0, .6, 19), (96, 1.4, 38)); [B_.box('rahmen', (q, 1.5, 19), (1.2, .6, 38)) for q in np.linspace(-48, 48, 7)]; B_.box('band_', (0, 1.2, 41), (130.5, 1.6, 4)); B_.netz(c, [(67 * math.cos(a), n_, 44 + 26 * math.sin(a)) for n_ in (3, -82) for a in A], [[i, i + 1, 30 + i + 1, 30 + i] for i in range(29)] + [list(range(30))])
    B_.lage(-8, 300, 0); B_.box('wand', (0, 0, 38), (26, 26, 76)); B_.box('rahmen', (0, 0, 77), (36, 36, 2.4)); B_.box('glas', (0, 0, 85), (31, 31, 14)); [B_.box('rahmen', (u, 15.8, 85), (1, 1, 14)) for u in np.linspace(-15, 15, 6)]; B_.box('band_', (0, 0, 93.5), (37, 37, 3)); B_.fertig(S_, .2)
    netz('beton', [(-900, -200, 0), (900, -200, 0), (900, 500, 0), (-900, 500, 0)], [(0, 1, 2, 3)], glatt('bfeld', (.72, .66, .54), .9, .07, .05)); netz('wiese', [(-1500, 500, -.1), (1500, 500, -.1), (1500, 2600, -.1), (-1500, 2600, -.1)], [(0, 1, 2, 3)], glattstoff('bwiese', (.16, .34, .09), .9, 0.)); li = glattstoff('blinie', (.90, .60, .08), .8, 0.); netz('linie', [(-400, 74, .06), (400, 74, .06), (400, 76.5, .06), (-400, 76.5, .06)], [(0, 1, 2, 3)], li, False); PM = {}
    [palme(x, y, h, i, PM) for i, (x, y, h) in enumerate(((-52, 200, 62), (38, 215, 70), (74, 190, 58), (-112, 190, 66), (118, 230, 74), (-26, 262, 56)))]
def staffelei(x, y, z=0., dreh_=0.):       # Tafel: Übung Nr. 1, Orientierung, mit kleinem Dreieckskurs
    ho, ta, kr = lack('tholz', (.46, .22, .07), .5), glattstoff('ttafel', (.030, .115, .085), .8, 0.), glattstoff('kreide', (.92, .92, .84), .9, 0.); T = [quader((0, 0, 14.0), (13.2, .5, 9.4), ho, .15), quader((0, -.24, 14.0), (12.2, .3, 8.4), ta, .05)] + [rohr([(v * 5.2, .3, 0), (v * 4.6, .25, 19.4)], .28, ho, 10) for v in (-1, 1)] + [rohr([(0, 5, 0), (0, .5, 17)], .25, ho, 10)]
    for s_, g, zz in (('ÜBUNG NR. 1', 2.15, 16.45), ('ORIENTIERUNG', 1.95, 14.25)): o = schrift3(s_, g, kr); o.location = (0, -.42, zz); o.rotation_euler = (math.pi / 2, 0, 0); T.append(o)
    P = [(-3.2, -.43, 11.0), (2.6, -.43, 11.5), (1.0, -.43, 12.9), (-3.2, -.43, 11.0)]; T.append(rohr(P, .07, kr, 6)); [T.append(quader((a, -.43, c), (.42, .05, .42), kr, 0.)) for a, _, c in P[:3]]; e = leer('staffelei', *T, ort=(x, y, z)); e.rotation_euler = (0, 0, math.radians(dreh_)); return e
# Karte: Länge, Breite in Grad, grob nach der Küstenlinie
FLORIDA = ((-90, 37), (-90, 30.2), (-88, 30.35), (-87.2, 30.35), (-86.2, 30.38), (-85.3, 29.70), (-84.2, 30.05), (-83.6, 29.75), (-83.05, 29.15), (-82.75, 28.6), (-82.82, 27.9), (-82.5, 27.3), (-82.1, 26.6), (-81.8, 26.0), (-81.2, 25.25), (-80.7, 25.12), (-80.35, 25.3), (-80.12, 25.8), (-80.03, 26.6), (-80.25, 27.3), (-80.55, 27.9), (-80.52, 28.45), (-80.85, 28.95), (-81.25, 29.75), (-81.42, 30.5), (-81.30, 31.2), (-80.90, 32.0), (-79.9, 32.7), (-79.2, 33.2), (-78, 33.9), (-76.6, 34.7), (-75.6, 35.4), (-75.9, 37))
INSELN = (((-78.95, 26.62), (-78.5, 26.75), (-77.95, 26.62), (-78.4, 26.50)), ((-77.9, 26.95), (-77.3, 26.85), (-77.0, 26.45), (-77.2, 25.95), (-77.35, 26.3), (-77.6, 26.75)), ((-78.35, 25.15), (-77.95, 25.1), (-77.7, 24.5), (-77.75, 23.9), (-78.1, 24.3), (-78.4, 24.7)), ((-77.55, 25.08), (-77.25, 25.08), (-77.3, 24.98)), ((-76.7, 25.5), (-76.2, 25.1), (-76.15, 24.7), (-76.5, 25.1)), ((-79.32, 25.78), (-79.22, 25.75), (-79.28, 25.60)))
class Seekarte:       # liegt auf dem Tisch (Höhe z), Mitte bei (79,4° W, 28,3° N); p(Länge, Breite) = Punkt
    def __init__(s, x=0., y=5.7, z=10., gr=1.5):
        s.c, s.g = np.array([x, y, z]), gr; B, Hv, Hh = 8.6, 4.5, 8.4; ym = y + (Hh - Hv) / 2; quader((x, ym, z - .7), (22, Hv + Hh + 2.2, 1.2), lack('kholz', (.30, .125, .040), .4), .2); quader((x, ym, z - .05), (2 * B + .8, Hv + Hh + .8, .10), glattstoff('kpapier', (.90, .84, .66), .85, 0.), .02); quader((x, ym, z + .005), (2 * B, Hv + Hh, .06), glattstoff('kmeer', (.33, .62, .62), .8, 0.), .01); li = glattstoff('klinie', (.52, .74, .72), .85, 0.)
        for lo in range(-92, -66, 2): a = s.p(lo, 28.); abs(a[0] - x) < B - .1 and quader((a[0], ym, z + .04), (.035, Hv + Hh, .02), li, 0.)
        for la in range(24, 38, 2): a = s.p(-79, la); y - Hv < a[1] < y + Hh and quader((x, a[1], z + .04), (2 * B, .035, .02), li, 0.)
        s.lm = glattstoff('kland', (.93, .62, .18), .8, 0.); rd = glattstoff('kkueste', (.30, .16, .06), .8, 0.)
        for P in (FLORIDA, *INSELN):
            q = np.array([s.p(*a)[:2] for a in P]); q = np.clip(q, [x - B, y - Hv], [x + B, y + Hh]); n_ = len(q)
            from scipy.interpolate import splprep, splev
            if len(P) <= 10:
                q = np.concatenate([q[i] + (q[(i + 1) % n_] - q[i]) * np.linspace(0, 1, 12, False)[:, None] for i in range(n_)])
                for _ in range(26): q = (np.roll(q, 1, 0) + 2 * q + np.roll(q, -1, 0)) / 4
            if len(P) > 10: u = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; v = np.linspace(0, u[-1], 220); q = np.stack([np.interp(v, u, q[:, i]) for i in (0, 1)], 1); q[3:-3] = (q[1:-5] + 2 * q[2:-4] + 3 * q[3:-3] + 2 * q[4:-2] + q[5:-1]) / 9
            c = bpy.data.curves.new('land', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = .05; c.bevel_depth = .02; l = c.splines.new('POLY'); l.points.add(len(q) - 1); l.points.foreach_set('co', np.c_[q, np.zeros(len(q)), np.ones(len(q))].ravel()); l.use_cyclic_u = True; o = bpy.data.objects.new('land', c); bpy.context.scene.collection.objects.link(o); o.location = (0, 0, z + .09); c.materials.append(s.lm)
        ti = glattstoff('ktinte', (.13, .06, .03), .8, 0.); o = schrift3('FLORIDA', .98, ti); a = s.p(-81.55, 28.25); o.location = (a[0], a[1], z + .19); o.rotation_euler = (0, 0, math.radians(-68)); s.fl = o; o = schrift3('BAHAMAS', .42, ti); a = s.p(-77.0, 25.75); o.location = (a[0], a[1] + .1, z + .12); o = schrift3('ATLANTIK', .62, glattstoff('ktinte2', (.10, .32, .36), .8, 0.)); a = s.p(-77.1, 30.6); o.location = (a[0], a[1], z + .07)
    def p(s, lo, la, h=0.): return s.c + np.array([(lo + 79.4) * .88 * s.g, (la - 28.3) * s.g, h])
def einfrieren(P, name):       # Haltung einmal festhalten, dann oft hinstellen (aus 034_mauerfall)
    for o in P.obj:
        for q in list(o.modifiers):
            if q.type == 'SUBSURF' and not o.name.startswith('kragen'): o.modifiers.remove(q)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, LI, LS, MI, MA, k = [], [], [], [], [], 0
    for o in P.obj:
        if o.hide_render or o.type != 'MESH': continue
        e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); ls = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', ls); mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi)
        V.append(v.reshape(-1, 3)); LI.append(li + k); k += len(v) // 3; LS.append(ls); MI.append(np.clip(mi, 0, max(len(o.data.materials) - 1, 0)) + len(MA)); MA += list(o.data.materials) or [None]; e.to_mesh_clear()
    V, LI, LS, MI = map(np.concatenate, (V, LI, LS, MI)); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(LI)); me.loops.foreach_set('vertex_index', LI); me.polygons.add(len(LS)); me.polygons.foreach_set('loop_start', np.r_[0, np.cumsum(LS)[:-1]].astype(np.int32)); [me.materials.append(m) for m in MA]; me.polygons.foreach_set('material_index', MI.astype(np.int32)); me.update(calc_edges=True); me.shade_smooth(); return me
def weg_damit(P):
    for o in P.obj: d = o.data; bpy.data.objects.remove(o, do_unlink=True); d.users == 0 and isinstance(d, bpy.types.Mesh) and bpy.data.meshes.remove(d)
def steuert(c, t, links='gas', u=1., zi=0.):       # unsere Haltung: rechte Hand am Knüppel, linke am Gashebel
    P = ichhaltung(t, 0, 0, 0); g = c.griff(t) + zittern(t, .025 * zi); am_stab(P, 'R', g + [0, .1, 0], ein((-.05, 1, .12)), ein((-.45, .10, -1)), (1, -1, .3))
    if links == 'gas': arm(P, 'L', st(GAS) + np.array([-.15, .55, .95]), ein((.05, -.28, -1)), ein((.15, -1, .25)), (-1, -.9, .2), {'1': (.3, .3, .2), '2': .55, '3': .60, '4': .65, '5': .7}, (20, 8), 2.)
    return reicht(P)
