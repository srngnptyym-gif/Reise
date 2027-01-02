# Dracula 1462: alle Einstellungen beider Teile. szenen37.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from orte37 import *; from bau33 import _L; from szenen33 import *
SULTAN, RADU, WESIR = sultan, radu, wesir; SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__] = f; return f
def w_(sz, w, n=0): return wort(sz, w, n)
def bau(b, p, bel=-.30, blende=16.): _L.clear(); s = bereit(b, p, bel=bel); rasch(); s.cycles.transparent_max_bounces = 24; s.cycles.use_light_tree = False; s.world.cycles.sampling_method = 'NONE'; k = kamera((0, -30, 12), (0, 0, 12), 35, blende); k.data.clip_end = 300000; k.data.clip_start = .1; return s, k
mi = lambda a, b, u: np.asarray(a, float) * (1 - u) + np.asarray(b, float) * u
ZU37 = {'1': (.55, .6, .5), '2': .9, '3': .95, '4': 1.0, '5': 1.05}
def leise(t, x, z0, dreh, T=1.3, a=1.35, ph=0., tief=.9): P = gehen(t, x, z0, dreh, T, a, ph); w = P['wurzel']; P['wurzel'] = (w[0], w[1] - tief, w[2], w[3]); return P       # geduckter Gang
def relativ(P): w = P['wurzel']; R = rot((0, 1, 0), w[3]); o = np.array([w[0], 0, w[2]]); return (lambda x, h, z: o + R @ np.array([x, h, z])), (lambda x, h, z: R @ np.array([x, h, z], float))       # (links, hoch, vorn) der Figur -> Bühne
def psst(P, u, tief=0.):       # rechter Zeigefinger vor den Mund
    p, r = relativ(P); g = p(-.55, 13.95 - tief, 2.45); h = p(-2.5, 9.6 - tief, 1.2); return arm(P, 'R', mi(h, g, u), ein(mi(r(0, -1, .3), r(.22, .96, -.10), u)), ein(mi(r(.9, 0, -.2), r(.45, .10, -1), u)), r(-1, -.7, .2), faust_mix(LOCKER, {**ZEIGT, '1': (.5, .7, .6)}, u), (60 * u, 0), 0.)
def still_(P, t, o=None): return P
# ================= TEIL 1 =================
def abendlager(b, p, bel=-.30, gross=True, n=150, gasse=15.): s, k = bau(b, p, bel); so = wetter(ABEND); feld(ABEND); L = Lager(0.); lagerfeld(L, n=n, gasse=gasse); L.gross(0, 250, 24.) if gross else None; return s, k, L, so
WAND = dict(y=11., h=23.)
def wandbuehne(b, p, bel=-.34):       # lange helle Leinwand, Abendlicht, dahinter Zeltspitzen
    s, k = bau(b, p, bel); so = wetter(ABEND); feld(ABEND, weg=0); L = Lager(0.); zeltwand(-60, 60, WAND['y'], WAND['h'], L.S['creme'], zeltstoff('z_hell', (.86, .62, .30)), L.mg, 6.)
    for i, x in enumerate((-46, -24, -2, 21, 44)): L.zelt(x, 30 + 5 * (i % 2), i + 1, 0, 1.45)
    return s, k, L, so
@szene_
def schleich(b, p):       # er schleicht an der Zeltwand entlang, Finger vor dem Mund; sein Schatten ist der Dracula, den jeder kennt
    s, k, L, so = wandbuehne(b, p); D = DA['schleich']; X = lambda t: -4.6 + 2.4 * t
    def h(t): P = leise(t + .35, -5.6, 1.5, 78, 1.25, 1.25); P['head'] = tuple(mi((2, -18, 0), (2, -40, -5), z_(t, .05, .40))); P['neck01'] = tuple(mi((4, -8, 0), (4, -24, 0), z_(t, .05, .40))); return psst(P, z_(t, -.25, .35), .9)
    v = vlad(h, D, 'turban', wind=lambda t: (-1.6, 0, .6), auf=lambda t: 128.); S_ = Schattenform(WAND['y'] - .75, rand=.5, dunkel=.86)
    def g(t): v.zeit(t); x = X(t); S_.setze(u_dracula(.5 * math.sin(t * 3)), (x + 6.6, .2), 1.12 + .03 * math.sin(t * 2), 1., 0); kam(k, (x + .6 + .5 * t, -16.5 + .8 * t, 11.6), (x + 1.7, 2, 11.3), 27, 18, .10)
    return g
@szene_
def turban(b, p):       # nah: er rückt den Turban gerade
    s, k, L, so = abendlager(b, p, -.34, n=90); D = DA['turban']
    def h(t):
        P = steht(t, 0, 0, 0, .05, (2, 10 * math.sin(t * 9) * (1 - z_(t, .3, .6)), 6 * (1 - z_(t, .25, .45)))); q_, r = relativ(P); ru = .22 * math.sin(t * 15) * (1 - z_(t, .3, .55))
        for q, v in (('L', 1), ('R', -1)): arm(P, q, q_(v * (2.35 + .8 * z_(t, .5, .8)), 15.3 + ru * v - 1.0 * z_(t, .5, .8), .6), r(-.35 * v, .88, .15), r(-.9 * v, .05, -.1), r(v, -.7, .1), {'1': .15, '2': .18, '3': .2, '4': .22, '5': .25}, None, 5.)
        return P
    v = vlad(h, D, 'turban'); V = Volk(KAFTAN[:3], ('steht',)); [V.stelle(a, 'steht', x, y, d) for a, x, y, d in (('k_gruen', -9, 30, 30), ('k_blau', 11, 36, -30), ('k_ocker', -13, 52, 20), ('k_gruen', 15, 60, 10))]
    def g(t): v.zeit(t); kam(k, (.4, -12.5 + 1.2 * t, 15.6), (0, 0, 15.0), 42, 12, .09)
    return g
@szene_
def lager(b, p):       # hinter ihm her in die Gasse, Kamera steigt: Zelte bis zum Horizont
    s, k, L, so = abendlager(b, p, -.34); D = DA['lager']; V = Volk(KAFTAN[:5], ('steht', 'speer', 'redet')); r = np.random.default_rng(5)
    for i in range(46): y = 16 + i * 4.6; q = -1 if i % 2 else 1; a = KAFTAN[i % 5]; V.stelle(a, ('steht', 'speer', 'redet')[(i // 2) % 3], q * r.uniform(9.5, 15.5), y, q * -60 + r.uniform(-50, 50), r.uniform(.95, 1.05))
    v = vlad(lambda t: leise(t, .0, 2., 180, 1.1, 1.5, 0, .25), D, 'turban', wind=lambda t: (.3, 0, 1.6)); dunst(ABEND['luft'], 110, 800, .78)
    def g(t): v.zeit(t); u = z_(t, .2, D); kam(k, (2.4 - .5 * u, -17 + 4 * t, 13.5 + 15 * u), (0, 60, 15 - 1 * u), 25, 40, .12)
    return g
@szene_
def zaehne(b, p):       # der Schatten hat Fangzähne, sie fallen herunter
    s, k, L, so = wandbuehne(b, p); D = DA['zaehne']; TK = w_('zaehne', 'keine') - .06; S_ = Schattenform(WAND['y'] - .75, rand=.5, dunkel=.90); S_.setze(u_dracula(.3), (4.2, -8.), 1.55); m = licht_stoff('zahn', (1., .96, .86), 1.5)[0]; Z = []
    for q in (-1, 1): o = netz('zahn', [(-.34, 0, 0), (.34, 0, 0), (.06, 0, -1.55), (.0, -.12, -.2)], [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)], m, False); Z.append((o, q))
    v = vlad(lambda t: steht(t, -4.6, 2, 30, .05, tuple(mi((2, 30, 0), (-10, 92, 0), z_(t, .15, .55)))), D, 'turban')
    def g(t):
        v.zeit(t); S_.setze(u_dracula(.3 + .3 * math.sin(t * 4)), (4.2, -8.0 + .25 * math.sin(t * 3)), 1.55)
        for o, q in Z: d = max(0, t - TK - (.06 if q > 0 else 0)); o.location = (4.2 + q * .78, WAND['y'] - .95, 19.2 + .25 * math.sin(t * 3) - 60 * d * d); o.rotation_euler = (0, q * 5 * d, 0)
        kam(k, (.2, -18 + .7 * t, 15.5), (.9, 6, 15.2), 30, 24, .10)
    return g
@szene_
def plan(b, p):       # er zieht das Schwert unter dem Umhang hervor, hinten das große Zelt
    s, k, L, so = abendlager(b, p, -.36, gasse=17.); D = DA['plan']; TH = w_('plan', 'Heute') - .1
    def h(t):
        P = steht(t, -2.9, 0, 32, .15, tuple(mi((10, 6, 0), (-2, -34, 0), z_(t, TH - .2, TH + .5))), 6, 0); q, r = relativ(P); u = z_(t, .05, 1.35); am_stab(P, 'R', mi(q(-.6, 10.3, 2.4), q(-1.2, 13.6, 4.0), u), ein(mi(r(.72, -.62, -.1), r(.50, .86, .12), u)), ein(mi(r(.5, .6, .5), r(.85, -.5, .2), u)), r(-1, -.5, .1)); arm(P, 'L', q(1.9, 11.0, 2.2), r(-.55, .1, .8), r(-.8, 0, -.4), r(1, -.6, -.3), ZU37, (40, 10), 0.); return P
    v = vlad(h, D, 'turban', auf=lambda t: 118.); e = schwert37(); V = Volk(KAFTAN[:2], ('steht', 'speer')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'speer', 10, 74, 10), ('k_blau', 'steht', -12, 90, -20), ('k_gruen', 'steht', 12, 120, 30))]; li = spot((-16, -14, 26), (0, 0, 15), 15000, (1, .80, .55), 40, .5); dunst(ABEND['luft'], 130, 800, .7)
    def g(t): v.zeit(t); schwert_setzen(e, v); u = t / D; kam(k, (1.9 - 1.2 * u, -14.5 + 1.4 * u, 11.0 + 2.2 * u), (.2, 4, 13.2 + .6 * u), 30, 15, .10)
    return g
def sultanzelt(b, p, bel=-.22): s, k = bau(b, p, bel); himmelsbild(amb=(1., .90, .78), ambst=.55); zeltraum(False, oeffnung=False); kartentisch(); c = kleinstadt(STADT); d = kleinburg(BURG); h = spot((-14, -18, 30), (0, 2, 9), 46000, (1, .84, .6), 70, .9, .9); f = licht((16, 16, 24), (0, 6, 12), 5200, (1., .72, .42), 6); return s, k
def am_stein(P, q, g, v):       # Hand hält eine Figur von oben, g = Kopf der Figur (Bühne)
    return arm(P, q, np.asarray(g, float) + np.array([0, 1.15, 0]) - np.asarray(v, float) * .55, ein(np.asarray(v, float) + [0, -1.3, 0]), ein(np.asarray(v, float) * -.3 + [0, -1, 0]) if False else ein(np.cross(ein(np.asarray(v, float) + [0, -1.3, 0]), np.cross([0, 1, 0], v)) * -1), None, {'1': (.35, .45, .3), '2': .42, '3': .44, '4': .48, '5': .55}, (30, 10), 1.)
@szene_
def sultan(b, p):       # Mehmed setzt seine goldene Figur mitten in die goldene Stadt
    s, k = sultanzelt(b, p); D = DA['sultan']; TK = w_('sultan', 'Konstantinopel') + .12; z = TI['z']; KO = figurstein(.86, True); ziel = np.array([STADT[0], STADT[1] + .1, z + .55 + 2.5]); ab_ = np.array([STADT[0] + 1.2, STADT[1] + 3, z + 9.5])
    def pos(t): u = float(kv(t, (TK - .55, 0), (TK, 1))) ** 2; return mi(ab_, ziel, u)
    def h(t):
        v_ = z_(t, TK - .55, TK); P = steht(t, 2.6, -10.9, 2, .05, tuple(mi((4, 0, 0), (14, -14, 0), v_)), 6 + 24 * v_, 0); g = st(pos(t)) + np.array([0, 3.5, 0]); am_stein(P, 'L', g, (.15, 0, 1)); return arm(P, 'R', (-2.6, TI['z'] + 1.1, -8.0), ein((-.1, -.15, 1)), (0, -1, 0), (-1, .1, -.3), OFFEN, None, 6.)
    f = SULTAN(h, D); M_ = [figurstein(.8, False, (.80, .74, .58)) for _ in range(5)]; [setattr(e, 'location', (x, y, z + .5)) for e, (x, y) in zip(M_, ((9.5, -6), (10.5, -3.4), (9.8, -.6), (8.8, 1.8), (9.2, -8.2)))]
    def g(t): f.zeit(t); KO.location = tuple(pos(t)); d = t - TK; kam(k, np.array([3.4, -18.5 + 1.0 * t, 20.5]) + (beben(d, 0, .30) if d > 0 else 0), (2.6, 4, 13.4), 29, 22, .08)
    return g
@szene_
def land(b, p):       # die goldene Figur schiebt sich auf die kleine Burg mit den roten Dächern zu, hinter ihr alle anderen
    s, k = sultanzelt(b, p, -.25); D = DA['land']; z = TI['z'] + .5; KO = figurstein(1.05, True); r = np.random.default_rng(3); R_ = ein(np.append(BURG - STADT, 0)); q_ = np.array([-R_[1], R_[0], 0]); N_ = [(figurstein(.72, False, (.80, .74, .58)), 2.4 + 1.5 * (i // 7) + r.uniform(-.3, .3), (i % 7 - 3) * 1.25 + r.uniform(-.25, .25)) for i in range(28)]
    def g(t):
        u = weich(z01_(t, .05, D - .15)); c = np.append(BURG, 0) - R_ * (12.5 - 8.2 * u); KO.location = (c[0], c[1], z + .12 * abs(math.sin(t * 16))); 
        for i, (e, d, x) in enumerate(N_): p_ = c - R_ * d + q_ * x; e.location = (p_[0], p_[1], z + .14 * abs(math.sin(t * 17 + i)))
        kam(k, (-15.0 + 1.2 * u, -3.6 + .6 * u, z + 5.6), (-2.6, 1.2, z + 1.9), 30, 11, .10)
    return g
def z01_(t, a, b): return float(np.clip((t - a) / (b - a), 0, 1))
@szene_
def heer(b, p):       # Kamera fährt an Speeren hoch: alle sind da
    s, k, L, so = abendlager(b, p, -.34, n=230, gasse=34.); D = DA['heer']; V = Volk(KAFTAN[:5], ('steht', 'speer')); r = np.random.default_rng(8); i = 0
    for j, y in enumerate(np.r_[np.arange(8, 60, 5.2), np.arange(62, 210, 8.)]):
        for x in np.arange(-30, 31, 5.4): V.stelle(KAFTAN[(j // 3 + i) % 5], 'speer' if (i + j) % 2 else 'steht', x + (j % 2) * 2.6 + r.uniform(-.5, .5), y + r.uniform(-.5, .5), r.uniform(-8, 8)); i += 1
    dunst(ABEND['luft'], 130, 900, .78)
    def g(t): u = float(weich(z01_(t, 0, D + .15))); kam(k, (1.5, -14 - 20 * u, 15.5 + 44 * u), (0, 40 + 60 * u, 14 - 4 * u), 25, 60, .12)
    return g
@szene_
def huegel(b, p):       # Dracula und seine paar Leute von hinten, unten das Lager bis zum Horizont
    s, k = bau(b, p, -.34); wetter(ABEND); D = DA['huegel']; g_ = 46; X, Y = np.meshgrid(np.linspace(-60, 60, g_), np.linspace(-50, 26, g_)); Z = 40 - .010 * X ** 2 - 22 * np.clip((Y - 4) / 22, 0, 1) ** 2; netz('kuppe', np.stack([X, Y, Z], -1).reshape(-1, 3), [[j * g_ + i, j * g_ + i + 1, (j + 1) * g_ + i + 1, (j + 1) * g_ + i] for j in range(g_ - 1) for i in range(g_ - 1)], glatt('kuppe', (.20, .19, .065), .95, .25, .1)); feld(ABEND, weg=0); L = Lager(0.); r = np.random.default_rng(4); P_ = []
    while len(P_) < 330:
        y = 70 + 640 * r.random() ** 1.2; x = r.uniform(-1, 1) * (50 + y * .6)
        if any((x - a) ** 2 + (y - c) ** 2 < 21 ** 2 for a, c in P_): continue
        P_.append((x, y)); L.zelt(x, y, r.integers(6), r.uniform(-40, 40), r.uniform(.9, 1.3), float(hoehe37(x, y)))
    L.gross(6, 300, 26.); W = lambda t: (3.4 + .8 * math.sin(t * 3), .4, -1.2); v = vlad(lambda t: steht(t, 0, 2, 180, .05, (2, -14, 0)), D, 'kappe', wind=W, hoch=40., auf=lambda t: 130.); N_ = {}
    for a in WALACHE:
        q = Kerl(a, lambda t: steht(t, kopf=(2, 6, 0)), 0, None, glattstoff('um_' + a, tuple(c * .8 for c in FARBE[a]), .85, .2)); q.um.w = lambda t: (3, .3, -.5); N_[a] = frieren(q, 'w_' + a, 0); weg_damit(q)
    [obj('mann', N_[a], (x, y, 40 - .010 * x * x + .02), 180 + d) for a, x, y, d in (('w_braun', -6.4, -.6, 8), ('w_moos', 6.6, -1.2, -10), ('w_grau', -11.6, 1.0, 14), ('w_ocker', 12.0, .6, -14))]; dunst(ABEND['luft'], 170, 1000, .75)
    def g(t): v.zeit(t); u = t / D; kam(k, (3.0 - 1.0 * u, -23 - 3 * u, 54.5 + 2.5 * u), (0, 60, 40), 25, 30, .10)
    return g
@szene_
def koenig(b, p):       # roter Handschuh schnippt den goldenen Sultan um, alle anderen kippen mit
    s, k = sultanzelt(b, p, -.25); D = DA['koenig']; TS = w_('koenig', 'kein') - .02; z = TI['z'] + .5; C = np.array([-.5, -2.2, z]); KO = figurstein(1.25, True); KO.location = tuple(C); r = np.random.default_rng(3); N_ = []
    for i in range(34): a, d = r.uniform(.2, 2.9), 2.9 + 1.25 * (i // 9) + r.uniform(-.2, .2); a = (i % 9) / 8 * 2.9 + .12 + r.uniform(-.05, .05); e = figurstein(.78, False, (.80, .74, .58)); e.location = (C[0] + d * 1.25 * math.cos(a), C[1] + d * math.sin(a), z); N_.append((e, d, a))
    def h(t):
        P = steht(t, -7.2, 9.4, 180 - 52, .05, (16, 0, 0), 22, 0); u = z_(t, -.2, TS - .25); k_ = z_(t, TS - .06, TS + .02); ri = ein(np.array([C[0] + 7.2 * 0, 0, 0]) + np.array([1., 0, -.55])); g = np.array([C[0], z + 2.7, -C[1]]) - ri * (2.55 - .55 * k_) + np.array([0, .45, 0]) - ri * 4 * (1 - u) + np.array([0, 1.5 * (1 - u), 0]); return arm(P, 'L', g, ein(ri + [0, -.12, 0]), ein((0, -1, -.1)), None, {'1': (.5, .6, .5), '2': tuple(mi((1.05, 1.0, .6), (.02, .05, .02), k_)), '3': .85, '4': .95, '5': 1.0}, (40, 10), 0.)
    v = vlad(h, D, 'kappe')
    def fall(e, t, t0, a, ab, dir_): d = max(0, t - t0); w = min(1.48, 6.5 * d * d * 2.2 + .9 * d); w -= .16 * math.exp(-max(0, d - .36) * 9) * abs(math.sin(max(0, d - .36) * 20)); e.rotation_euler = (Matrix.Rotation(w, 3, Vector((-math.sin(a), math.cos(a), 0)))).to_euler()
    def g(t):
        v.zeit(t); fall(KO, t, TS, math.radians(28), 0, 0); [fall(e, t, TS + .16 + .05 * (d - 2.9) / 1.25 * 1.6, a, 0, 0) for e, d, a in N_]; kam(k, (1.6 + .5 * t, -16.0 + 1.0 * t, z + 9.0), (-.4, .4, z + 1.9), 33, 16, .10)
    return g
# ---- im Lager: an den Wachen vorbei, er grüßt. Zwischen den Leuten steht einer, der nicht dazugehört
SM = (-7.4, 31.)
def wachlager(b, p): s, k, L, so = abendlager(b, p, -.34, n=110, gasse=17.); V = Volk(KAFTAN[:4], ('steht', 'redet')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'redet', -13.5, 36, 50), ('k_ocker', 'steht', 9.5, 40, -20), ('k_lila', 'steht', 13.6, 34, -50), ('k_blau', 'redet', -11.8, 50, 20), ('k_ocker', 'redet', 6, 62, 10), ('k_gruen', 'steht', -5, 72, 0), ('k_lila', 'redet', 12, 76, -30), ('k_blau', 'steht', -16, 27, 75))]; return s, k, L, so
def wache(a, x, y, d, D, blick): 
    P = soldat(a, lambda t: mit_speer(steht(t, x, -y, d, .05, blick(t)), t), D, 1); e = speer(20.); return P, e, lambda t: (P.zeit(t), setattr(e, 'location', (handlage(P)[0][0], -handlage(P)[0][2], .1)))
@szene_
def wachen(b, p):       # er spaziert zwischen zwei Wachen hindurch auf uns zu
    s, k, L, so = wachlager(b, p); D = DA['wachen']; W1, W2 = [wache(a, x, 13., d, D, bl) for a, x, d, bl in (('k_blau', -6.6, 14, lambda t: (-2, 16 - 30 * z_(t, .7, 1.5), 0)), ('k_gruen', 6.6, -14, lambda t: (-2, -14 + 30 * z_(t, .9, 1.7), 0)))]
    def h(t): P = gehen(t, .2, -19.5, 0, .98, 1.95); P['head'] = (-6, 8 * math.sin(t * 2.2), 4 * math.sin(t * 6)); q, r = relativ(P); s_ = math.sin(2 * math.pi * t / .98); arm(P, 'R', q(-2.5, 10.1, 1.2 + 1.5 * s_), r(0, -.9, .3), r(.9, 0, -.2), None, LOCKER); arm(P, 'L', q(2.5, 10.1, 1.2 - 1.5 * s_), r(0, -.9, .3), r(-.9, 0, -.2), None, LOCKER); return P
    v = vlad(h, D, 'turban', wind=lambda t: (.4 * math.sin(t * 6), 0, -2.0), auf=lambda t: 122.); sm = SchattenFigur(lambda t: steht(t, SM[0], -SM[1], 6, .02, (-2, 0, 4), ph=2), D); BL = 1.05; dunst(ABEND['luft'], 110, 800, .78)
    def g(t): v.zeit(t); W1[2](t); W2[2](t); sm.zu(z_(t, BL, BL + .06) - z_(t, BL + .14, BL + .20)); sm.zeit(t); kam(k, (.8, -13.5 - 1.5 * t, 14.0), (0, 16, 13.2), 27, 30, .10)
    return g
@szene_
def tuerkisch(b, p):       # Hand aufs Herz, ein Gruß, die Wache grüßt zurück
    s, k, L, so = wachlager(b, p); D = DA['tuerkisch']; TG = w_('tuerkisch', 'Türkisch'); dunst(ABEND['luft'], 110, 800, .78)
    def h(t): u = z_(t, -.1, .30); P = steht(t, -2.8, 0, 48, .05, tuple(mi((0, 4, 0), (16, 4, 0), z_(t, .15, .45) * (1 - .6 * z_(t, .7, 1.)))), 4 + 7 * z_(t, .15, .45), 0); q, r = relativ(P); return frei(P, 'R', u, q(-.15, 12.75, 2.05), r(.92, .32, .05), r(.1, .05, -1), {'1': .1, '2': .08, '3': .08, '4': .1, '5': .14}, r(-1, -.5, .1), (0, 0, .6), t, 2.)
    v = vlad(h, D, 'turban'); P = soldat('k_blau', lambda t: mit_speer(steht(t, 4.6, 1.4, -58, .05, (4 + 14 * z_(t, TG, TG + .3), 0, 0), 2 + 6 * z_(t, TG, TG + .3)), t, -2.6), D, 1); e = speer(20.)
    def g(t): v.zeit(t); P.zeit(t); q = handlage(P)[0]; e.location = (q[0], -q[2], .1); kam(k, (.4 - .4 * t, -17.5 + 1. * t, 14.4), (.3, 2, 14.2), 31, 18, .09)
    return g
@szene_
def geisel(b, p):       # er bleibt stehen: sein Schatten wird zu zwei Jungen, Hand in Hand, daneben zwei Wachen
    s, k, L, so = wandbuehne(b, p, -.34); D = DA['geisel']; TB = w_('geisel', 'Mit') - .1; TK = w_('geisel', 'Kind') - .05; y = WAND['y'] - .75; S_ = Schattenform(y, rand=.42, dunkel=.88); S2 = Schattenform(y, rand=.42, dunkel=.88); WA = [Schattenform(y - .02, rand=.4, dunkel=.72) for _ in (0, 1)]
    def h(t): P = steht(t, -6.1, 1.6, 168 - 60 * (1 - z_(t, -.1, .5)), .05, (-10 * z_(t, .2, .9), 0, 3)); return P
    v = vlad(h, D, 'turban', auf=lambda t: 134.); A, B1, B2 = u_dracula(.2), u_kind(13.2, 1), u_kind(10.2, -1); A2 = A[:, :] * [1, 1]; WU = u_wache()
    def g(t):
        v.zeit(t); u = z_(t, TK, TK + .62); q = np.roll(A, 0, 0) * (1 - u) + passend(A, B1) * u; S_.setze(q, (mi((-2.6,), (-.9,), u)[0], .2 + .25 * math.sin(math.pi * u)), float(mi((1.0,), (1.16,), u)[0])); w = z_(t, TB, TB + .42); S2.setze(B2, (7.2 + 3 * (1 - w), .2), 1.16, w); z = z_(t, TK + .5, TK + 1.0)
        for i, (x, S) in enumerate(zip((-9.6, 14.2), WA)): S.setze(WU * [1 if i else -1, 1], (x + (5 if i else -5) * (1 - z), .2), 1.0, z)
        d = z_(t, TB - .1, TB + .5); kam(k, (.9 + 1.5 * d, -24 + 1.6 * t, 12.4), (1.8 + 1.4 * d, 8, 12.2 - .6 * d), 28, 26, .09)
    return g
def passend(A, B_):       # Umriss B so durchzählen, dass er beim Verwandeln nicht verdreht
    return min((np.roll(B_, i, 0) for i in range(0, len(B_), 4)), key=lambda Q: ((A - Q * [1.3, 1.5]) ** 2).sum())
def u_wache(): L = [(0, 18.9), (.95, 18.6), (1.05, 16.6), (1.15, 16.2), (1.05, 14.9), (.7, 14.2), (1.9, 13.7), (2.6, 12.6), (2.9, 9.0), (2.45, 8.8), (2.1, 10.8), (1.9, 7), (2.6, .9), (1.2, .5), (.0, .5)]; R_ = [(-1.2, .5), (-2.6, .9), (-1.9, 7), (-2.0, 10.2), (-2.75, 10.9), (-2.85, .2), (-3.15, .2), (-3.15, 21.6), (-3.5, 22.0), (-3.0, 24.6), (-2.5, 22.0), (-2.85, 21.6), (-2.85, 12.4), (-2.2, 13.3), (-1.9, 13.7), (-.7, 14.2), (-1.05, 14.9), (-1.15, 16.2), (-1.05, 16.6), (-.95, 18.6)]; return glaetten(L + R_)
@szene_
def bruder(b, p):       # nur noch der Kleine
    s, k, L, so = wandbuehne(b, p, -.34); D = DA['bruder']; y = WAND['y'] - .75; S_ = Schattenform(y, rand=.42, dunkel=.88); S2 = Schattenform(y, rand=.42, dunkel=.88)
    def g(t): S_.setze(u_kind(13.2, 1), (-.9, .2), 1.16); S2.setze(u_kind(10.2, -1), (7.2, .2 + .12 * math.sin(t * 3)), 1.16); u = z_(t, 0, .35); kam(k, (4.2 + 2.2 * u, -20 + 6.5 * u + t, 11.6 - 2.6 * u), (4.6 + 2.2 * u, 9, 11.2 - 3.4 * u), 30, 24, .10)
    return g
ZA, ZB = np.array([-5., 74.]), np.array([30., 96.])       # das größte Zelt (falsch) und dahinter das des Sultans
def zweizelte(L, glut=False): a = L.gross(*ZA, 21., 'gold', 'blau', 0, 15., 19.); c = L.gross(*ZB, 19., 'creme', 'tuerkis', -12, 14.5, 17.); return a, c
@szene_
def groesstes(b, p):       # das größte Zelt von allen
    s, k, L, so = abendlager(b, p, -.34, gross=False, n=10, gasse=44.); D = DA['groesstes']; zweizelte(L); r = np.random.default_rng(6); [L.zelt(x, y, i, r.uniform(-20, 20), r.uniform(.9, 1.1), float(hoehe37(x, y))) for i, (x, y) in enumerate(((-34, 60), (-44, 88), (-33, 118), (48, 60), (62, 92), (0, 134), (34, 140), (-64, 70), (-62, 120), (70, 130), (-20, 170), (20, 180), (60, 180), (-60, 190)))]; V = Volk(KAFTAN[:3], ('speer', 'steht')); [V.stelle(KAFTAN[i % 3], 'speer', x, y, d) for i, (x, y, d) in enumerate(((-16, 50, -10), (5, 50, 10), (-24, 54, -20), (14, 55, 20)))]
    def h(t): u = z_(t, -.3, .4); P = steht(t, -5.2, 7.5, 180 - 8, .1, (-6, 6, 0)); return P
    v = vlad(h, D, 'turban', wind=lambda t: (.6, 0, 0)); dunst(ABEND['luft'], 120, 800, .75)
    def g(t): v.zeit(t); u = z_(t, 0, D); z = z_(t, .05, .45); kam(k, (1.5 - .5 * u, -24 + 6 * u, 12.5), (-3.5, 74, 7 + 11 * z + 3 * u), 25 + 4 * u, 60, .13)
    return g
# ---- NACHT
def nachtlager(b, p, bel=-.05, n=150, gasse=15., y0=30.): s, k = bau(b, p, bel); so = wetter(NACHT); feld(NACHT); L = Lager(.62, 4.); lagerfeld(L, n=n, gasse=gasse, y0=y0); return s, k, L, so
@szene_
def beben_(b, p):       # Wasser in der Schale zittert, Steinchen hüpfen, hinten hebt die Wache den Kopf
    s, k = bau(b, p, .05); wetter(NACHT); feld(NACHT, weg=0); L = Lager(.62, 4.); [L.zelt(x, y, i, d) for i, (x, y, d) in enumerate(((-17, 36, 25), (15, 44, -25), (0, 74, 0), (-34, 66, 0), (34, 78, 0), (-15, 104, 0), (18, 112, 0)))]; D = DA['beben_']; ho = glatt('fassholz', (.26, .11, .04), .6, .25, .6); mg = metall((.95, .62, .18), .3, name='schalengold'); dreh('trommel', [(.0001, 7.4), (4.9, 7.4), (5.0, 7.2), (5.0, 0), (.0001, 0)], ho, 48, (0, 0, 0)); [dreh('reifen', [(5.02, z), (5.2, z), (5.2, z + .7), (5.02, z + .7)], mg, 48, (0, 0, 0)) for z in (.3, 6.5)]; dreh('schale', [(.0001, 7.5), (1.0, 7.5), (1.1, 7.7), (2.2, 8.3), (2.9, 9.3), (3.0, 9.3), (2.3, 8.15), (1.3, 7.6)][:6] + [(2.75, 9.25), (2.1, 8.45), (.0001, 7.9)], mg, 56, (0, 0, 0)); n, q = 26, 72; A = np.linspace(0, 2 * math.pi, q, False); R_ = np.linspace(.02, 2.62, n); wa = mat('schalenwasser', Base_Color=(.02, .10, .20, 1), Roughness=.04, Specular_IOR_Level=.9, Metallic=.35); o = netz('wasser', [(r * math.cos(a), r * math.sin(a), 9.0) for r in R_ for a in A], [[i * q + j, i * q + (j + 1) % q, (i + 1) * q + (j + 1) % q, (i + 1) * q + j] for i in range(n - 1) for j in range(q)], wa, True); r = np.random.default_rng(2); ST_ = [(dreh('kiesel', [(.0001, 0), (.2, .03), (.26, .14), (.18, .26), (.0001, .3)], glatt('kiesel', (.50, .48, .46), .8), 12, (0, 0, 0)), *(lambda a, d: (d * math.cos(a), d * math.sin(a)))(r.uniform(3.3, 6.1), r.uniform(3.5, 4.5)), r.uniform(0, 6)) for _ in range(7)]
    W = soldat('k_gruen', lambda t: mit_speer(steht(t, -5.0, -14, 30, .05, tuple(mi((34, 0, 6), (-8, -46, 0), z_(t, .65, .95)))), t), D, 1); e = speer(20.); fl = Flamme(1.5, 9000.); S_ = [0.10, .48, .86, 1.16, 1.38]; li = licht((5, -9, 16), (0, 0, 9), 1500, (.55, .72, 1.), 3)
    def g(t):
        W.zeit(t); g0 = handlage(W)[0]; e.location = (g0[0], -g0[2], .1); fl.setze(t, (7.2, 9.5, 8.)); H_ = np.zeros(n); am = sum(math.exp(-max(0, t - a) * 5) * (t > a) * (.5 + .25 * i) for i, a in enumerate(S_)); Z = 9.0 + .10 * am * np.sin(R_ * 7.5 - t * 34) * np.clip(1 - R_ / 3.2, .2, 1); o.data.vertices.foreach_set('co', np.array([(r_ * math.cos(a), r_ * math.sin(a), z) for r_, z in zip(R_, Z) for a in A], np.float32).ravel()); o.data.update()
        for i, (m, x, y, ph) in enumerate(ST_): hu = sum(.42 * (.5 + .2 * j) * max(0, math.sin(math.pi * min(1, (t - a) / .20))) * (t > a) for j, a in enumerate(S_)); m.location = (x + .05 * math.sin(t * 40 + ph) * am, y, 7.42 + hu * (.6 + .4 * math.sin(ph) ** 2)); m.rotation_euler = (hu * 2, hu * 3, ph)
        kam(k, np.array([1.2, -12.2 + .8 * t, 14.2]) + sum(beben(t, a, .10 + .05 * i) for i, a in enumerate(S_)), (0, 1.0, 9.4), 33, 13, .11)
    return g
def reiterhang(b, p, bel=.0): s, k = bau(b, p, bel); so = wetter(NACHT); return s, k, so
@szene_
def reiter(b, p):       # Reiter mit Fackeln kommen über den Hügel
    s, k, so = reiterhang(b, p, .08); D = DA['reiter']; h_ = lambda x, y: 11 * math.exp(-((y - 62) / 34) ** 2) + .5 * math.sin(x * .09); g_ = 60; X, Y = np.meshgrid(np.linspace(-160, 160, g_), np.linspace(-60, 220, g_)); Z = 11 * np.exp(-((Y - 62) / 34) ** 2) + .5 * np.sin(X * .09); netz('hang', np.stack([X, Y, Z], -1).reshape(-1, 3), [[j * g_ + i, j * g_ + i + 1, (j + 1) * g_ + i + 1, (j + 1) * g_ + i] for j in range(g_ - 1) for i in range(g_ - 1)], glatt('hang', NACHT['boden'], .95, .25, .08)); R = Reiterei(); r = np.random.default_rng(5); O = []
    for i in range(46): x = (i % 12 - 5.5) * 9.4 + r.uniform(-2.5, 2.5); y = 34 + 21 * (i // 12) + r.uniform(-5, 5); O.append((R.neu(i % 3), x, y, r.uniform(0, 1), r.uniform(.94, 1.06)))
    fu = Funken(46, 1.5); li = [punkt((0, 0, 0), 5200, (1, .5, .16), 1.) for _ in range(5)]; dunst(NACHT['luft'], 90, 420, .7)
    def g(t):
        for i, (o, x, y, ph, v) in enumerate(O): yy = y - 62 * v * t; c = R.setze(o, t, x, yy, h_(x, yy), 0, ph); fu.setze(i, c, t); i < 5 and setattr(li[i], 'location', tuple(c + [0, -1, 1]))
        kam(k, np.array([0, -44, 9.5]) + zittern(t, .10), (0, 40, 16.5), 28, 70, .10)
    return g
class Ross:       # ein Pferd mit eigenem Reiter: zwölf Galoppstellungen, genau ein Bild je Stellung
    def __init__(s, farbe='rappe', h=.36, gal=1., n=12):
        s.n = n; s.S = []
        for j in range(n): T, _ = pferdnetz(j / n, farbe, gal, h); e = leer('ross', *T); s.S.append(e)
    def setze(s, t, x, y, z=0., dreh_=0., T_=.5):
        j = int(round((t / T_) * s.n)) % s.n
        for i, e in enumerate(s.S): [setattr(o, 'hide_render', i != j) for o in e.children]
        e = s.S[j]; e.location = (x, y, z); e.rotation_euler = (0, 0, math.radians(dreh_))
def zu_pferd(t, x, y, dreh_, kopf=(-10, 0, 0), vor=12., arm_=True, T_=.5): return reitet(t, 0, x, -y, dreh_, vor, kopf, T_)
@szene_
def vorneweg(b, p):       # Dracula vorneweg, Schwert oben, der rote Umhang fliegt
    s, k, so = reiterhang(b, p, .10); D = DA['vorneweg']; feld(NACHT, weg=0); ro = Ross(); YY = lambda t: 22 - 15 * t
    def h(t): P = zu_pferd(t, -.5, 0, 24, (-10, -14, 0)); q, r = relativ(P); g = q(-2.4, 18.3 + .4 * math.sin(t * 12), 1.6); return am_stab(P, 'R', g, r(-.12, .96, .26), r(.2, -.2, 1), r(-1, -.4, -.3))
    v = vlad(h, D, 'kappe', wind=lambda t: (-3.2, 2.2 + .8 * math.sin(t * 7), -10.5), auf=lambda t: 112., hang=lambda t: .15, saum_=9.0); e = schwert37(1.05); R = Reiterei(('w_braun', 'w_grau'), ('braun', 'fuchs'), (0, 1)); r = np.random.default_rng(3); O = [(R.neu(i % 2), x, y, r.uniform(0, 1)) for i, (x, y) in enumerate(((-15, 30), (14, 26), (-28, 44), (27, 42), (2, 48), (-12, 62), (16, 64), (-34, 74), (36, 72), (0, 84), (-22, 92), (22, 96)))]; fu = Funken(12, 1.5); L_ = [punkt((0, 0, 0), 9000, (1, .5, .16), 1.) for _ in range(3)]; licht((10, -24, 20), (0, 0, 14), 7000, (1., .62, .34), 6); dunst(NACHT['luft'], 90, 420, .7)
    def g(t):
        v.zeit(t); ro.setze(t, -.5, 0, 0, 24); schwert_setzen(e, v)
        for i, (o, x, y, ph) in enumerate(O): c = R.setze(o, t, x + 1.2 * math.sin(t * 3 + i), y + 2 * math.sin(t * 2 + i * 2), 0, 10, ph); fu.setze(i, c, t); i < 3 and setattr(L_[i], 'location', tuple(c + [0, -1, 1]))
        kam(k, np.array([5.5 - 3.0 * t, -29 + 4.5 * t, 11.0]) + zittern(t, .12), (.4, 2, 16.4), 28, 30, .10)
    return g
@szene_
def ritt(b, p):       # hinter ihm her durch die Gasse auf das eine Zelt zu
    s, k = bau(b, p, .02); wetter(NACHT); feld(NACHT); D = DA['ritt']; L = Lager(.62, 4.); r = np.random.default_rng(7); [L.zelt(q * (23 + r.uniform(0, 3)), y, i + (q > 0) * 3, q * -75, 1.05) for q in (-1, 1) for i, y in enumerate(np.arange(-20, 200, 21.))]; [L.zelt(r.uniform(44, 150) * (1 if i % 2 else -1), r.uniform(0, 420), i, r.uniform(-30, 30), 1.2) for i in range(46)]; L.gross(0, 250, 30., 'gold', 'blau', 0, 20, 27); ro = Ross(); Y = lambda t: 4 + 62 * t
    def h(t): P = zu_pferd(t, 0, Y(t), 180, (-10, 6, 0), 16); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.9, 16.6, 1.0), r_(-.45, .62, .62), r_(.2, -.6, .7), r_(-1, -.4, -.3))
    v = vlad(h, D, 'kappe', wind=lambda t: (1.6 * math.sin(t * 5), 3.0 + .8 * math.sin(t * 8), 9.5), auf=lambda t: 116., hang=lambda t: .15, saum_=9.0); e = schwert37(); F_ = Rennt37(KAFTAN[:4], fackel=(0, 2)); O = [(F_.neu(KAFTAN[i % 4]), KAFTAN[i % 4], x, y, d, sp, t0) for i, (x, y, d, sp, t0) in enumerate(((-15, 46, 60, 16, .0), (15, 62, -70, 15, .1), (-16, 84, 40, 14, .3), (16, 100, -50, 15, .5), (-15, 118, 60, 15, .8), (15, 138, -60, 15, .9)))]; Fl = [Flamme(1.6, 12000.) for _ in range(6)]; [f.setze(0, (q * 12.5, y, 9)) for f, (q, y) in zip(Fl, ((-1, 30), (1, 52), (-1, 76), (1, 98), (-1, 124), (1, 150)))]; [dreh('mast', [(.0001, 0), (.35, 0), (.30, 9), (.8, 9.4), (.7, 9.8), (.0001, 9.6)], glatt('mastholz', (.16, .07, .03), .8), 12, (q * 12.5, y, 0)) for q, y in ((-1, 30), (1, 52), (-1, 76), (1, 98), (-1, 124), (1, 150))]; dunst(NACHT['luft'], 130, 620, .65)
    def g(t):
        v.zeit(t); ro.setze(t, 0, Y(t), 0, 180); schwert_setzen(e, v); [f.setze(t, None, i) for i, f in enumerate(Fl)]
        for o, a, x, y, d, sp, t0 in O: w = math.radians(d); F_.setze(o, a, t, x + math.sin(w) * sp * .25 * max(0, t - t0), y - math.cos(w) * sp * .25 * max(0, t - t0), d, x)
        kam(k, np.array([3.4 * math.sin(t * 1.5) + 2.5, Y(t) - 33 + 4 * t, 20.5]) + zittern(t, .12), (0, Y(t) + 70, 17.5), 24 + 3 * t, 40, .10)
    return g
@szene_
def hundert(b, p):       # von der Seite, Zelte sausen vorbei
    s, k = bau(b, p, .05); wetter(NACHT); feld(NACHT, weg=0); D = DA['hundert']; L = Lager(.62, 4.); [L.zelt(-70 + 23 * i, 26 + 4 * (i % 2), i, 0, 1.1) for i in range(14)]; [L.zelt(-90 + 31 * i, 62, i + 2, 0, 1.3) for i in range(12)]; ro = Ross(); X = lambda t: -10 + 78 * t
    def h(t): P = zu_pferd(t, X(t), 0, 90, (-8, -8, 0), 22); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.3, 15.6, 2.6), r_(-.1, .25, .96), r_(.3, -1, .1), r_(-1, -.4, -.3))
    v = vlad(h, D, 'kappe', wind=lambda t: (-10.5, 2.6 + .9 * math.sin(t * 8), 0), auf=lambda t: 114., hang=lambda t: .15, saum_=9.0); e = schwert37(); Fl = [Flamme(1.5, 9000.) for _ in range(5)]; [f.setze(0, (-30 + 32 * i, 14, 9)) for i, f in enumerate(Fl)]; [dreh('mast', [(.0001, 0), (.35, 0), (.30, 9), (.8, 9.4), (.0001, 9.6)], glatt('mastholz', (.16, .07, .03), .8), 12, (-30 + 32 * i, 14, 0)) for i in range(5)]; vl = licht((0, -20, 20), (0, 0, 14), 5200, (.62, .76, 1.), 7); dunst(NACHT['luft'], 90, 500, .6)
    def g(t): v.zeit(t); ro.setze(t, X(t), 0, 0, 90); schwert_setzen(e, v); [f.setze(t, None, i) for i, f in enumerate(Fl)]; vl.location.x = X(t); kam(k, np.array([X(t) + 3 - 2 * t, -37, 13.5]) + zittern(t, .12), (X(t) + 2.5 - 1. * t, 0, 13.6), 28, 37, .10)
    return g
@szene_
def fuenfzig(b, p):       # zu Fuß, rennt auf uns zu, hinter ihm das Durcheinander
    s, k, L, so = nachtlager(b, p, .05, n=90, gasse=18.); D = DA['fuenfzig']; Y = lambda t: 22 - 24 * t
    def h(t): P = laufarme(rennt(t + .1, 0, 22, 0, 24., 0, 12, (-2, 0, 0)), t + .1); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.6, 12.3 + .5 * math.sin(t * 22), 2.2), r_(-.5, .86, .1), r_(.3, 0, 1), r_(-1, -.4, -.5))
    v = vlad(h, D, 'kappe', wind=lambda t: (.8 * math.sin(t * 11), 1.2, -6.5), auf=lambda t: 116., hang=lambda t: .3); e = schwert37(); F_ = Rennt37(KAFTAN[:4], fackel=(0, 2)); O = [(F_.neu(KAFTAN[i % 4]), KAFTAN[i % 4], x, y, d, ph) for i, (x, y, d, ph) in enumerate(((-13, 52, 75, 0), (13, 64, -80, .3), (-6, 78, 95, .6), (12, 92, -95, .1), (-14, 108, 80, .5), (4, 122, -85, .8)))]; Fl = [Flamme(1.7, 15000.) for _ in range(3)]; licht((6, -18, 18), (0, 6, 12), 5200, (1., .66, .38), 5); dunst(NACHT['luft'], 110, 600, .65)
    def g(t):
        v.zeit(t); schwert_setzen(e, v)
        for o, a, x, y, d, ph in O: w = math.radians(d); F_.setze(o, a, t, x + math.sin(w) * 17 * t, y - math.cos(w) * 17 * t, d, ph)
        for i, f in enumerate(Fl): f.setze(t, ((-15, 34, 8), (15, 48, 8), (-15, 70, 8))[i], i)
        y = Y(t + .1); kam(k, np.array([1.6, y - 20 + 3 * t, 11.5]) + zittern(t, .14), (0, y + 2, 13.0), 29, 20, .10)
    return g
@szene_
def zehn(b, p):       # die Zeltwand füllt das Bild
    s, k = bau(b, p, .05); wetter(NACHT); feld(NACHT, weg=0); D = DA['zehn']; L = Lager(.55, 4.); zeltwand(-60, 60, 12, 26, zeltstoff('zw1', ZF['gold'], .30, 26.), zeltstoff('zw2', ZF['blau'], .30, 26.), L.mg, 8., .9)
    def h(t): u = z_(t, -.25, .28); P = steht(t, -2.5 + 2.6 * u, -3 - .4 * u, 168, .25, (-2, 6, 0), 8, 0); q, r_ = relativ(P); return am_stab(P, 'R', mi(q(-2.8, 12.0, 2.), q(-1.9, 15.4, 3.6), u), ein(mi(r_(-.4, .9, .2), r_(.05, .18, 1), u)), ein(mi(r_(.3, 0, 1), r_(.1, -1, .2), u)), r_(-1, -.3, -.3))
    v = vlad(h, D, 'kappe', wind=lambda t: (-3 + 5 * t, 0, 1.5), auf=lambda t: 122.); e = schwert37(); licht((-9, -16, 20), (0, 4, 13), 5200, (1., .62, .34), 5)
    def g(t): v.zeit(t); schwert_setzen(e, v); kam(k, np.array([3.6, -17 + 7 * t, 14.0]) + zittern(t, .08), (.3, 10, 14.2), 27, 20, .09)
    return g
# ---- im Zelt. Schlitz hinten bei (0, 48), Bett quer davor mit dem Kopfende rechts, Dracula steht dahinter und sieht auf das Bett
BX, BY, VX, VY, VD = 3.2, 3.0, .6, 12.6, 30.; KOPF = np.array([BX + 4.4, BY, 9.6])       # Kopf der sitzenden Gestalt
def zeltnacht(b, p, bel=.08, strahl=1., amb=.34, decke=True):
    s, k = bau(b, p, bel); himmelsbild(amb=(.40, .55, 1.), ambst=amb); R = zeltraum(); kl = schlitzklappen(R); bett37(BX, BY, 180); d = Decke37(BX, BY, None, 180) if decke else None
    R['strahl'] = spot((-1.5, 78, 40), (1.5, 4, 5), 620000 * strahl, (.60, .78, 1.), 17, .6, .5); R['kante'] = licht((-20, 30, 24), (0, 10, 12), 2600 * strahl, (.45, .66, 1.), 5); R['fuell'] = licht((-6, -22, 16), (2, 6, 8), 1500, (.55, .66, 1.), 9); nn = netz('nachthimmel', [(-60, 90, -10), (60, 90, -10), (60, 90, 70), (-60, 90, 70)], [(0, 1, 2, 3)], licht_stoff('draussen', (.10, .26, .62), 1.5)[0], False); nn.visible_diffuse = nn.visible_shadow = False; return s, k, R, kl, d
@szene_
def schlitz(b, p):       # von innen: die Klinge sticht durch die Wand und schneidet nach unten, Licht fällt herein
    s, k, R, kl, d = zeltnacht(b, p, .10); D = DA['schlitz']; e = schwert37(1.25); TA = .18; TE = D - .30; d.setze(0); E0 = R['strahl'].data.energy; F0 = R['kante'].data.energy; yw = ZI['y'] + ZI['r']
    def g(t):
        u = z01_(t, TA + .12, TE); z = 20.6 - 17.4 * u ** 1.25; st_ = z_(t, TA - .08, TA + .04); kl(.02 + .62 * z_(t, TA + .2, TE) + .38 * z_(t, TE, D), z if u < 1 else 0., 20.9, t); raus = z_(t, TE + .03, TE + .22); setz_mat(e, (0, yw + 9.3 - 7.4 * st_ + 9 * raus, z + 1.1), (1, 0, 0), (0, -1, -.16)); R['strahl'].data.energy = E0 * .9 * (.02 + .98 * u ** 1.4) * (u > 0); R['kante'].data.energy = F0 * (.25 + .75 * u); kam(k, np.array([3.2 - .6 * t, 22.5 + 1.6 * t, 11.5]) + beben(t, TA, .10), (.2, yw, 12.6 - .8 * u), 26, 24, .09)
    return g
def strebt(t, x, y, d): return steht(t, x, -y, d, .05, (4, 0, 0))
@szene_
def still(b, p):       # Stille. Er steht im Schlitz, vorn das Bett
    s, k, R, kl, d = zeltnacht(b, p, .10); D = DA['still']; yw = ZI['y'] + ZI['r']; d.setze(.0); kl(1., 0.)
    def h(t): P = leise(t, -.4, -(yw - 1.5), 0, 1.5, 1.1, .1, .3); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.7, 10.4, 1.6), r_(-.25, -.60, .76), r_(.3, .5, .8), r_(-1, -.4, -.4))
    v = vlad(h, D, 'kappe', auf=lambda t: 128.); e = schwert37()
    def g(t): v.zeit(t); schwert_setzen(e, v); d.setze(.015 * math.sin(t * 2.4)); kam(k, (BX + 3.0 - .5 * t, -18.5 + .7 * t, 14.0), (.6, 30, 9.6), 25, 40, .09)
    return g
@szene_
def bett(b, p):       # unter der Decke richtet sich jemand auf, über ihm wächst der Schatten
    s, k, R, kl, d = zeltnacht(b, p, .12); D = DA['bett']; kl(1., 0.); TR = w_('bett', 'richtet') - .25; S_ = Schattenform(0, rand=.9, dunkel=.0); v = vlad(lambda t: strebt(t, VX - 3.5, VY + 2.5, 25), D, 'kappe'); e = schwert37()
    def g(t): v.zeit(t); schwert_setzen(e, v); u = float(kv(t, (TR, 0), (TR + .35, .30), (TR + .5, .28), (D + .05, 1.))); d.setze(u, None, 7.4, t); kam(k, (-10.5 + 1.0 * t, -12.5 + 1.2 * t, 12.0 - 1.0 * t), (BX + 2.2, BY + 1, 7.0 + 2.2 * u), 31, 19, .10)
    return g
# ---- die Naht: eine einzige Einstellung, Teil 1 hört darin auf, Teil 2 beginnt darin
NB = [bahn(*[(t, w[j]) for t, w in ((-1., ((-1.3, 13.2, 2.6), (-.30, .90, .10), (.1, -.1, 1))), (.10, ((-.9, 14.6, 2.3), (-.15, .97, -.10), (.1, .1, 1))), (1.05, ((-.35, 17.1, 1.3), (.05, .74, -.67), (0, .67, .74))), (2.55, ((-.32, 17.35, 1.05), (.05, .62, -.78), (0, .78, .62))), (3.10, ((-.32, 17.1, 1.5), (.04, .84, -.54), (0, .54, .84))), (4.10, ((-.28, 16.3, 2.9), (.02, .995, .10), (0, -.10, 1.)))) for w in [w]]) for j in range(3)]
def h_naht(t):
    u = z_(t, 2.9, 4.1); P = steht(t, VX, -VY, VD, .10 + .30 * u, (14 - 2 * z_(t, 0, 1.) + 4 * u, 0, 0), -6 * z_(t, .1, 1.1) + 14 * u, 0); q, r_ = relativ(P); g, d, v = [b_(t) for b_ in NB]; d = ein(d); g = q(*g); d = r_(*d); v = r_(*v); am_stab(P, 'R', g, d, v, r_(-1, -.45, -.25)); am_stab(P, 'L', g + d * ZWEI, d, v, r_(1, -.45, -.25)); return P
@szene_
def naht(b, p):       # das Schwert ist oben und beginnt zu fallen
    s, k, R, kl, d = zeltnacht(b, p, .12); D = DA['naht']; kl(1., 0.); d.setze(1., None, 7.6); v = vlad(h_naht, D, 'kappe', wind=lambda t: (.5 * math.sin(t * 2), 0, -1.2 * z_(t, 2.8, 4.)), auf=lambda t: 138 - 34 * z_(t, 0, 1.), hang=lambda t: 1 - .6 * z_(t, 0, 1.)); e = schwert37(1.12); li = spot((16, -6, 7), (VX, VY, 15), 9000, (1., .74, .48), 34, .6, .6); fl = licht((-9, 6, 22), (VX, VY, 15), 1300, (.6, .75, 1.), 4)
    def g(t): v.zeit(t); schwert_setzen(e, v); d.setze(1. + .02 * math.sin(t * 5), None, 7.6, t); u = t / D; kam(k, (KOPF[0] + 2.6 - .9 * u, KOPF[1] - 10.5 + 1.5 * u, 7.6 - .5 * u), (VX + .8, VY, 16.6 + .9 * z_(t, .1, 1.2)), 25, 18, .05)
    return g
