# Wie die rechte Hand die Hutkrempe fasst: Finger oben auf der Krempe, Daumen darunter, Handgelenk gerade. Alle Gelenke werden zusammen gesucht.
# griff_hut.py such <Startzahl>  |  griff_hut.py bild <Datei…>   Ergebnis als griff.json (Kopf-Achsen in Ruhe)
from wer import *; from greifen import *; import json, time
from scipy.optimize import differential_evolution
k = Koerper(MANN_); H = Hand(k, 'R'); v = k.v[:k.nk]; y0 = v[:, 1].max(); s_ = (v[:, 1] > y0 - .75) & (v[:, 1] < y0 - .55); bx, bz = np.abs(v[s_, 0]).max() + .08, (v[s_, 2].max() - v[s_, 2].min()) / 2 + .08; r = (bx + bz) / 2; mi = np.array([0, y0 - .72, (v[s_, 2].max() + v[s_, 2].min()) / 2]); w_ = eul((-7, 0, 3)); K = 1.62
PR = np.array([(0, -.05), (r * .98, -.05), (r, .02), (r * 1.25, -.03), (r * K * .96, .10), (r * K, .16), (r * K * .985, .20), (r * 1.25, .06), (r * 1.03, .10), (r * .99, .5), (r * .97, 1.2), (r * 1.02, 1.84), (r * 1.09, 2.2), (r * 1.05, 2.3), (r * .6, 2.33), (0, 2.32)])
def lokal(p): L = (p - mi) @ w_; a = np.arctan2(L[:, 2] * r / bz, L[:, 0] * r / bx); q = np.hypot(L[:, 0] * r / bx, L[:, 2] * r / bz); return q, L[:, 1] - .13 * np.cos(a) ** 2 * np.clip((q / r - 1.03) / .15, 0, 1), a
def hut(p):       # Abstand zum Hut (negativ = drin)
    q, y, _ = lokal(p); X = np.stack([q, y], 1); A, B_ = PR, np.roll(PR, -1, 0); d = B_ - A; t = np.clip(((X[:, None] - A) * d).sum(2) / np.maximum((d * d).sum(1), 1e-9), 0, 1); e = np.linalg.norm(X[:, None] - A - t[..., None] * d, axis=2); e[:, -1] = 9; c = (A[:, 1] > y[:, None]) != (B_[:, 1] > y[:, None]); xi = A[:, 0] + (y[:, None] - A[:, 1]) * d[:, 0] / np.where(np.abs(d[:, 1]) < 1e-9, 1e-9, d[:, 1]); return e.min(1) * np.where(((q[:, None] < xi) & c).sum(1) % 2 == 1, -1, 1)
def haltung(x):       # x: Höhe und Richtung der Finger, Rolle, Handgelenk, Krümmung, Daumen
    el, az, ro = x[:3]; f = np.array([math.cos(el) * math.cos(az), math.sin(el), -math.cos(el) * math.sin(az)]); p = ein(np.cross(np.cross(f, [0, -1, 0]), f)) if abs(f[1]) < .98 else np.array([1., 0, 0]); p = rot(f, math.degrees(ro)) @ p
    return {'wurzel': (0, 0, 0, 0), 'clavicle.R': (0, 0, -10), 'armR': dict(ziel=x[3:6], pol=(-1, -.8, -.1), finger=f, flaeche=p), 'spreizR': 0., 'daumenR': (x[8], x[9]), 'faustR': {'1': (x[10], x[10], x[10]), **{q: (x[6] + d, x[7] + d, x[7] * .8 + d) for q, d in zip('2345', (0, 0, .03, .08))}}}
def kosten(x, voll=False):
    P = haltung(x); p = H.punkte(P); a = hut(p); q, y, _ = lokal(p); l = H.lage; M = [k.G['lowerarm01.R'], k.T['lowerarm01.R']]; un = ein(M[0] @ (k.kopf('wrist.R') - k.kopf('lowerarm01.R'))); f = np.asarray(P['armR']['finger']); kn = math.degrees(math.acos(np.clip(un @ f, -1, 1)))
    e = 14 * sum(max(0, .006 - a[i].min()) for i in l.values() if a[i].size) + max(0, kn - 22) * .010
    for z, g in (('2', 1.), ('3', 1.), ('4', .4)): i = l[f'finger{z}-3']; e += g * (3 * max(0, a[i].min() - .008) + 3 * max(0, .13 - y[i].mean()) + 2 * max(0, q[i].mean() - r * 1.50) + .5 * max(0, r * 1.12 - q[i].mean()))
    i = l['finger1-3']; e += 3 * max(0, a[i].min() - .008) + 4 * max(0, y[i].mean() + .06) + 2 * max(0, q[i].mean() - r * 1.55) + .15 * (abs(x[8]) + abs(x[9])) / 60; e += .3 * max(0, x[6] - 1.) + .3 * max(0, x[7] - .8); return (e, kn, a, y, q) if voll else e
if __name__ == '__main__':
    DU = os.environ['B3D'] + '/durch/'
    if sys.argv[1] == 'such':
        n = int(sys.argv[2]); t0 = time.time(); G_ = [(-.3, 1.2), (-.5, 1.0), (-.9, .9), (-2.9, -1.4), (16.0, 17.6), (.2, 2.4), (0, 1.2), (0, 1.0), (-60, 110), (-60, 70), (0, 1.1)]; z = lambda x, convergence=0: time.time() - t0 > 62
        e = differential_evolution(kosten, G_, popsize=7, maxiter=900, seed=n, callback=z, polish=False, mutation=(.4, .9), recombination=.8); x = e.x; c, kn, a, y, q = kosten(x, True); l = H.lage; P = haltung(x); print(n, 'Kosten', round(c, 3), 'Knick', round(kn), 'tiefste mm', round(-100 * a.min(), 1), 'Kuppen Abstand mm', [round(100 * a[l[f'finger{i}-3']].min(), 1) for i in range(1, 6)], 'Höhe über Krempe', [round(y[l[f'finger{i}-3']].mean(), 2) for i in range(1, 6)], 'Runden', e.nit, flush=True)
        json.dump(dict(w=list(map(float, x[3:6])), fi=list(map(float, P['armR']['finger'])), fl=list(map(float, P['armR']['flaeche'])), faust=P['faustR'], daumen=P['daumenR'], x=list(map(float, x))), open(f'{DU}griff_{n}.json', 'w'))
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True); o, V, _ = zylinder(k, None, None)[0]; F = [tuple(p.vertices) for p in o.data.polygons]; D = [('netz', BVHTree.FromPolygons([tuple(q) for q in V], F), .0, V, F)]; L = []
        for d in sys.argv[2:]: g = json.load(open(d)); P = haltung(np.array(g['x'])); m = np.array(g['w']) + [.7, .5, -.2]; L += [(P, D, m, (-3., 2.0, 7), 38, 'R'), (P, D, m, (-4., -4.5, 4.), 38, 'R')]
        griffbild(DU + 'griff', k, L, 260)
