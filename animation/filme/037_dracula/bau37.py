# Dracula 1462: Figuren, Zelte, Pferde, Lager, Orte. Lädt die Bausteine von Pompeji (bau33, szenen33) mit dem Schnittplan dieses Films, ohne dort etwas zu ändern.
import os, sys, types, math
P37 = os.path.dirname(os.path.abspath(__file__)); _a = os.path.abspath(P37 + '/../033_pompeji'); sys.path.insert(1, _a); sys.path.insert(1, os.path.abspath(P37 + '/../../drei_d'))
def _lade(name, tausch=()):
    m = types.ModuleType(name); m.__file__ = P37 + f'/{name}.py'; sys.modules[name] = m; q = open(f'{_a}/{name}.py').read()
    for x, y in tausch: assert x in q, x; q = q.replace(x, y)
    exec(compile(q, f'{_a}/{name}.py', 'exec'), m.__dict__); return m
_lade('bau33'); _lade('szenen33')
from bau33 import *; from bau33 import _L; from szenen33 import puls, beben, zittern, wackel, rennt, laufarme; import bmesh
from dino import kapsel, netz_aus; from dino import weich as wv
AB = {a: b for a, b, _ in PL2['schnitt']}; NAHT = PL2['naht']; ROTM = (.60, .010, .008)
def dreht(t, *p): return float(kv(t, *p))
def st(p): return np.array([p[0], p[2], -p[1]])       # Blender -> Bühne
def obj(name, me, ort=(0, 0, 0), dreh_=0., gr=1.): o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = ort; o.rotation_euler = (0, 0, math.radians(dreh_)); o.scale = (gr,) * 3 if np.isscalar(gr) else gr; return o
# ---- Farben. Rot gehört nur Dracula
NEUF = dict(vlad=(.030, .024, .030), sultan=(.030, .10, .42), wesir=(.66, .58, .42), radu=(.030, .40, .40), k_gruen=(.05, .27, .10), k_blau=(.045, .17, .46), k_ocker=(.62, .34, .05), k_lila=(.27, .10, .32), k_petrol=(.02, .24, .25), k_creme=(.64, .56, .40), w_braun=(.20, .10, .045), w_moos=(.10, .15, .05), w_grau=(.20, .19, .20), w_ocker=(.42, .24, .07))
FARBE.update(NEUF); F_.update({k: (c,) * 2 for k, c in NEUF.items()})
KAFTAN = ('k_gruen', 'k_blau', 'k_ocker', 'k_lila', 'k_petrol', 'k_creme'); WALACHE = ('w_braun', 'w_moos', 'w_grau', 'w_ocker')
for i, k in enumerate(KAFTAN): ART[k] = dict(k='chef' if i == 2 else 'mann', stoff=k, rock=(1.5, .20), hut=None, kragen=0, guertel=1)
for i, k in enumerate(WALACHE): ART[k] = dict(k='chef' if i == 1 else 'mann', stoff=k, rock=(5.2, .14), hut=('filz', 'kappe', None, 'kappe')[i], kragen=1 if i % 2 else 0, guertel=1)
HAAR['w_grau'] = (.06, .03, .014)
ART.update(vlad=dict(k='mann', stoff='vlad', rock=(4.8, .14), hut=None, kragen=0, guertel=1), sultan=dict(k='mann', stoff='sultan', rock=(1.3, .24), hut=None, kragen=0, guertel=1), wesir=dict(k='chef', stoff='wesir', rock=(1.6, .20), hut=None, kragen=0, guertel=0), radu=dict(k='mann', stoff='radu', rock=(4.0, .16), hut=None, kragen=0, guertel=1))
GOLD = lambda: metall((.95, .62, .18), .30, name='gold37')
# ---- Kopfbedeckungen: [(Punkte, Flächen, Stoff)] am Kopfknochen
def turban(k, m, band_=None, gr=1., hoch=1., juwel=None, kipp=(-6, 0, 3)):       # gewickelt: schräge Wülste laufen um den Kopf
    P = [(1.0, -.10), (1.10, -.06), (1.34, .10), (1.50, .36), (1.52, .62), (1.40, .90), (1.16, 1.10), (.86, 1.20), (.60, 1.24)]; n = 96; V = []
    for r, z in P:
        for a in np.linspace(0, 2 * math.pi, n, False): w = .055 * math.sin(a * 5 + z * 5.5) * min(1, max(0, r - 1.0) * 4); q = 1 + (r - 1) * gr + w; V.append([q * math.sin(a), z * hoch * (1 + .10 * math.cos(a)), q * math.cos(a)])
    F = [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(len(P) - 1) for j in range(n)]; R = [(auf_kopf(k, np.array(V), .70, kipp, .07), F, m)]
    V, F = ringe([(.74, 1.02), (.70, 1.30), (.55, 1.62), (.30, 1.80), (.001, 1.84)], 48); V[:, [0, 2]] *= 1 + (gr - 1) * .5; V[:, 1] *= hoch; R.append((auf_kopf(k, V, .70, kipp, .07), F, band_ or m))
    if juwel:       # Brosche mit Feder vorn
        zc = 1 + .52 * gr; A = np.linspace(0, 2 * math.pi, 20, False); V = np.array([(.20 * r * math.sin(a), .58 * hoch + .26 * r * math.cos(a), zc + .05 + .10 * (1 - r * r)) for r in (1., .6, .01) for a in A]); R.append((auf_kopf(k, V, .70, kipp, .07), [[i * 20 + j, i * 20 + (j + 1) % 20, (i + 1) * 20 + (j + 1) % 20, (i + 1) * 20 + j] for i in range(2) for j in range(20)], juwel))
        T = np.linspace(0, 1, 16); V, F = [], []
        for i, u in enumerate(T):
            b = .16 * math.sin(math.pi * min(1, .15 + .85 * u)) ** .8; y = .80 * hoch + 1.55 * u; z = zc - .15 - .50 * u * u
            V += [(-b, y, z), (0, y + .02, z + .06), (b, y, z), (0, y, z - .05)]
        F = [[i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + (j + 1) % 4, (i + 1) * 4 + j] for i in range(15) for j in range(4)]; R.append((auf_kopf(k, np.array(V), .70, kipp, .07), F, glattstoff('reiher', (.90, .88, .82), .8, .3)))
    return R
def filzhaube(k, m, band_, kipp=(-8, 0, 0)):       # hohe helle Filzmütze der Wachen, hinten umgeschlagen
    P = [(1.0, -.08), (1.08, -.02), (1.06, .50), (1.0, 1.2), (.94, 1.9), (.80, 2.25), (.45, 2.42), (.001, 2.45)]; V, F = ringe(P, 64, .03, 3); u = np.clip((V[:, 1] - 1.1) / 1.3, 0, 1); V[:, 2] -= .75 * u ** 1.6; V[:, 1] -= .35 * u ** 2 * (V[:, 2] < 0); R = [(auf_kopf(k, V, .62, kipp, .07), F, m)]; V, F = ringe([(1.10, -.10), (1.14, -.06), (1.14, .24), (1.09, .28)], 64); return R + [(auf_kopf(k, V, .62, kipp, .07), F, band_)]
def vladhut(k, kipp=(-7, 0, 0), m=None):       # rote Samtkappe mit Perlenband und Goldstern wie auf seinem Bild
    m = m or glattstoff('vladsamt', ROTM, .8, .35); V, F = ringe([(1.0, -.04), (1.10, .02), (1.20, .30), (1.18, .62), (1.02, .92), (.70, 1.10), (.34, 1.16), (.001, 1.17)], 84, .07, 4); R = [(auf_kopf(k, V, .66, kipp, .08), F, m)]; pe = metall((.95, .62, .18), .32, name='perle'); A = np.linspace(0, 2 * math.pi, 30, False); u = np.linspace(0, 2 * math.pi, 8, False); w = np.linspace(0, math.pi, 6); K = np.array([[math.sin(b) * math.cos(a), math.cos(b), math.sin(b) * math.sin(a)] for b in w for a in u]); V, F = [], []
    for j, y in enumerate((.02, .24)):
        for a in A: c = np.array([1.17 * math.sin(a + j * .1), y, 1.17 * math.cos(a + j * .1)]); i = len(V); V += list(c + K * [.115, .125, .115]); F += [[i + p * 8 + q, i + p * 8 + (q + 1) % 8, i + (p + 1) * 8 + (q + 1) % 8, i + (p + 1) * 8 + q] for p in range(5) for q in range(8)]
    R.append((auf_kopf(k, np.array(V), .66, kipp, .08), F, pe)); g = GOLD(); S = [(((.34 if i % 2 == 0 else .15) * math.sin(i * math.pi / 8)), .58 + (.34 if i % 2 == 0 else .15) * math.cos(i * math.pi / 8), 1.24) for i in range(16)]; V = np.array(S + [(0, .58, 1.36)]); R.append((auf_kopf(k, V, .66, kipp, .08), [[i, (i + 1) % 16, 16] for i in range(16)], g)); T = np.linspace(0, 1, 18); V = []
    for u_ in T: w_ = .24 * math.sin(math.pi * min(1, .12 + .88 * u_)) ** .7; y = .80 + 2.05 * u_; z = 1.16 - .25 * u_ - .75 * u_ ** 2.2; V += [(-w_ + .15 * u_, y, z), (.15 * u_, y + .02, z + .07), (w_ + .15 * u_, y, z), (.15 * u_, y, z - .05)]
    R.append((auf_kopf(k, np.array(V), .66, kipp, .08), [[i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + (j + 1) % 4, (i + 1) * 4 + j] for i in range(17) for j in range(4)], glattstoff('reiher_v', (.10, .09, .10), .7, .3))); return R
def langhaar(k, m, lang=2.75, weit=.8):       # schulterlanges gewelltes Haar, Gesicht frei
    y0, bx, bz, mz = kopfmass(k, .62); A = np.radians(np.linspace(58, 302, 56)); V = []; nr = 16
    for i in range(nr):
        v = i / (nr - 1)
        for a in A: r = 1.10 + .10 * math.sin(math.pi * min(1, v * 1.5)) + (.30 * weit) * v ** 1.5 + .045 * math.sin(a * 11 + v * 7) + .03 * math.sin(v * 17 + a * 3); V.append((bx * r * math.sin(a), y0 - .45 - lang * v, mz + bz * r * (math.cos(a) if math.cos(a) < .2 else .2 + (math.cos(a) - .2) * .55) + .12 * v * (math.cos(a) < 0)))
    n = len(A); return [(np.array(V), [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(nr - 1) for j in range(n - 1)], m)]
def bart(k, m, lang=1.1, breit=1.):       # Bart als eine Form: Kieferlinie bis zur Spitze
    v = k.v[:k.nk]; y0 = v[:, 1].max(); q = v[(np.abs(v[:, 1] - (y0 - 2.05)) < .15) & (np.abs(v[:, 0]) < .9) & (v[:, 2] > .2)]; zk = q[:, 2].max(); A = np.radians(np.linspace(-96, 96, 41)); V = []; nr = 12
    for i in range(nr):
        u = i / (nr - 1); r = (1 - u) ** .62
        for a in A: s_ = abs(a) / 1.68; oben = y0 - 1.92 + .92 * s_ ** 1.7; unten = y0 - 2.30 - lang * math.cos(a * .92) ** 1.2; V.append(((.86 * breit * (.35 + .65 * r)) * math.sin(a) * (1 + .03 * math.sin(a * 13 + u * 5)), oben * (1 - u) + unten * u, zk - .78 + (.90 * (1 - .30 * u)) * math.cos(a) * (.55 + .45 * r) + .05 * math.sin(a * 11)))
    n = len(A); R = [(np.array(V), [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(nr - 1) for j in range(n - 1)], m)]; return R + schnurr(k, m)
def schnurr(k, m, br=.62, dick=.13):       # Schnurrbart
    v = k.v[:k.nk]; y0 = v[:, 1].max(); q = v[(np.abs(v[:, 1] - (y0 - 1.78)) < .10) & (np.abs(v[:, 0]) < .25)]; zk = q[:, 2].max(); V, F = [], []; n, c = 24, 8
    for i, u in enumerate(np.linspace(-1, 1, n)):
        p = np.array([br * u, y0 - 1.80 - .26 * abs(u) ** 1.6 + .10 * (abs(u) < .12), zk + .05 - .22 * u * u]); r = dick * (1 - abs(u) ** 2.4) + .012
        for a in np.linspace(0, 2 * math.pi, c, False): V.append(p + [0, r * .8 * math.cos(a), r * math.sin(a)])
    return [(np.array(V), [[i * c + j, i * c + (j + 1) % c, (i + 1) * c + (j + 1) % c, (i + 1) * c + j] for i in range(n - 1) for j in range(c)], m)]
# ---- Figuren mit Umhang
import inspect as _in; _D = dict(vars(FI)); exec(_in.getsource(sys.modules['bau32']._K).replace('class Kragen:', 'class WeitKragen:').replace('max(0, .09 - ', 'max(0, .24 - '), _D); WeitKragen = _D['WeitKragen']       # wie der Kragen, hält aber mehr Abstand zum Ärmel
class Umhang:       # hängt am Schulterkragen: fällt gerade nach unten, öffnet sich vorn, weht
    def __init__(s, P, m, saum_=2.6, kragen=None, saat=1):
        s.P, s.saum = P, saum_; k = P.k; s.kr = WeitKragen(k, P.t[0], m, .60, 2.10, hoch=.95, dick=.08); P.obj += s.kr.obj; s.nr = 22; s.na = 72; F = [[j * s.na + i, j * s.na + i + 1, (j + 1) * s.na + i + 1, (j + 1) * s.na + i] for j in range(s.nr - 1) for i in range(s.na - 1)]; s.o = netz('umhang', np.zeros((s.nr * s.na, 3)) + np.arange(s.nr * s.na)[:, None] * .001, F, m); q = s.o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .07; q.offset = 1; sub(s.o, 1); P.obj.append(s.o); s.ph = np.random.default_rng(saat).uniform(0, 6.3, 3); s.w = lambda t: (0, 0, 0); s.auf = lambda t: 138.; s.hang = lambda t: 1.
        [setattr(o, 'location', (0, 0, P.hoch)) for o in (s.o, *s.kr.obj)]
    def stelle(s, t, M, E):
        kr = s.kr; kr.stelle(M, E[0]); nr, na = kr.n; V = np.empty(nr * na * 3, np.float32); kr.o.data.vertices.foreach_get('co', V); V = V.reshape(nr, na, 3); R = np.stack([V[-4, :, 0], V[-4, :, 2] - .05, -V[-4, :, 1]], 1)       # Rand des Kragens in Bühnenachsen
        c = R.mean(0); wu = s.P.k; Rw = M[wu.nr['root']][:, :3]; th = np.radians(s.auf(t)); A = np.linspace(-th, th, s.na); w = (A + math.pi) % (2 * math.pi); i = w / (2 * math.pi) * na; a = i.astype(int) % na; u = (i % 1)[:, None]; K = R[a] * (1 - u) + R[(a + 1) % na] * u; d = np.stack([np.sin(w), 0 * w, np.cos(w)], 1) @ Rw.T; d[:, 1] = 0; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; sei = np.abs(np.sin(w)) ** 1.5; L = np.maximum(K[:, 1] - s.saum, 1.) ; W = np.asarray(s.w(t), float); v = np.linspace(0, 1, s.nr); h = s.hang(t); Q = []
        for x in v:
            f = .55 * min(1, x / .05) + .10 * weich(x / .20) + 1.15 * sei * weich(x / .14) * h + .50 * x; fa = .17 * x ** .8 * np.sin(A * 7 + s.ph[0]) + .10 * x * np.sin(A * 13 + s.ph[1] + 2 * x); wz = np.linalg.norm(W) * .10 * x * np.sin(t * 7.5 - x * 5 + A * 2.2 + s.ph[2]); q = K + d * (f + fa + wz)[:, None] + W[None] * (x ** 1.55) * (1 + .12 * np.sin(t * 5.1 - 3.4 * x + A))[:, None]; q[:, 1] -= L * max(0, x - .03) * (1 - .16 * min(1, np.linalg.norm(W) / 9) * x); q[:, 1] += .25 * np.sin(t * 6.3 - 4 * x + A * 1.7) * x * min(1, np.linalg.norm(W) / 4); Q.append(q)
        Q = np.array(Q); bv = BVHTree.FromPolygons([tuple(p_) for p_ in np.asarray(E[0], float)], [tuple(f_) for f_ in s.P.t[0].F]); nz = s.nr * 6 // 10; dd = np.zeros((s.nr, s.na)); rw = d
        for j in range(nz):       # Ärmel drücken den Umhang nach außen, nichts sticht durch
            for i_ in range(s.na):
                o_, n_, _, ab_ = bv.find_nearest(Vector(Q[j, i_].tolist()), 1.6)
                if o_ is not None and np.dot(n_, rw[i_]) > .15: dd[j, i_] = min(1.5, max(0, .26 - float((Q[j, i_] - np.array(o_)) @ np.array(n_))))
        if dd.max() > 0: dd = np.maximum(gaussian_filter(maximum_filter(dd, (4, 5)), (1.6, 1.6)), 0); Q += rw[None] * dd[..., None]
        Q = Q.reshape(-1, 3); Q[:, 1] = np.maximum(Q[:, 1], .12 + Q[:, 1] * .0); s.o.data.vertices.foreach_set('co', B(Q).astype(np.float32).ravel()); s.o.data.update()
class Kerl(Puppe):       # Puppe mit freier Kopfbedeckung, Bart und Umhang. teile(k) -> [(Punkte, Flächen, Stoff)]
    def __init__(s, art, h, dauer=0., teile=None, umhang=None, hoch=0., handschuh=None, saum_=2.6, arm_=5.05):
        super().__init__(art, lambda t: reicht(h(t), arm_), dauer, hoch); k = s.k
        for V, F, m in (teile(k) if teile else ()):
            o = netz('kopfteil', B(V), F, m, True); merke(o, B(V)); s.obj.append(o); s.L.append(('starr', o, (V, 'head'))); o.location = (0, 0, hoch)
            if len(F[0]) == 4 and m.name[:5] != 'perle': sub(o, 1)
            if m.name.startswith(('langhaar', 'bart')): q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .10; q.offset = -1
        if handschuh:
            for o in s.obj:
                if o.name.startswith('hand'): o.data.materials[0] = handschuh
        s.um = Umhang(s, umhang, saum_) if umhang else None
        if umhang: [setattr(o, 'hide_render', True) for o in s.kragen.obj]       # der kleine Kragen darunter sticht sonst durch
    def stelle(s, M, E=None):
        super().stelle(M, E)
        if getattr(s, 'um', None): s.um.stelle(s.t_, M, E or [s.k.beuge(M, t.p, t.W) for t in s.t])
    def zeit(s, t): s.t_ = t; return super().zeit(t)
def rotstoff(): return glattstoff('umhangrot', ROTM, .78, .35)
def rotleder(): return glattstoff('handschuhrot', (.52, .012, .010), .55, .1)
HAARSCHW = lambda: glattstoff('langhaar', (.020, .011, .008), .5, .15)
def vlad(h, D=0., hut='kappe', wind=None, auf=None, hoch=0., saum_=2.6, hang=None, arm_=5.05):       # Dracula: rote Kappe (oder Turban), langes schwarzes Haar, Schnurrbart, roter Umhang, rote Handschuhe
    P = Kerl('vlad', h, D, lambda k: (vladhut(k) if hut == 'kappe' else turban(k, glattstoff('turban_w', (.80, .76, .66), .9, .2), glattstoff('turban_k', (.05, .20, .24), .8, .2), .95, .92) if hut == 'turban' else []) + langhaar(k, HAARSCHW()) + schnurr(k, glattstoff('bart_v', (.045, .020, .010), .7, .1)), rotstoff(), hoch, rotleder(), saum_, arm_)
    if wind: P.um.w = wind
    if auf: P.um.auf = auf
    if hang: P.um.hang = hang
    return P
def sultan(h, D=0., hoch=0., arm_=5.05):
    P = Kerl('sultan', h, D, lambda k: turban(k, glattstoff('turban_s', (.90, .87, .78), .9, .2), glattstoff('turban_g', (.03, .12, .46), .8, .2), 1.45, 1.22, GOLD()) + bart(k, glattstoff('bart_s', (.030, .016, .010), .6, .1), .75), glattstoff('mantel_s', (.78, .47, .08), .6, .2), hoch, arm_=arm_); return P
def wesir(h, D=0., hoch=0.): return Kerl('wesir', h, D, lambda k: kappe(k, glattstoff('nachtmuetze', (.70, .66, .55), .9, .2)) + bart(k, glattstoff('bart_w', (.27, .28, .31), .8, .2), 1.9, 1.10), None, hoch)
def radu(h, D=0., hoch=0.): return Kerl('radu', h, D, lambda k: langhaar(k, glattstoff('langhaar_r', (.26, .11, .030), .5, .2), 2.9) + [(V, F, m) for V, F, m in kappe(k, glattstoff('kappe_r', (.80, .74, .58), .8, .2))], glattstoff('mantel_r', (.03, .44, .44), .75, .25), hoch)
def soldat(art, h, D=0., haube=None): i = KAFTAN.index(art); haube = i % 2 if haube is None else haube; return Kerl(art, h, D, lambda k: filzhaube(k, glattstoff('filz_w', (.82, .78, .66), .9, .2), GOLD()) if haube else turban(k, glattstoff('turban_%d' % (i % 3), ((.78, .73, .60), (.62, .66, .66), (.80, .66, .36))[i % 3], .9, .2), glattstoff('tk_' + art, tuple(c * .8 for c in FARBE[art]), .8, .2), .8, .85))
# ---- Waffen, Fackel
def schwert37(gr=1., lang=8.6):       # gerades Schwert mit Spitze; Griff = Ursprung, z zur Klinge
    st_ = metall((.80, .82, .86), .24, .85, name='klinge37'); me = GOLD(); le = leder('griff37', (.030, .012, .008), (.060, .022, .014), .5); V, F = [], []; n = 34
    for u in np.linspace(0, 1, n):
        z = .62 + lang * u; b = .40 * (1 - .22 * u) * (1 if u < .86 else max(1 - ((u - .86) / .14) ** 1.3, .004)); h = .060 * (1 - .3 * u); V += [(-b, 0, z), (-b * .25, h, z), (b * .25, h, z), (b, 0, z), (b * .25, -h, z), (-b * .25, -h, z)]
    F = [[i * 6 + j, i * 6 + (j + 1) % 6, (i + 1) * 6 + (j + 1) % 6, (i + 1) * 6 + j] for i in range(n - 1) for j in range(6)]; T = [netz('klinge', V, F, st_, False), quader((0, 0, .56), (2.9, .24, .26), me, .07)] + [dreh('pk', [(.0001, -.20), (.16, -.12), (.20, 0), (.16, .12), (.0001, .20)], me, 18, (x, 0, .56)) for x in (-1.5, 1.5)] + [dreh('griff', [(.15, -1.75), (.17, -1.2), (.16, -.5), (.17, .1), (.15, .46)], le, 18), dreh('knauf', [(.0001, -2.28), (.20, -2.24), (.33, -2.05), (.33, -1.88), (.18, -1.72)], me, 24)]; e = leer('schwert', *T); e.scale = (gr,) * 3; return e
def rolle(e, grad): e.matrix_world = e.matrix_world @ Matrix.Rotation(math.radians(grad), 4, 'Z')       # Klinge um ihre Achse drehen, damit man die breite Seite sieht
class Flamme:       # Feuer: drei Zungen, flackert; optional mit Licht
    def __init__(s, gr=1., watt=0., st=7.):
        s.m, s.st = licht_stoff('feuer37', (1., .42, .06), st); s.k, _ = licht_stoff('feuerkern', (1., .78, .30), st * 1.6); pr = lambda r, h: [(.0001, -.15), (r * .55, -.05), (r, .28 * h), (r * .78, .55 * h), (r * .36, .82 * h), (.0001, h)]; s.T = [dreh('zunge', pr(.42, 1.7), s.m, 14, (0, 0, 0)), dreh('zunge', pr(.26, 1.25), s.m, 12, (.20, .05, 0)), dreh('zunge', pr(.26, 1.1), s.m, 12, (-.18, -.06, 0)), dreh('kern', pr(.22, .9), s.k, 12, (0, -.05, .05))]; s.e = leer('flamme', *s.T); s.e.scale = (gr,) * 3; s.gr = gr; s.w = watt; s.l = punkt((0, 0, .9), watt, (1., .50, .16), .5) if watt else None
        if s.l: s.l.parent = s.e; s.l.visible_camera = False
        for o in s.T: o.visible_shadow = False
    def setze(s, t, ort=None, ph=0., an=1.):
        if ort is not None: s.e.location = tuple(ort)
        for i, o in enumerate(s.T): f = 1 + .16 * math.sin(t * 17 + i * 2 + ph) + .10 * math.sin(t * 29 + i * 3 + ph * 2); o.scale = (1 - .10 * (f - 1), 1, f * max(an, .01)); o.rotation_euler = (.14 * math.sin(t * 11 + i + ph), .16 * math.sin(t * 13 + i * 2 + ph), 0)
        if s.l: s.l.data.energy = s.w * an * (1 + .07 * math.sin(t * 9 + ph))
def fackelstab(m=None, lang=4.2): h = glatt('fackelholz', (.16, .07, .026), .8); return [dreh('stab', [(.0001, -1.2), (.16, -1.2), (.20, lang - 1.2), (.0001, lang - 1.2)], h, 12), dreh('tuch', [(.20, lang - 2.0), (.36, lang - 1.7), (.40, lang - 1.2), (.0001, lang - 1.1)], glatt('fackeltuch', (.10, .05, .03), .9), 14)]
def speer(lang=22.): h = glatt('speerholz', (.24, .11, .04), .6); me = metall((.75, .77, .80), .3, name='speerspitze'); return leer('speer', dreh('schaft', [(.0001, 0), (.15, 0), (.13, lang), (.0001, lang)], h, 10), dreh('spitze', [(.12, lang - .1), (.34, lang + .6), (.22, lang + 1.5), (.0001, lang + 2.6)], me, 4))
# ---- Zelte
class Netz:       # sammelt Teile mit mehreren Stoffen in einem Netz
    def __init__(s): s.V, s.F, s.M, s.m, s.k = [], [], [], [], 0
    def dazu(s, V, F, m):
        if m not in s.m: s.m.append(m)
        V = np.asarray(V, float); s.V.append(V); s.F += [[i + s.k for i in f] for f in F]; s.M += [s.m.index(m)] * len(F); s.k += len(V)
    def kasten(s, c, g, m): q = np.array([[a, b, d] for a in (-.5, .5) for b in (-.5, .5) for d in (-.5, .5)]) * g + c; s.dazu(q, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m)
    def rund(s, prof, m, n=24, ort=(0, 0, 0)): V = [(ort[0] + r * math.cos(a), ort[1] + r * math.sin(a), ort[2] + z) for r, z in prof for a in np.linspace(0, 2 * math.pi, n, False)]; s.dazu(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(prof) - 1) for j in range(n)], m)
    def fertig(s, name): o = netz(name, np.concatenate(s.V), s.F, s.m[0], False); [o.data.materials.append(m) for m in s.m[1:]]; o.data.polygons.foreach_set('material_index', s.M); o.data.update(); return o
def zeltstoff(name, c, glut=0., hoehe=14., warm=(1., .60, .22)):       # Leinwand; glut: Licht von innen, unten heller
    m = mat(name, Roughness=.85, Specular_IOR_Level=.15, Sheen_Weight=.1); n = N(m); co = n('TexCoord').outputs[3]; a = n('TexNoise', co, Scale=.22, Detail=3.); q = n.misch(n.rampe(a, (.35, (0, 0, 0)), (.68, (1, 1, 1))), tuple(x * .88 for x in c), tuple(min(1, x * 1.10) for x in c)); n.v(q, n.b.inputs['Base Color'])
    if glut: z = n('SeparateXYZ', co).outputs[2]; g = n.rampe(n.rechne('DIVIDE', z, hoehe), (.0, (1, 1, 1)), (.45, (.55,) * 3), (1., (.10,) * 3)); e = n.misch(1., n.misch(.55, warm, tuple(min(1, x * 1.6) for x in c)), g, 'MULTIPLY'); n.v(e, n.b.inputs['Emission Color']); n.b.inputs['Emission Strength'].default_value = glut
    return m
ZF = dict(creme=(.78, .68, .48), tuerkis=(.05, .44, .44), blau=(.05, .17, .52), ocker=(.80, .46, .07), gruen=(.08, .36, .15), lila=(.32, .13, .40), gold=(.86, .56, .12), nacht=(.03, .07, .20))
def zeltform(r, hw, hd, m1, m2, mg, n=16, tuer=True, zacken=True, wimpel=None, mt=None, je=4):       # rundes Zelt: n Bahnen abwechselnd, Dach mit Schwung, Zackenkante, Goldknauf
    N_ = Netz(); k = n * je; A = np.linspace(0, 2 * math.pi, k, False) + math.pi / n - math.pi / 2; rr = lambda a, s_: r * s_ * (1 + .018 * math.cos(n * (a + math.pi / 2)))
    def mantel(prof, wahl, aus=()):
        V = [(rr(a, s_) * math.cos(a), rr(a, s_) * math.sin(a), z) for s_, z in prof for a in A]; F1, F2 = [], []
        for i in range(len(prof) - 1):
            for j in range(k):
                if j in aus: continue
                (F1 if wahl(j // je) else F2).append([i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j])
        N_.dazu(V, F1, m1); F2 and N_.dazu(V, F2, m2)
    tu = [j for j in range(k) if tuer and j // je == n - 1]; mantel([(1.06, 0), (1.03, hw * .5), (1.0, hw)], lambda b: b % 2 == 0, tu); mantel([(1.10, hw - .25), (.86, hw + hd * .16), (.60, hw + hd * .36), (.36, hw + hd * .60), (.16, hw + hd * .84), (.035, hw + hd)], lambda b: b % 2 == 1)
    if zacken:
        V, F = [], []
        for b in range(n):
            a0 = 2 * math.pi * (b - .5) / n + math.pi / n - math.pi / 2; L = []
            for i in range(9): a = a0 + 2 * math.pi / n * i / 8; L.append((a, .0)); 
            for i in range(9): a = a0 + 2 * math.pi / n * i / 8; s_ = math.sin(math.pi * i / 8) ** .6; i0 = len(V); V += [(r * 1.115 * math.cos(a), r * 1.115 * math.sin(a), hw - .22), (r * 1.125 * math.cos(a), r * 1.125 * math.sin(a), hw - .55 - .11 * hw * s_)]
            F += [[len(V) - 18 + 2 * i, len(V) - 18 + 2 * i + 2, len(V) - 18 + 2 * i + 3, len(V) - 18 + 2 * i + 1] for i in range(8)]
        N_.dazu(V, F, mg)
    N_.rund([(r * 1.118, hw - .36), (r * 1.14, hw - .28), (r * 1.13, hw - .05), (r * 1.10, hw + .02)], mg, 48); h = hw + hd; N_.rund([(.0001, h - .4), (.10 * r ** .5, h - .3), (.10 * r ** .5, h + .3), (.20 * r ** .5, h + .55), (.20 * r ** .5, h + .95), (.08 * r ** .5, h + 1.3), (.05 * r ** .5, h + 2.4), (.0001, h + 2.5)], mg, 16)
    if tuer:       # zurückgeschlagene Türbahnen und dunkle Öffnung
        a = -math.pi / 2 + 0.; w = math.pi / n; d = mt or glatt('zelttuer', (.05, .035, .03), .9); N_.dazu([(r * .97 * math.cos(a - w), r * .97 * math.sin(a - w), 0), (r * .97 * math.cos(a + w), r * .97 * math.sin(a + w), 0), (r * .97 * math.cos(a + w), r * .97 * math.sin(a + w), hw), (r * .97 * math.cos(a - w), r * .97 * math.sin(a - w), hw)], [(0, 1, 2, 3)], d)
        for q in (-1, 1): N_.dazu([(r * 1.05 * math.cos(a + q * w * s_), r * 1.05 * math.sin(a + q * w * s_) - o_, z) for z, s0 in ((0, .50), (hw * .45, .62), (hw * .78, .40), (hw, .02)) for s_, o_ in ((1.02, .0), ((1 + s0) / 2, .35), (s0, .1))], [[i * 3 + j, i * 3 + j + 1, (i + 1) * 3 + j + 1, (i + 1) * 3 + j] for i in range(3) for j in range(2)], m2)
    if wimpel: N_.dazu([(0, 0, h + 2.3), (0, 0, h + 1.2), (2.6, .3, h + 1.55), (4.0, -.1, h + 1.95), (2.6, .3, h + 2.15)], [(0, 1, 2, 4), (4, 2, 3)], wimpel)
    return N_
class Lager:       # viele Zelte: je Farbpaar ein Netz, oft hingestellt
    PAAR = (('creme', 'tuerkis'), ('ocker', 'creme'), ('blau', 'creme'), ('gruen', 'gold'), ('lila', 'creme'), ('tuerkis', 'ocker'))
    def __init__(s, glut=0., tuerlicht=0.):
        g = GOLD() if not glut else metall((.95, .62, .18), .45, name='gold37'); s.g = glut; s.S = {k: zeltstoff('z_' + k, c, glut) for k, c in ZF.items()}; s.mt = licht_stoff('tuerglut', (1., .55, .18), tuerlicht)[0] if tuerlicht else None; s.Z = []; s.mg = g
        for i, (a, b) in enumerate(s.PAAR): o = zeltform(8.5, 9.0, 8.5, s.S[a], s.S[b], g, 12, mt=s.mt, wimpel=s.S[b]).fertig('zelt%d' % i); s.Z.append(o.data); bpy.data.objects.remove(o)
    def zelt(s, x, y, i=0, dreh_=0., gr=1., z=0.): return obj('zelt', s.Z[i % 6], (x, y, z), dreh_, gr)
    def gross(s, x, y, r=17., a='gold', b='blau', dreh_=0., hw=14., hd=17., wimpel='creme', z=0.): o = zeltform(r, hw, hd, s.S[a], s.S[b], s.mg, 18, mt=s.mt, wimpel=s.S[wimpel]).fertig('grosszelt'); o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(dreh_)); return o
def dunst(farbe, ab, bis, hoechst=.85, ausser=()):       # Luft: alle Stoffe gehen mit der Entfernung in die Himmelsfarbe über
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(ausser) or 'dunst_' in m.node_tree.nodes: continue
        t = m.node_tree; aus = next((n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'), None)
        if not aus or not aus.inputs[0].links: continue
        q = aus.inputs[0].links[0].from_socket; c = t.nodes.new('ShaderNodeCameraData'); r = t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = ab, bis, 0., hoechst; r.name = 'dunst_'; t.links.new(c.outputs[2], r.inputs[0]); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*farbe, 1); x = t.nodes.new('ShaderNodeMixShader'); t.links.new(r.outputs[0], x.inputs[0]); t.links.new(q, x.inputs[1]); t.links.new(e.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], aus.inputs[0])
# ---- Himmel und Boden. ABEND = goldenes Licht, NACHT = heller blauer Mond, MORGEN = Nebel
ABEND = dict(oben=(.16, .30, .62), unten=(1., .62, .28), wolke=(1., .76, .50), st=1.05, amb=(.92, .80, .84), ambst=.62, menge=.55, so=((-46, -26, 26), 4.6, (1., .68, .36)), boden=(.30, .25, .085), weg=(.56, .40, .22), luft=(.96, .62, .36))
NACHT = dict(oben=(.010, .030, .15), unten=(.055, .16, .42), wolke=(.10, .20, .46), st=1.0, amb=(.34, .52, 1.), ambst=.42, menge=.56, so=((30, -20, 44), 1.7, (.50, .68, 1.)), boden=(.035, .085, .085), weg=(.13, .14, .19), luft=(.050, .13, .34))
MORGEN = dict(oben=(.42, .52, .66), unten=(.88, .80, .74), wolke=(.95, .90, .88), st=1.0, amb=(.86, .88, 1.), ambst=.78, menge=.50, so=((40, 30, 24), 2.2, (1., .84, .66)), boden=(.20, .19, .13), weg=(.42, .36, .28), luft=(.80, .77, .76))
def wetter(Z): himmelsbild(Z['oben'], Z['unten'], Z['wolke'], Z['st'], Z['amb'], Z['ambst'], Z['menge']); p, e, c = Z['so']; return sonne(p, e, c, 1.6)
def hoehe37(x, y): return 2.2 * np.sin(x * .013 + 1.) * np.cos(y * .011) * np.clip((np.hypot(x, y - 20) - 40) / 120, 0, 1) + 9. * np.clip((np.asarray(y) - 160) / 420, 0, 1)
def feld(Z, weg=8., x1=520., y0=-90., y1=900.):
    g, h = 70, 90; X, Y = np.meshgrid(np.linspace(-x1, x1, g), np.r_[np.linspace(y0, 160, h // 2), np.linspace(170, y1, h - h // 2)]); V = np.stack([X, Y, hoehe37(X, Y)], -1).reshape(-1, 3); m = mat('wiese37', Roughness=.95, Specular_IOR_Level=.1); n = N(m); co = n('NewGeometry').outputs[0]; a = n('TexNoise', co, Scale=.035, Detail=4., Roughness=.6); q = n.misch(n.rampe(a, (.34, (0, 0, 0)), (.66, (1, 1, 1))), tuple(c * .80 for c in Z['boden']), tuple(c * 1.25 for c in Z['boden']))
    if weg: x = n.rechne('ABSOLUTE', n.rechne('ADD', n('SeparateXYZ', co).outputs[0], n.rechne('MULTIPLY', n.rechne('SUBTRACT', n('TexNoise', co, Scale=.07, Detail=2.), .5), 7.))); q = n.misch(n.rampe(n.rechne('DIVIDE', x, weg * 1.5), (.60, (1, 1, 1)), (.95, (0, 0, 0))), q, Z['weg'])
    n.v(q, n.b.inputs['Base Color']); return netz('feld', V, [[j * g + i, j * g + i + 1, (j + 1) * g + i + 1, (j + 1) * g + i] for j in range(h - 1) for i in range(g - 1)], m)
def lagerfeld(L, saat=2, y0=30., y1=620., gasse=15., n=170, x=300.):       # Zelte rechts und links einer Gasse bis zum Horizont
    r = np.random.default_rng(saat); O = []; P = []
    for q in (-1, 1):
        for i, y in enumerate(np.arange(y0, y0 + 190, 23.)): xx = q * (gasse + 9 + r.uniform(0, 2)); P.append((xx, y)); O.append(L.zelt(xx, y + r.uniform(-2, 2), i * 2 + (q > 0) * 3, q * -70 + r.uniform(-12, 12), r.uniform(.95, 1.12), float(hoehe37(xx, y))))
    v = 0
    while len(P) < n and v < 6000:
        v += 1; y = y0 + (y1 - y0) * r.random() ** 1.25; xx = r.uniform(-1, 1) * (x * .35 + y * .55)
        if abs(xx) < gasse + 26 or any((xx - a) ** 2 + (y - b) ** 2 < 24 ** 2 for a, b in P): continue
        P.append((xx, y)); O.append(L.zelt(xx, y, r.integers(6), r.uniform(-40, 40), r.uniform(.9, 1.35), float(hoehe37(xx, y))))
    return O
def zeltwand(x0, x1, y, h, m1, m2, mg, br=5., knick=.5):       # lange gerade Leinwand (Hofzaun des Zeltlagers), darauf spielen die Schatten
    N_ = Netz(); X = np.arange(x0, x1 + .1, br)
    for i in range(len(X) - 1):
        V, F = [], []
        for j in range(9): u = j / 8; V += [(X[i] + br * u, y - knick * .5 * math.sin(math.pi * u), z) for z in (0, h)]
        F = [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(8)]; N_.dazu(V, F, (m1, m2)[i % 2]); V, F = [], []
        for j in range(9): u = j / 8; s_ = math.sin(math.pi * u) ** .6; V += [(X[i] + br * u, y - .30 - knick * .5 * math.sin(math.pi * u), h + .05), (X[i] + br * u, y - .34 - knick * .5 * math.sin(math.pi * u), h - .9 - 1.1 * s_)]
        N_.dazu(V, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(8)], mg)
    for x in X: N_.kasten(np.array([x, y + .1, h / 2 + .6]), np.array([.42, .42, h + 1.2]), mg); N_.rund([(.0001, -.1), (.42, .1), (.42, .6), (.0001, .95)], mg, 12, (x, y + .1, h + 1.2))
    return N_.fertig('zeltwand')
# ---- Schatten als Form auf der Wand: weicher Rand, kann sich verwandeln
def glaetten(Q, n=360): Q = np.asarray(Q, float); Q = np.vstack([Q, Q[:1]]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; u = np.linspace(0, l[-1], n, False); P = np.stack([np.interp(u, l, Q[:, i]) for i in (0, 1)], 1); return (np.roll(P, 1, 0) + 2 * P + np.roll(P, -1, 0)) / 4
class Schattenform:
    def __init__(s, y, n=360, rand=.28, dunkel=.90, farbe=(.020, .012, .030)):
        s.n, s.y, s.r = n, y, rand; s.m = bpy.data.materials.new('wandschatten'); s.m.use_nodes = True; t = s.m.node_tree; t.nodes.clear(); a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'tief'; k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = dunkel; s.d = k.inputs[1]; t.links.new(a.outputs[2], k.inputs[0]); tr = t.nodes.new('ShaderNodeBsdfTransparent'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*farbe, 1); e.inputs[1].default_value = .6; x = t.nodes.new('ShaderNodeMixShader'); aus = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(k.outputs[0], x.inputs[0]); t.links.new(tr.outputs[0], x.inputs[1]); t.links.new(e.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], aus.inputs[0])
        s.o = None; s.dunkel = dunkel
    def setze(s, Q, mitte=(0, 0), gr=1., an=1., dreh_=0.):       # Q: Umriss im Uhrzeigersinn oder dagegen (x, z)
        from mathutils.geometry import tessellate_polygon
        Q = np.asarray(Q, float); fl = (Q[:, 0] * np.roll(Q[:, 1], -1) - np.roll(Q[:, 0], -1) * Q[:, 1]).sum(); Q = Q if fl > 0 else Q[::-1]; w = math.radians(dreh_); Q = Q @ np.array([[math.cos(w), math.sin(w)], [-math.sin(w), math.cos(w)]]) * gr + mitte; d = np.roll(Q, -2, 0) - np.roll(Q, 2, 0); nn = np.stack([-d[:, 1], d[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; n = len(Q); I, A_ = Q + nn * s.r * .5, Q - nn * s.r * .5; V = np.vstack([np.c_[A_[:, 0], np.full(n, s.y), A_[:, 1]], np.c_[I[:, 0], np.full(n, s.y), I[:, 1]]]); F = [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]; F += [[n + a for a in f] for f in tessellate_polygon([[Vector((x, z, 0)) for x, z in I]])]
        if s.o is not None: o = s.o; me = o.data; o.data = bpy.data.meshes.new('ws'); bpy.data.meshes.remove(me); me = o.data; me.from_pydata(V.tolist(), [], F); me.materials.append(s.m)
        else: s.o = o = netz('ws', V, F, s.m, False); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; me = o.data
        me.attributes.new('tief', 'FLOAT', 'POINT').data.foreach_set('value', np.r_[np.zeros(n), np.ones(n)].astype(np.float32)); me.update(); s.d.default_value = s.dunkel * an; o.hide_render = an < .01
spiegel = lambda P: P + [(-x, z) for x, z in P[::-1]]
def u_dracula(a=0., krallen=1.):       # Umhang mit hohem spitzem Kragen, Spitzohren-Haar, ein Arm hält den Umhang vor sich; Füße bei z = 0, Höhe 20
    P = [(0, 20.0), (.55, 19.9), (.95, 19.5), (1.12, 18.8), (1.10, 18.0), (1.0, 17.5), (1.35, 17.3), (2.5, 19.2), (2.75, 18.2), (2.55, 16.4), (2.45, 15.4), (3.1, 14.6), (3.9, 13.0), (4.9 + .6 * a, 9.5), (6.0 + .9 * a, 4.5), (7.1 + 1.2 * a, .6), (6.2 + a, 1.3), (5.3 + .8 * a, .3), (4.3, 1.2), (3.3, .2), (2.2, 1.0), (1.2, .2), (0, .8)]; return glaetten(spiegel(P))
def u_kind(h=11.5, arm_=0, x=0., hoch=0.):       # Junge von vorn; arm_: +1 reicht die Hand nach rechts, -1 nach links; hoch: Hand höher oder tiefer, damit sich zwei verschieden große Kinder an der Hand halten
    k = h / 11.5; L = [(0, 11.9), (.45, 11.82), (.85, 11.5), (1.08, 11.0), (1.10, 10.4), (.98, 9.75), (.62, 9.1), (.42, 8.8), (.46, 8.5), (1.10, 8.3), (1.50, 7.8)]; hang = [(1.85, 5.9), (2.06, 5.0), (2.02, 4.40), (1.52, 4.40), (1.22, 6.6), (1.06, 6.1)]; reich = [(2.35, 6.3 + .45 * hoch), (3.35, 5.25 + .9 * hoch), (3.78, 4.95 + hoch), (3.72, 4.45 + hoch), (3.20, 4.35 + hoch), (2.15, 5.45 + .45 * hoch), (1.22, 6.5), (1.04, 6.0)]; unt = [(1.28, 4.5), (1.0, 4.35), (.92, 2.4), (.84, .6), (1.30, .28), (1.28, 0), (.26, 0), (.24, 2.4), (.14, 4.1), (0, 4.2)]; S = lambda a: L + (reich if a else hang) + unt; P = S(arm_ > 0) + [(-a, b) for a, b in S(arm_ < 0)[::-1]]; return glaetten(np.array(P) * k + [x, 0])
