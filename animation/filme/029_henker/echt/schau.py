# schau.py <Ziel.png> <Breite> <Art…>: Figuren nebeneinander auf der Bühne (ohne Stoffrechnung)
import sys; from buehne import *
ziel, br, L = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; B_ = buehne(br, 3, 'franz', 1.0, watt=150000, grad=60); n = len(L); t0 = time.time() if 'time' in globals() else 0
import time; t0 = time.time()
for i, a in enumerate(L):
    x = (i - (n - 1) / 2) * 6.2; v = 1; P = dict(wurzel=(x, -.05, 0, (-18, 12, 0, 20)[i % 4]), **{q: dict(ziel=(w * 2.5, 9.6, 1.0), pol=(.6 * w, -.1, -1), finger=(-.05 * w, -.95, .25), flaeche=(-.93 * w, .02, -.15)) for q, w in (('armL', 1), ('armR', -1))}, faustL=.3, faustR=.3)
    if ART[a]['k'] == 'kind': [P.pop(q) for q in ('armL', 'armR')]
    f = Figur(a, [P], leicht=False); f.bild(0); (f.roete(1.6, 0.) if a == 'franz' else f.roete(.45, 0) if a == 'vater' else None); print(a, round(time.time() - t0, 1), flush=True)
s = B_['s']; s.render.resolution_x, s.render.resolution_y = br, int(br * .62); kam(B_['k'], (0, -44, 12), (0, 0, 8.8), 24 * 44 / (n * 6.4 + 3)); s.render.filepath = ziel; bpy.ops.render.render(write_still=True); print('fertig', round(time.time() - t0, 1))
