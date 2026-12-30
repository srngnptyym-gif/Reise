# Der Henker von Nürnberg, Teil 1: alle Einstellungen. szenen29.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from dinge29 import *; from bewegung29 import *; import time
SZ = {}
def szene_(f): SZ[f.__name__] = f; return f
def rolle(name, art, h, **w):       # Figur mit Bewegung; Stoff kommt aus dem Lager, wenn er gerechnet ist
    return Figur(art, BEW[name](), name, **w)
# ---- 1: Montag köpft er dich. Kamera kniet vor ihm
@szene_
def hieb(b, p):
    B_ = buehne(b, p, 'franz', 1.05, haupt=(-15, -19, 27), auf=(0, 0, 13), kwatt=14000); f = rolle('hieb', 'franz', None); f.roete(2.); e, _ = schwert(); k = B_['k']; k.data.dof.aperture_fstop = 11
    def g(t): f.bild(t * FPS); schwert_setzen(e, f); u = t / DAU['hieb']; kam(k, np.array([-1.9 + .4 * u, -12.6 + .9 * u, 9.6 + 1.0 * u]) + wackel(t, .03), (-.35, -.4, 14.6 - .9 * u), 24 + 2 * u, 12, hoch=.03)
    return g
@szene_
def franz(b, p, ab=0.):
    B_ = buehne(b, p, 'franz', 1.0, kwatt=14000); f = rolle('steht', 'franz', None); f.roete(2.); e, _ = schwert(); k = B_['k']
    def g(t): f.bild((t + ab) * FPS); schwert_setzen(e, f, True); u = float(weich((t + .3) / 2.6)); w = float(kv(t, (-.12, 0), (.46, 1), (2.2, 1))); kam(k, mische((7, -30, 5.5), np.array([2.0 - 1.8 * u, -26 + 6.5 * u, 8.2 + 2.4 * u]), w) + wackel(t, .04), mische((9, 30, 66), (0, -1, 11.0 + 1.0 * u), w), 30 + 10 * w, float(60 - 38 * w), hoch=.06 * w)       # vom Turm herunter auf ihn
    return g
@szene_
def nie(b, p):
    B_ = buehne(b, p, 'franz', 1.05, kwatt=16000, versatz=(-10, 4, -16)); f = rolle('steht', 'franz', None); f.roete(2.); e, _ = schwert(); k = B_['k']; k.data.dof.aperture_fstop = 4.
    def g(t): f.bild((t + ST_AB) * FPS); schwert_setzen(e, f, True); u = t / DAU['nie']; kam(k, np.array([-4.6 + .7 * u, -11.6 + .5 * u, 8.6]) + wackel(t, .03), (-.1, -2.0, 11.9 + .2 * u), 34, 9.3, hoch=.02)
    return g
@szene_
def koepfen(b, p):
    B_ = buehne(b, p, 'franz', 1.0, haupt=(-14, -20, 26), auf=(0, -4, 8), kwatt=14000, versatz=(-22, 0, 22)); f = rolle('koepft', 'franz', None); f.roete(2.); e, _ = schwert(); k = B_['k']; k.data.dof.aperture_fstop = 9; hackblock(0, -8.3, 7.6, 2.1); br = Brot()
    def g(t): f.bild(t * FPS); schwert_setzen(e, f); a = float(kv(t, (KP_T - .02, 0), (KP_T + .26, 1))); br.setze((0, -8.3, 7.6), a); st = .10 * math.exp(-max(t - KP_T, 0) * 9) * math.sin(max(t - KP_T, 0) * 70) * (t > KP_T); u = t / DAU['koepfen']; kam(k, np.array([5.2 - 1.0 * u, -24.5 + 1.6 * u, 11.0 + st]) + wackel(t, .03), (0, -5, 11.0 + st - .6 * u), 38 + 4 * u, 17, hoch=.05)
    return g

# ---- 2: Dienstag flickt er deinen Nachbarn zusammen
class Verband:       # Wickel um den Unterarm, das freie Ende führt zur roten Hand
    def __init__(s, f, q='L'):
        s.f, s.q = f, q; m, _ = gewebe('verband', (.62, .58, .50), (.78, .74, .66), faden=60, rau=.9, sheen=.2, dreck=.25); s.n, s.k = 260, 5; F = [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(s.n - 1) for j in range(4)]; s.w = netz('wickel', np.zeros((s.n * 5, 3)), F, m); s.b = netz('ende', np.zeros((24 * 5, 3)), [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(23) for j in range(4)], m)
        for o, z in ((s.w, s.n * 5), (s.b, 120)): merke(o, np.random.default_rng(1).uniform(0, 3, (z, 3)) * 0 + np.stack([np.arange(z) * .01, np.arange(z) % 5 * .1, np.zeros(z)], 1)); d = o.modifiers.new('d', 'SOLIDIFY'); d.thickness = .035; d.offset = 0; sub(o, 1)
    def setze(s, hand, stramm=0.):
        f, k = s.f, s.f.k; M = f.mi; e, w = [k.starr(M, b + '.' + s.q, k.kopf(b + '.' + s.q)[None])[0] for b in ('lowerarm01', 'wrist')]; a = ein(w - e); L = np.linalg.norm(w - e); u1 = ein(np.cross(a, [0, 1, 0])); u1 = u1 if u1[2] > 0 else -u1; u2 = ein(np.cross(u1, a)); u2 = u2 if u2[1] > 0 else -u2
        V = np.asarray(k.beuge(M, f.t[0].p, f.t[0].W), float) if f.E is None else None; V = V if V is not None else np.asarray(f.E[0][int(np.clip(round(f.i_), 0, f.n - 1))], float); q = V - e; h = q @ a; r = np.linalg.norm(q - h[:, None] * a, axis=1); nah = (r < 1.1) & (h > .1) & (h < L); winkel = np.arctan2(q @ u2, q @ u1); rh = lambda x, w_: max([.52] + list(r[nah & (np.abs(h - x) < .16) & (np.abs((winkel - w_ + math.pi) % (2 * math.pi) - math.pi) < .45)])) + .05
        hz = hand - e; end = math.atan2(hz @ u2, hz @ u1); tang = end + math.radians(62); tour = 5; T = np.linspace(tang - tour * 2 * math.pi, tang, s.n); X = L * (.36 + .46 * np.linspace(0, 1, s.n)); R0 = np.array([rh(x, w_) for x, w_ in zip(X[::4], T[::4])]); R0 = np.interp(np.arange(s.n), np.arange(0, s.n, 4), R0); R0 = np.convolve(np.r_[[R0[0]] * 6, R0, [R0[-1]] * 6], np.hanning(13) / np.hanning(13).sum(), 'valid') * (1 - .05 * stramm); P = []
        for x, w_, r_ in zip(X, T, R0): c = e + a * x + (r_) * (math.cos(w_) * u1 + math.sin(w_) * u2); P += [c + a * .19 * v for v in (-1, -.5, 0, .5, 1)]
        setz(s.w, B(np.array(P))); c0 = np.array(P[-3]); D = hand - c0; n_ = ein(np.cross(D, a)); quer = ein(np.cross(n_, D)); Q = [];
        for u in np.linspace(0, 1, 24): c = c0 + D * u - np.array([0, 1, 0]) * .28 * (1 - stramm) * math.sin(math.pi * u); b_ = .19 * (1 - .45 * u); ax = ein(a * (1 - u) + quer * np.sign(quer @ a + 1e-9) * u); Q += [c + ax * b_ * v for v in (-1, -.5, 0, .5, 1)]
        setz(s.b, B(np.array(Q)))
def setz(o, P): o.data.vertices.foreach_set('co', np.asarray(P, np.float32).ravel()); o.data.update()
def faustmitte(f, q='R'): k, M = f.k, f.mi; w = M[k.nr['wrist.' + q]]; o = w[:, :3] @ k.kopf('wrist.' + q) + w[:, 3]; return o + .80 * (w[:, :3] @ k.hand[q][0]) + .28 * (w[:, :3] @ k.hand[q][1])
@szene_
def flickt(b, p):
    B_ = buehne(b, p, 'henker', 1.0, haupt=(-9, -24, 27), auf=(0, 0, 12), kwatt=12000, watt=88000); f = rolle('flickt', 'franz', None); n = rolle('nachbar', 'verletzt', None); f.roete(2.); v = Verband(n); k = B_['k']; k.data.dof.aperture_fstop = 7
    def g(t): f.bild(t * FPS); n.i_ = t * FPS; n.bild(t * FPS); r = fl_ruck(t); v.setze(faustmitte(f), min(1, r * 1.5)); u = t / DAU['flickt']; st = .10 * math.exp(-max(t - FL_ZUG, 0) * 8) * math.sin(max(t - FL_ZUG, 0) * 55) * (t > FL_ZUG); kam(k, np.array([.9 - 1.0 * u, -14.2 + 1.7 * u + .5 * r, 13.8 + st]) + wackel(t, .03), (.15, -.8, 12.9 + st), 32, 13, hoch=.10)
    return g
# ---- Hof, 1553
VOLK, GASSE = (-38, -50, 90), (14, -44, -90)
def hofbuehne(b, p, **w): return buehne(b, p, 'hof', **{**dict(bel=1.0, tief=12., haupt=(-16, -22, 27), auf=(0, 0, 9), watt=110000, grad=46, kante=FEUER, kwatt=9000), **w})
def fesseln(f):       # Strick um die Handgelenke
    s_ = Seil(60, .10)
    def setze(): k, M = f.k, f.mi; L = [k.starr(M, 'wrist.' + q, k.kopf('wrist.' + q)[None])[0] for q in 'LR']; c = (L[0] + L[1]) / 2; h = np.linalg.norm(L[0] - L[1]) / 2 + .50; a = ein(k.starr(M, 'wrist.L', (k.kopf('wrist.L') + k.hand['L'][0])[None])[0] - L[0]); x = ein(L[0] - L[1]); y = np.cross(a, x); T = np.linspace(0, 4 * math.pi, 60); s_.setze(B(c - a * .28 + np.outer(np.cos(T) * h, x) + np.outer(np.sin(T) * .50, y) + np.outer((T / (4 * math.pi) - .5) * .42, a)))
    return s_, setze
def galgen(n=3): balken(-9.5, 9.5, 3.2, 21.0); S = [Seil(80, .17) for _ in range(n)]; return S, lambda t, an=1.: [s_.setze(haengend(x, 2.6, 20.6, 13.2, t, .22 * an, .42, i * 1.7)) for i, (s_, x) in enumerate(zip(S, (-7.4, -2.5, 2.5)))]
def gefangene(blick=0.): G = [Figur('gefangen', [h_gefangen(i, j / FPS, blick) for j in range(60)], None) for i in range(3)]; F = [fesseln(f) for f in G]; return G, lambda t: [(f.bild(t * FPS), z[1]()) for f, z in zip(G, F)]
@szene_
def hof(b, p):
    B_ = hofbuehne(b, p); S, sw_ = galgen(); G, gb = gefangene(); k = B_['k']
    def g(t): gb(t); sw_(t); u = t / DAU['hof']; w = float(kv(t, (-.10, 0), (.56, 1), (2., 1))); kam(k, mische((-30, -46, 74), np.array([-9.5 + 6.5 * u, -25 + 2.0 * u, 6.0 + 1.5 * u]), w) + wackel(t, .04), mische((4, 30, 46), (-.6 + .6 * u, 0, 12.0), w), 24 + 3 * w, float(60 - 36 * w), hoch=.03 * w)       # von den Dächern herunter auf den Platz
    return g
@szene_
def will(b, p):
    B_ = hofbuehne(b, p, haupt=(-13, -27, 26), auf=(0, -3, 10)); S, sw_ = galgen(); G, gb = gefangene(); m = rolle('will', 'markgraf', None); k = B_['k']; k.data.dof.aperture_fstop = 5.6
    def g(t): gb(t + 1.9); sw_(t + 1.9); m.bild(t * FPS); u = float(weich((t + .2) / 1.9)); kam(k, np.array([.6 - .4 * u, -25.5 + 2.6 * u, 12.6 + .6 * u]) + wackel(t, .04), (.5, -4, 12.4 + .4 * u), 36, 18.5, hoch=.07)
    return g
@szene_
def sofort(b, p):
    B_ = hofbuehne(b, p, versatz=(-6, 0, 16), haupt=(-12, -20, 24), auf=(0, 0, 13)); m = rolle('sofort', 'markgraf', None); k = B_['k']
    def g(t): m.bild(t * FPS); st = .14 * math.exp(-max(t - .20, 0) * 9) * math.sin(max(t - .20, 0) * 60) * (t > .20); u = t / DAU['sofort']; kam(k, np.array([1.6, -13.4 + .9 * u, 12.6 + st]) + wackel(t, .03), (-.05, -1.2, 14.1 + st), 31, 12, hoch=.04)
    return g
@szene_
def keiner(b, p):
    B_ = hofbuehne(b, p, watt=60000); S, sw_ = galgen(); G, gb = gefangene(1.); k = B_['k']; hackblock(0, -8.6, 7.0, 1.9); e, _ = schwert(); d_ = ein(np.array([.42, .10, .90])); x_ = ein(np.cross([0, 1, 0], d_)); y_ = np.cross(d_, x_); g_ = np.array([3.55, -8.9, 8.55]); e.matrix_world = Matrix([[x_[j], y_[j], -d_[j], [g_[0], g_[1], g_[2]][j]] for j in range(3)] + [[0, 0, 0, 1]])
    def g(t): gb(t); sw_(t + 3.6); u = float(weich((t + .2) / 1.8)); kam(k, np.array([2.6 - 2.0 * u, -27.5 + 2.2 * u, 15.6 - 1.2 * u]) + wackel(t, .04), (0, -4.2, 9.6), 33, 26, hoch=.05)
    return g
@szene_
def menge(b, p):
    B_ = hofbuehne(b, p, versatz=(-30, -34, 90), tief=18., haupt=(-12, -14, 30), auf=(0, 8, 8), grad=62, watt=150000); m = rolle('menge', 'markgraf', None); L = [Figur(a, [h_duck(i, j / FPS) for j in range(36)], None, haende='haut', leicht=False) for i, (_, _, a) in enumerate(MENGE)]; k = B_['k']; k.data.dof.aperture_fstop = 5.6
    def g(t): m.bild(t * FPS); [f.bild(t * FPS) for f in L]; u = t / DAU['menge']; kam(k, np.array([4.5 - .3 * u, -10.8 + .9 * u, 16.8]) + wackel(t, .04), (.7, 7.0, 12.4), 26, 17, hoch=.05)
    return g
@szene_
def duda(b, p):
    B_ = hofbuehne(b, p, versatz=(8, 0, -14), haupt=(-12, -24, 24), auf=(0, 0, 13)); m = rolle('duda', 'markgraf', None); k = B_['k']; k.data.dof.aperture_fstop = 4.
    def g(t): m.bild(t * FPS); s_ = float(kv(t, (.62, 0), (.80, 1))); u = t / DAU['duda']; st = .10 * math.exp(-max(t - .78, 0) * 9) * math.sin(max(t - .78, 0) * 60) * (t > .78); kam(k, np.array([-1.95 + .1 * u, -9.7 + .6 * s_, 14.1 + st]) + wackel(t, .02), (-.75, 0, 14.5 + st), 21 + 1.5 * s_, 3.6 - 1.3 * s_, hoch=.03)
    return g
@szene_
def finger(b, p):
    B_ = buehne(b, p, 'hof', 1.0, haupt=(-9, -15, 21), auf=(0, -4, 14), watt=26000, kwatt=12000, kante=FEUER); m = rolle('zeigend', 'markgraf', None); k = B_['k']; k.data.dof.aperture_fstop = 4.
    def g(t): m.bild(t * FPS); u = float(weich((t + .1) / 1.45)); sp_ = m.welt('finger2-3.R', m.k.b['finger2-3.R'][2]); pos = sp_ + mische((-4.2, 1.6, .9), (-.30, -1.9, .22), u); auf = sp_ + mische((.1, 1.5, -.10), (.25, 1.2, .0), u); kam(k, pos + wackel(t, .012), auf, 32 + 6 * u, float(np.linalg.norm(pos - sp_)) + .10, hoch=.05)
    return g
# ---- der Vater
def rand_leute(raus=True):       # Leute links und rechts, treten zur Seite
    P = [(-4.2, -1.2, 'a', 14), (-6.6, -3.4, 'b', 20), (5.4, -2.4, 'd', -14), (7.9, -4.4, 'c', -20)]
    def h(i, t):
        x, z, a, d = P[i]; r = z_(t, .10 + .06 * i, .75 + .06 * i) if raus else 1.; v = np.sign(x); Q = steht(t, x + v * 1.7 * r, z, d, .05 + .10 * math.sin(math.pi * r), (4, -v * 30 * (1 - .6 * r), 0), -5 * r, 0, 0, i); Q['ort'] = (x + v * 1.7 * r, 0, z, d); return beine(Q, hL=.3 * math.sin(math.pi * min(1, r * 1.7)), hR=.3 * math.sin(math.pi * max(0, 1.7 * r - .7)))
    return [Figur(a, [h(i, j / FPS) for j in range(46)], None) for i, (_, _, a, _) in enumerate(P)]
def kaefig_an(f, e, t, am=5.): g = B(griffmitte(f, 'L')[None])[0]; e.matrix_world = Matrix.Translation(tuple(g + [0, 0, -.05])) @ Matrix.Rotation(math.radians(am * math.sin(t * 3.1)), 4, 'Y') @ Matrix.Rotation(math.radians(.6 * am * math.sin(t * 2.6 + 1)), 4, 'X'); return g
def griffmitte(f, q): k, M = f.k, f.mi; w = M[k.nr['wrist.' + q]]; R = w[:, :3]; return R @ k.kopf('wrist.' + q) + w[:, 3] + .90 * (R @ k.hand[q][0]) + .40 * (R @ k.hand[q][1])
@szene_
def vater(b, p):
    B_ = hofbuehne(b, p, versatz=VOLK, haupt=(-9, -24, 30), auf=(0, 0, 9), grad=24, watt=120000); f = rolle('vater', 'vater', None); L = rand_leute(); e, T, z0 = kaefig(); v = Vogel(); k = B_['k']; k.data.dof.aperture_fstop = 5.6
    def g(t): f.bild(t * FPS); [q.bild(t * FPS) for q in L]; h = kaefig_an(f, e, t); v.bild(t, tuple(h + [.25 * math.sin(t * 5), .2 * math.cos(t * 4), z0 + 1.75 + .25 * math.sin(t * 6)]), 1.2 * math.sin(t * 3)); u = float(weich((t + .2) / 1.9)); kam(k, np.array([.8 - .4 * u, -29 + 6.0 * u, 11.6 + .8 * u]) + wackel(t, .04), (.5, 0, 10.8 + .9 * u), 37, hoch=.07)
    return g
@szene_
def kaefig_(b, p):
    B_ = hofbuehne(b, p, versatz=(-30, -52, 100), haupt=(11, -17, 22.), auf=(0, 0, 13), grad=34, watt=70000); f = rolle('kaefig', 'vater', None); e, T, z0 = kaefig(); v = Vogel(1.15); k = B_['k']; k.data.dof.aperture_fstop = 6.3
    def g(t): f.bild(t * FPS); h = kaefig_an(f, e, t, 4.); v.bild(t, tuple(h + [.35 * math.sin(t * 7), .25 * math.cos(t * 6), z0 + 1.75 + .35 * math.sin(t * 8)]), 1.4 * math.sin(t * 4)); u = t / DAU['kaefig']; kam(k, np.array([2.4 - .5 * u, -13.6 + 1.2 * u, 12.8]) + wackel(t, .03), (.75, -1.0, 13.6), 34, 10.6, hoch=.06)
    return g
SZ['kaefig'] = SZ.pop('kaefig_')
@szene_
def nein(b, p):
    B_ = hofbuehne(b, p, versatz=(-44, -50, 80), haupt=(-11, -20, 26), auf=(0, 0, 13), grad=34); f = rolle('nein', 'vater', None); e, T, z0 = kaefig(); v = Vogel(); k = B_['k']
    def g(t): f.bild(t * FPS); h = kaefig_an(f, e, t, 7.); v.bild(t, tuple(h + [.25 * math.sin(t * 9), .2 * math.cos(t * 8), z0 + 1.7 + .3 * math.sin(t * 9)]), 1.2 * math.sin(t * 6)); u = t / DAU['nein']; kam(k, np.array([-1.0, -15.6 + .8 * u, 13.2]) + wackel(t, .03), (.2, -.8, 13.6), 32, 14, hoch=.05)
    return g
@szene_
def mit(b, p):
    B_ = hofbuehne(b, p, versatz=(-10, 0, -10), haupt=(-12, -22, 27), auf=(0, 0, 12)); f = rolle('mit', 'vater', None); balken(-12, 12, 3.4, 23.5); S = [Seil(80, .17) for _ in range(3)]; vier = Seil(110, .19); k = B_['k']; k.data.dof.aperture_fstop = 5.6
    def g(t):
        f.bild(t * FPS); [s_.setze(haengend(x, 3.0, 23.1, 15.4, t, .22, .42, i)) for i, (s_, x) in enumerate(zip(S, (-6.4, -4.1, 6.2)))]; T0 = .33; q = max(0, t - T0 + .24); fall = 27 - 60 * q * q; ruh = 13.6; n = max(0, t - T0 - .05); un = max(fall, ruh) if fall > ruh else ruh + .75 * math.exp(-n * 5.5) * abs(math.sin(n * 11)); P = haengend(2.05, -1.6, max(30, un + 14), un, t, .55 * math.exp(-n * 1.2) * (n > 0), .8, .5, 40); vier.setze(P); u = t / DAU['mit']; st = .07 * math.exp(-n * 9) * math.sin(n * 55) * (n > 0); kam(k, np.array([.9 - .3 * u, -16.6 + .9 * u, 13.0 + st]) + wackel(t, .03), (.35, -.6, 13.9 + st), 33, 15.4, hoch=.05)
    return g
@szene_
def tut(b, p):
    B_ = hofbuehne(b, p, versatz=(-34, -4, 12), haupt=(-11, -19, 26), auf=(0, -3, 14), grad=30); f = rolle('tut', 'vater', None); s_ = Seil(110, .20); k = B_['k']; k.data.dof.aperture_fstop = 5.
    def g(t): f.bild(t * FPS); G_ = B(griffmitte(f, 'R')[None])[0]; H_ = B(griffmitte(f, 'L')[None])[0]; d = G_ - H_; P = [G_ + [0, 0, 14], G_ + [0, 0, 7], G_ + [0, 0, 2.5], G_ + d * .5, G_, H_, H_ - d * .6, H_ + [.05, .2, -3.0], H_ + [.1, .5, -7]]; s_.setze(np.array(P)); f.roete(-.25 + 1.0 * z_(t, .28, .88)); u = t / DAU['tut']; kam(k, G_ * [.4, .5, .0] + np.array([-3.6 + .5 * u, -9.6 + .9 * u, 14.6 - .8 * u]) + wackel(t, .02), (G_[0] * .8 + .1, G_[1], 14.9 - 1.0 * u), 36, 7.0, hoch=.08)
    return g
@szene_
def los(b, p):
    B_ = hofbuehne(b, p, versatz=(24, -2, -8), haupt=(-11, -20, 25), auf=(0, -1, 13), grad=32); f = rolle('los', 'vater', None); k = B_['k']; k.data.dof.aperture_fstop = 6.3
    def g(t): f.bild(t * FPS); f.roete(.72 + .75 * z_(t, .25, 1.2)); u = float(weich((t + .1) / 1.7)); kam(k, np.array([-1.5 + .5 * u, -13.8 + 2.0 * u, 14.4 - .1 * u]) + wackel(t, .025), (-.15, -1.8, 13.5 - .1 * u), 34, 9.6 - 1.4 * u, hoch=.06)
    return g
@szene_
def hand(b, p):
    B_ = hofbuehne(b, p, versatz=GASSE, haupt=(-12, -22, 27), auf=(0, 0, 11)); f = rolle('hand', 'vater', None); f.roete(1.6); L = [Figur(a, [h_weg(j / FPS, i) for j in range(36)], None) for i, a in enumerate(('b', 'a'))]; k = B_['k']; k.data.dof.aperture_fstop = 6.3
    def g(t): f.bild(t * FPS); [q.bild(t * FPS) for q in L]; u = t / DAU['hand']; kam(k, np.array([-.5 + .5 * u, -19.5 + 1.0 * u, 13.4]) + wackel(t, .03), (.35, -.6, 12.4), 35, 17, hoch=.09)
    return g
@szene_
def ehrlos(b, p):
    B_ = hofbuehne(b, p, versatz=(2, -46, -78), haupt=(-9, -22, 26), auf=(0, 0, 12.5), grad=34); f = rolle('ehr_vater', 'vater', None); f.roete(1.6); n = rolle('ehr_nachbar', 'nachbar', None); k = B_['k']; k.data.dof.aperture_fstop = 5.6
    def hh(i, t): x, z, d = [(7.4, -5.0, -40), (-6.6, -5.4, 34)][i]; r = z_(t, 1.95 + .1 * i, 2.5 + .1 * i); v = np.sign(x); Q = steht(t, x + v * 1.2 * r, z - .6 * r, d, .05, (0, -v * 10, 0), -9 * r, 0, 0, i); return beine(Q)
    L = [Figur(a, [hh(i, j / FPS) for j in range(66)], None) for i, a in enumerate(('c', 'd'))]
    def g(t): f.bild(t * FPS); n.bild(t * FPS); [q.bild(t * FPS) for q in L]; n.roete(None, -.25 + .30 * z_(t, EH_T, EH_T + .12) + 1.5 * z_(t, EH_T + .15, EH_T + .95)); u = float(weich(t / 1.3)); w = float(weich((t - 1.25) / 1.1)); kam(k, mische(mische((-.2, -10.6, 13.6), (.2, -8.8, 13.0), u), (.4, -13.6, 14.2), w) + wackel(t, .025), mische((.15, -1.9, 12.0), (1.4, -1.0, 13.9), w), 36 - 1 * w, float(8.4 - 1.4 * u + 4.2 * w), hoch=.09)
    return g
@szene_
def sohn(b, p):
    B_ = hofbuehne(b, p, versatz=(26, -42, -102), haupt=(-10, -20, 24), auf=(0, 0, 9), grad=36); f = rolle('so_vater', 'vater', None); f.roete(1.6); c = rolle('so_kind', 'kind', None); k = B_['k']; k.data.dof.aperture_fstop = 6.3
    def g(t): f.bild(t * FPS); c.bild(t * FPS); c.roete(-.25 + 1.75 * z_(t, .85, 1.95)); u = float(weich((t - .1) / 1.6)); kam(k, mische((-.6, -19.0, 10.8), (-.7, -12.6, 11.4), u) + wackel(t, .03), mische((.2, -.4, 10.8), (.2, -.8, 9.9), u), 33, float(18 - 6.2 * u), hoch=.08)
    return g
@szene_
def baecker(b, p):
    B_ = buehne(b, p, 'brot', 1.0, haupt=(-14, -20, 26), auf=(0, -4, 8), kwatt=9000, kante=FEUER); f = rolle('baecker', 'baecker', None); k = B_['k']; k.data.dof.aperture_fstop = 9; hackblock(0, -4.55, 7.6, 2.1); br = Brot()
    def g(t): f.bild(t * FPS); br.setze((0, -4.55, ba_brot(t)), 0); u = t / DAU['baecker']; kam(k, np.array([5.0 - .8 * u, -20.7 + 1.0 * u, 11.0]) + wackel(t, .03), (0, -1.5, 11.0 - .2 * u), 38, 17, hoch=.05)
    return g
# ---- das Tagebuch
SEITE = HE + '/bilder/seite.png'
def pultbuehne(b, p, watt=26000, **w): B_ = buehne(b, p, 'dunkel', 1.0, **{**dict(haupt=(-9, -17, 23), auf=(0, -4, 9), watt=watt, kwatt=7000, kante=FEUER, fuell=350, amb=.45), **w}); pult(); return B_
def ohne_kamera(f, namen=('kopf', 'hut', 'kragen', 'haar')):
    for o in f.obj:
        if o.name.startswith(namen): o.visible_camera = o.visible_shadow = False
def dunkle_tinte(T): m = T.O[0].data.materials[0]; b = m.node_tree.nodes['Principled BSDF']; [setattr(b.inputs[n], 'default_value', v) for n, v in (('Base Color', (.012, .006, .004, 1)), ('Roughness', .9), ('Coat Weight', 0.), ('Specular IOR Level', .05))]; return T
class Feder:
    def __init__(s, f, bahn): s.f, s.b, s.h = f, bahn, Halter(f.k)
    def bild(s, t, bis=9.):
        if t < bis or not hasattr(s.h, 'rel'): s.h.bild(s.f.mi, s.b.spitze(min(t, bis)))
        else: s.h.bild(s.f.mi)
@szene_
def buch_(b, p):
    B_ = pultbuehne(b, p, 14000); f = rolle('schreibt', 'franz', None); f.roete(2.); buch(); ti = dunkle_tinte(Tinte(DATUM, .0125)); fe = Feder(f, DATUM); ohne_kamera(f); ks, li, fw = kerze(3.6, -8.2, BLATT - BU_D - .04, hoch=2.2); k = B_['k']; k.data.dof.aperture_fstop = 5.6
    def g(t): f.bild(t * FPS); fe.bild(t); ti.bild(t); fl = 1 + .025 * math.sin(t * 7.1) + .02 * math.sin(t * 11.3 + 1); li.data.energy = 330 * fl; ks(2.2, t); u = t / DAU['buch']; kam(k, np.array([1.25 - .45 * u, -2.30 - .20 * u, 10.9 - .35 * u]) + wackel(t, .010), (-.30 + .05 * u, -4.42, 7.62), 36 + 3 * u, hoch=.10)
    return g
SZ['buch'] = SZ.pop('buch_')
@szene_
def jahre(b, p):       # 45 Jahre: die Seiten fliegen, die Kerze brennt herunter
    B_ = pultbuehne(b, p, 30000); buch(SEITE); bl = Blaetter(14, SEITE); D = DAU['jahre']; ks, li, fw = kerze(-2.75, -5.0, BLATT - BU_D - .04, hoch=3.4); k = B_['k']; k.data.dof.aperture_fstop = 9
    def g(t): bl.bild(t, .118, .30, -.22); h = 3.4 - 2.75 * min(1, t / (D - .05)); ks(h, t); li.data.energy = 520 * (1 + .025 * math.sin(t * 7.1)); u = t / D; kam(k, np.array([2.9 - 1.6 * u, -14.6 + .8 * u, 15.6 - .6 * u]) + wackel(t, .03), (.25, -5.0, 9.0), 36, 12, hoch=.04)
    return g
@szene_
def frage(b, p):       # er merkt uns, deckt die Seite zu. Hinter ihm der Schatten eines Käfigs
    B_ = pultbuehne(b, p, 20000, tief=5., fenster_x=-17., regal=False, amb=.30); f = rolle('frage', 'franz', None); f.roete(2.); buch(); ti = dunkle_tinte(Tinte(DATUM, .0125)); [setattr(o, 'hide_render', False) for o in ti.O]; [setattr(o.data, 'bevel_factor_end', 1.) for o in ti.O]; fe = Halter(f.k); ks, li, fw = kerze(3.7, -7.4, BLATT - BU_D - .04, hoch=.75); k = B_['k']; k.data.dof.aperture_fstop = 5.6
    e, T, z0 = kaefig(); e.scale = (1.25, 1.25, 1.25); e.location = (-1.1, -9.5, 13.9); wa = spot((-1.8, -17, 9.8), (0, 6, 15.5), 60000, (1, .70, .40), 46, .05, .35); nur_in(wa, T, [B_['haupt'], B_['kante'], B_['fuell'], li]); [wa.light_linking.blocker_collection.objects.link(o) for o in f.obj]; rc = bpy.data.collections.new('nurwand'); wa.light_linking.receiver_collection = rc; rc.objects.link(B_['w'])
    ohne_licht(B_['haupt'], [B_['w']])
    def g(t): f.bild(t * FPS); q = z_(t, FR_ZU - .5, FR_ZU - .35); fe.bild(f.mi, FERTIG_.spitze(min(t, .55))) if t < .55 or not hasattr(fe, 'rel') else fe.bild(f.mi); [setattr(o, 'hide_render', q > .5) for o in fe.T]; fl = 1 + .03 * math.sin(t * 7.1) + .02 * math.sin(t * 11.3 + 1); li.data.energy = 380 * fl; ks(.75, t); st = .07 * math.exp(-max(t - FR_ZU, 0) * 9) * math.sin(max(t - FR_ZU, 0) * 60) * (t > FR_ZU); u = float(weich((t + .2) / 3.)); w = float(weich((t - 2.62) / 2.)); kam(k, np.array([1.3 - 1.1 * u, -19.6 + 3.4 * u + 1.6 * w, 14.6 - .3 * u + st + .5 * w]) + wackel(t, .03), (.1, -2.2, 11.4 + .7 * u + st + 1.9 * w), 35, float(18 - 3.2 * u), hoch=.13)       # zum Schluss (w) langsam hoch zum Schatten des Käfigs
    return g
BEW = dict(schreibt=lambda: sitzend(h_schreibt, 'buch'), frage=lambda: sitzend(h_frage, 'frage'),
    hieb=lambda: folge(h_hieb, 'hieb', 0., ARME), steht=lambda: lebendig(h_steht, ST_AB + 1.3, exakt=ARME + ('wurzel',) + FUSS), koepft=lambda: folge(h_koepft, 'koepfen', 0., ARME), flickt=lambda: folge(h_flickt, 'flickt', 0., ARME), nachbar=lambda: folge(h_nachbar, 'flickt', 0., ('armL',)),
    will=lambda: folge(h_will, 'will'), sofort=lambda: folge(h_sofort, 'sofort', 0., ARME), menge=lambda: folge(h_menge, 'menge', 0., ('armR', 'faustR')), duda=lambda: folge(h_duda, 'duda', 0., ('faustR',)), zeigend=lambda: folge(h_zeigend, 'finger', 0., ARME),
    vater=lambda: folge(h_vater, 'vater', 0., ('armL', 'faustL', 'daumenL')), kaefig=lambda: folge(h_kaefig, 'kaefig', 0., ('armL', 'faustL', 'daumenL')), nein=lambda: folge(h_nein, 'nein', 0., ('armL', 'faustL', 'daumenL')), mit=lambda: folge(h_mit, 'mit'), tut=lambda: folge(h_tut, 'tut', 0., ARME), los=lambda: folge(h_los, 'los', 0., ARME),
    hand=lambda: folge(h_hand, 'hand'), ehr_vater=lambda: folge(h_ehr_vater, 'ehrlos', 0., ARME), ehr_nachbar=lambda: folge(h_ehr_nachbar, 'ehrlos', 0., ('armL',)), so_vater=lambda: folge(h_so_vater, 'sohn', 0., ARME), so_kind=lambda: folge(h_so_kind, 'sohn', 0., ARME), baecker=lambda: folge(h_baecker, 'baecker', 0., ARME))
SCHNELL = dict(hieb=(.96, 1.42), koepfen=(.54, .80), mit=(.30, .62), sofort=(.06, .24), duda=(.64, .80), flickt=(1.32, 1.46), hof=(0., .50), franz=(0., .42))       # Zeiten mit schnellen Schlägen: dort Bewegungsunschärfe aus fünf Zwischenbildern
def malen(f, i, ziel, schnell, viel=4, klein=100):
    s = bpy.context.scene; s.cycles.seed = i + 1; t = i / FPS
    if os.environ.get('KERNE'): s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ['KERNE'])
    s.render.filepath = ziel
    if not schnell or not schnell[0] <= t <= schnell[1]: f(t); bpy.ops.render.render(write_still=True); return
    from PIL import Image; S_, n, p = 0., viel, s.cycles.samples; s.cycles.samples = max(1, p - 1); s.render.resolution_percentage = klein; g = (s.render.resolution_x, s.render.resolution_y)       # bei reinen Kamerafahrten reichen kleinere Zwischenbilder, sie werden ohnehin verwischt
    for j in range(n): f(max(0., t + (j / (n - 1) - .5) * .5 / FPS)); bpy.ops.render.render(write_still=True); S_ = S_ + (np.asarray(Image.open(ziel).convert('RGB').resize(g, Image.LANCZOS), np.float32) / 255) ** 2.2
    s.cycles.samples = p; s.render.resolution_percentage = 100; Image.fromarray(np.uint8(np.round(np.clip(S_ / n, 0, 1) ** (1 / 2.2) * 255))).save(ziel)
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle'); L = list(range(round(DAU[n] * FPS))) if alle else [int(round(float(x) * FPS)) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png') or not alle]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        t1 = time.time(); orte_echt.zz.bit_generator.state = ZZ0; f = SZ[n](b, p); print('AUFBAU', n, round(time.time() - t1, 1), flush=True)
        for i in L:
            if alle:
                try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            t0 = time.time(); malen(f, i, f'{o}/{i:04d}.t.png', SCHNELL.get(n), 11 if n in ('hieb', 'koepfen') and i / FPS > (1.14 if n == 'hieb' else .58) else (13 if 3 <= i <= 11 else 5) if n in ('hof', 'franz') else 4, 62 if n in ('hof', 'franz') else 100); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
