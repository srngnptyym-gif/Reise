# Misst in den gerechneten Bildern: steckt Stoff im Körper, im Hut oder schleift der Saum? mess_stoff.py [Schritt]
from wer import *; import griff_hut as G; from mathutils.bvhtree import BVHTree
st = int(sys.argv[1]) if len(sys.argv) > 1 else 4; M, E = pickle.load(open(f'{LAGER}/ripper.pkl', 'rb')); k = Koerper(MANN_); n0 = int(round(VOR * FPS)); H = hutbahn(k, np.stack([k.pose(x) for x in haltungen(k)]))[n0:]; f_ = [tuple(a for a, _ in q) for q in k.f['body']]; v0, W = k.v[:k.nk], k.W[:k.nk]; r = rockteil(k); u = r.p[:, 1] < 3.3; T = []
for i in range(0, 120, st):
    V = k.beuge(M[i], v0, W); bv = BVHTree.FromPolygons([tuple(p) for p in V], f_); z = []
    for e in E:
        t = 0.
        for p in e[i][::7]: h, n, _, d = bv.find_nearest(Vector(p)); s = (Vector(p) - h).dot(n); t = max(t, -s if s < 0 and d < .6 else 0.)
        z.append(round(t * 100, 1))
    A = H[i]; hj = [round(-100 * float(G.hut((e[i] - A[:, 3]) @ A[:, :3]).min()), 1) for e in E]; T.append((round(i / FPS, 2), *z, *hj, round(float(E[1][i][u, 1].mean()), 2)))
print('Zeit | Jacke im Körper mm, Schoß im Körper mm | Hut in Jacke mm, in Schoß mm | Saumhöhe dm'); [print(*t) for t in T]
