# Ganze Menschen in echter Kleidung (Stoff wird gerechnet), Gesicht im Schatten. Körper und Skelett: MakeHuman (CC0). Kleidung, Haltung, Haare selbst gebaut.
# Rechnen in MakeHuman-Achsen (x = links der Person, y hoch, z vorn), Maße in Dezimetern, Füße auf y = 0. Ausgabe in Blender-Achsen (z hoch, vorn = -y).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mensch import *
import struct, scipy.sparse as sp
from mathutils.bvhtree import BVHTree
FPS = 24
RIG = json.load(open(MH + '/rigs/default.mhskel')); GEW = json.load(open(MH + '/rigs/default_weights.mhw'))['weights']
ein = lambda a: np.asarray(a, float) / (np.linalg.norm(a) + 1e-12)
weich = lambda x: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(np.clip(x, 0, 1))
def kv(t, *p):       # Schlüsselbilder: (Zeit, Wert oder Tupel), dazwischen weich
    T = [a for a, _ in p]
    if t <= T[0]: return np.asarray(p[0][1], float)
    for (a, x), (b, y) in zip(p, p[1:]):
        if t < b: return np.asarray(x, float) + (np.asarray(y, float) - np.asarray(x, float)) * weich((t - a) / (b - a))
    return np.asarray(p[-1][1], float)
def rot(achse, grad): a = ein(achse); w = math.radians(grad); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(w) * K + (1 - math.cos(w)) * K @ K
def eul(r): return rot((0, 1, 0), r[1]) @ rot((1, 0, 0), r[0]) @ rot((0, 0, 1), r[2])       # (nicken, drehen, kippen)
def rahmen(a, n): a = ein(a); n = ein(np.asarray(n) - a * np.dot(a, n)); return np.stack([a, n, np.cross(a, n)], 1)
FRAU = {'macrodetails/caucasian-female-young': 1, 'macrodetails/universal-female-young-averagemuscle-averageweight': .5, 'macrodetails/universal-female-young-averagemuscle-minweight': .5}
CHEF = {'macrodetails/caucasian-male-old': 1, 'macrodetails/universal-male-old-averagemuscle-maxweight': .75, 'macrodetails/universal-male-old-averagemuscle-averageweight': .25}
MANN = {'macrodetails/caucasian-male-young': 1, 'macrodetails/universal-male-young-averagemuscle-averageweight': 1}

class Koerper:
    def __init__(s, grund=FRAU):
        v, s.uv, s.f = basis()
        for k, w in grund.items(): v = v + w * ziel(k)
        s.nk = 13380; v = v - [0, v[:s.nk, 1].min(), 0]; s.v = v; s.j = {k: v[i].mean(0) for k, i in RIG['joints'].items()}; s.b = {}; offen = dict(RIG['bones'])
        while offen:
            for k in list(offen):
                if offen[k]['parent'] is None or offen[k]['parent'] in s.b: b = offen.pop(k); s.b[k] = (b['parent'], s.j[b['head']], s.j[b['tail']])
        s.nr = {k: i for i, k in enumerate(s.b)}; I, J, X = [], [], []
        for b, w in GEW.items():
            for i, x in w: I.append(int(i)); J.append(s.nr[b]); X.append(x)
        W = sp.csr_matrix((X, (I, J)), (len(v), len(s.b))); s.W = sp.diags(1 / np.maximum(np.asarray(W.sum(1)).ravel(), 1e-6)) @ W
        s.hand = {}
        for q in 'LR':
            h = s.b['wrist.' + q][1]; f = s.b['finger3-1.' + q][1] - h; quer = s.b['finger2-1.' + q][1] - s.b['finger5-1.' + q][1]; p = np.cross(f, quer) * (1 if q == 'L' else -1); s.hand[q] = (ein(f), ein(p))       # p zeigt aus der Handfläche
    def kopf(s, b): return s.b[b][1]
    def pose(s, P):       # P: wurzel=(x, y, z, Drehung), <Knochen>=(nicken, drehen, kippen), armL/armR=dict(ziel, pol, finger, flaeche), beinL/beinR=dict(ziel, pol), faustL/faustR=Krümmung 0..1
        G, T = {}, {}; w = P.get('wurzel', (0, 0, 0, 0)); R0 = rot((0, 1, 0), w[3]); T0 = np.asarray(w[:3], float); ik = {}
        for b, (e, h, t) in s.b.items():
            Ge, Te = (G[e], T[e]) if e else (R0, T0); g = Ge @ eul(P[b]) if b in P else Ge; q = b[-1]; n = b[:-2]; o = Ge @ h + Te
            if n in ('upperarm01', 'upperleg01') and P.get(('arm' if n == 'upperarm01' else 'bein') + q):
                a = P[('arm' if n == 'upperarm01' else 'bein') + q]; E, H = (s.kopf('lowerarm01.' + q), s.kopf('wrist.' + q)) if n == 'upperarm01' else (s.kopf('lowerleg01.' + q), s.kopf('foot.' + q))
                la, lb = np.linalg.norm(E - h), np.linalg.norm(H - E); z = R0 @ np.asarray(a['ziel'], float) + T0; d = z - o; l = min(np.linalg.norm(d), (la + lb) * .998); d = ein(d); x = (la * la - lb * lb + l * l) / (2 * l); y = math.sqrt(max(la * la - x * x, 1e-6)); p = R0 @ np.asarray(a.get('pol', (0, -1, -.4)), float); p = ein(p - d * (p @ d)); E2 = o + d * x + p * y; H2 = o + d * l
                nb = np.cross(E - h, H - E) if n == 'upperarm01' else np.array([1., 0, 0]); nn = np.cross(E2 - o, H2 - E2); nn = nn if n == 'upperarm01' else nn * (1 if nn @ (R0 @ [1, 0, 0]) > 0 else -1)
                g = rahmen(E2 - o, nn) @ rahmen(E - h, nb).T; ik[q + n[5:8]] = (rahmen(H2 - E2, nn) @ rahmen(H - E, nb).T, a)
            elif n in ('lowerarm01', 'lowerleg01') and q + n[5:8] in ik: g = ik[q + n[5:8]][0]
            elif n == 'wrist' and q + 'arm' in ik and 'finger' in ik[q + 'arm'][1]: a = ik[q + 'arm'][1]; f, p = s.hand[q]; g = rahmen(R0 @ np.asarray(a['finger'], float), R0 @ np.asarray(a['flaeche'], float)) @ rahmen(f, p).T
            elif n == 'lowerarm02' and q + 'arm' in ik and 'finger' in ik[q + 'arm'][1]:
                a = ik[q + 'arm'][1]; f, p = s.hand[q]; gh = rahmen(R0 @ np.asarray(a['finger'], float), R0 @ np.asarray(a['flaeche'], float)) @ rahmen(f, p).T; ax = ein(s.kopf('wrist.' + q) - s.kopf('lowerarm01.' + q)); r = Ge.T @ gh; qu = Matrix(r.tolist()).to_quaternion(); tw = 2 * math.degrees(math.atan2(np.dot([qu.x, qu.y, qu.z], ax), qu.w)); tw = (tw + 180) % 360 - 180; g = Ge @ rot(ax, tw * .55)
            elif n == 'foot' and q + 'leg' in ik: g = R0 @ eul(ik[q + 'leg'][1].get('fuss', (0, 0, 0)))
            elif n.startswith('finger') and ('faust' + q) in P:
                c = P['faust' + q]; c = c if isinstance(c, dict) else {k: c for k in '12345'}; k = c[n[6]]; k = k if np.isscalar(k) else k[int(n[8]) - 1]; ax = np.cross(s.hand[q][1], s.hand[q][0]) * -1; w_ = {'1': (12, 30, 35), '2': (55, 80, 55)}.get(n[6] if n[6] == '1' else '2')[int(n[8]) - 1] * k
                if n[6] == '1': ax = ein(s.hand[q][0] * .4 * (1 if q == 'L' else -1) + ax * .6)
                g = Ge @ rot(ax, w_); sp_ = P.get('spreiz' + q, 0.) * {'1': -.8, '2': 1., '3': .15, '4': -.65, '5': -1.45}[n[6]]
                if n[8] == '1' and abs(sp_) > 1e-3: pn = s.hand[q][1]; qu = s.b['finger2-1.' + q][1] - s.b['finger5-1.' + q][1]; g = Ge @ rot(pn, sp_ * (1 if np.cross(pn, s.hand[q][0]) @ qu > 0 else -1)) @ rot(ax, w_)
                if n[6] == '1' and n[8] == '1' and P.get('daumen' + q): da = P['daumen' + q]; g = Ge @ rot(s.hand[q][0], da[0] * (1 if q == 'L' else -1)) @ rot(s.hand[q][1], da[1] * (1 if q == 'L' else -1)) @ Ge.T @ g       # Daumen herumlegen: (zur Handfläche hin, zu den Fingern hin)
            G[b] = g; T[b] = o - g @ h
        s.G, s.T = G, T; return np.stack([np.concatenate([G[b], T[b][:, None]], 1) for b in s.b])       # (Knochen, 3, 4)
    def beuge(s, M, v, W):       # Punkte mit Gewichten W in die Haltung bringen
        A = (W @ M.reshape(len(M), 12)).reshape(-1, 3, 4); return np.einsum('nij,nj->ni', A[:, :, :3], v) + A[:, :, 3]
    def starr(s, M, b, p): A = M[s.nr[b]]; return np.asarray(p) @ A[:, :3].T + A[:, 3]

def teile(F, n):       # jedes Viereck in vier teilen (Catmull-Clark); gibt Matrix alt -> neu und neue Vierecke
    F = np.asarray(F); k = {}; Q = []; ke = {}; ein_ = []
    for i, q in enumerate(F):
        for a, b in zip(q, np.roll(q, -1)):
            e = (min(a, b), max(a, b)); k.setdefault(e, len(k)); ke.setdefault(e, []).append(i)
    ne, nf = len(k), len(F); ko, nfl = n, n + ne; I, J, X = [], [], []; rand = {}; grad = np.zeros(n); nb = [[] for _ in range(n)]
    for i, q in enumerate(F):
        for a in q: I.append(nfl + i); J.append(a); X.append(.25)
        for h in range(4): a, b, c = q[h], q[(h + 1) % 4], q[(h + 3) % 4]; Q.append((a, ko + k[(min(a, b), max(a, b))], nfl + i, ko + k[(min(a, c), max(a, c))]))
    for e, i in k.items():
        fl = ke[e]
        if len(fl) == 2:
            for a in e: I.append(ko + i); J.append(a); X.append(.25)
            for f in fl:
                for a in F[f]: I.append(ko + i); J.append(a); X.append(.0625)
        else:
            for a in e: I.append(ko + i); J.append(a); X.append(.5); rand.setdefault(a, []).append(e[0] if e[1] == a else e[1])
        for a, b in (e, e[::-1]): nb[a].append(b)
    vf = [[] for _ in range(n)]
    for i, q in enumerate(F):
        for a in q: vf[a].append(i)
    for a in range(n):
        if a in rand or not vf[a]:
            r = rand.get(a, []); 
            if len(r) == 2: I += [a] * 3; J += [a, *r]; X += [.75, .125, .125]
            else: I.append(a); J.append(a); X.append(1.)
        else:
            m = len(vf[a]); I.append(a); J.append(a); X.append((m - 3) / m)
            for f in vf[a]:
                for b in F[f]: I.append(a); J.append(b); X.append(.25 / m / m)
            for b in nb[a]:
                for c in (a, b): I.append(a); J.append(c); X.append(1. / m / m)
    return sp.csr_matrix((X, (I, J)), (n + ne + nf, n)), np.array(Q)
def normalen(p, F):
    F = np.asarray(F); x = np.cross(p[F[:, 2]] - p[F[:, 0]], p[F[:, 3 if F.shape[1] > 3 else 2]] - p[F[:, 1]]) if F.shape[1] == 4 else np.cross(p[F[:, 1]] - p[F[:, 0]], p[F[:, 2]] - p[F[:, 0]])
    n = np.zeros_like(p)
    for i in range(F.shape[1]): np.add.at(n, F[:, i], x)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)

class Kleid:       # ein Kleidungsstück: Punkte in Ruhe (p), Vierecke (F), Knochengewichte (W), wie fest es am Körper sitzt (halt 0..1)
    def __init__(s, k, gruppe, wahl, ab=.08, fein=2, form=None, name='kleid'):
        q = [[a for a, _ in x] for x in k.f[gruppe]]; q = [x for x in q if len(x) == 4 and wahl(k.v[x].mean(0))]; ix = sorted({a for x in q for a in x}); nr = {a: i for i, a in enumerate(ix)}; F = np.array([[nr[a] for a in x] for x in q]); p = k.v[ix].copy(); W = k.W[ix]; s.name = name
        p = p + normalen(p, F) * (ab(p)[:, None] if callable(ab) else ab)
        for _ in range(fein): A, F = teile(F, len(p)); p = A @ p; W = A @ W
        if form: p = form(p)
        s.p, s.F, s.W = p, F, W.tocsr(); s.halt = np.zeros(len(p)); s.art = {}
    def fest(s, wo, w=1.): m = wo(s.p); s.halt = np.maximum(s.halt, np.where(m, w, 0) if m.dtype == bool else m * w); return s
    def rand(s, wo, tiefe=0, w=1.):       # Randpunkte (offene Kanten) festhalten
        e = np.sort(np.concatenate([s.F[:, [i, (i + 1) % 4]] for i in range(4)]), 1); u, c = np.unique(e, axis=0, return_counts=True); r = np.zeros(len(s.p), bool); r[u[c == 1].ravel()] = True
        for _ in range(tiefe): z = r[s.F].any(1); r[s.F[z].ravel()] = True
        m = r & wo(s.p); s.halt[m] = np.maximum(s.halt[m], w); return s

def pc2(datei, folge): 
    f = np.asarray(folge, np.float32)
    with open(datei, 'wb') as d: d.write(struct.pack('<12siiffi', b'POINTCACHE2\0', 1, f.shape[1], 0., 1., f.shape[0])); d.write(f.tobytes())
def tischkasten(kante, unten, oben, breit=12., tief=8.):       # Tischplatte als Hindernis für den Stoff: simuliere(..., hindernis=[tischkasten(...)]); kante = Vorderkante z, liegt vor dem Bauch
    b = breit; h = kante + tief; return [(-b, unten, kante), (b, unten, kante), (b, unten, h), (-b, unten, h), (-b, oben, kante), (b, oben, kante), (b, oben, h), (-b, oben, h)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
def simuliere(k, kleider, posen, tmp, vor=36, ruhe=14, hindernis=None, sprich=False, reibung=8.):       # reibung: wie sehr der Stoff am Körper haftet; lange Mäntel und Röcke beim Gehen 1 bis 2, sonst klettern sie an den Beinen hoch
    """posen: Haltungen je Bild. Erst geht die Figur in vor Bildern von der Ruhehaltung in die erste, dann ruhe Bilder still, dann läuft die Handlung. Gibt je Kleid (Bilder, Punkte, 3) in Dezimetern, MakeHuman-Achsen."""
    M = np.stack([k.pose(P) for P in posen]); M0 = k.pose({'wurzel': posen[0].get('wurzel', (0, 0, 0, 0))}); vl = []
    P0 = posen[0]; w0 = P0.get('wurzel', (0, 0, 0, 0))
    for i in range(vor): vl.append(zwischen(k, P0, weich(i / vor)))
    alle = np.concatenate([np.stack(vl), np.repeat(M[:1], ruhe, 0), M]); n = len(alle); os.makedirs(tmp, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.gravity = (0, 0, -9.81); s.render.fps = FPS; s.frame_start, s.frame_end = 1, n
    def cache(o, folge, name): pc2(f'{tmp}/{name}.pc2', folge); c = o.modifiers.new('mc', 'MESH_CACHE'); c.cache_format = 'PC2'; c.filepath = f'{tmp}/{name}.pc2'; c.frame_start = 1; c.play_mode = 'SCENE'; return c
    fb = [[a for a, _ in q] for q in k.f['body']]; vb = k.v[:k.nk]; Wb = k.W[:k.nk]; ko = netz('koerper', B(vb) * .1, fb); cache(ko, [B(k.beuge(m, vb, Wb)) * .1 for m in alle], 'koerper'); c = ko.modifiers.new('k', 'COLLISION'); ko.collision.thickness_outer = .004; ko.collision.thickness_inner = .06; ko.collision.cloth_friction = reibung
    for (hv, hf) in (hindernis or []): o = netz('hindernis', B(np.asarray(hv)) * .1, hf); o.modifiers.new('k', 'COLLISION'); o.collision.thickness_outer = .004
    O = []
    for t in kleider:
        o = netz(t.name, B(t.p) * .1, t.F); cache(o, [B(k.beuge(m, t.p, t.W)) * .1 for m in alle], t.name); g = o.vertex_groups.new(name='halt')
        for w in np.unique(t.halt.round(2)):
            if w > 0: g.add([int(i) for i in np.where(t.halt.round(2) == w)[0]], float(w), 'REPLACE')
        c = o.modifiers.new('stoff', 'CLOTH'); e = c.settings; a = t.art; e.quality = a.get('guete', 8); e.mass = a.get('masse', .25); e.tension_stiffness = e.compression_stiffness = a.get('zug', 18); e.shear_stiffness = a.get('scher', 6); e.bending_stiffness = a.get('biege', .5); e.tension_damping = e.compression_damping = 6; e.shear_damping = 6; e.bending_damping = .6; e.air_damping = a.get('luft', 1.5); e.vertex_group_mass = 'halt'; e.pin_stiffness = 1; e.shrink_min = a.get('schrumpf', 0.)
        z = c.collision_settings; z.collision_quality = 4; z.distance_min = .004; z.use_self_collision = a.get('selbst', False); z.self_distance_min = .003; c.point_cache.frame_start, c.point_cache.frame_end = 1, n; O.append(o); t.erg = []
    import time as _t; t0 = _t.time()
    for f in range(1, n + 1):
        s.frame_set(f)
        if f <= vor + ruhe: continue
        dg = bpy.context.evaluated_depsgraph_get()
        for t, o in zip(kleider, O): me = o.evaluated_get(dg).data; a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', a); a = a.reshape(-1, 3) * 10; t.erg.append(np.stack([a[:, 0], a[:, 2], -a[:, 1]], -1))
        if sprich and f % 24 == 0: print('Bild', f, 'von', n, round(_t.time() - t0), 's', flush=True)
    return M, [np.stack(t.erg) for t in kleider]
def feder(X, dt, f, z, r):       # Feder mit Dämpfung: z < 1 schwingt über, r < 0 holt vor der Bewegung kurz aus
    k1, k2, k3 = z / (math.pi * f), 1 / (2 * math.pi * f) ** 2, r * z / (2 * math.pi * f); y, v = X[0].copy(), np.zeros_like(X[0]); A = [y.copy()]
    for a, b in zip(X, X[1:]): y = y + dt * v; v = v + dt * (b + k3 * (b - a) / dt - y - k1 * v) / k2; A.append(y.copy())
    return np.array(A)
def lebendig(h, dauer, weit=1., ruhig=None, exakt=()):
    """Macht aus einer Haltung je Zeit h(t) eine lebendige Bewegung. Der Rumpf geht zuerst mit, der Arm folgt mit Schwung und schwingt leicht über, das Handgelenk schleppt nach,
    jeder Finger bewegt sich etwas später als der davor, die Fingerspitzen zuletzt. Gibt Haltungen je Bild. ruhig: Schlüssel, die fast genau so bleiben (z. B. 'armR' beim Malen), exakt: bleiben ganz genau so (Hand hält etwas fest)."""
    dt = 1 / (FPS * 5); vor = .8; T = np.arange(-vor, dauer + dt * 5, dt); n0 = int(round(vor / dt)); ruhig = ruhig or (); Z = lambda d: [h(float(max(t + d, 0))) for t in T]; N0 = Z(0.); aus = [dict(p) for p in N0]
    def zieh(L, hol, f, z, r): return feder(np.array([np.asarray(hol(p), float) for p in L]), dt, f, z, r)
    lag = lambda f, z: z / (math.pi * f)       # um so viel hinkt die Feder nach, deshalb wird früher abgelesen
    L1 = Z(lag(2.0, .85) + .07); W = zieh(L1, lambda p: p.get('wurzel', (0, 0, 0, 0)), 2.0, .85, 0.); [a.__setitem__('wurzel', tuple(w)) for a, w in zip(aus, W)]
    for b in [b for b in N0[0] if b.startswith(('spine', 'clavicle', 'neck', 'head'))]:
        f, z, r = (2.0, .80, 0.) if b.startswith('spine') else (2.6, .62, -.15); V = zieh(L1 if b.startswith('spine') else Z(lag(f, z) + .04), lambda p: p.get(b, (0, 0, 0)), f, z, r); [a.__setitem__(b, tuple(v)) for a, v in zip(aus, V)]
    for q, vz in (('L', 1), ('R', -1)):
        if 'arm' + q not in N0[0]: continue
        fest = 'arm' + q in ruhig; f, z, r = (3.0, .60, -.22) if not fest else (6., 1., 0.); L2 = Z(lag(f, z)); zi = zieh(L2, lambda p: p['arm' + q]['ziel'], f, z, r); po = zieh(L2, lambda p: p['arm' + q].get('pol', (0, -1, -.4)), 2.4, .9, 0.); v = np.gradient(zi, dt, axis=0); vl = feder(v, dt, 3.5, .7, 0.) * (0 if fest else 1) * weit
        fi = zieh(Z(lag(2.6, .55)), lambda p: ein(p['arm' + q]['finger']), 2.6 if not fest else 5., .55 if not fest else .9, 0.) - .030 * vl; fl = zieh(Z(lag(2.6, .62)), lambda p: ein(p['arm' + q]['flaeche']), 2.6, .62, 0.); fl = fl / np.linalg.norm(fl, axis=1, keepdims=True)       # Hand schleppt der Bewegung nach
        for a, x, y, u, w in zip(aus, zi, po, fi, fl): a['arm' + q] = dict(ziel=tuple(x), pol=tuple(y), finger=tuple(u), flaeche=tuple(w))
        gr = np.einsum('ij,ij->i', vl, fl); D = {}
        for i, k in enumerate('12345'):       # Daumen und Zeigefinger zuerst, kleiner Finger zuletzt
            d = (.015, 0., .035, .070, .105)[i]; g_ = []
            for j in range(3): V = zieh(Z(lag(4., .55) - d - .03 * j), lambda p: (lambda c: (lambda e: e if np.isscalar(e) else e[j])(c[k] if isinstance(c, dict) else c))(p.get('faust' + q, .25)), 4., .55, 0.); g_.append(V + (0 if fest else np.clip(.020 * gr, -.16, .16)) + .012 * np.sin(T * (2.1 + .37 * i) + i * 1.7 + j))
            D[k] = np.stack(g_, 1)
        s_ = zieh(Z(lag(3., .6)), lambda p: p.get('spreiz' + q, 2.), 3., .6, 0.)
        for i, a in enumerate(aus): a['faust' + q] = {k: tuple(D[k][i]) for k in D}; a['spreiz' + q] = float(s_[i])
        ho = weich((zi[:, 1] - 10.8) / 5.) * 9. + feder(np.clip(v[:, 1] * .25, -3, 3), dt, 3., .8, 0.); b = 'clavicle.' + q       # Schulter geht mit, wenn die Hand hoch geht
        for a, w in zip(aus, ho): c = a.get(b, (0, 0, 0)); a[b] = (c[0], c[1], c[2] + vz * float(w))
    for a, p in zip(aus, N0): a.update({x: p[x] for x in exakt})
    return [aus[n0 + 5 * i] for i in range(int(round(dauer * FPS)))]
def zwischen(k, P, u):       # Mischung aus Ruhehaltung (u=0) und Haltung P (u=1): Drehungen je Knochen gegenüber dem Elternknochen werden gemischt
    k.pose(P); G, T = k.G, k.T; G2, T2 = {}, {}; w = P.get('wurzel', (0, 0, 0, 0)); R0 = rot((0, 1, 0), w[3]); T0 = np.asarray(w[:3], float) * u + np.array([w[0], 0, w[2]]) * (1 - u)
    for b, (e, h, t) in k.b.items():
        Ge = G[e] if e else R0; r = Matrix((Ge.T @ G[b]).tolist()).to_quaternion(); r = np.array(Matrix.Identity(3).to_quaternion().slerp(r, float(u)).to_matrix()); g0, t0 = (G2[e], T2[e]) if e else (R0, T0); G2[b] = g0 @ r; T2[b] = g0 @ h + t0 - G2[b] @ h
    return np.stack([np.concatenate([G2[b], T2[b][:, None]], 1) for b in k.b])

class Haftung:       # Kragen, Knöpfe, Revers: an eine Stofffläche geheftet, machen jede Falte mit
    def __init__(s, p, fl, F, ab=None):
        s.F = np.asarray(F); tr = s.F[:, [0, 1, 2]] if s.F.shape[1] == 3 else np.concatenate([s.F[:, [0, 1, 2]], s.F[:, [0, 2, 3]]]); s.t = tr; bv = BVHTree.FromPolygons([tuple(q) for q in fl], [tuple(int(i) for i in q) for q in tr]); I, W, H = [], [], []; no = normalen(fl, tr)
        for q in p:
            o, n, i, d = bv.find_nearest(Vector(q)); a, b, c = fl[tr[i]]; o = np.array(o); v0, v1, v2 = b - a, c - a, o - a; d00, d01, d11, d20, d21 = v0 @ v0, v0 @ v1, v1 @ v1, v2 @ v0, v2 @ v1; de = d00 * d11 - d01 * d01 + 1e-12; v = (d11 * d20 - d01 * d21) / de; w = (d00 * d21 - d01 * d20) / de; I.append(tr[i]); W.append((1 - v - w, v, w)); m = ein((no[tr[i]] * np.array([[1 - v - w], [v], [w]])).sum(0)); H.append((q - o) @ m)
        s.i, s.w, s.h = np.array(I), np.array(W)[..., None], np.array(H)[:, None]
    def __call__(s, fl): no = normalen(fl, s.t); m = (no[s.i] * s.w).sum(1); return (fl[s.i] * s.w).sum(1) + m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-9) * s.h
