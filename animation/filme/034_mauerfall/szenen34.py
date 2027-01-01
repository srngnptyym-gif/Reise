# Mauerfall in der Ich-Sicht: alle Einstellungen. szenen34.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from bau34 import *; import bau34; from bau33 import _L
SZ = {}; DA = DAU2; AB = {a: b for a, b, _ in PL2['schnitt']}; TY = bau34.TY
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def bau(b, p, bel=-.08, blende=11.): _L.clear(); s = bereit(b, p, bel=bel); rasch(); return s, kamera((0, -30, 12), (0, 0, 12), 21, blende)
def sicht(k, x, y, blick, nick, t=0., mm=21, roll=0., dazu=(0, 0, 0), hoch=.11, h=AUGE, fokus=12., vor=VOR): return augen(k, x, y, blick, nick, mm, roll, hoch, h, vor, fokus, np.asarray(dazu) + wackel(t, .04))
def dreht(t, *p): return float(kv(t, *p))
def hell_(R, u, warm=1.): [setattr(R[k].data, 'energy', e * (1 + u * f)) for (k, e), f in zip(R['E'].items(), (1.1, .5))]
def splitter(x, n=16, saat=0):       # Späne aus dem Schlagbaum
    r = np.random.default_rng(saat); m = (lack('spanw', (.86, .85, .82), .5), lack('spanr', (.80, .012, .008), .5), glatt('spanh', (.62, .40, .18), .9)); L = [(quader((0, 0, 0), (r.uniform(.12, .5), .05, r.uniform(.05, .11)), m[i % 3], .0), r.uniform(-7, 7), r.uniform(-9, 3), r.uniform(4, 17), r.uniform(-500, 500, 3)) for i in range(n)]
    def setze(t, p):
        for o, vx, vy, vz, w in L: o.hide_render = not 0 <= t < 1.2; q = max(t, 0); o.location = (p[0] + vx * q, p[1] - .4 + vy * q, p[2] + .3 + vz * q - 40 * q * q); o.rotation_euler = [math.radians(a * q) for a in w]
    return setze
def haende_am_baum(t, sb, x=0., y=0., a=1.9, mitte=0., blick=0.): P = ichhaltung(t, x, y, blick); am_baum(P, 'L', sb, mitte - a); return am_baum(P, 'R', sb, mitte + a)
# ---- 1: die Menge drückt, der Schlagbaum kracht
KR = 1.42
def ruck1(t): return .55 + .36 * math.sin(t * 6.6 + 1.0) + 1.0 * z_(t, KR - .05, KR + .05) * (1 - .55 * z_(t, KR + .1, KR + .7)), 0., .55 * z_(t, KR - .04, KR + .03)
@szene_
def tor(b, p):
    s, k = bau(b, p); D = DA['tor']; R = grenze(west=False); sb = Schlagbaum(); L = menschen_vorn(sb, D, ruck=ruck1); wo = menge(Masse()); sp = splitter(2.)
    def h(t): sb.b, sb.w, sb.riss = ruck1(t); return haende_am_baum(t, sb, 0, -.45 * sb.b)
    I = Ich(h, D, 'ich34')
    def g(t): q = ruck1(t); sb.setze(*q); [f.zeit(t) for f in L]; I.zeit(t); wo(t, 1.2, .8 * (q[0] - .5)); sp(t - KR, sb.p(2.)); sicht(k, 0, -.45 * q[0], 2.5 * math.sin(t * 1.3), -20 + 2.5 * t / D, t, roll=2.2 * math.sin(t * 2.1), dazu=beben(t, KR, .5) + [0, 0, .12 * math.sin(t * 5.3)], vor=VOR + (.75 * math.exp(-(t - KR) * 6) if t >= KR else 0))
    return g
# ---- 2: Blick zurück: eine Handvoll Kollegen. Dann wieder nach vorn: Tausende
@szene_
def zurueck(b, p):
    s, k = bau(b, p); D = DA['zurueck']; R = grenze(); sb = Schlagbaum(); L = menschen_vorn(sb, D, ruck=lambda t: ruck1(t + 3.25)); wo = menge(Masse(), y1=130.); T2 = 1.22; fu = licht((6, 4, 26), (0, -18, 12), 3200, (1, .84, .62), 5)
    G = [Mann('petrow', lambda t, x=x, y=y, d=d, i=i: (lambda P: frei(P, 'R', z_(t, .45, .75), (x + .2, 16.9, -y + 1.4), (.55, .75, .1), (.1, -.2, 1), OFFEN, None, (0, 0, .4), t) if i == 1 else P)(steht(t, x, -y, d, .05, (4, 10 * math.sin(t * 2.4 + i * 2), 0), 0, 0, 0, i)), D) for i, (x, y, d) in enumerate(((5.6, -13, 170), (.6, -16, 182), (-4.2, -14.5, 190), (9.0, -24, 176)))]
    bl = lambda t: dreht(t, (.0, 0), (.27, 178), (T2, 184), (T2 + .28, 360), (D, 361))
    def h(t): sb.setze(*ruck1(t + 3.25)); return haende_am_baum(t, sb, 0, -.45 * sb.b) if not .1 < t < T2 + .16 else ichhaltung(t, 0, 0, 180)
    I = Ich(h, D, 'ich34')
    def g(t): q = ruck1(t + 3.25); sb.setze(*q); [f.zeit(t) for f in (*L, *G)]; I.zeit(t); wo(t + 3.25, 1.2); u = z_(t, T2 + .2, D); w = bl(t); sicht(k, 0, -.45 * q[0], w, -18 + 14 * z_(t, .05, .3) - 11 * z_(t, T2, T2 + .3) + 11 * u, t, h=AUGE + 3.4 * u, roll=5 * math.sin(math.pi * z_(t, 0, .27)) + 5 * math.sin(math.pi * z_(t, T2, T2 + .28)))
    return g
# ---- 3, 5: das Telefon
REST = np.array([TX - .80, TY, TH + 1.98 + .10])       # Hörer auf der Gabel
def hoerergriff(t, W, r_, u, halt=(.55, 3.55, 15.1)):       # rechte Hand: von der Gabel (u = 0) vor unser Gesicht (u = 1). gibt (Griff, Daumenrichtung, Knöchelrichtung)
    g0, g1 = st(REST), W(*halt); g = mische(g0, g1, u) + np.array([0, 1.1, 0]) * math.sin(math.pi * u); return g, ein(mische(r_(-1, 0, 0), r_(-.28, .05, 1), u)), mische(r_(0, .55, .75), r_(.10, 1, .15), u)
def telefonszene(b, p, name, blick, T0, T1, T2, WZ_, laut, halt, x=0., y=0., extra=0):       # T0 greifen, T1 heben, T2 vor dem Gesicht
    s, k = bau(b, p); D = DA[name]; R = grenze(west=False); sb = Schlagbaum(); ru = lambda t: (.9 + .3 * math.sin(t * 5.5), 0, .4); L = menschen_vorn(sb, D, X=(-6.7, -2.3, 2.2), ruck=ru); M = Masse(haltungen=('winkt', 'winkt2')); wo = menge(M, y1=60.); [M.stelle(a, 'winkt', x_, y_, d_) for a, x_, y_, d_ in (('j_gruen', -10.2, 7.2, 30), ('j_ocker', -13.4, 8.6, 26), ('j_blau', -9.0, 11.4, 20))]; e, m = telefon34(); ho = hoerer(m, 1.05); sn = Schnur(m); fu = licht((1.5, -3.5, 21), (-5.3, 0, 13), 700, (1, .84, .60), 3); fu.visible_camera = False
    W, r_ = welt_(x, y, blick), richt_(blick); be = lambda t: laut * max([0.] + [math.sin(math.pi * min(1, max(0, (t - a) / (b_ - a)))) ** .4 for a, b_ in WZ_])
    def h(t):
        if t < .21: return ichhaltung(t, x, y, blick * z_(t, -.04, .24))       # der Körper dreht sich mit dem Blick
        P = ichhaltung(t, x, y, blick); u = z_(t, T1, T2); n = be(t); z = zittern(t, .07 * n)
        if t < T1: v = z_(t, T0, T1); g, d, kn = hoerergriff(t, W, r_, 0.); q = mische(W(1.7, 2.6, 11.6), g, v) + [0, .8 * math.sin(math.pi * v), 0]
        else: g, d, kn = hoerergriff(t, W, r_, u, halt); q = g + r_(0, .45 * n, .1 * n) + z
        am_stab(P, 'R', q, d, kn, r_(.9, -.3, -1)); arm(P, 'L', W(-1.5, 3.9, TH + .48), r_(.25, 1, -.05), r_(0, .1, -1), r_(-1, -.3, .2), OFFEN, None, 6.); return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t):
        sb.setze(*ru(t)); [f.zeit(t) for f in L]; I.zeit(t); wo(t, 1.3); u = z_(t, T1, T2)
        if t < T1: setz_mat(ho, REST, (0, 0, -1), (0, -1, 0))
        else: halte(ho, I, 'R', tuple(mische((0, -1, 0), r_(.15, -1, 0), u)))
        bpy.context.view_layer.update(); sn.setze(ho.matrix_world @ Vector((0, 0, -1.32)), (TX + .3, TY - 1.38, TH + .5), .8 + .5 * u); return t, D, u, k, be(t)
    return g
@szene_
def chef1(b, p):
    a = wort('chef1', 'Abwarten!'); g_ = telefonszene(b, p, 'chef1', -94, .28, .62, 1.05, [(a, a + .71)], 1., (.5, 3.6, 14.75))
    def g(t): t, D, u, k, n = g_(t); sicht(k, 0, 0, dreht(t, (0, 0), (.27, -97), (D, -92)), -18 + 14 * u, t, roll=-5 * math.sin(math.pi * z_(t, 0, .27)), dazu=zittern(t, .02 * n) + [-.5 * z_(t, .2, .7), 0, 0])
    return g
@szene_
def chef2(b, p):
    a = wort('chef2', 'Abwarten'); g_ = telefonszene(b, p, 'chef2', -78, .12, .32, .66, [(a, a + .55), (a + .62, a + 1.33)], 1.5, (.55, 3.4, 14.8), 0., .2)
    def g(t): t, D, u, k, n = g_(t); sicht(k, 0, .2, dreht(t, (0, 0), (.25, -80), (D, -74)), -15 + 11 * u, t, roll=-5 * math.sin(math.pi * z_(t, 0, .25)) + 2.5 * n, dazu=zittern(t, .035 * n) + [.25 * n, 0, 0])
    return g
# ---- 4: der Schlagbaum biegt sich
@szene_
def druck(b, p):
    s, k = bau(b, p); D = DA['druck']; R = grenze(west=False); sb = Schlagbaum(); ru = lambda t: (1.0 + .9 * z_(t, .2, 2.2) + .30 * math.sin(t * 6.1), 0., .5 + .5 * z_(t, 1.1, 1.3)); L = menschen_vorn(sb, D, jacken=('j_creme', 'j_gruen', 'j_gelb', 'j_blau', 'j_tuerkis'), ruck=ru); M = Masse(haltungen=('winkt', 'winkt2', 'jubel')); wo = menge(M, 1.12, 11.8, 120., 4, ('winkt', 'winkt2', 'jubel')); sp = splitter(2., 12, 3)
    def h(t): sb.b, sb.w, sb.riss = ru(t); return haende_am_baum(t, sb, 0, -.62 * sb.b, 2.1, -.1) if t > .15 else ichhaltung(t, 0, -.62 * sb.b, -74 + 74 * z_(t, -.03, .2))
    I = Ich(h, D, 'ich34')
    def g(t): q = ru(t); sb.setze(*q); [f.zeit(t) for f in L]; I.zeit(t); wo(t, 1.7, q[0] - 1); sp(t - 1.15, sb.p(2.)); sicht(k, 0, -.62 * q[0], dreht(t, (0, -74), (.25, 2), (D, -3)), -15 - 4 * z_(t, .2, D), t, roll=5 * math.sin(math.pi * z_(t, 0, .25)) + 3.5 * math.sin(t * 2.6), dazu=zittern(t, .05) + beben(t, 1.15, .4))
    return g
# ---- 6: die Lautesten dürfen raus, der Stempel macht den Ausweis ungültig
SX, SY = -4.75, 1.25; STT = 1.0
def ausweis():
    bl, pa = lack('ausweisdeckel', (.05, .16, .30), .5), blattpapier('ausweispapier', (.86, .84, .70)); ti = glatt('atinte', (.04, .05, .10), .9); T = [quader((0, 0, -.03), (4.5, 3.3, .07), bl, .05), quader((0, 0, .03), (4.2, 3.0, .06), pa, .02), quader((-1.25, -.15, .075), (1.25, 1.65, .03), glatt('fotogrund', (.30, .50, .55), .8), .01)]
    o = schrift3('AUSWEIS', .72, ti); o.location = (.1, 1.08, .07); T.append(o); T.append(dreh('kopfbild', [(.0001, 0), (.33, 0), (.33, .03), (.0001, .03)], schwarz(), 24, (-1.25, .12, .09))); T.append(quader((-1.25, -.65, .10), (.95, .62, .02), glatt('bildjacke', JACKE['j_gelb'], .8), .01)); [T.append(quader((.75, .40 - .42 * i, .07), (2.1 - .5 * (i == 2), .10, .02), ti, 0.)) for i in range(4)]
    return leer('ausweis', *T)
@szene_
def stempel(b, p):
    s, k = bau(b, p, -.05); D = DA['stempel']; R = grenze(west=False); sb = Schlagbaum(); ru = lambda t: (.5 + .1 * math.sin(t * 4), 0, .6); L = menschen_vorn(sb, D, X=(-1.6, 1.8), jacken=('j_tuerkis', 'j_lila'), ruck=ru); M = Masse(haltungen=('steht', 'winkt')); wo = menge(M, 1., 11.5, 70., 6, ('steht', 'winkt')); telefon34(); BL = -76; x0, y0 = -.5, .2; W, r_ = welt_(x0, y0, BL), richt_(BL); au = ausweis(); gr = .50; au.scale = (gr,) * 3; un = schrift3('UNGÜLTIG', .98, lack('stempelrot', (.80, .012, .008), .7, .15)); un.parent = au; un.location = (.1, -.25, .13); un.rotation_euler = (0, 0, .16); se = stempelding(.5); se.scale = (.50,) * 3; se['gr'] = (.50,) * 3; fu = licht((1.0, -2.5, 21), (-5., 1.4, 12), 800, (1, .86, .64), 3); fu.visible_camera = False; PX_, PY_ = -6.5, 6.2; TN = 1.62
    def hm(t): u = float(kv(t, (-.2, .55), (.30, .55), (.62, 1.0), (STT - .10, 1.0))); z = 1.7 * u if t < STT - .10 else 1.7 * (1 - min(1, (t - STT + .10) / .10) ** 2) if t < STT + .16 else 1.6 * z_(t, STT + .16, STT + .4) - 3.5 * z_(t, STT + .4, STT + .9); return np.array([SX, SY, TH + .14 + z]), z_(t, STT + .22, STT + .8)       # Fuß des Stempels
    def h(t): P = ichhaltung(t, x0, y0, BL); q, u = hm(t); g = st(q + [0, 0, 1.0]) + r_(2.6 * u, -1.6 * u, 0); am_stab(P, 'R', g, r_(0, 0, 1), r_(-.1, 1, .05), r_(1, -.3, -.2)); arm(P, 'L', W(-2.15, 3.7 - 1.6 * z_(t, TN - .2, TN + .2), TH + .46 - 2. * z_(t, TN - .1, TN + .3)), r_(.30, 1, -.05), r_(0, .1, -1), r_(-1, -.3, .2), OFFEN, None, 6.); return reicht(P)
    I = Ich(h, D, 'ich34'); KT = lambda t: mische((SX, SY, TH + .07), (PX_ + 1.9, PY_ - 2.5, 14.9), z_(t, TN, TN + .5))
    def hg(t):       # der Laute: freut sich, nimmt den Ausweis und hält ihn hoch
        u, v = z_(t, TN - .45, TN), z_(t, TN, TN + .5); P = steht(t, PX_, -PY_, 46, .05, tuple(kv(t, (0, (10, 0, 0)), (TN - .1, (16, 4, 0)), (TN + .4, (-8, -4, 6)))), 10 + 8 * u - 20 * v + 2 * math.sin(t * 8)); c = st(KT(t)); g = mische((PX_ + 1.6, 12.6, -PY_ + 2.2), c + [-.55, .05, -.75], u) if t < TN else c + mische((-.55, .05, -.75), (-.25, -1.95, -.45), v); arm(P, 'L', g, ein(mische((.45, -.15, .9), (.12, 1, .25), v)), ein(mische((.1, -1, .1), (-.1, 0, 1), v)), (1, -.6, 0), {'1': .25, '2': .30, '3': .32, '4': .36, '5': .4}, (20, 0), 3.); return winkt(P, t, 'R', 17.6 + .5 * math.sin(t * 9), 2.2) if v > .5 else reicht(P)
    F = Buerger('j_gelb', hg, D)
    def g(t):
        sb.setze(*ru(t)); [f.zeit(t) for f in (*L, F)]; I.zeit(t); wo(t, .7); q, u = hm(t); halte(se, I, 'R', tuple(r_(1, 0, 0))); se.location = tuple(np.array(se.matrix_world.translation) - [0, 0, 0]); d = np.array(handlage(I, 'R')[3]); se.location = tuple(B(np.array([handlage(I, 'R')[0]]))[0] - B(np.array([d]))[0] * 1.02); un.hide_render = t < STT + .10; v = z_(t, TN, TN + .5); c = KT(t); au.location = tuple(c); au.rotation_euler = (math.radians(68 * v), 0, math.radians(-BL - 28 * v))
        sicht(k, x0, y0, dreht(t, (0, -78), (.2, -76), (TN - .1, -75), (TN + .35, -50), (D, -48)), -31 + 24 * z_(t, TN - .1, TN + .4), t, dazu=beben(t, STT, .22), fokus=7., vor=1.9)
    return g
# ---- 7: warten oder aufmachen. Fast still
@szene_
def wahl(b, p):
    s, k = bau(b, p); D = DA['wahl']; R = grenze(west=False); sb = Schlagbaum(); ru = lambda t: (.55 + .05 * math.sin(t * 2), 0, .7); L = menschen_vorn(sb, D, ruck=lambda t: ru(t)); M = Masse(haltungen=('steht',)); wo = menge(M, 1., 12.4, 100., 2, ('steht',)); e, m = telefon34(); ho = hoerer(m, 1.05); sn = Schnur(m); X = .84; W, r_ = welt_(0, 0, -96), richt_(-96); fu = licht((1.5, -3.5, 21), (-5.3, 0, 13), 700, (1, .84, .60), 3); fu.visible_camera = False
    def h(t):
        sb.b, sb.w, sb.riss = ru(t)
        if t < X: P = ichhaltung(t, 0, 0, -96); am_stab(P, 'L', W(-.25, 3.6, 14.45), r_(.25, .05, 1), r_(-.1, 1, .1), r_(-.9, -.3, -1)); return reicht(P)
        return haende_am_baum(t, sb, 0, 0, 1.7, .1)
    I = Ich(h, D, 'ich34')
    def g(t): sb.setze(*ru(t)); [f.zeit(t * .35) for f in L]; I.zeit(t); wo(t * .6, .25); halte(ho, I, 'L', tuple(r_(.15, -1, 0))); zeige(ho, t < X); zeige(sn.o, t < X); bpy.context.view_layer.update(); sn.setze(ho.matrix_world @ Vector((0, 0, -1.32)), (TX + .3, TY - 1.38, TH + .5), 1.2); sicht(k, 0, 0, dreht(t, (0, -62), (.2, -97), (X - .12, -95), (X + .12, 2), (D, 0)), -10 - 9 * z_(t, X - .1, X + .1), t, roll=5 * math.sin(math.pi * z_(t, X - .12, X + .12)), mm=21 + 1.5 * z_(t, X, D))
    return g
# ---- 8: der Hörer fällt, der Schlagbaum geht hoch
AUF = 1.14       # ab hier bewegt er sich
def winkel(t): return dreht(t, (AUF, 0), (AUF + .32, 9), (AUF + .78, 76), (AUF + .95, 72), (AUF + 1.1, 74)) 
@szene_
def auf_(b, p):
    s, k = bau(b, p); D = DA['auf']; R = grenze(west=False); sb = Schlagbaum(); ru = lambda t: (.55 * (1 - z_(t, AUF - .1, AUF + .15)), winkel(t), .5 * (1 - z_(t, AUF, AUF + .3))); L = menschen_vorn(sb, D, ruck=ru, los=AUF + .12); M = Masse(haltungen=('steht', 'jubel')); wo = menge(M, 1., 12.4, 100., 2, ('steht',)); J = [(o, o.data, M.N[next(a for (a, h_), n in M.N.items() if n == o.data), 'jubel'], i * .618 % 1) for i, o in enumerate(o for o in bpy.data.objects if o.name.startswith('mensch'))]; e, m = telefon34(); ho = hoerer(m, 1.05); sn = Schnur(m); W, r_ = welt_(0, 0, -96), richt_(-96); X = .74; TF = .24; fu = licht((1.5, -3.5, 21), (-5.3, 0, 13), 700, (1, .84, .60), 3); fu.visible_camera = False; go = licht((-4, -10, 30), (0, 14, 15), 0, (1, .80, .46), 9); go.visible_camera = False; hp = []
    def h(t):
        if t < .11: return ichhaltung(t, 0, 0, -96 * z_(t, -.02, .14))
        if t < X: P = ichhaltung(t, 0, 0, -96); u = z_(t, TF - .05, TF + .06); arm(P, 'L', W(-.25 - .5 * u, 2.9, 14.2), r_(.15, .9, .5), r_(1 - .4 * u, .1, -.9 * u), r_(-.9, -.3, -1), faust_mix({'1': .5, '2': .8, '3': .85, '4': .9, '5': .9}, OFFEN, u), None, 8. * u) if u > 0 else am_stab(P, 'L', W(-.25, 3.6, 14.45), r_(.25, .05, 1), r_(-.1, 1, .1), r_(-.9, -.3, -1)); return reicht(P)
        sb.b, sb.w, sb.riss = ru(min(t, AUF + .46)); P = ichhaltung(t, 0, 0, 0)
        for q, v in (('L', -1), ('R', 1)): c = st(sb.p(v * 1.7)); n = z_(t, AUF - .25, AUF); arm(P, q, c + np.array([.1 * v, -1.0, .55]), ein((-.15 * v, .9, -.3)), ein((0, .55, -1)), (v, -1, .2), OFFEN, None, 9.)
        u = z_(t, AUF + .62, AUF + 1.05)
        for q, v in (('L', -1), ('R', 1)): a = P['arm' + q]; a['ziel'] = tuple(mische(a['ziel'], (-v * 3.0, 9.6, 1.6), u))
        return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t):
        q = ru(t); sb.setze(*q); [f.zeit(t) for f in L]; I.zeit(t); ju = z_(t, AUF + .1, AUF + .5); wo(t, .25 + 1.3 * ju, 0, .55 * ju)
        for o, a, c, f in J: o.data = c if t > AUF + .15 + .45 * f else a
        if t < 4.5 / 24: halte(ho, I, 'L', tuple(r_(.15, -1, 0)))
        elif t < X:
            if not hp: I.zeit(4 / 24); halte(ho, I, 'L', tuple(r_(.15, -1, 0))); hp[:] = [ho.matrix_world.copy()]; I.zeit(t)
            n = max(t - TF, 0); fa = min(49 * n * n, 5.0) - .5 * math.sin(math.pi * min(1, max(0, n - .32) / .14)); ho.matrix_world = Matrix.Translation((.5 * min(1, n * 5), 0, -fa)) @ hp[0] @ Matrix.Rotation(1.7 * min(1, n * 5), 4, 'Z')
        zeige(ho, t < X); zeige(sn.o, t < X); bpy.context.view_layer.update(); sn.setze(ho.matrix_world @ Vector((0, 0, -1.32)), (TX + .3, TY - 1.38, TH + .5), .8); li = z_(t, AUF + .15, AUF + .8); hell_(R, .25 * li); go.data.energy = 7000 * li; s.view_settings.exposure = -.08 + .16 * li
        sicht(k, 0, 0, dreht(t, (0, 0), (.16, -95), (X - .11, -95), (X + .12, 0), (D, -3)), -14 - 17 * z_(t, TF, TF + .2) * (t < X) - 2 * (t >= X) + 20 * z_(t, AUF + .1, AUF + .75) - 8 * z_(t, AUF + .9, D), t, roll=-4 * math.sin(math.pi * z_(t, 0, .16)) + 5 * math.sin(math.pi * z_(t, X - .11, X + .12)), dazu=[0, 0, .5 * math.sin(math.pi * z_(t, AUF - .2, AUF + .6))], vor=1.95 if t < X else VOR)
    return g
# ---- 9: alle strömen an uns vorbei, einer umarmt uns. Zwischen ihnen steht der Schattenmann
SMX, SMY = -3.5, 17.5
@szene_
def strom(b, p):
    s, k = bau(b, p, .08); D = DA['strom']; R = grenze(west=False, laternen=(18, 46, 80)); hell_(R, .25); go = licht((-4, -10, 30), (0, 14, 15), 7000, (1, .80, .46), 9); go.visible_camera = False; sb = Schlagbaum(); sb.setze(0, 74); LF = Laeufer(); r = np.random.default_rng(12); A = []; K = LF.jacken
    for i in range(74):       # Bahnen links und rechts an uns vorbei, um den Schattenmann herum
        x = [-11.5, -8.2, 3.2, 6.6, 10.2, -5.9][i % 6] + r.uniform(-.7, .7); y = 9 + 1.62 * i + r.uniform(-2, 2); A.append((LF.neu(K[(i * 5 + i // 6) % 6]), K[(i * 5 + i // 6) % 6], x, y, r.uniform(21, 26), r.random()))
    for x, y, a, v in ((-2.9, 10, 'j_blau', 25), (-.6, 20, 'j_lila', 24), (-2.5, 58.5, 'j_tuerkis', 24), (-3.0, 64, 'j_lila', 24), (-3.1, 74, 'j_gruen', 24)): A.append((LF.neu(a), a, x, y, v, r.random()))
    M = Masse(haltungen=('jubel',)); wo = menge(M, 1., 74., 128., 3, ('jubel',)); sm = SchattenFigur(lambda t: steht(t, SMX, -SMY, 11.5, .02, (0, 0, 0), ph=2), D); [setattr(o, 'location', (0, 0, boden(SMY))) for o in sm.obj]; ge = punkt((SMX + 2.2, SMY - 6, 20), 1500, (1, .76, .46), 1.); TH_, TW = 2.05, 3.15; UX = 1.7
    def hu(t):       # der Umarmer läuft an, drückt uns und rennt weiter
        y = 4.6 + 23 * max(0, TH_ - t); u = z_(t, TH_ - .35, TH_ + .08); P = rennt(t, UX, y + 23 * t, 0, 23., .2, 6, (-4, 0, 0)) if t < TH_ else steht(t, UX, -4.6, 0, .5, (2, -14, 10 + 3 * math.sin(t * 9)), 7); w = P['wurzel']; P['wurzel'] = (w[0], w[1], -y, 0); P['ort'] = P['wurzel']
        for q, v in (('L', 1), ('R', -1)): g = mische((UX + v * 3.1, 15.2 + .4 * math.sin(t * 20), -y + 2.0), (UX - .6 + v * 1.9, 14.9, -y + 3.9), u); arm(P, q, g, ein(mische((v * .7, .5, .5), (-v * .35, .1, 1), u)), ein(mische((-v * .2, -.1, 1), (-v, 0, .2), u)), (v, -.5, -.3), OFFEN, None, 7.)
        return reicht(P)
    F = Buerger('j_gelb', hu, D)
    def h(t): P = ichhaltung(t, 0, 0, 2); W = welt_(0, 0, 2); u = z_(t, TH_ - .7, TH_ - .1); [arm(P, q, W(v * (2.0 + .5 * u), 2.7 + .8 * u, 12.0 + 1.9 * u), ein(W(v * .15, .8, .45) - W(0, 0, 0)), ein(W(-v * .5, .25, .8) - W(0, 0, 0)), None, OFFEN, None, 9.) for q, v in (('L', -1), ('R', 1))]; return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t):
        for o, a, x, y, v, ph in A: yy = y - v * t; e = 5.9 if x > 0 else 4.9; LF.setze(o, a, t, x + math.copysign(max(0, e - abs(x)), x) * float(weich(np.clip((11.5 - yy) / 6.5, 0, 1))), yy, 0, ph); o.hide_render = yy < -1
        F.zeit(t); I.zeit(t); wo(t, 1.4, 0, .6); sm.zu(z_(t, 1.10, 1.16) - z_(t, 1.24, 1.30)); sm.zeit(t); [setattr(o, 'hide_render', t > TH_) for o in sm.obj]; q = z_(t, TH_ - .05, TH_ + .12); sicht(k, 0, 0, dreht(t, (0, -3), (.4, -7), (1.6, -7), (TH_, 3), (D, 4)), -4 + 3 * q, t, roll=3.0 * q * math.sin((t - TH_) * 4.5), dazu=np.array([0, -.5 * q, 0]) + beben(t, TH_, .22))
    return g
# ---- 10: der Hörer baumelt, hinten läuft die Menge nach Westen
@szene_
def ende(b, p):
    s, k = bau(b, p, .25, 8.); D = DA['ende']; R = grenze(ost=False); hell_(R, 0.); R['schein'].data.energy = 0; w_ = spot((4, 16, 34), (0, -40, 8), 260000, (1, .84, .58), 60, 2., .8); LF = Laeufer(); r = np.random.default_rng(5); A = []; K = LF.jacken; HX = -3.55
    for i in range(70): x = [2.4, 5.2, 8.0, 11.0][i % 4] + r.uniform(-.7, .7); y = -128 + 2.55 * i + r.uniform(-2, 2); a = K[(i * 5 + i // 5) % 6]; A.append((LF.neu(a), a, x, y, r.uniform(20, 24), r.random()))
    G = Mann('petrow', lambda t: steht(t, -5.2 + 7.6, 23, 30 + 130 * z_(t, .5, 1.2), .05, (0, 20 * math.sin(t * 1.3), 0)), D); e, m = telefon34(); ho = hoerer(m, 1.4); sn = Schnur(m, n=13); hl = licht((-1.0, 3.6, 16.5), (-3.6, -1, 9.5), 1250, (1, .88, .66), 2.); hl.visible_camera = False; T = [wort('ende', 'Hallo', i) for i in (0, 1)]
    def g(t):
        for o, a, x, y, v, ph in A: LF.setze(o, a, t, x, y - v * t, 0, ph); o.hide_render = y - v * t > -5 - 2 * (x < 4)
        G.zeit(t); n = sum(puls(t, a - .02, a + .04, a + .34, a + .42) for a in T); a = math.radians(5 + 10 * math.exp(-t * .30) * math.cos(t * 4.6)); b_ = math.radians(5 * math.sin(t * 3.1 + 1)); o0 = np.array([HX, TY, TH - .05]); d = np.array([math.sin(a), math.sin(b_), -math.cos(a)]); d /= np.linalg.norm(d); c = o0 + d * 2.9 + zittern(t, .045 * n); tw = .55 * math.sin(t * 1.7 + .6) + .15; setz_mat(ho, c, (math.cos(tw), -math.sin(tw) * -1, 0), d); bpy.context.view_layer.update(); oben = ho.matrix_world @ Vector((0, 0, -1.75)); sn.setze(oben, tuple(o0 + [.02, 0, .12]), .0); v = float(weich(t / D)); kam(k, np.array([-3.2 + .15 * v, 4.5 - .8 * v, 13.0]) + wackel(t, .03), (-3.6, -60, 2.0), 22, 5.4, hoch=.20)
    sk = Schnur(m, n=8); sk.setze((TX + .35, TY - 1.38, TH + .45), (HX - .02, TY, TH + .10), .0); return g
# ---- Titelbild (kein Teil des Films)
DA['titel'] = 1.
@szene_
def titel(b, p):
    s, k = bau(b, p, -.05, 8.); R = grenze(west=False); sb = Schlagbaum(); sb.setze(0, 20); menge(Masse(haltungen=('winkt', 'winkt2', 'jubel')), 1.15, 8.6, 100., 9)(0, 1.); m = lack('telefoncreme', (.80, .66, .36), .3, .03); ho = hoerer(m, 1.05); licht((-5, -13, 21), (0, -2, 15), 2600, (1, .86, .66), 4); licht((8, 1, 22), (0, -2, 15), 1200, (.55, .70, 1.), 3)
    def h(t): P = steht(t, .1, 2.2, 6, .05, (3, -8, -7)); am_stab(P, 'R', (-1.38, 15.85, 3.05), (-.25, .90, -.36), (-.35, .10, 1.), (-1, -.8, -.1)); return arm(P, 'L', (2.9, 13.3, 3.6), (.15, 1, .1), (0, -.1, 1), (1, -.8, -.2), OFFEN, None, 9.)
    f = Mann('petrow', h, 0)
    def g(t): f.zeit(0); halte(ho, f, 'R', (1, .1, -.35)); kam(k, (.2, -9.9, 14.4), (.1, 4, 15.7), 25.5, 8., hoch=.08)
    return g
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle'); L = list(range(round(DA[n] * FPS))) if alle else [min(int(round(float(x) * FPS)), round(DA[n] * FPS) - 1) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png') or not alle]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        try:
            t1 = time.time(); orte_echt.zz.bit_generator.state = ZZ0; f = SZ[n](b, p); print('AUFBAU', n, round(time.time() - t1, 1), flush=True)
            for i in L:
                if alle:
                    try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                    except FileExistsError: continue
                t0 = time.time(); S1.malen(f, i, f'{o}/{i:04d}.t.png', None, 5, 62); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
        except Exception as x:
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-6:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
