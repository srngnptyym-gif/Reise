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
    p, r = relativ(P); gi = P['neck01'][1] + P['head'][1]; w_0 = P['wurzel']; R2 = rot((0, 1, 0), w_0[3] + gi); o2 = np.array([w_0[0], 0, w_0[2]]) + r(0, 0, .35); g = o2 + R2 @ np.array([.38, 13.12 - tief, 2.55]); h = p(-2.5, 9.6 - tief, 1.2); return arm(P, 'R', mi(h, g, u), ein(mi(r(0, -1, .3), R2 @ ein((.02, .99, .04)), u)), ein(mi(r(.9, 0, -.2), R2 @ ein((.35, .0, -.93)), u)), r(-1, -1.1, .1), faust_mix(LOCKER, {**ZEIGT, '1': (.5, .7, .6)}, u), (85 * u, 0), 0.)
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
    s, k, L, so = wandbuehne(b, p); D = DA['schleich']; X = lambda t: -4.3 + 1.5 * t
    def h(t): u = z_(t, -.55, .04); P = leise(t + .35, X(0) - .55, 1.0, 38, 1.3, .78, 0, .55); P['head'] = (2 + 3 * math.sin(t * 4), -16 + 3 * math.sin(t * 3), -6 + 3 * math.sin(t * 3.4 + 1)); P['neck01'] = (3, -12, -2); P = psst(P, u, .15 - .10 * math.sin(t * 7)); return P
    v = vlad(h, D, 'turban', wind=lambda t: (-1.4, 0, .4), auf=lambda t: 114.); S_ = Schattenform(WAND['y'] - .75, rand=.30, dunkel=.90)
    def g(t): v.zeit(t); x = X(t); S_.setze(u_dracula(.9 * math.sin(t * 4.5)), (x + 9.3, .1 + .12 * math.sin(t * 9)), 1.02 + .02 * math.sin(t * 2), 1., 0); kam(k, (x + 3.0 - .5 * t, -17.2 + .9 * t, 12.0), (x + 3.7 - .5 * t, 2, 12.4), 26, 18, -.02)
    return g
@szene_
def turban(b, p):       # nah: er rückt den Turban gerade
    s, k, L, so = abendlager(b, p, -.34, n=90); D = DA['turban']
    def h(t):
        P = steht(t, 0, 0, 0, .05, (2, 10 * math.sin(t * 9) * (1 - z_(t, .3, .6)), 6 * (1 - z_(t, .25, .45)))); q_, r = relativ(P); ru = .22 * math.sin(t * 15) * (1 - z_(t, .3, .55))
        for q, v in (('L', 1), ('R', -1)): arm(P, q, q_(v * (1.98 + .9 * z_(t, .5, .8)), 15.55 + ru * v - 1.0 * z_(t, .5, .8), .55), r(-.35 * v, .88, .15), r(-.9 * v, .05, -.1), r(v, -.7, .1), {'1': .15, '2': .18, '3': .2, '4': .22, '5': .25}, None, 5.)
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
    s, k, L, so = wandbuehne(b, p); D = DA['zaehne']; TK = w_('zaehne', 'keine') - .06; S_ = Schattenform(WAND['y'] - .75, rand=.30, dunkel=.92); S_.setze(u_dracula(.3), (4.2, -9.4), 1.5); m = licht_stoff('zahn', (1., .96, .86), 1.5)[0]; Z = []
    for q in (-1, 1): o = netz('zahn', [(-.34, 0, 0), (.34, 0, 0), (.06, 0, -1.55), (.0, -.12, -.2)], [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)], m, False); Z.append((o, q))
    v = vlad(lambda t: steht(t, -4.6, 2, 30, .05, tuple(mi((2, 30, 0), (-10, 92, 0), z_(t, .15, .55)))), D, 'turban')
    def g(t):
        v.zeit(t); S_.setze(u_dracula(.3 + .3 * math.sin(t * 4)), (4.2, -9.4 + .25 * math.sin(t * 3)), 1.5)
        for o, q in Z: d = max(0, t - TK - (.06 if q > 0 else 0)); o.location = (4.2 + q * .72, WAND['y'] - .95, 17.4 + .25 * math.sin(t * 3) - 60 * d * d); o.rotation_euler = (0, q * 5 * d, 0)
        kam(k, (.2, -18 + .7 * t, 15.5), (.9, 6, 15.2), 30, 24, .10)
    return g
@szene_
def plan(b, p):       # er zieht das Schwert unter dem Umhang hervor, hinten das große Zelt
    s, k, L, so = abendlager(b, p, -.36, gasse=17.); D = DA['plan']; TH = w_('plan', 'Heute') - .1
    def h(t):
        P = steht(t, -2.9, 0, 32, .15, tuple(mi((10, 6, 0), (-2, -34, 0), z_(t, TH - .2, TH + .5))), 6, 0); q, r = relativ(P); u = z_(t, .05, 1.35); am_stab(P, 'R', mi(q(-.6, 10.3, 2.4), q(-1.75, 12.9, 3.9), u), ein(mi(r(.72, -.62, -.1), r(-.10, .98, .14), u)), ein(mi(r(.5, .6, .5), r(.75, .1, .65), u)), r(-1, -.5, .1)); return P
    v = vlad(h, D, 'turban', auf=lambda t: 106.); e = schwert37(); V = Volk(KAFTAN[:2], ('steht', 'speer')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'speer', 10, 74, 10), ('k_blau', 'steht', -12, 90, -20), ('k_gruen', 'steht', 12, 120, 30))]; li = spot((-16, -14, 26), (0, 0, 15), 15000, (1, .80, .55), 40, .5); dunst(ABEND['luft'], 130, 800, .7)
    def g(t):
        v.zeit(t); schwert_setzen(e, v)
        if t < TH: kam(k, (1.9 - .8 * t, -14.8 + 1.5 * t, 11.2 + 1.0 * t), (.4, 4, 13.4), 30, 15, .10)
        else: w = (t - TH) / (D - TH); kam(k, (.3 - .9 * w, -10.8 + 1.5 * w, 10.6 + .6 * w), (-2.6 - .2 * w, 2, 15.6 + .3 * w), 31, 10, .06)       # Schnitt: von unten auf Klinge und Gesicht
    return g
def sultanzelt(b, p, bel=-.30): s, k = bau(b, p, bel); himmelsbild(amb=(1., .90, .78), ambst=.62); zeltraum(False, c1='creme', c2='tuerkis', oeffnung=False, teppich=False); kartentisch(); c = kleinstadt(STADT); d = kleinburg(BURG); h = spot((-14, -18, 30), (0, 2, 9), 46000, (1, .84, .6), 70, .9, .9); f = licht((16, 16, 24), (0, 6, 12), 5200, (1., .72, .42), 6); return s, k
def am_stein(P, q, g, v):       # Hand hält eine Figur von oben, g = Kopf der Figur (Bühne)
    return arm(P, q, np.asarray(g, float) + np.array([0, 1.15, 0]) - np.asarray(v, float) * .55, ein(np.asarray(v, float) + [0, -1.3, 0]), ein(np.asarray(v, float) * -.3 + [0, -1, 0]) if False else ein(np.cross(ein(np.asarray(v, float) + [0, -1.3, 0]), np.cross([0, 1, 0], v)) * -1), None, {'1': (.35, .45, .3), '2': .42, '3': .44, '4': .48, '5': .55}, (30, 10), 1.)
@szene_
def sultan(b, p):       # Mehmed setzt seine goldene Figur mitten in die goldene Stadt
    s, k = sultanzelt(b, p); D = DA['sultan']; TK = w_('sultan', 'Konstantinopel') + .12; z = TI['z']; KO = figurstein(.86, True); ziel = np.array([STADT[0], STADT[1] + .1, z + .55 + 2.5]); ab_ = np.array([STADT[0] + 1.6, STADT[1] + 2.4, z + 7.6])
    def pos(t): u = float(kv(t, (TK - .55, 0), (TK, 1))) ** 2; return mi(ab_, ziel, u)
    def h(t):
        v_ = z_(t, TK - .55, TK); P = steht(t, 3.0, -11.9, -4, .05, tuple(mi((2, 0, 0), (12, -4, 0), v_)), 4 + 20 * v_, 0); g = st(pos(t)) + np.array([0, 3.5, 0]); am_stein(P, 'L', g, (-.05, 0, 1)); return arm(P, 'R', (-1.9, TI['z'] + .95, -8.3), ein((-.1, -.15, 1)), (0, -1, 0), (-1, .1, -.3), OFFEN, None, 6.)
    f = SULTAN(h, D, 0., 9.); M_ = [figurstein(.8, False, (.80, .74, .58)) for _ in range(7)]; [setattr(e, 'location', (x, y, z + .5)) for e, (x, y) in zip(M_, ((8.6, 2), (9.6, 4.2), (9.0, 6.6), (7.6, .2), (9.8, -1.0), (6.0, -1.2), (8.2, -2.8)))]
    def g(t): f.zeit(t); KO.location = tuple(pos(t)); d = t - TK; kam(k, np.array([.2 + .5 * t, -11.5 + 1.0 * t, 17.6]) + (beben(d, 0, .30) if d > 0 else 0), (2.9, 9, 13.6), 30, 20, .08)
    return g
@szene_
def land(b, p):       # die goldene Figur schiebt sich auf die kleine Burg mit den roten Dächern zu, hinter ihr alle anderen
    s, k = sultanzelt(b, p, -.32); D = DA['land']; z = TI['z'] + .5; KO = figurstein(1.15, True); r = np.random.default_rng(3); R_ = ein(np.append(BURG - STADT, 0)); q_ = np.array([-R_[1], R_[0], 0]); N_ = [(figurstein(.78, False, (.80, .74, .58)), 2.5 + 1.5 * (i // 7) + r.uniform(-.3, .3), (i % 7 - 3) * 1.3 + r.uniform(-.25, .25)) for i in range(42)]
    def g(t):
        u = weich(z01_(t, .05, D - .15)); c = np.append(BURG, 0) - R_ * (11.5 - 7.4 * u); KO.location = (c[0], c[1], z + .14 * abs(math.sin(t * 16)))
        for i, (e, d, x) in enumerate(N_): p_ = c - R_ * d + q_ * x; e.location = (p_[0], p_[1], z + .14 * abs(math.sin(t * 17 + i)) + (.5 if p_[0] ** 2 > 175 or p_[1] ** 2 > 88 else 0) * 0); e.hide_render = False; zeige(e, abs(p_[0]) < 12.4 and abs(p_[1]) < 8.8)
        kam(k, (-9.6 + .8 * u, -13.2 + .8 * u, z + 5.2), (-4.2, 1.0, z + 2.6), 30, 12, .10)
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
    [obj('mann', N_[a], (x, y, 40 - .010 * x * x + .02), 180 + d) for a, x, y, d in (('w_braun', -7.4, 1.6, 8), ('w_moos', 7.6, 1.2, -10), ('w_grau', -13.6, 3.0, 14), ('w_ocker', 13.8, 2.6, -14))]; dunst(ABEND['luft'], 170, 1000, .75)
    def g(t): v.zeit(t); u = t / D; kam(k, (3.4 - 1.4 * u, -30 - 4 * u, 67 + 5 * u), (0, 30, 45 + 1 * u), 25, 34, .10)
    return g
@szene_
def koenig(b, p):       # roter Handschuh schnippt den goldenen Sultan um, alle anderen kippen mit
    s, k = sultanzelt(b, p, -.32); D = DA['koenig']; TS = w_('koenig', 'kein') - .02; z = TI['z'] + .5; C = np.array([-.8, -1.6, z]); KO = figurstein(1.35, True); KO.location = tuple(C); r = np.random.default_rng(3); N_ = []
    for i in range(36): d = 3.1 + 1.35 * (i // 9) + r.uniform(-.15, .15); a = (i % 9) / 8 * 2.5 + .02 + r.uniform(-.05, .05); x, y = C[0] + d * 1.15 * math.cos(a), C[1] + d * math.sin(a); e = figurstein(.82, False, (.80, .74, .58)); e.location = (x, y, z); N_.append((e, d, a)); zeige(e, abs(x) < 12.4 and abs(y) < 8.8 and math.hypot(x - STADT[0], y - STADT[1]) > 3.4)
    def h(t):
        P = steht(t, -7.6, 11.2, 148, .05, (10, 0, 0), 40, 0); u = z_(t, -.25, TS - .3); k_ = z_(t, TS - .06, TS + .02); ri = ein(np.array([.80, 0, -.60])); g = np.array([C[0], z + 2.9, -C[1]]) - ri * (2.75 - .6 * k_ + 4 * (1 - u)) + np.array([0, .35 + 1.5 * (1 - u), 0]); return arm(P, 'R', g, ein(ri + [0, -.14, 0]), ein((0, -1, -.1)), (-.3, -.8, .6), {'1': (.5, .6, .5), '2': tuple(mi((1.05, 1.0, .6), (.02, .05, .02), k_)), '3': .85, '4': .95, '5': 1.0}, (40, 10), 0.)
    v = vlad(h, D, 'kappe', arm_=9.)
    def fall(e, t, t0, a): d = max(0, t - t0); w = min(1.48, 14 * d * d + .9 * d); w -= .16 * math.exp(-max(0, d - .30) * 9) * abs(math.sin(max(0, d - .30) * 20)); e.rotation_euler = (Matrix.Rotation(w, 3, Vector((-math.sin(a), math.cos(a), 0)))).to_euler()
    def g(t): v.zeit(t); fall(KO, t, TS, math.radians(14)); [fall(e, t, TS + .16 + .06 * (d - 3.1), a) for e, d, a in N_]; kam(k, (.8 + .5 * t, -15.5 + 1.0 * t, z + 8.4), (-2.3, 1.0, z + 2.0), 29, 15, .10)
    return g
# ---- im Lager: an den Wachen vorbei, er grüßt. Zwischen den Leuten steht einer, der nicht dazugehört
SM = (-6.6, 31.)
def wachlager(b, p): s, k, L, so = abendlager(b, p, -.34, n=110, gasse=17.); V = Volk(KAFTAN[:4], ('steht', 'redet')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'redet', -14.5, 40, 50), ('k_ocker', 'steht', 9.5, 40, -20), ('k_lila', 'steht', 13.6, 34, -50), ('k_blau', 'redet', -11.8, 58, 20), ('k_ocker', 'redet', 6, 62, 10), ('k_gruen', 'steht', -5, 72, 0), ('k_lila', 'redet', 12, 76, -30), ('k_blau', 'steht', -16, 27, 75))]; return s, k, L, so
def wache(a, x, y, d, D, blick): 
    P = soldat(a, lambda t: mit_speer(steht(t, x, -y, d, .05, blick(t)), t), D, 1); e = speer(20.); return P, e, lambda t: (P.zeit(t), setattr(e, 'location', (handlage(P)[0][0], -handlage(P)[0][2], .1)))
@szene_
def wachen(b, p):       # er spaziert zwischen zwei Wachen hindurch auf uns zu
    s, k, L, so = wachlager(b, p); D = DA['wachen']; W1, W2 = [wache(a, x, 13., d, D, bl) for a, x, d, bl in (('k_blau', -8.6, 16, lambda t: (-2, 16 - 30 * z_(t, .7, 1.5), 0)), ('k_gruen', 8.2, -16, lambda t: (-2, -14 + 30 * z_(t, .9, 1.7), 0)))]
    def h(t): P = gehen(t, .2, -19.5, 0, .98, 1.95); P['head'] = (-6, 8 * math.sin(t * 2.2), 4 * math.sin(t * 6)); q, r = relativ(P); s_ = math.sin(2 * math.pi * t / .98); arm(P, 'R', q(-2.5, 10.1, 1.2 + 1.5 * s_), r(0, -.9, .3), r(.9, 0, -.2), None, LOCKER); arm(P, 'L', q(2.5, 10.1, 1.2 - 1.5 * s_), r(0, -.9, .3), r(-.9, 0, -.2), None, LOCKER); return P
    v = vlad(h, D, 'turban', wind=lambda t: (.4 * math.sin(t * 6), 0, -2.0), auf=lambda t: 122.); sm = SchattenFigur(lambda t: steht(t, SM[0], -SM[1], 6, .02, (-2, 0, 4), ph=2), D); BL = 1.05; dunst(ABEND['luft'], 110, 800, .78)
    def g(t): v.zeit(t); W1[2](t); W2[2](t); sm.zu(z_(t, BL, BL + .06) - z_(t, BL + .14, BL + .20)); sm.zeit(t); kam(k, (.8, -13.5 - 1.5 * t, 14.0), (0, 16, 13.2), 27, 30, .10)
    return g
@szene_
def tuerkisch(b, p):       # Hand aufs Herz, ein Gruß, die Wache grüßt zurück
    s, k, L, so = wachlager(b, p); D = DA['tuerkisch']; TG = w_('tuerkisch', 'Türkisch'); dunst(ABEND['luft'], 110, 800, .78)
    def h(t): u = z_(t, -.1, .30); P = steht(t, -2.8, 0, 44, .05, tuple(mi((0, 4, 0), (16, 4, 0), z_(t, .15, .45) * (1 - .6 * z_(t, .7, 1.)))), 4 + 7 * z_(t, .15, .45), 0); q, r = relativ(P); return frei(P, 'R', u, q(-.35, 12.55, 2.95), r(.92, .30, .05), r(.1, .05, -1), {'1': .1, '2': .08, '3': .08, '4': .1, '5': .14}, r(-1, -.5, .1), (0, 0, .6), t, 2.)
    v = vlad(h, D, 'turban', auf=lambda t: 136 - 24 * z_(t, -.1, .3)); P = soldat('k_blau', lambda t: mit_speer(steht(t, 4.6, 1.4, -58, .05, (4 + 14 * z_(t, TG, TG + .3), 0, 0), 2 + 6 * z_(t, TG, TG + .3)), t, -3.3), D, 1); e = speer(20.)
    def g(t): v.zeit(t); P.zeit(t); q = handlage(P)[0]; e.location = (q[0], -q[2], .1); kam(k, (.4 - .4 * t, -17.5 + 1. * t, 14.4), (.3, 2, 14.2), 31, 18, .09)
    return g
@szene_
def geisel(b, p):       # er bleibt stehen: sein Schatten wird zu zwei Jungen, Hand in Hand, daneben zwei Wachen
    s, k, L, so = wandbuehne(b, p, -.34); D = DA['geisel']; TB = w_('geisel', 'Mit') - .1; TK = w_('geisel', 'Kind') - .05; y = WAND['y'] - .75; S_ = Schattenform(y, rand=.20, dunkel=.90); S2 = Schattenform(y, rand=.20, dunkel=.90); WA = [Schattenform(y - .02, rand=.16, dunkel=.70) for _ in (0, 1)]
    def h(t): P = steht(t, -9.4, 3.0, 150 - 50 * (1 - z_(t, -.1, .5)), .05, (-10 * z_(t, .2, .9), 0, 3)); return P
    v = vlad(h, D, 'turban', auf=lambda t: 134.); A, B1, B2 = u_dracula(.2), u_kind(13.2, 1, 0., -.35), u_kind(10.2, -1, 0., .95); A2 = A[:, :] * [1, 1]; WU = u_wache()
    def g(t):
        v.zeit(t); u = z_(t, TK, TK + .62); q = np.roll(A, 0, 0) * (1 - u) + passend(A, B1) * u; S_.setze(q, (mi((-2.6,), (-.9,), u)[0], .2 + .25 * math.sin(math.pi * u)), float(mi((1.0,), (1.16,), u)[0])); w = z_(t, TB, TB + .42); S2.setze(B2, (7.2 + 3 * (1 - w), .2), 1.16, w); z = z_(t, TK + .5, TK + 1.0)
        for i, (x, S) in enumerate(zip((-7.2, 14.6), WA)): S.setze(WU * [1 if i else -1, 1], (x + (5 if i else -5) * (1 - z), .2), 1.0, z)
        d = z_(t, TB - .1, TB + .5); kam(k, (.6 + 2.0 * d, -25.5 + 1.8 * t, 12.4), (.6 + 2.6 * d, 8, 12.0 - .6 * d), 27, 28, .09)
    return g
def passend(A, B_):       # Umriss B so durchzählen, dass er beim Verwandeln nicht verdreht
    return min((np.roll(B_, i, 0) for i in range(0, len(B_), 4)), key=lambda Q: ((A - Q * [1.3, 1.5]) ** 2).sum())
def u_wache(): L = [(0, 18.9), (.95, 18.6), (1.05, 16.6), (1.15, 16.2), (1.05, 14.9), (.7, 14.2), (1.9, 13.7), (2.6, 12.6), (2.9, 9.0), (2.45, 8.8), (2.1, 10.8), (1.9, 7), (2.6, .9), (1.2, .5), (.0, .5)]; R_ = [(-1.2, .5), (-2.6, .9), (-1.9, 7), (-2.0, 10.2), (-2.65, 10.9), (-2.70, .2), (-3.25, .2), (-3.25, 19.0), (-3.55, 19.3), (-2.97, 21.2), (-2.40, 19.3), (-2.70, 19.0), (-2.70, 12.4), (-2.2, 13.3), (-1.9, 13.7), (-.7, 14.2), (-1.05, 14.9), (-1.15, 16.2), (-1.05, 16.6), (-.95, 18.6)]; return glaetten(L + R_)
@szene_
def bruder(b, p):       # nur noch der Kleine
    s, k, L, so = wandbuehne(b, p, -.34); D = DA['bruder']; y = WAND['y'] - .75; S_ = Schattenform(y, rand=.20, dunkel=.90); S2 = Schattenform(y, rand=.20, dunkel=.90)
    def g(t): S_.setze(u_kind(13.2, 1, 0., -.35), (-.9, .2), 1.16); S2.setze(u_kind(10.2, -1, 0., .95), (7.2, .2 + .12 * math.sin(t * 3)), 1.16); u = z_(t, 0, .35); kam(k, (4.2 + 2.2 * u, -20 + 6.5 * u + t, 11.6 - 2.6 * u), (4.6 + 2.2 * u, 9, 11.2 - 3.4 * u), 30, 24, .10)
    return g
ZA, ZB = np.array([-3., 92.]), np.array([58., 128.])       # das größte Zelt (falsch) und dahinter das des Sultans
def zweizelte(L, glut=False): a = L.gross(*ZA, 34., 'gold', 'blau', 0, 23., 33.); c = L.gross(*ZB, 30., 'creme', 'tuerkis', -16, 21., 28.); return a, c
@szene_
def groesstes(b, p):       # das größte Zelt von allen
    s, k, L, so = abendlager(b, p, -.34, gross=False, n=10, gasse=44.); D = DA['groesstes']; zweizelte(L); r = np.random.default_rng(6); [L.zelt(x, y, i, r.uniform(-20, 20), r.uniform(.9, 1.1), float(hoehe37(x, y))) for i, (x, y) in enumerate(((-52, 70), (-60, 98), (-50, 128), (46, 76), (-34, 52), (0, 154), (30, 166), (-80, 80), (-78, 130), (98, 120), (-30, 180), (110, 170), (70, 190), (-70, 190)))]; V = Volk(KAFTAN[:3], ('speer', 'steht')); [V.stelle(KAFTAN[i % 3], 'speer', x, y, d) for i, (x, y, d) in enumerate(((-11, 54, -10), (5, 54, 10), (-22, 57, -20), (17, 57, 20)))]
    def h(t): u = z_(t, -.3, .4); P = steht(t, -5.4, 2.5, 180 - 8, .1, (-10, 4, 0)); return P
    v = vlad(h, D, 'turban', wind=lambda t: (.6, 0, 0)); dunst(ABEND['luft'], 120, 800, .75)
    def g(t): v.zeit(t); u = z_(t, 0, D); z = z_(t, .05, .45); kam(k, (1.8 - .6 * u, -25 + 5 * u, 11.5), (-1.5, 92, 12 + 14 * z + 3 * u), 25 + 2 * u, 60, .13)
    return g
# ---- NACHT
def nachtlager(b, p, bel=-.05, n=150, gasse=15., y0=30.): s, k = bau(b, p, bel); so = wetter(NACHT); feld(NACHT); L = Lager(.62, 4.); lagerfeld(L, n=n, gasse=gasse, y0=y0); return s, k, L, so
@szene_
def beben_(b, p):       # Wasser in der Schale zittert, Steinchen hüpfen, hinten hebt die Wache den Kopf
    s, k = bau(b, p, .05); wetter(NACHT); feld(NACHT, weg=0); L = Lager(.62, 4.); [L.zelt(x, y, i, d) for i, (x, y, d) in enumerate(((-17, 36, 25), (15, 44, -25), (0, 74, 0), (-34, 66, 0), (34, 78, 0), (-15, 104, 0), (18, 112, 0)))]; D = DA['beben_']; ho = glatt('fassholz', (.26, .11, .04), .6, .25, .6); mg = metall((.95, .62, .18), .3, name='schalengold'); dreh('trommel', [(.0001, 7.4), (4.9, 7.4), (5.0, 7.2), (5.0, 0), (.0001, 0)], ho, 48, (0, 0, 0)); [dreh('reifen', [(5.02, z), (5.2, z), (5.2, z + .7), (5.02, z + .7)], mg, 48, (0, 0, 0)) for z in (.3, 6.5)]; dreh('schale', [(.0001, 7.5), (1.0, 7.5), (1.1, 7.7), (2.2, 8.3), (2.9, 9.3), (3.0, 9.3), (2.3, 8.15), (1.3, 7.6)][:6] + [(2.75, 9.25), (2.1, 8.45), (.0001, 7.9)], mg, 56, (0, 0, 0)); n, q = 26, 72; A = np.linspace(0, 2 * math.pi, q, False); R_ = np.linspace(.02, 2.62, n); wa = mat('schalenwasser', Base_Color=(.02, .10, .20, 1), Roughness=.04, Specular_IOR_Level=.9, Metallic=.35); o = netz('wasser', [(r * math.cos(a), r * math.sin(a), 9.0) for r in R_ for a in A], [[i * q + j, i * q + (j + 1) % q, (i + 1) * q + (j + 1) % q, (i + 1) * q + j] for i in range(n - 1) for j in range(q)], wa, True); r = np.random.default_rng(2); ST_ = [(dreh('kiesel', [(.0001, 0), (.2, .03), (.26, .14), (.18, .26), (.0001, .3)], glatt('kiesel', (.50, .48, .46), .8), 12, (0, 0, 0)), *(lambda a, d: (d * math.cos(a), d * math.sin(a)))(r.uniform(3.3, 6.1), r.uniform(3.5, 4.5)), r.uniform(0, 6)) for _ in range(7)]
    W = soldat('k_gruen', lambda t: mit_speer(steht(t, -7.6, -22, 24, .05, tuple(mi((34, 0, 6), (-8, -46, 0), z_(t, .65, .95)))), t), D, 1); e = speer(20.); fl = Flamme(1.5, 9000.); S_ = [0.10, .48, .86, 1.16, 1.38]; li = licht((5, -9, 16), (0, 0, 9), 1500, (.55, .72, 1.), 3)
    def g(t):
        W.zeit(t); g0 = handlage(W)[0]; e.location = (g0[0], -g0[2], .1); fl.setze(t, (7.2, 9.5, 8.)); H_ = np.zeros(n); am = sum(math.exp(-max(0, t - a) * 5) * (t > a) * (.5 + .25 * i) for i, a in enumerate(S_)); Z = 9.0 + .10 * am * np.sin(R_ * 7.5 - t * 34) * np.clip(1 - R_ / 3.2, .2, 1); o.data.vertices.foreach_set('co', np.array([(r_ * math.cos(a), r_ * math.sin(a), z) for r_, z in zip(R_, Z) for a in A], np.float32).ravel()); o.data.update()
        for i, (m, x, y, ph) in enumerate(ST_): hu = sum(.42 * (.5 + .2 * j) * max(0, math.sin(math.pi * min(1, (t - a) / .20))) * (t > a) for j, a in enumerate(S_)); m.location = (x + .05 * math.sin(t * 40 + ph) * am, y, 7.42 + hu * (.6 + .4 * math.sin(ph) ** 2)); m.rotation_euler = (hu * 2, hu * 3, ph)
        kam(k, np.array([1.2, -12.2 + .8 * t, 14.2]) + sum(beben(t, a, .10 + .05 * i) for i, a in enumerate(S_)), (0, 1.0, 10.2), 31, 13, .09)
    return g
def reiterhang(b, p, bel=.0): s, k = bau(b, p, bel); so = wetter(NACHT); return s, k, so
@szene_
def reiter(b, p):       # Reiter mit Fackeln kommen über den Hügel
    s, k, so = reiterhang(b, p, .08); D = DA['reiter']; h_ = lambda x, y: 11 * math.exp(-((y - 62) / 34) ** 2) + .5 * math.sin(x * .09); g_ = 60; X, Y = np.meshgrid(np.linspace(-160, 160, g_), np.linspace(-60, 220, g_)); Z = 11 * np.exp(-((Y - 62) / 34) ** 2) + .5 * np.sin(X * .09); netz('hang', np.stack([X, Y, Z], -1).reshape(-1, 3), [[j * g_ + i, j * g_ + i + 1, (j + 1) * g_ + i + 1, (j + 1) * g_ + i] for j in range(g_ - 1) for i in range(g_ - 1)], glatt('hang', NACHT['boden'], .95, .25, .08)); R = Reiterei(); r = np.random.default_rng(5); O = []
    for i in range(60): x = -62 + (i % 15) * 9.5 + r.uniform(-2.5, 2.5) - 10 * (i // 15); y = 30 + 19 * (i // 15) + .30 * (i % 15) * 4 + r.uniform(-4, 4); O.append((R.neu(i % 3), x, y, r.uniform(0, 1), r.uniform(.94, 1.06)))
    fu = Funken(60, 1.5); li = [punkt((0, 0, 0), 9000, (1, .5, .16), 1.) for _ in range(6)]; licht((-20, -40, 40), (0, 30, 12), 30000, (.55, .72, 1.), 14); dunst(NACHT['luft'], 90, 420, .7)
    def g(t):
        for i, (o, x, y, ph, v) in enumerate(O): xx = x + 56 * v * t; yy = y - 22 * v * t; c = R.setze(o, t, xx, yy, h_(xx, yy), 68, ph); fu.setze(i, c, t); i % 3 == 1 and i < 18 and setattr(li[i // 3], 'location', tuple(c + [0, -1, 1]))
        kam(k, np.array([4, -42, 9.5]) + zittern(t, .10), (0, 30, 17.5), 26, 70, .10)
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
    def h(t): P = zu_pferd(t, -.5, 0, 58, (-8, -26, 0)); q, r = relativ(P); g = q(-2.5, 18.5 + .4 * math.sin(t * 12), 1.9); return am_stab(P, 'R', g, r(-.10, .90, .42), r(.2, -.3, 1), r(-1, -.4, -.3))
    v = vlad(h, D, 'kappe', wind=lambda t: (-9.0, 2.6 + .8 * math.sin(t * 7), -4.6), auf=lambda t: 112., hang=lambda t: .15, saum_=9.0); e = schwert37(1.05); R = Reiterei(('w_braun', 'w_grau'), ('braun', 'fuchs'), (0, 1)); r = np.random.default_rng(3); O = [(R.neu(i % 2), x, y, r.uniform(0, 1)) for i, (x, y) in enumerate(((-20, 16), (-8, 30), (-34, 28), (14, 34), (-22, 44), (2, 52), (26, 50), (-44, 46), (-14, 66), (14, 70), (38, 68), (-36, 74)))]; fu = Funken(12, 1.5); L_ = [punkt((0, 0, 0), 9000, (1, .5, .16), 1.) for _ in range(3)]; licht((10, -24, 20), (0, 0, 14), 7000, (1., .62, .34), 6); dunst(NACHT['luft'], 90, 420, .7)
    def g(t):
        v.zeit(t); ro.setze(t, -.5, 0, 0, 58); schwert_setzen(e, v)
        for i, (o, x, y, ph) in enumerate(O): c = R.setze(o, t, x + 1.2 * math.sin(t * 3 + i), y + 2 * math.sin(t * 2 + i * 2), 0, 58, ph); fu.setze(i, c, t); i < 3 and setattr(L_[i], 'location', tuple(c + [0, -1, 1]))
        kam(k, np.array([7.5 - 2.0 * t, -29 + 4.0 * t, 10.0]) + zittern(t, .12), (2.2, 2, 16.6), 27, 30, .10)
    return g
@szene_
def ritt(b, p):       # hinter ihm her durch die Gasse auf das eine Zelt zu
    s, k = bau(b, p, .02); wetter(NACHT); feld(NACHT); D = DA['ritt']; L = Lager(.62, 4.); r = np.random.default_rng(7); [L.zelt(q * (23 + r.uniform(0, 3)), y, i + (q > 0) * 3, q * -75, 1.05) for q in (-1, 1) for i, y in enumerate(np.arange(-20, 200, 21.))]; [L.zelt(r.uniform(44, 150) * (1 if i % 2 else -1), r.uniform(0, 420), i, r.uniform(-30, 30), 1.2) for i in range(46)]; L.gross(0, 250, 30., 'gold', 'blau', 0, 20, 27); ro = Ross(); Y = lambda t: 4 + 62 * t
    def h(t): P = zu_pferd(t, 0, Y(t), 180, (-10, 6, 0), 16); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.9, 16.6, 1.0), r_(-.45, .62, .62), r_(.2, -.6, .7), r_(-1, -.4, -.3))
    v = vlad(h, D, 'kappe', wind=lambda t: (1.6 * math.sin(t * 5), 5.0 + .8 * math.sin(t * 8), 9.0), auf=lambda t: 116., hang=lambda t: .15, saum_=9.0); e = schwert37(); F_ = Rennt37(KAFTAN[:4], fackel=(0, 2)); O = [(F_.neu(KAFTAN[i % 4]), KAFTAN[i % 4], x, y, d, sp, t0) for i, (x, y, d, sp, t0) in enumerate(((-15, 46, 60, 16, .0), (15, 62, -70, 15, .1), (-16, 84, 40, 14, .3), (16, 100, -50, 15, .5), (-15, 118, 60, 15, .8), (15, 138, -60, 15, .9)))]; Fl = [Flamme(1.6, 12000.) for _ in range(6)]; [f.setze(0, (q * 12.5, y, 9)) for f, (q, y) in zip(Fl, ((-1, 30), (1, 52), (-1, 76), (1, 98), (-1, 124), (1, 150)))]; [dreh('mast', [(.0001, 0), (.35, 0), (.30, 9), (.8, 9.4), (.7, 9.8), (.0001, 9.6)], glatt('mastholz', (.16, .07, .03), .8), 12, (q * 12.5, y, 0)) for q, y in ((-1, 30), (1, 52), (-1, 76), (1, 98), (-1, 124), (1, 150))]; dunst(NACHT['luft'], 130, 620, .65)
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
        y = Y(t + .1); kam(k, np.array([1.6, y - 20 + 3 * t, 11.5]) + zittern(t, .14), (0, y + 2, 13.0), 28, 20, .04)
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
def zeltnacht(b, p, bel=.08, strahl=1., amb=.80, decke=True):
    s, k = bau(b, p, bel); himmelsbild(amb=(.46, .62, 1.), ambst=amb); R = zeltraum(); kl = schlitzklappen(R); bett37(BX, BY, 180); d = Decke37(BX, BY, None, 180) if decke else None
    R['strahl'] = spot((-1.5, 120, 32), (2.0, 4, 5), 2300000 * strahl, (.66, .82, 1.), 16, .8, .5); R['kante'] = licht((-20, 34, 24), (0, 10, 12), 7000 * strahl, (.50, .70, 1.), 5); R['fuell'] = licht((-8, -22, 20), (2, 6, 8), 3800, (.62, .72, 1.), 9); nn = netz('nachthimmel', [(-60, 90, -10), (60, 90, -10), (60, 90, 70), (-60, 90, 70)], [(0, 1, 2, 3)], licht_stoff('draussen', (.30, .55, 1.), 2.4)[0], False); nn.visible_diffuse = nn.visible_shadow = False; return s, k, R, kl, d
@szene_
def schlitz(b, p):       # von innen: die Klinge sticht durch die Wand und schneidet nach unten, Licht fällt herein
    s, k, R, kl, d = zeltnacht(b, p, .10); D = DA['schlitz']; e = schwert37(1.25); TA = .18; TE = D - .30; d.setze(0); E0 = R['strahl'].data.energy; F0 = R['kante'].data.energy; yw = ZI['y'] + ZI['r']
    def g(t):
        u = z01_(t, TA + .12, TE); z = 20.6 - 17.4 * u ** 1.25; st_ = z_(t, TA - .08, TA + .04); kl(.02 + .40 * z_(t, TA + .2, TE) + .58 * z_(t, TE - .05, D), z if u < 1 else 0., 20.9, t); raus = z_(t, TE + .03, TE + .22); setz_mat(e, (0, yw + 9.3 - 7.4 * st_ + 9 * raus, z + 1.1), (1, 0, 0), (0, -1, -.16)); R['strahl'].data.energy = E0 * .9 * (.02 + .98 * u ** 1.4) * (u > 0); R['kante'].data.energy = F0 * (.25 + .75 * u); kam(k, np.array([3.2 - .6 * t, 22.5 + 1.6 * t, 11.5]) + beben(t, TA, .10), (.2, yw, 12.6 - .8 * u), 26, 24, .09)
    return g
def strebt(t, x, y, d): return steht(t, x, -y, d, .05, (4, 0, 0))
@szene_
def still(b, p):       # Stille. Er steht im Schlitz, vorn das Bett
    s, k, R, kl, d = zeltnacht(b, p, .10); D = DA['still']; yw = ZI['y'] + ZI['r']; d.setze(.0); kl(1., 0.); ge = Gestalt(BX + 4.4, BY)
    def h(t): P = leise(t, -.4, -(yw - 9), 0, 1.5, 1.1, .1, .3); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.7, 10.4, 1.6), r_(-.25, -.60, .76), r_(.3, .5, .8), r_(-1, -.4, -.4))
    v = vlad(h, D, 'kappe', auf=lambda t: 128.); e = schwert37()
    def g(t): v.zeit(t); schwert_setzen(e, v); ge.setze(.02 + .012 * math.sin(t * 2.4)); kam(k, (BX + 3.4 - .5 * t, -19.5 + .9 * t, 13.5), (.9, 30, 10.4), 32, 40, .09)
    return g
@szene_
def bett(b, p):       # unter der Decke richtet sich jemand auf, hinten steht er
    s, k, R, kl, d = zeltnacht(b, p, .12); D = DA['bett']; kl(1., 0.); d.setze(0); ge = Gestalt(BX + 4.4, BY); TR = w_('bett', 'richtet') - .25
    def h(t): P = steht(t, VX - 2.6, -(VY + 3.5), 32, .05, (4, 0, 0)); q, r_ = relativ(P); return am_stab(P, 'R', q(-2.7, 10.6, 1.6), r_(-.30, -.50, .80), r_(.3, .5, .8), r_(-1, -.4, -.4))
    v = vlad(h, D, 'kappe'); e = schwert37()
    def g(t): v.zeit(t); schwert_setzen(e, v); u = float(kv(t, (TR, .03), (TR + .40, .34), (TR + .55, .32), (D - .1, 1.))); ge.setze(u, t, .3); kam(k, (-3.4 + .8 * t, -17.5 + 1.4 * t, 11.6 - .6 * t), (2.9 + .3 * t, 8, 9.9), 27, 24, .10)
    return g
# ---- die Naht: eine einzige Einstellung, Teil 1 hört darin auf, Teil 2 beginnt darin
NB = [bahn(*[(t, w[j]) for t, w in ((-1., ((-1.3, 13.2, 2.6), (-.30, .90, .10), (.1, -.1, 1))), (.10, ((-1.0, 16.0, 2.3), (-.22, .96, .10), (.1, 0, 1))), (1.05, ((-.15, 18.5, 1.5), (.24, .96, .06), (0, 0, 1))), (2.55, ((-.10, 18.7, 1.1), (.26, .94, -.18), (0, .18, .98))), (3.05, ((-.10, 18.6, 1.3), (.24, .96, -.12), (0, .12, .99))), (4.00, ((-.20, 16.4, 3.7), (.05, .62, .78), (0, -.78, .62))), (4.6, ((-.25, 13.6, 4.2), (.0, -.03, 1.), (0, -1, -.03)))) for w in [w]]) for j in range(3)]
def h_naht(t):
    u = z_(t, 2.9, 4.1); P = steht(t, VX, -VY, VD, .10 + .30 * u, (14 - 2 * z_(t, 0, 1.) + 4 * u, 0, 0), -6 * z_(t, .1, 1.1) + 14 * u, 0); q, r_ = relativ(P); g, d, v = [b_(t) for b_ in NB]; d = ein(d); g = q(*g); d = r_(*d); v = r_(*v); am_stab(P, 'R', g, d, v, r_(-1, -.45, -.25)); am_stab(P, 'L', g + d * ZWEI, d, v, r_(1, -.45, -.25)); return P
@szene_
def naht(b, p):       # das Schwert ist oben und beginnt zu fallen
    s, k, R, kl, d = zeltnacht(b, p, .12); D = DA['naht']; kl(1., 0.); d.setze(0); ge = Gestalt(BX + 4.4, BY); v = vlad(h_naht, max(D, 4.), 'kappe', arm_=5.4, wind=lambda t: (.5 * math.sin(t * 2), 0, -1.2 * z_(t, 2.8, 4.)), auf=lambda t: 138 - 34 * z_(t, 0, 1.), hang=lambda t: 1 - .6 * z_(t, 0, 1.)); e = schwert37(1.12); li = spot((18, -12, 10), (VX, VY, 16), 26000, (1., .78, .54), 30, .6, .6); fl = licht((-12, 4, 24), (VX, VY, 16), 2600, (.6, .78, 1.), 4)
    def g(t): v.zeit(t); schwert_setzen(e, v); rolle(e, 78); ge.setze(1., t, .5 * z_(t, .2, 1.)); u = t / D; w = float(weich(z01_(t, -.3, 3.6))); kam(k, (9.2 - 2.6 * w, -8.2 + 5.4 * w, 8.4 - 2.2 * w), (2.7 - 1.0 * w, VY, 15.4 + 2.7 * w), 24 + 1.5 * w, 20, .03); k.rotation_euler.rotate_axis('Z', math.radians(4.5 * w - 1.5))
    return g
@szene_
def warte(b, p):       # Schluss von Teil 1: nah an Dracula, das Schwert zittert, im letzten Augenblick saust es los
    s, k, R, kl, d = zeltnacht(b, p, .12); D = DA['warte']; kl(1., 0.); d.setze(0); ge = Gestalt(BX + 4.4, BY); TF = D - .40; tau = lambda t: 2.05 + .10 * t + .07 * math.sin(t * 23) * z_(t, .3, 1.6) if t < TF else 2.05 + .10 * TF + 1.95 * ((t - TF) / .40) ** 1.6
    v = vlad(lambda t: h_naht(tau(t)), D, 'kappe', arm_=5.4, wind=lambda t: (.5 * math.sin(t * 2), 0, -.3), auf=lambda t: 104., hang=lambda t: .4); e = schwert37(1.12); spot((18, -12, 10), (VX, VY, 16), 26000, (1., .78, .54), 30, .6, .6); licht((-12, 4, 24), (VX, VY, 16), 2600, (.6, .78, 1.), 4)
    def g(t): v.zeit(t); schwert_setzen(e, v); rolle(e, 78 - 16 * z_(t, .25, 1.0)); ge.setze(1., t, .5); u = t / D; kam(k, np.array([5.6 - 1.5 * u, 3.3 - .2 * u, 12.3 + 1.2 * u]), (.9, VY, 17.6), 29 + 6 * u, 12, .13); k.rotation_euler.rotate_axis('Z', math.radians(-2.5 + 4 * u))
    return g
# ================= TEIL 2 =================
@szene_
def naht2(b, p):       # dieselbe Einstellung wie naht, ab Bild 30: Teil 2 beginnt noch einmal mit „Ein einziger Schlag“. Die Bilder können aus roh/naht kopiert werden
    f = naht(b, p); return lambda t: f(t + 30 / 24)
@szene_
def haelt(b, p):       # von der Seite: die Klinge fällt und bleibt eine Handbreit über dem Kopf stehen
    s, k, R, kl, d = zeltnacht(b, p, .12); D = DA['haelt']; kl(1., 0.); d.setze(0); ge = Gestalt(BX + 4.4, BY); TS = .30
    def h(t): P = h_naht(min(3.98 + t * 2.1, 4.6)); w = P['wurzel']; P['wurzel'] = (w[0], w[1] - .25 * z_(t, .1, TS), w[2], w[3]); q, r_ = relativ(P); z = .10 * math.exp(-max(0, t - TS) * 5) * math.sin(t * 60) * (t > TS); g, dd, v_ = [b_(min(3.98 + t * 2.1, 4.6)) for b_ in NB]; dd = r_(*ein(np.array(dd) + [0, z, 0])); g = q(*(np.array(g) + [0, .25 * z_(t, .1, TS), 0])); am_stab(P, 'R', g, dd, r_(*v_), r_(-1, -.45, -.25)); am_stab(P, 'L', g + dd * ZWEI, dd, r_(*v_), r_(1, -.45, -.25)); return P
    v = vlad(h, D, 'kappe', arm_=5.4, wind=lambda t: (-.4, 0, 1.8 * math.exp(-t * 2.5)), auf=lambda t: 112., hang=lambda t: .6); e = schwert37(1.12); spot((-20, -16, 20), (2, 8, 12), 22000, (1., .80, .58), 44, .8, .6)
    def g(t): v.zeit(t); schwert_setzen(e, v); ge.setze(1., t, 1.2 * z_(t, TS - .05, TS + .05), 1.1 * z_(t, .05, TS)); u = z_(t, TS, D); kam(k, np.array([-12.5 + 2.2 * u, -12.5 + 1.8 * u, 12.4]) + beben(t, TS, .22), (3.5 + .6 * u, 7.6 - .8 * u, 12.0), 27 + 4 * u, 24, .09)
    return g
def im_bett(t, dreh=-112., kopf=(0, 0, 0), vor=-4.):       # sitzt im Bett, Beine unter der Decke
    P = rumpf(t, vor, 0, 0, kopf); P['ort'] = (BX + 4.0, 0, -BY, dreh); P['wurzel'] = (BX + 4.0, -5.0, -BY, dreh); P.update(armL=haengt(1, t), armR=haengt(-1, t, 1), faustL=LOCKER, faustR=LOCKER, daumenL=(0, 0), daumenR=(0, 0), spreizL=2.5, spreizR=2.5)
    for q, v in (('L', 1), ('R', -1)): P['bein' + q] = dict(ziel=(v * .9, 9.3, 7.2), pol=(v * .1, 1, .2), fuss=(-60, 0, 0))
    return P
def wesirbett(D, h): W = WESIR(h, D); [setattr(x, 'hide_render', True) for x in W.obj if x.name.startswith(('hose', 'schuh', 'schoss'))]; return W
@szene_
def licht_(b, p):       # Fackelschein fällt aufs Bett: ein alter Mann mit grauem Bart
    s, k, R, kl, d = zeltnacht(b, p, -.02); D = DA['licht_']; kl(1., 0.); d.setze(0, -2.3); TL = w_('licht_', 'Licht') - .10
    def h(t):
        u = z_(t, TL - .05, TL + .30); P = im_bett(t, -118, tuple(mi((6, 10, 0), (-6, -14, 0), u)), -4 - 6 * u); q, r_ = relativ(P); z = .12 * math.sin(t * 31) * (1 - .6 * z_(t, 1.2, 2.))
        for w, v_ in (('L', 1), ('R', -1)): arm(P, w, q(v_ * (2.0 + 1.25 * u) + z, 6.6 + 3.0 * u, 2.4 + .3 * u), r_(-.10 * v_, .96, .12), r_(-.25 * v_, .05, 1), r_(v_, -.7, -.1), OFFEN, None, 8.)
        return P
    W = wesirbett(D, h); e = schwert37(1.05); wa = spot((-9, 40, 20), (BX + 4, BY, 9), 0., (1., .70, .36), 30, .7, .5); E_ = {n: R[n].data.energy for n in ('strahl', 'kante', 'fuell')}; zu = licht((2, 16, 24), (BX + 4, BY, 10), 0., (1., .76, .48), 4)
    def g(t): W.zeit(t); u = z_(t, TL, TL + .35); [setattr(R[n].data, 'energy', E_[n] * (.30 + .70 * u)) for n in E_]; wa.data.energy = 60000 * u; zu.data.energy = 2300 * u; s.world.node_tree.nodes['Background'].inputs[1].default_value = 1.; z = z_(t, 1.2, 1.7); setz_mat(e, (-4.6 - .8 * z + .04 * math.sin(t * 9), 13.2, 11.0), (0, 0, 1), (9.6, -8.4, -.9 + .1 * math.sin(t * 7))); kam(k, (-2.6 + 1.6 * z + .3 * t, 15.6 - 2.0 * z, 14.6 - .6 * z), (BX + 3.5 + .3 * z, BY + .2, 9.9 + .9 * z), 31 + 7 * z, 14, .10)
    return g
@szene_
def dreissig(b, p):       # so sieht der Sultan aus: dreißig, schwarzer Bart
    s, k = sultanzelt(b, p, -.28); D = DA['dreissig']; f = SULTAN(lambda t: steht(t, 0, -12.6, 180 - 180 * z_(t, -.35, .22), .05, tuple(kv(t, (.1, (-4, 0, 0)), (.5, (-8, 8, 0)), (1.2, (-6, -6, 0)))), -4), D)
    def g(t): f.zeit(t); u = t / D; kam(k, (.6 - .5 * u, -5.5 + 1.8 * u, 15.9), (0, 12.6, 14.6), 33, 16, .09)
    return g
@szene_
def falsch(b, p):       # Kamera steigt aus dem Lager auf: daneben steht noch ein Zelt, davor der Sultan
    s, k = bau(b, p, -.05); wetter(NACHT); feld(NACHT, weg=0); D = DA['falsch']; L = Lager(.62, 4.); zweizelte(L); r = np.random.default_rng(6); [L.zelt(x, y, i, r.uniform(-20, 20), r.uniform(.9, 1.1), float(hoehe37(x, y))) for i, (x, y) in enumerate(((-52, 70), (-60, 98), (-50, 128), (-34, 50), (0, 154), (18, 160), (-80, 80), (-78, 130), (112, 120), (-30, 180), (110, 170), (80, 190), (-70, 190), (96, 90), (40, 200), (0, 200), (-100, 160), (130, 150)))]
    f = SULTAN(lambda t: steht(t, 0, 0, 0, .05, (-4, 0, 0)), 0); me = frieren(f, 'sultan_klein', 0); weg_damit(f); obj('sultan', me, (48.0, 90, 0), -10, 1.8); V = Volk(KAFTAN[:2], ('fackel',)); P_ = ((38, 90, 10), (59, 92, -20), (-12, 54, 0), (8, 55, 10)); [V.stelle(KAFTAN[i % 2], 'fackel', x, y, d, 1.15) for i, (x, y, d) in enumerate(P_)]; fu = Funken(4, 1.4); [punkt((x - 2.4, y - 2, 24), 9000, (1, .5, .16), 1.) for x, y, d in P_]; dunst(NACHT['luft'], 150, 700, .6)
    def g(t): [fu.setze(i, (x - 2.9, y - 2.0, 24.2), t) for i, (x, y, d) in enumerate(P_)]; u = float(weich(z01_(t, .0, .62))); n = float(weich(z01_(t, .34, 1.05))); q = mi((-3, -14, 15), (30, -18, 30), u); kam(k, mi(q, (41, 22, 25), n), mi((-3, 92, 28), mi((31, 104, 19), (40, 100, 17.5), n), u), 25 + 2 * n, 120, .12)
    return g
@szene_
def minister(b, p):       # der alte Mann winkt vorsichtig
    s, k, R, kl, d = zeltnacht(b, p, .0); D = DA['minister']; kl(1., 0.); d.setze(0, -2.3)
    def h(t): P = im_bett(t, -124, (4, -12 + 4 * math.sin(t * 3), 6), 2); q, r_ = relativ(P); w = math.sin(t * 19); arm(P, 'L', q(2.5 + .35 * w, 10.6, 2.4), r_(.30 * w, .95, .05), r_(-.1, 0, 1), r_(1, -.7, -.1), OFFEN, None, 7.); return arm(P, 'R', q(-1.0, 6.4, 2.6), r_(.9, .2, .1), r_(0, -.2, -1), r_(-1, -.5, .2), ZU37, (30, 10), 0.)
    W = wesirbett(D, h); spot((-9, 40, 20), (BX + 4, BY, 9), 60000, (1., .70, .36), 30, .7, .5); licht((2, 16, 24), (BX + 4, BY, 10), 2300, (1., .76, .48), 4)
    def g(t): W.zeit(t); kam(k, (-.2 + .5 * t, 12.6 - .8 * t, 13.2), (BX + 3.9, BY, 10.9), 36, 12, .10)
    return g
@szene_
def wach(b, p):       # von oben: alle Zelte gehen an, Fackeln laufen von allen Seiten zusammen
    s, k = bau(b, p, .0); wetter(NACHT); feld(NACHT, weg=0); D = DA['wach']; L = Lager(.62, 4.); L.gross(0, 60, 34., 'gold', 'blau', 0, 23., 33.); r = np.random.default_rng(9); P_ = []
    while len(P_) < 120:
        y = -30 + 420 * r.random(); x = r.uniform(-1, 1) * (70 + y * .42)
        if (x ** 2 + (y - 60) ** 2) < 62 ** 2 or any((x - a) ** 2 + (y - c) ** 2 < 23 ** 2 for a, c in P_): continue
        P_.append((x, y)); L.zelt(x, y, r.integers(6), r.uniform(-40, 40), r.uniform(.9, 1.2), float(hoehe37(x, y)))
    M_ = [(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value) for m in (*L.S.values(), L.mt)]; F_ = Rennt37(KAFTAN[:3], fackel=(0, 1, 2)); N_ = 64; fu = Funken(N_, 2.0); O = []
    for i in range(N_): w = 2 * math.pi * (i + r.uniform(-.3, .3)) / N_ * 5.0; d = r.uniform(95, 250); O.append((F_.neu(KAFTAN[i % 3]), KAFTAN[i % 3], w, d, r.uniform(46, 64), r.uniform(0, 1)))
    gl = [punkt((48 * math.cos(w), 60 + 48 * math.sin(w), 9), 0., (1, .5, .16), 2.) for w in np.linspace(0, 2 * math.pi, 7, False)]; v = vlad(lambda t: steht(t, 0, -18, 30 - 60 * t, .1, (0, 30 * math.sin(t * 4), 0)), D, 'kappe'); e = schwert37(); dunst(NACHT['luft'], 190, 800, .55)
    def g(t):
        u = z_(t, -.1, .7); [setattr(i, 'default_value', v_ * (.12 + .88 * u)) for i, v_ in M_]; v.zeit(t); schwert_setzen(e, v)
        for i, (o, a, w, d, sp, ph) in enumerate(O): q = max(44 + 6 * (i % 3), d - sp * (t + .4)); x, y = q * math.cos(w), 60 + q * math.sin(w); dr = math.degrees(math.atan2(-x, y - 60)); F_.setze(o, a, t, x, y, dr, ph); z = float(hoehe37(x, y)); fu.setze(i, (x, y, z + 20.5), t)
        [setattr(l.data, 'energy', 16000 * z_(t, .5, 1.2)) for l in gl]; kam(k, (6 * math.sin(t), -62 + 10 * t, 128 - 16 * t), (0, 52, 4), 27, 130, .07)
    return g
@szene_
def flucht(b, p):       # er reitet davon, Pfeile schlagen neben ihm ein
    s, k, so = reiterhang(b, p, .06); D = DA['flucht']; feld(NACHT, weg=0); ro = Ross(); TG = w_('flucht', 'Gerade') - .12; X = lambda t: -6 + 7 * t
    def h(t): du = puls(t, TG - .1, TG + .05, TG + .45, TG + .8); P = zu_pferd(t, 0, 0, 62, (4 + 14 * du, 40 * puls(t, .2, .45, .75, 1.) - 20, 0), 18 + 16 * du); return P
    v = vlad(h, D, 'kappe', wind=lambda t: (-9.5, 2.8 + .8 * math.sin(t * 7), -4.2), auf=lambda t: 112., hang=lambda t: .15, saum_=9.0); F_ = Rennt37(KAFTAN[:4], fackel=(0, 1, 2, 3)); r = np.random.default_rng(4); O = [(F_.neu(KAFTAN[i % 4]), KAFTAN[i % 4], -46 + 7.2 * (i % 13) + r.uniform(-2, 2), 48 + 15 * (i // 13) + r.uniform(-4, 4), r.uniform(0, 1)) for i in range(39)]; fu = Funken(39, 1.6); L_ = [punkt((0, 0, 0), 9000, (1, .5, .16), 1.) for _ in range(5)]; ho = glatt('pfeilholz', (.45, .30, .14), .6); fe = glatt('pfeilfeder', (.86, .84, .78), .9); PF = []
    for i, (x, y, t0) in enumerate(((7.5, -9, .20), (-7.5, -11, .55), (11.0, 4, .80), (4.2, -13.5, TG + .06), (-2.5, -14, TG + .30), (9.5, -7, TG + .52), (-9, -4, 1.0))): e = leer('pfeil', dreh('schaft', [(.0001, 0), (.11, 0), (.11, 7.2), (.0001, 7.2)], ho, 8), *[quader((0, 0, 6.4), (.9 if j else .05, .05 if j else .9, 1.4), fe, .0) for j in (0, 1)]); PF.append((e, x, y, t0))
    vo = licht((10, -24, 22), (0, 0, 14), 8000, (1., .66, .38), 6); dunst(NACHT['luft'], 90, 420, .7)
    def g(t):
        v.zeit(t); ro.setze(t, 0, 0, 0, 62)
        for i, (o, a, x, y, ph) in enumerate(O): yy = y - 7 * t; xx = x - 3 * t; F_.setze(o, a, t, xx, yy, 14, ph, 0.); fu.setze(i, (xx - 2.3, yy - 2.4, 20.2), t); i < 5 and setattr(L_[i], 'location', (xx * 1.6, yy - 4, 20))
        for e, x, y, t0 in PF: d = t - t0; zx = x - 52 * 0 ; f = max(0, -d) * 190; w = .5 * math.exp(-max(0, d) * 9) * math.sin(max(0, d) * 70); dr = Vector((.10, .72, .68)); e.location = Vector((x - 62 * max(0, d) * .55, y, -.9)) + dr * f; e.rotation_euler = dr.to_track_quat('Z', 'Y').to_euler(); e.rotation_euler.x += .12 * w; zeige(e, f < 60)
        u = z_(t, TG - .1, TG + .1); kam(k, np.array([5.5 - 1.5 * t, -30 + 3.0 * t + 3 * u, 10.5]) + zittern(t, .12) + sum(beben(t, q_[3], .12) for q_ in PF), (3.6, 2, 15.6), 25 + 2 * u, 30, .10)
    return g
def marsch(t, i): P = gehen(t, 0, 0, 0, 1.06, 1.75); w = P['wurzel']; P['wurzel'] = (0, w[1], 0, 0); P['ort'] = (0, 0, 0, 0); a = 1.75; F = [(lambda q: (a - 2 * a * q / .6, 0.) if q < .6 else (-a + 2 * a * float(weich((q - .6) / .4)), .95 * math.sin(math.pi * (q - .6) / .4)))((t / 1.06 + o) % 1) for o in (0., .5)]; beine(P, (.62, F[0][0]), (-.62, F[1][0]), F[0][1], F[1][1], 6); return mit_speer(P, t, -2.75, 12.2, 1.6) if i % 2 == 0 else P
@szene_
def zug(b, p):       # der Sultan reitet im Morgenlicht, neben ihm sein Heer
    s, k = bau(b, p, -.30); wetter(MORGEN); feld(MORGEN); D = DA['zug']; ro = Ross('schimmel', .36, .38, 12); GE = Schleife(KAFTAN[:4], marsch, 1.06, n=12, ding=lambda i: speer(20.) if i % 2 == 0 else leer('leer_')); T_ = 1.0
    f = SULTAN(lambda t: (lambda P: (P, P.__setitem__('head', (-6, -24 + 10 * t, 0)))[0])(reitet(t, 0, 0, 0, 58, 2, (-4, -18, 0), T_, .25)), D); f.um.w = lambda t: (-2.2, .4, -1.2); f.um.auf = lambda t: 118.; f.um.hang = lambda t: .3; f.um.saum = 8.; r = np.random.default_rng(2); O = [(GE.neu(KAFTAN[i % 4]), KAFTAN[i % 4], -26 + 7.6 * (i % 9) + r.uniform(-.6, .6), 13 + 8.5 * (i // 9), (i * .37) % 1) for i in range(36)]; dunst(MORGEN['luft'], 50, 330, .88)
    def g(t):
        f.zeit(t); ro.setze(t, 0, 0, 0, 58, T_)
        for o, a, x, y, ph in O: GE.setze(o, a, t, x + 2.2 * t, y - 1.4 * t, 58, ph, 0.)
        kam(k, (7.0 - 2.5 * t, -28 + 1.5 * t, 11.5), (3.0, 3, 15.4), 25, 30, .10)
    return g
SM2 = (-6.3, 13.)
@szene_
def tor_(b, p):       # das Tor steht offen, drinnen niemand
    s, k = bau(b, p, -.32); wetter(MORGEN); feld(MORGEN); D = DA['tor_']; F, M = stadttor(MORGEN); gassehinten(M); V = Volk(KAFTAN[:4], ('steht', 'speer')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'speer', -8.4, 6, 172), ('k_ocker', 'steht', -12.6, 10, 196), ('k_blau', 'speer', 10.6, 5, 186), ('k_lila', 'steht', 14.2, 9.5, 170), ('k_gruen', 'steht', -16.5, 4, 176))]; f = SULTAN(lambda t: steht(t, -1.2, -4.5, 180, .05, (-4, 26 * puls(t, .35, .6, .85, 1.1) - 20 * puls(t, 1.1, 1.3, 1.6, 1.8), 0)), D); sm = SchattenFigur(lambda t: steht(t, SM2[0], -SM2[1], 4, .02, (-2, 0, 4), ph=2), D); BL = 1.1; hu = hutding('strohhut', (.52, .36, .13), 1.9, .8); dunst(MORGEN['luft'], 60, 420, .82)
    def g(t):
        f.zeit(t); sm.zu(z_(t, BL, BL + .06) - z_(t, BL + .14, BL + .20)); sm.zeit(t); [setattr(e, 'rotation_euler', (0, 0, math.radians(q * (-74 - (9 * math.sin(t * 2.2 + .4) if q > 0 else 0))))) for e, q in F]; hu.location = (-10 + 9.5 * t, 37, 1.9 + .5 * abs(math.sin(t * 7))); hu.rotation_euler = (math.radians(86), t * 6.5, 0); kam(k, (.8, -25 + 5.5 * t, 17.5 + .5 * t), (.3, 46, 21), 25 + 2.5 * t, 50, .12)
    return g
def nebel_(ab, bis): [(setattr(n.inputs[1], 'default_value', ab), setattr(n.inputs[2], 'default_value', bis)) for m in bpy.data.materials if m.use_nodes for n in (m.node_tree.nodes.get('dunst_'),) if n]
GRAU = dict(MORGEN, oben=(.40, .46, .56), unten=(.74, .71, .69), wolke=(.72, .71, .71), so=((30, 20, 34), 1.5, (1., .92, .82)), luft=(.68, .67, .67), ambst=.70)
@szene_
def wald(b, p):       # im Nebel stehen lauter Stämme
    s, k = bau(b, p, -.30); wetter(GRAU); feld(GRAU, weg=7); D = DA['wald']; pfahlwald(700, y0=30., gasse=6.5); V = Volk(KAFTAN[:3], ('steht', 'speer')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'speer', -7.8, 7, 176), ('k_blau', 'steht', 8.0, 6, 184), ('k_ocker', 'steht', -12.6, 4, 170), ('k_blau', 'speer', 13.2, 9, 188))]; f = SULTAN(lambda t: gehen(t, 0, -2, 180, 1.3, 1.2) if t < 1.05 else steht(t, 0, -2 - 1.2 * 2 / (.6 * 1.3) * 1.05, 180, .1, tuple(mi((0, 0, 0), (-16, 0, 0), z_(t, 1.1, 1.6)))), D); dunst(GRAU['luft'], 10, 60, .97)
    def g(t): f.zeit(t); u = z_(t, .3, D); nebel_(10 + 12 * u, 62 + 110 * u); kam(k, (1.4, -23 + 4.0 * t, 14.5), (0, 50, 19 + 2 * u), 25, 50, .11)
    return g
@szene_
def pfaehle(b, p):       # am Stamm hinauf bis zur Spitze, dahinter unzählige
    s, k = bau(b, p, -.30); wetter(GRAU); feld(GRAU, weg=7); D = DA['pfaehle']; TT = w_('pfaehle', 'Tausende'); pfahlwald(1100, y0=18., gasse=5., saat=7, y1=460., frei=((0, 22, 9),)); m = glatt('pfahl0', (.20, .125, .075), .85, .25, .5); dreh('pfahl', [(1.15, -1), (1.05, 12), (.95, 27), (.82, 31), (.0001, 36)], m, 24, (-2.2, 22, 0)); dunst(GRAU['luft'], 24, 210, .96)
    def g(t): u = float(weich(z01_(t, .05, TT - .05))); w = z_(t, TT - .1, D); kam(k, (1.0 - 1.0 * w, 5 - 9 * w, 8 + 9 * u + 14 * w), mi(mi((-2.0, 22, 9), (-1.8, 22, 31), u), (0, 90, 25), w), 27 - 3 * w, 20 + 30 * w, .09)
    return g
@szene_
def kehrt(b, p):       # der Sultan weicht zurück, dreht sich um, geht
    s, k = bau(b, p, -.30); wetter(GRAU); feld(GRAU, weg=7); D = DA['kehrt']; TK = w_('kehrt', 'kehrt') - .30; pfahlwald(150, y0=-22., y1=70., gasse=9.5, saat=12, frei=((0, 24, 15),)); V = Volk(KAFTAN[:4], ('steht', 'speer')); [V.stelle(a, h_, x, y, d) for a, h_, x, y, d in (('k_gruen', 'speer', -7.8, 30, 4), ('k_blau', 'speer', 7.6, 31, -6), ('k_ocker', 'steht', -3.8, 40, 0), ('k_lila', 'steht', 3.6, 42, 0), ('k_gruen', 'steht', 11.5, 40, -10), ('k_blau', 'steht', -12, 41, 10))]
    def h(t):
        u = z_(t, .25, 1.0); z = -13 - 2.2 * u; w = z_(t, TK, TK + .5)
        if t < TK + .5: P = steht(t, 0, z, 180 * w, .05 + .15 * math.sin(math.pi * w), tuple(mi((-9, -30 * puls(t, .28, .48, .70, .90) + 28 * puls(t, .84, 1.02, 1.22, TK), 0), (4, 20 * (1 - w), 0), z_(t, TK - .1, TK + .2))), -6 * u * (1 - w)); return P
        return gehen(t - TK - .5, 0, z, 180, 1.05, 1.75)
    f = SULTAN(h, D); f.um.w = lambda t: (2.0 * puls(t, TK, TK + .25, TK + .4, TK + .8), 0, 1.6 * z_(t, TK + .4, TK + .8)); dunst(GRAU['luft'], 24, 150, .95)
    def g(t): f.zeit(t); u = t / D; kam(k, (.9 - .9 * u, -14 - 1.2 * u + 3.2 * z_(t, .0, TK), 12.5), (0, 20, 14.0), 29, 30, .10)
    return g
# ---- Draculas Halle
SITZ37 = dict(x=0., y=9.5)
def auf_thron(t, kopf=(0, 0, 0), x=0., y=9.5): P = rumpf(t, -3, 0, 0, kopf); P['ort'] = (x, 2.2, -y, 0); P['wurzel'] = (x, 2.2 - 3.65, -y + .6, 0); P.update(armL=haengt(1, t), armR=haengt(-1, t, 1), faustL=LOCKER, faustR=LOCKER, daumenL=(0, 0), daumenR=(0, 0), spreizL=2.5, spreizR=2.5); [P.__setitem__('bein' + q, dict(ziel=(v * 1.5, 3.65 + .69, 3.4), pol=(v * .35, .3, 1), fuss=(0, v * 14, 0))) for q, v in (('L', 1), ('R', -1))]; return P
def hallenlicht(w=1.): return spot((-16, -34, 40), (0, 14, 12), 78000 * w, (1, .86, .62), 62, .9, .8), licht((26, -6, 30), (0, 10, 10), 5200 * w, (.66, .80, 1.), 9)
@szene_
def sieger(b, p):       # Dracula auf dem Thron, hebt den Becher; der Schatten hinter ihm feiert mit
    s, k = bau(b, p, -.34); himmelsbild(amb=(1., .92, .82), ambst=.52); halle(); thron(*[SITZ37[q] for q in 'xy']); hallenlicht(); D = DA['sieger']; TD = w_('sieger', 'Denkt') - .1
    def h(t): u = z_(t, -.1, .35); P = auf_thron(t, tuple(mi((-8, -6, 0), (4, 26, 4), z_(t, TD, TD + .3)))); q, r_ = relativ(P); am_stab(P, 'R', mi(q(-3.0, 11.0, 2.0), q(-3.1, 16.4, 2.0), u) - [0, .9 * z_(t, TD, TD + .35), 0], (0, 1, 0), r_(.3, 0, 1), r_(-1, -.5, -.2)); return arm(P, 'L', q(3.0, 11.2, 2.4), r_(0, -.15, 1), r_(0, -1, 0), r_(1, -.3, -.4), LOCKER)
    v = vlad(h, D, 'kappe', auf=lambda t: 110., saum_=3.4); mg = metall((.95, .62, .18), .25, name='bechergold'); be = leer('becher', dreh('kelch', [(.0001, -.9), (.75, -.9), (.80, -.75), (.22, -.55), (.18, .1), (.30, .35), (.72, .8), (.85, 1.9), (.78, 1.9), (.62, .9), (.0001, .6)], mg, 32)); S_ = Schattenform(21.3, rand=.35, dunkel=.55)
    def g(t): v.zeit(t); g0 = B(np.array([handlage(v)[0]]))[0]; be.location = tuple(g0); be.rotation_euler = (.1 * math.sin(t * 5), .12 * math.sin(t * 4), 0); S_.setze(u_dracula(.4 * math.sin(t * 3)), (9.0, 7.0), 1.25); u = t / D; kam(k, (-2.2 + 1.4 * u, -21 + 3.5 * u, 14.5), (1.6, 10, 14.6), 29, 30, .09)
    return g
RA = (0., 24.)
def abzug(b, p, D, n=40, saat=3): s, k = bau(b, p, -.30); wetter(GRAU); feld(GRAU, weg=9); GE = Schleife(KAFTAN[:4], marsch, 1.06, n=12, ding=lambda i: speer(20.) if i % 2 == 0 else leer('leer_')); r = np.random.default_rng(saat); O = [(GE.neu(KAFTAN[i % 4]), KAFTAN[i % 4], (i % 8 - 3.5) * 6.2 + r.uniform(-.7, .7), 34 + 8.5 * (i // 8) + r.uniform(-.8, .8), (i * .37) % 1) for i in range(n)]; dunst(GRAU['luft'], 30, 170, .96); return s, k, lambda t: [GE.setze(o, a, t, x, y + 5.5 * t, 180, ph, 0.) for o, a, x, y, ph in O]
@szene_
def bleibt(b, p):       # das Heer zieht ab, einer bleibt stehen
    D = DA['bleibt']; s, k, los = abzug(b, p, D); TL = w_('bleibt', 'lässt') - .2; R_ = RADU(lambda t: steht(t, 0, -RA[1], 180 - 180 * z_(t, TL, TL + .5), .05, tuple(mi((0, 0, 0), (-4, 0, 0), z_(t, TL, TL + .5)))), D); R_.um.w = lambda t: (2.4 * puls(t, TL, TL + .25, TL + .45, TL + .8), 0, .6)
    def g(t): los(t); R_.zeit(t); kam(k, (1.2, -6 + 3.5 * t, 13.5), (0, 30, 13.2), 28, 30, .10)
    return g
@szene_
def radu(b, p):       # Draculas kleiner Bruder
    D = DA['radu']; s, k, los = abzug(b, p, D, 24, 5); R_ = RADU(lambda t: steht(t, 0, -RA[1] + 5 * 0, 14 - 14 * z_(t, 0, .6), .05, tuple(mi((10, -14, 0), (-6, 6, 3), z_(t, .1, .7)))), D); licht((-10, 6, 22), (0, 24, 14), 1800, (1., .86, .70), 5)
    def g(t): los(t + 2.); R_.zeit(t); u = z_(t, 0, D); kam(k, (1.4 - 1.0 * u, 7.5 + 4.0 * u, 15.6), (0, 24, 15.0), 32, 15, .09)
    return g
@szene_
def frieden(b, p):       # er streckt die offene Hand aus
    D = DA['frieden']; s, k, los = abzug(b, p, D, 24, 5); licht((-10, 6, 22), (0, 24, 14), 1800, (1., .86, .70), 5)
    def h(t): u = z_(t, -.15, .40); P = steht(t, 0, -RA[1], 0, .05, (4, 0, 4), 8 * u, 10 * u); q, r_ = relativ(P); return frei(P, 'R', u, q(-1.1, 12.4, 5.2), r_(.10, .05, 1), r_(.35, 1, -.05), {'1': .0, '2': .05, '3': .08, '4': .12, '5': .16}, r_(-.8, -1, .2), (0, 0, .8), t, 5.)
    R_ = RADU(h, D)
    def g(t): los(t + 3.6); R_.zeit(t); kam(k, (1.0 - .6 * t, 10.5 + .8 * t, 14.6), (-.2, 24, 13.6), 27, 12, .09)
    return g
@szene_
def gehen_(b, p):       # seine Leute drehen sich um und gehen, einer nach dem anderen
    s, k = bau(b, p, -.34); himmelsbild(amb=(1., .92, .82), ambst=.52); halle(); thron(*[SITZ37[q] for q in 'xy']); hallenlicht(); D = DA['gehen_']; v = vlad(lambda t: (lambda P: (relativ(P), P)[1])(auf_thron(t, tuple(kv(t, (.1, (-4, 0, 0)), (.8, (0, 20, 0)), (1.5, (0, -20, 0)), (2.4, (14, 0, 0)))))), D, 'kappe', auf=lambda t: 110., saum_=3.4); O = []
    for i, (a, x, y, t0, ri) in enumerate((('w_braun', -3.6, -7.5, .10, -14), ('w_moos', 4.2, -7.0, .48, 15), ('w_grau', -8.2, -3.0, .86, -20), ('w_ocker', 8.6, -3.2, 1.28, 20), ('w_braun', -4.4, -.6, 1.70, -12), ('w_moos', 4.6, -.4, 2.10, 14))):
        def h(t, x=x, y=y, t0=t0, ri=ri, i=i):
            if t < t0 + .28: return steht(t, x, -y, 180 - (180 - ri) * z_(t, t0 - .05, t0 + .28) * (1), .05, (4 * (1 - z_(t, t0, t0 + .2)), 0, 0), 0, 0, 0, i)
            return gehen(t - t0 - .28, x, -y, ri, .80, 2.1)
        O.append(Kerl(a, h, D, None, glattstoff('gm_' + a, tuple(c * .8 for c in FARBE[a]), .85, .2) if i % 2 else None))
    def g(t): v.zeit(t); [f.zeit(t) for f in O]; kam(k, (.8, -33 + .8 * t, 17.0), (0, 8, 13.2), 30, 42, .09)
    return g
@szene_
def leer_(b, p):       # er sitzt allein in der leeren Halle
    s, k = bau(b, p, -.36); himmelsbild(amb=(1., .92, .82), ambst=.44); halle(); thron(*[SITZ37[q] for q in 'xy']); hallenlicht(.8); D = DA['leer_']; v = vlad(lambda t: auf_thron(t, tuple(mi((10, 0, 0), (24, 0, 0), z_(t, .2, 1.2)))), D, 'kappe', auf=lambda t: 110., saum_=3.4)
    def g(t): v.zeit(t); u = t / D; kam(k, (.6, -30 - 7 * u, 19 + 5 * u), (0, 9, 14.5), 27, 42, .09)
    return g
@szene_
def hand(b, p):       # die Brüder stehen sich gegenüber; an der Wand gehen zwei Jungen Hand in Hand
    s, k = bau(b, p, -.32); himmelsbild(amb=(1., .92, .82), ambst=.54); halle(c=(.84, .63, .33), so=(.18, .40, .40)); hallenlicht(1.1); D = DA['hand']; TF = w_('hand', 'früher') - .25; y = 21.2; X = 9.0
    v = vlad(lambda t: steht(t, -X, -4.0, 82, .05, tuple(mi((2, 0, 0), (14, 0, 0), z_(t, TF + .6, TF + 1.3)))), D, 'kappe', auf=lambda t: 132.); R_ = RADU(lambda t: steht(t, X, -4.0, -82, .05, tuple(mi((-2, 0, 0), (12, 0, 0), z_(t, TF + .7, TF + 1.4))), 0, 0, 0, 2), D); S1_, S2_ = Schattenform(y, rand=.22, dunkel=.86), Schattenform(y, rand=.22, dunkel=.86); A = glaetten(u_wache()); M1, M2 = u_mann(1), u_mann(-1); B1, B2 = u_kind(13.2, 1, 0., -.35), u_kind(10.2, -1, 0., .95)
    def g(t): v.zeit(t); R_.zeit(t); u = z_(t, TF, TF + .75); S1_.setze(M1 * (1 - u) + passend(M1, B1) * u, (float(mi((-5.0,), (-4.9,), u)[0]), .9 + .5 * math.sin(math.pi * u)), float(mi((1.0,), (1.42,), u)[0])); S2_.setze(M2 * (1 - u) + passend(M2, B2) * u, (float(mi((5.0,), (5.05,), u)[0]), .9 + .5 * math.sin(math.pi * u)), float(mi((1.0,), (1.42,), u)[0])); w = z_(t, 0, D); kam(k, (.0, -32 + 9 * w, 13.6), (0, 16, 12.9 - .3 * w), 27, 36, .09)
    return g
def u_mann(s_): L = [(0, 18.6), (.9, 18.3), (1.12, 17.2), (1.0, 16.0), (.7, 15.0), (1.9, 14.3), (2.6, 13.0), (3.1, 9.0), (3.6, 3.0), (3.4, 2.2), (1.2, 2.2), (1.1, .4), (1.6, 0), (0, 0)]; return glaetten(spiegel(L))

if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle'); L = list(range(round(DA[n] * FPS))) if alle else [min(int(round(float(x) * FPS)), round(DA[n] * FPS) - 1) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png') or not alle]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        try:
            t1 = time.time(); orte_echt.zz.bit_generator.state = ZZ0; f = SZ[n](b, p); [setattr(m.cycles, 'emission_sampling', 'NONE') for m in bpy.data.materials]; print('AUFBAU', n, round(time.time() - t1, 1), flush=True)
            for i in L:
                if alle:
                    try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                    except FileExistsError: continue
                t0 = time.time(); S1.malen(f, i, f'{o}/{i:04d}.t.png', None, 5, 62); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
        except Exception as x:
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-8:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
