# Pompeji in der Ich-Sicht: alle Einstellungen. szenen33.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from bau33 import *; from bau33 import _L
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def bau(b, p, bel=-.62, blende=11.): _L.clear(); s = bereit(b, p, bel=bel); rasch(); return s, kamera((0, -30, 12), (0, 0, 12), 21, blende)
def puls(t, a, b, c, d): return z_(t, a, b) * (1 - z_(t, c, d))
def beben(t, t0=0., g=.35): q = t - t0; return np.array([math.sin(q * 71), math.cos(q * 63 + 1), math.sin(q * 83 + 2)]) * g * math.exp(-max(q, 0) * 5.5) * (q >= 0)
def zittern(t, g): return np.array([math.sin(t * 53), .6 * math.cos(t * 47), math.sin(t * 61 + 1)]) * g
def schritt(t, f=2.9, h=.34, s_=.16): return np.array([s_ * math.sin(math.pi * f * t), 0, h * abs(math.sin(math.pi * f * t)) - h * .5])
def halt2(P, w, r, v, h, breit=.92, hoch_=0., d=None):       # beide Hände halten etwas Rundes zwischen sich, Mitte bei (rechts, voraus, hoch)
    for q, s_ in (('L', -1), ('R', 1)): arm(P, q, w(r + s_ * (breit + .26), v - .95, h - .30 + hoch_), ein(w(s_ * -.10, 1, .18) - w(0, 0, 0)), ein(w(-s_, .10, .35) - w(0, 0, 0)), ein(w(s_ * .7, -.3, -1) - w(0, 0, 0)), {'1': (.25, .25, .1), '2': (.22, .35, .25), '3': (.24, .38, .25), '4': (.28, .40, .25), '5': (.34, .42, .25)}, (8, 4), 6.)
    return P
def rennt(t, x, y0, dreh, tempo=24., ph=0., schief=10., kopf=(0, 0, 0)):       # Lauf: Strecke läuft nach „dreh“ (180 = von uns weg, +y)
    T_ = .56; a = 2.7; w = math.radians(dreh); s_ = tempo * t; X, Zz = x + math.sin(w) * s_, -y0 + math.cos(w) * s_; c = t / T_ + ph; P = steht(t, X, Zz, dreh, .25 + .22 * math.cos(4 * math.pi * c), kopf, schief, 9 * math.sin(2 * math.pi * c)); F = []
    for o in (0., .5): q = (c + o) % 1; F.append((a - 2 * a * q / .5, 0.) if q < .5 else (-a + 2 * a * float(weich((q - .5) / .5)), 2.4 * math.sin(math.pi * (q - .5) / .5)))
    beine(P, (.55, F[0][0]), (-.55, F[1][0]), F[0][1], F[1][1], 4); return P
def laufarme(P, t, ph=0.):       # angewinkelte Arme im Lauf
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); c = 2 * math.pi * (t / .56 + ph)
    for q, v in (('L', 1), ('R', -1)): s_ = -v * math.sin(c); arm(P, q, np.asarray(w[:3]) + R @ np.array([v * 2.0, 11.9 + .8 * s_, 1.0 + 2.2 * s_]), R @ ein((-.25 * v, .55, .8)), R @ np.array([-v, 0, .1]), R @ np.array([v * .5, -.5, -1.]), FAUST, (20, 10), 0.)
    return P
def haelt_kissen(P, t=0., u=1.):       # beide Hände am Kissen
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); g = lambda p: np.asarray(w[:3]) + R @ np.array(p)
    for q, v in (('L', 1), ('R', -1)): frei(P, q, u, g((v * 2.55, 17.2, .55)), R @ ein((-.35 * v, .92, .1)), R @ np.array([-v, .0, -.1]), {'1': .2, '2': .25, '3': .28, '4': .32, '5': .36}, R @ np.array([v, -.6, -.3]), (0, 0, .8), t, 4.)
    return P
def brett(n=3, m=None):       # Backbrett mit Broten, Mitte = Ursprung
    T = [quader((0, 0, 0), (7.6, 2.7, .26), lack('brett33', (.40, .19, .07), .6), .05)]; k = m or brotstoff('kruste35'); T += [laib(-2.4 + 2.4 * i, 0, .14, 1.14, k, i * 1.1, i) for i in range(n)]; return leer('brett', *T)
def traegt_brett(P, e, t, hoch_=11.4, vor=2.9, kipp=0.):
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); g = lambda p: np.asarray(w[:3]) + R @ np.array(p)
    for q, v in (('L', 1), ('R', -1)): arm(P, q, g((v * 2.9, hoch_ - .62, vor - .75)), R @ ein((-.15 * v, .25, 1)), R @ np.array([-.1 * v, 1, -.1]), R @ np.array([v * .8, -1, -.5]), {'1': (.1, .1, .1), '2': (.25, .25, .1), '3': (.26, .26, .1), '4': (.28, .28, .1), '5': (.3, .3, .1)}, (0, 0), 5.)
    c = g((0, hoch_, vor)); e.location = (c[0], -c[2], c[1]); e.rotation_euler = (0, math.radians(kipp), math.radians(w[3])); return P
GR = 1.6       # Abstand der Griffe an der Ofentür
# ---- 1: das Brot kommt in den Ofen, die Erde zittert
@szene_
def ofen_(b, p):
    s, k = bau(b, p, -.42); D = DA['ofen']; R = backstube(); Himmel(); sonne((40, -20, 40), 2.4, (1, .86, .62)); spot((9, -7, 26), (-2, 8, 9), 17000, (1, .95, .86), 70, 1.2, .8); aussen(); m = lack('schieber', (.46, .24, .09), .6); sch = leer('brotschieber', rohr([(0, -9, 0), (0, 2.2, 0)], .20, m, 14), quader((0, 3.9, -.05), (2.9, 3.6, .16), m, .05)); br = laib(0, 4.0, .05, 1.16, brotstoff('kruste36', (.72, .40, .14)), .3); br.parent = sch
    W = welt_(0, 1.0, 0); G = lambda t: float(kv(t, (-.3, 1.0), (.15, 2.0), (1.05, 4.9), (1.5, 5.0), (2.0, 4.5)))
    def h(t):
        P = ichhaltung(t, 0, 1.0, 0); P = {**P}; z = 12.1; y = G(t); z_r = zittern(t, .05 * z_(t, .8, 1.6)); am_stab(P, 'L', W(-.05, y - .55, z) + z_r, (.05, .1, -1), (-.55, .85, 0), (-1, -1, .2)); am_stab(P, 'R', W(.05, y - 2.9, z - .05) + z_r, (.05, .1, -1), (.55, .85, 0), (1, -1, .3)); return P
    f = Ich(h, D); kr = [(o, o.location.copy()) for o in R['kruege']]; st_ = ascheflocken(70, ((-6, 6), (5, 8.2), (11, 24)), 3, (.02, .045))
    def g(t):
        f.zeit(t); y = G(t); q = z_(t, .85, 1.9); zr = zittern(t, .05 * z_(t, .8, 1.6)); sch.location = (zr[0], 1.0 + y - 1.2, 12.1 + zr[1]); st_(t, 7. * q + .1)
        for i, (o, l) in enumerate(kr): a = q * .09 * math.sin(t * 47 + i * 2); o.rotation_euler = (a, a * .7, 0); o.location = l + Vector((0, 0, abs(a) * .6))
        augen(k, 0, 1.0, -5 + 7 * t / D, -13 + 3 * t / D, 21, 0, .13, dazu=zittern(t, .07 * q) + [0, .5 * z_(t, 0, 1.2), .3]); return
    return g
def aussen(vulkan=True, leute=False, y=-50.):       # was man durch die offene Ladenseite sieht: Gasse, Häuser, der Vesuv in der Ferne
    B_ = Bau(); roemhaus(B_, 56, 34, -90, 36, 'tuerkis', 's_gelb', 34, 1, 'm_gelb', 3); roemhaus(B_, 66, -66, -90, 40, 'lachs', 's_blau', 30, 1, 'm_blau', 4); roemhaus(B_, 90, 82, -90, 40, 'creme', 's_rot', 30, 1, None, 6); B_.lage(RX + 4, 0, -90); B_.box('gehweg', (0, 0, .5), (160, 7, 1.)); B_.fertig(strassenstoffe(), .1); netz('gasse', [(RX, -300, -.02), (400, -300, -.02), (400, 300, -.02), (RX, 300, -.02)], [(0, 1, 2, 3)], pflasterstoff((.30, .28, .27), (.44, .41, .38), (.36, .33, .31)))
    zy = glatt('zypresse', (.030, .13, .055), .95, .25, .2); [dreh('zypresse', [(.3, 0), (.4, 2), (2.6, 7), (2.9, 14), (1.9, 26), (.0001, 36)], zy, 18, (x, y_, 0)) for x, y_ in ((120, 8), (132, 18), (126, -78), (140, -92))]
    if vulkan: v, _ = gruppe(vesuv, 420, y, 92); c, st_ = pinie(420, y, 78, 1.); return c, st_
# ---- 2: der Knall. Blick zur Tür: der Berg
@szene_
def berg(b, p):
    s, k = bau(b, p, -.50); D = DA['berg']; backstube(regal=False); Himmel(oben=(.05, .24, .62), unten=(.72, .80, .86)); so = sonne((-60, -80, 70), 4.2, (1, .88, .68)); spot((6, -6, 27), (13, 2, 10), 30000, (1, .84, .62), 80, 1.5, .9); c, gl = aussen(); T1, T2 = wort('berg', 'Chef'), wort('berg', 'Berg')
    def h(t):
        d = float(kv(t, (0, 104), (T1 - .28, 100), (T1 + .08, -48), (T2 - .15, -46), (T2 + .25, -28))); u = z_(t, T2 - .30, T2 + .05); P = steht(t, 13.2, -2.6, d, .06, tuple(kv(t, (0, (-10, 6, 0)), (T1 - .2, (-8, 0, 0)), (T1 + .1, (2, -12, 4)), (T2 - .1, (0, 0, 0)), (T2 + .30, (-4, 42, 0)), (T2 + .75, (4, -14, 8)))), 0, 0); return frei(P, 'L', u, (17.4, 15.9 + .1 * math.sin(t * 7), 1.6), (.60, .30, .72), (.1, -1, 0), ZEIGT, (.5, -1, .5), (0, .4, .6), t, 0.)
    f = Puppe('gehilfe', h, D); W = welt_(5.2, -1.6, 82); I = Ich(lambda t: (lambda P, u: [arm(P, q, W(v * (1.9 + .5 * u), 3.3 + 1.0 * u, 13.3 + 1.2 * u), ein(W(v * -.15, .6, .8) - W(0, 0, 0)), ein(W(v * -.2, 1, -.25) - W(0, 0, 0)), None, OFFEN, None, 9.) for q, v in (('L', -1), ('R', 1))] and P)(ichhaltung(t, 5.2, -1.6, 82), puls(t, -.1, .18, .9, 1.5)), D); stn = Steine(26, (16, 34), (-26, 14), 60, 70, (.12, .28), 4)
    def g(t): f.zeit(t); I.zeit(t); u = float(weich((t + .10) / .42)); c.scale = (1, 1, .74 + .30 * z_(t, -.3, D)); c.rotation_euler = (0, 0, .10 * t); stn.setze(t - 1.2); v = t / D; augen(k, 2.2 + 3.0 * u + 1.0 * z_(t, .5, 2.3), -.6 - 1.0 * u, 34 + 44 * u, -6 + 14 * u + 2.5 * v, 21, 5 * math.sin(math.pi * min(1, t / .5)), .12, dazu=beben(t, 0, .55) + wackel(t, .05) + [.9 * v, 0, 0])
    return g
# ---- 3: auf der Straße, alle sehen hoch
@szene_
def strasse_(b, p):
    s, k = bau(b, p, -.15); D = DA['strasse']; strasse(); fu = licht((-9, -20, 24), (0, -6, 13), 3600, (1, .86, .70), 6); Himmel(oben=(.05, .24, .62), unten=(.72, .80, .86)); sonne((-46, -60, 62), 4.4, (1, .87, .66)); vesuv(14, 440, 104); c, gl = pinie(14, 440, 90, 1.08, 2); L = []
    for i, (a, x, y, d, ko) in enumerate((('t_blau', -9.5, 15, 168, -22), ('t_lila', 6.2, 20, 196, -24), ('t_gruen', 11.5, 9, 205, -20), ('t_rost', -2.0, 30, 176, -22), ('t_creme', -14, 32, 158, -20), ('t_petrol', 13.5, 38, 190, -22))):
        def h(t, x=x, y=y, d=d, ko=ko, i=i): u = z_(t, .2 + .15 * i, .7 + .15 * i); P = steht(t, x, -y, d - 20 * (1 - u), .05, (ko * u, 8 * math.sin(t * 1.1 + i), 0), -2 * u, 0, 0, i); return frei(P, 'R', u, (x + (1.2 if i % 2 else 2.0), 17.6, -(y + 2.6)), (.05, .62, -.78), (-1, 0, 0), ZEIGT, None, (0, 0, .4), t, 0.) if i in (0, 3) else haelt_kopf(P, t, u) if i in (2, 4) else P
        L.append(Puppe(a, h, D))
    br = laib(0, 0, 0, 1.25, brotstoff('kruste36'), .4); X = lambda t: (-9.5 + 6.5 * float(weich(t / 1.6)), -14 + 9 * t / D); BL = lambda t: 34 * (1 - float(weich(t / 1.3))) - 2
    def hi(t): x, y = X(t); W = welt_(x, y, BL(t)); return halt2(ichhaltung(t, x, y, BL(t)), W, .5, 4.1, 13.5 + .12 * math.sin(t * 9) - 1.2 * z_(t, 1.3, 2.4), 1.22)
    I = Ich(hi, D)
    def g(t): [q.zeit(t) for q in L]; I.zeit(t); x, y = X(t); W = welt_(x, y, BL(t)); q = W(.5, 4.1, 13.5 + .12 * math.sin(t * 9) - 1.2 * z_(t, 1.3, 2.4)); br.location = (q[0], -q[2], q[1] - .45); br.rotation_euler = (math.radians(-14), 0, .4 - math.radians(BL(t))); c.scale = (1.08, 1.08, 1.0 + .07 * t); c.rotation_euler = (0, 0, .06 * t); u = z_(t, .9, 2.3); augen(k, x, y, BL(t), -5 + 15 * u, 21, 0, .11, dazu=schritt(t, 2.0, .28) * (1 - .7 * u) + wackel(t, .04))
    return g
def haelt_kopf(P, t, u):       # Hände am Kopf vor Schreck
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); g = lambda p: np.asarray(w[:3]) + R @ np.array(p)
    for q, v in (('L', 1), ('R', -1)): frei(P, q, u, g((v * 1.75, 15.9, .7)), R @ ein((-.25 * v, .95, -.25)), R @ np.array([-v, .0, -.1]), OFFEN, R @ np.array([v, -.5, .2]), (0, 0, .7), t, 5.)
    return P
# ---- 4: es regnet Steine
@szene_
def steine(b, p):
    s, k = bau(b, p, .05); D = DA['steine']; strasse(saat=1); hi = Himmel(oben=(.10, .16, .30), unten=(.62, .58, .52)); hi.dunkel(.30); sonne((-46, -60, 62), 3.2, (1, .80, .58)); vesuv(14, 440, 104); c, gl = pinie(14, 440, 90, 1.25, 2); stn = Steine(230, (-20, 20), (-3, 50), 46, 95, (.14, .40), 5, voll=.35); L = [Puppe(a, (lambda t, x=x, y=y, d=d, i=i: haelt_kopf(steht(t, x, -y, d, .5, (14, 6 * math.sin(t * 5 + i), 0), 9, 0, 0, i), t, 1.)), D) for i, (a, x, y, d) in enumerate((('t_gruen', 9.0, 15, -30), ('t_blau', -10.5, 20, 30), ('t_creme', 3.5, 34, 10)))]; W = welt_(-1.5, -10, 4); ta, tb = .30, .78; hm = np.array([-.35, 5.2, 14.5]); m2 = glatt('bims2', (.52, .47, .43), .95, .25, 1.5); S = []
    for i in range(2): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.); r = np.random.default_rng(i); V = np.array([v.co[:] for v in bm.verts]); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); V *= (1 + .16 * np.sin(V @ r.normal(size=3) * 3 + 1) + .09 * np.sin(V @ r.normal(size=3) * 6))[:, None] * (.42, .34)[i]; S.append(netz('fang', V, F, m2, True))
    def hand(t): return hm + [0, 0, -.55 * math.exp(-max(t - ta, 0) * 7) * math.sin(max(t - ta, 0) * 16) * (t > ta) - .30 * math.exp(-max(t - tb, 0) * 8) * math.sin(max(t - tb, 0) * 18) * (t > tb) + .25 * z_(t, -.2, .25)]
    def h(t): P = ichhaltung(t, -1.5, -10, 4); q = hand(t); return arm(P, 'L', W(q[0] - .1, q[1] - 1.1, q[2] - .25), ein(W(.18, 1, .05) - W(0, 0, 0)), ein(W(.05, -.12, 1) - W(0, 0, 0)), ein(W(-.8, -.2, -1) - W(0, 0, 0)), {'1': (.2, .2, .1), '2': (.16, .28, .2), '3': (.16, .30, .2), '4': (.2, .32, .2), '5': (.24, .34, .2)}, (0, 0), 8.)
    I = Ich(h, D)
    def g(t):
        [q.zeit(t) for q in L]; I.zeit(t); stn.setze(t); q = hand(t)
        a = W(q[0] + .02, q[1] + .05, q[2] + .28 + (max(0, ta - t) * 62)); S[0].location = (a[0], -a[2], a[1]); S[0].rotation_euler = (min(t, ta) * 9, 1, min(t, ta) * 7); n = max(t - tb, 0); a = W(q[0] + .55 + 3.5 * n, q[1] + .2 - .5 * n, q[2] + .55 + max(0, tb - t) * 62 + 7 * n - 30 * n * n); S[1].location = (a[0], -a[2], a[1]); S[1].rotation_euler = (t * 8, t * 5, 0); c.rotation_euler = (0, 0, .05 * t); augen(k, -1.5, -10, 4, -15 + 2 * t, 23, 0, .11, dazu=wackel(t, .05) + beben(t, ta, .10) + beben(t, tb, .08))
    return g
# ---- 5: Kissen auf dem Kopf
@szene_
def kissen_(b, p):
    s, k = bau(b, p, .05); D = DA['kissen']; strasse(saat=4); hi = Himmel(oben=(.10, .16, .30), unten=(.62, .55, .48)); hi.dunkel(.42); sonne((-46, -60, 62), 3.0, (1, .78, .56)); licht((0, -12, 24), (0, 6, 12), 5200, (1, .80, .60), 9); vesuv(-10, 440, 104); c, gl = pinie(-10, 440, 90, 1.3, 2); stn = Steine(200, (-20, 20), (2, 60), 46, 95, (.14, .36), 7, voll=.4); w = wort('kissen', 'Kein')
    A = kissen_auf(Puppe('t_blau', lambda t: laufarme(rennt(t, 6.6, 44, 2, 27, .1, 8), t, .1), D)); B2 = kissen_auf(Puppe('t_gruen', lambda t: haelt_kissen(rennt(t - .55, 9.5, 52, 6, 24, .4, 8), t), D), dreh_=8); C2 = kissen_auf(Puppe('t_lila', lambda t: laufarme(rennt(t, -11, -4, 176, 22, .3, 9), t, .3), D)); E_ = kissen_auf(Puppe('t_creme', lambda t: laufarme(rennt(t - .2, -8, 52, -3, 17, .7, 8), t, .7), D))
    def h(t): u = float(weich((t - .25) / 1.15)); x = -10.5 + 9.2 * u; P = gehen(t, x, -3.4, 90 - 86 * z_(t, 1.0, 1.5), 1.0, .01) if t > 1.35 else rennt(t, x, 3.4, 90, 0.01, .2, 6); P['ort'] = P['wurzel']; n = 11 * puls(t, w - .02, w + .12, w + .16, w + .34) + 7 * puls(t, w + .36, w + .46, w + .5, w + .7); P['head'] = (P['head'][0] + n, *P['head'][1:]); return haelt_kissen(P, t, z_(t, .75, 1.45))
    F = kissen_auf(Puppe('t_rost', h, D), kipp=-4)
    def g(t): [q.zeit(t) for q in (A, B2, C2, E_, F)]; stn.setze(t); c.rotation_euler = (0, 0, .05 * t); u = z_(t, .55, 1.35); augen(k, 1.2, -9.5, 7 - 17 * u, -3 + 1.5 * u, 23 + 3 * z_(t, 1.3, D), 0, .12, dazu=wackel(t, .07) + schritt(t, 1.3, .08))
    return g
# ---- 6: und das Brot?
@szene_
def brot_(b, p):
    s, k = bau(b, p, -.80); D = DA['brot']; backstube(); hi = Himmel(); hi.dunkel(.35); sonne((60, -40, 46), 2.6, (1, .78, .54)); spot((7, -7, 26), (-5, 6, 11), 26000, (1, .84, .62), 60, 1.2, .8); licht((3, -6, 18), (-4, 5, 13), 1100, (.8, .86, 1.), 6); e = brett(); T = wort('brot', 'Und'); tb = wort('brot', 'Gute')
    def h(t): P = steht(t, -3.9, -4.3, 47, .05, tuple(kv(t, (0, (6, -6, 0)), (T, (-2, 4, 0)), (T + .35, (-4, 6, 12)), (tb, (-2, 2, 13)), (D, (0, -2, 6)))), 0, 0); return traegt_brett(P, e, t, 11.3 + .9 * puls(t, T - .05, T + .28, tb + .2, D), 2.9)
    f = kissen_auf(Puppe('gehilfe', h, D), kipp=-3); st_ = ascheflocken(80, ((-9, 4), (1, 8), (9, 26)), 5, (.03, .06)); stn = Steine(20, (15, 30), (-9, 6), 50, 90, (.14, .3), 9)
    def g(t): f.zeit(t); st_(t, 5.); stn.setze(t); n = 5.5 * puls(t, tb + .02, tb + .18, tb + .24, tb + .46); u = z_(t, D - .28, D + .1); augen(k, 3.5, -2.5, -47 + 16 * u, -4 - n, 24, 0, .13, dazu=wackel(t, .05) + zittern(t, .025) + [-.5 * t / D, .5 * t / D, 0])
    return g
# ---- 7: 81 Brote im Ofen
@szene_
def zahl(b, p):
    s, k = bau(b, p, -.45, 16.); D = DA['zahl']; R = backstube(glut=1.25); Himmel().dunkel(.5); spot((0, -5, 24), (0, 9, 11), 9000, (1, .8, .6), 60, 1.2, .8); fl = R['g0']
    def g(t): [setattr(l.data, 'energy', e * (1 + .10 * math.sin(t * 11 + i) + .05 * math.sin(t * 23))) for i, (l, e) in enumerate(fl)]; u = float(weich((t + .15) / (D + .1))); kam(k, np.array([.5 - .6 * u, 6.8 + 2.8 * u, 14.6 - .1 * u]) + wackel(t, .04), (0, 18, 8.4), 19, 12, hoch=.13)
    return g
# ---- 8: draußen wird der Tag zur Nacht
@szene_
def nacht(b, p):
    s, k = bau(b, p, -.30); D = DA['nacht']; R = backstube(regal=False, glut=1.3); hi = Himmel(oben=(.10, .22, .46), unten=(.74, .72, .66)); so = sonne((60, -90, 70), 3.6, (1, .84, .62)); c, gl = aussen(); c.scale = (1.35, 1.35, 1.1); wa = spot((-1, 4, 17), (14, 0, 9), 16000, (1, .50, .18), 80, 1., .9); L = [kissen_auf(Puppe(a, lambda t, x=x, y=y, v=v, d=d, o=o: laufarme(rennt(t - o, x, y, d, v, o, 9), t, o), D)) for a, x, y, d, v, o in (('t_blau', 22, 20, 0, 27, 0), ('t_lila', 27, 34, 0, 26, .25), ('t_gruen', 21, -38, 180, 24, .5))]; stn = Steine(120, (16, 46), (-30, 26), 60, 95, (.16, .4), 8, voll=.3); vl = sonne((420, -60, 150), 0., (1, .36, .10), 6.); ob = licht((26, -6, 46), (24, 4, 8), 0, (1, .48, .24), 16); I = Ich(lambda t: arm(ichhaltung(t, 8.8, 2.6, 78), 'L', np.array([12.5, 14.6, -5.35]), ein((.50, .84, -.22)), ein((.15, -.05, -.98)), (-.2, -1, .6), OFFEN, None, 8.), D); fa = lack('pfosten', (.27, .115, .040), .6); quader((RX - .2, 6.3, 12.5), (2.4, .9, 25), fa, .08); a, e_ = wort('nacht', 'wird') - .05, wort('nacht', 'Nacht') + .05
    def g(t): [q.zeit(t) for q in L]; I.zeit(t); stn.setze(t); u = z_(t, a - .15, e_); hi.dunkel(u); so.data.energy = 3.6 * (1 - u) + .05; gl.default_value = 1 + 3.2 * u; wa.data.energy = 9000 + 26000 * u; vl.data.energy = 3.4 * u; ob.data.energy = 42000 * u; v = t / D; augen(k, 7.6 + 1.0 * v, 1.9 + .5 * v, 75 + 4 * v, 4, 21, 0, .11, dazu=wackel(t, .05))
    return g
# ---- 9: bleiben oder rennen
@szene_
def wahl(b, p):
    s, k = bau(b, p, -.35); D = DA['wahl']; R = backstube(regal=False, glut=1.5); hi = Himmel(); hi.dunkel(1.); c, gl = aussen(); gl.default_value = 4.2; c.scale = (1.35, 1.35, 1.1); spot((-2, 3, 19), (12, 0, 9), 30000, (1, .50, .18), 90, 1., .9); sonne((420, -60, 150), 2.6, (1, .36, .10), 6.); licht((6, -6, 20), (4, 6, 12), 2200, (.55, .50, .9), 7); spot((9, -4, 24), (2, 8, 11), 11000, (1, .70, .42), 60, 1., .8); tu = eisentuer(); tu.location = (6.9, 7.5, 10.45); tu.rotation_euler = (math.radians(-4), 0, 0); licht((26, -6, 46), (24, 4, 8), 42000, (1, .48, .24), 16); L = [kissen_auf(Puppe(a, lambda t, x=x, y=y, v=v, d=d, o=o: laufarme(rennt(t - o, x, y, d, v, o, 9), t, o), D)) for a, x, y, d, v, o in (('t_rost', 21, 21, 0, 27, .45), ('t_petrol', 26, 36, 0, 27, .5), ('t_creme', 30, -20, 180, 25, .55))]; stn = Steine(110, (16, 44), (-26, 26), 60, 95, (.16, .4), 8, voll=.3); W = welt_(6.0, 1.6, 20); x = wort('wahl', 'Oder')
    def h(t): P = ichhaltung(t, 6.0, 1.6, 20 + 22 * z_(t, x - .2, x + .1)); am_stab(P, 'L', np.array([6.9 - GR, 10.45 + 3.1, -(7.5 - 1.50)]), (0, 1, 0), (-.25, .1, -1), (-1, -.8, .3)); u = z_(t, x - .22, x + .12); return arm(P, 'R', mische((9.0, 11.2, .6), (11.4, 14.0, -.5), u), ein((.96, .30, -.1)), ein((-.05, -.2, -1)), (0, -1, .8), OFFEN, None, 12.)
    I = Ich(h, D)
    def g(t): [q.zeit(t) for q in L]; I.zeit(t); stn.setze(t); u = float(weich((t - x + .24) / .24)); v = z_(t, x + .5, D + .1); augen(k, 6.0, 1.6, -26 + 110 * u - 3 * v, -15 + 19 * u, 21, -7 * math.sin(math.pi * u), .12, dazu=wackel(t, .07) + zittern(t, .03))
    return g
# ---- 10: der Ofen geht zu
@szene_
def zu(b, p):
    s, k = bau(b, p, -.35); D = DA['zu']; R = backstube(glut=1.5); Himmel().dunkel(1.); fu = spot((7, -5, 24), (0, 8, 12), 15000, (1, .66, .40), 70, 1.2, .8); licht((-7, -5, 20), (0, 7, 12), 2600, (.60, .55, 1.), 7); tu = eisentuer(); T = wort('zu', 'zu') - .02; Y = lambda t: float(kv(t, (-.1, 5.3), (.18, 5.5), (T - .22, 6.9), (T, OFEN['y'] - .22), (D, OFEN['y'] - .22))) + .18 * math.exp(-max(t - T, 0) * 14) * math.sin(max(t - T, 0) * 50) * (t > T) * -1; ZT = lambda t: 9.1 + 1.3 * z_(t, .05, T - .14); yk = lambda t: Y(t) - 1.35 - 4.3; fu_ = [(l, e) for l, e in R['g0']]; gs0 = R['gs'].default_value
    def h(t):
        P = ichhaltung(t, 0, yk(t), 0)
        for q, v in (('L', -1), ('R', 1)): am_stab(P, q, np.array([v * GR, ZT(t) + 3.1, -(Y(t) - 1.35)]), (0, 1, 0), (v * .25, .1, -1), (v, -1, .3))
        return P
    I = Ich(h, D)
    def g(t): I.zeit(t); tu.location = (0, Y(t), ZT(t)); u = z_(t, T - .05, T + .05); [setattr(l.data, 'energy', e * (1 - .97 * u)) for l, e in fu_]; augen(k, 0, yk(t), 1.5 * math.sin(t * 4), -17, 20, 0, .13, dazu=wackel(t, .04) + beben(t, T, .42) + [0, 0, .2])
    return g
# ---- 11: rennen. Zwischen den Leuten steht der Schattenmann
@szene_
def rennen(b, p):
    s, k = bau(b, p, -.30); D = DA['rennen']; strasse(saat=2, licht=.55, dunkel=.5, laenge=190, y0=-70); hi = Himmel(horizont=(1., .46, .16)); hi.dunkel(1.); sonne((-20, -80, 46), 2.1, (1, .50, .26), 4.); licht((0, -20, 40), (0, 40, 8), 60000, (.70, .55, .95), 30); tor33(0, 176); Y = lambda t: -38 + 25.5 * t; X = lambda t: 1.6 + .9 * math.sin(t * 1.1); stn = Steine(330, (-20, 20), (-30, 120), 46, 95, (.16, .42), 11, voll=.45); fl = ascheflocken(240, ((-14, 14), (-30, 90), (3, 34)), 6, (.03, .07)); YS, XS = 31., -8.6; L = []
    for a, x, y, v, o, ki in (('t_blau', 5.4, -12, 25, .0, 1), ('t_rost', -3.6, 4, 24, .35, 1), ('t_lila', 9.2, 16, 23, .6, 2), ('t_gruen', -12.0, -4, 27, .2, 0), ('t_petrol', 1.6, 34, 24, .8, 1)): L.append(kissen_auf(Puppe(a, lambda t, x=x, y=y, v=v, o=o, ki=ki: (haelt_kissen if ki == 2 else laufarme)(rennt(t, x, y, 180, v, o, 10), t, *(() if ki == 2 else (o,))), D), dreh_=6 * o))
    for a, x, y, d in (('t_creme', -12.8, 32, 150), ('t_blau', -10.6, 38, 200), ('t_rost', -11.4, 25.5, 170)): L.append(kissen_auf(Puppe(a, lambda t, x=x, y=y, d=d: haelt_kissen(steht(t, x, -y, d, .12, (12, 9 * math.sin(t * 3 + x), 0), 5, 0, 0, x), t, 1.), D)))
    sm = SchattenFigur(lambda t: steht(t, XS, -YS, float(np.degrees(math.atan2(X(t) - XS, YS - Y(t)))) * .8, .02, (1, float(np.degrees(math.atan2(X(t) - XS, YS - Y(t)))) * .2, 0), ph=2), D); ge = punkt((XS + 1.5, YS - 7, 21), 900, (1, .74, .46), 1.)
    def h(t):
        x, y = X(t), Y(t); P = ichhaltung(t, x, y, 0); W = welt_(x, y, 0); c = 2 * math.pi * t * 1.45
        for q, v in (('L', -1), ('R', 1)): s_ = v * math.sin(c); arm(P, q, W(v * 2.1 - .45 * v * max(s_, 0), 2.7 + 1.9 * s_, 13.2 + 1.5 * s_), ein(W(-.30 * v, .75, .60) - W(0, 0, 0)), ein(W(-v, .0, -.15) - W(0, 0, 0)), ein(W(v * .6, -.6, -1) - W(0, 0, 0)), {'1': (.1, .15, .2), '2': (.30, .40, .25), '3': (.34, .45, .28), '4': (.38, .48, .3), '5': (.42, .5, .3)}, (0, 0), 3.)
        return P
    I = Ich(h, D)
    def g(t): [q.zeit(t) for q in L]; sm.zu(z_(t, 1.30, 1.35) - z_(t, 1.42, 1.48)); sm.zeit(t); I.zeit(t); stn.setze(t); fl(t, 7.); x, y = X(t), Y(t); augen(k, x, y, 2.0 * math.sin(t * 1.3) - 4 * puls(t, .7, 1.3, 1.9, 2.4), 1.5, 22, 2.2 * math.sin(2 * math.pi * 1.45 * t), .11, dazu=schritt(t, 2.9, .55, .24))
    return g
def tor33(x, y):       # Stadttor am Ende der Straße, dahinter Meer und heller Streifen
    B_ = Bau(); B_.lage(x, y, 0); [B_.box('stein', (q * 19, 0, 17), (18, 10, 34)) for q in (-1, 1)]; B_.box('stein', (0, 0, 30), (40, 10, 9)); B_.box('strich', (0, 0, 35.2), (58, 12, 1.6)); B_.fertig(dict(stein=glatt('torstein', (.50, .38, .26), .9, .2), strich=glatt('torsims', (.62, .50, .36), .85, .1)), .2); w, mp = wasserstoff((.10, .10, .14)); netz('meer', [(-900, y + 30, -6), (900, y + 30, -6), (900, 1600, -6), (-900, 1600, -6)], [(0, 1, 2, 3)], w)
# ---- 12: am nächsten Morgen ist Pompeji verschwunden
@szene_
def weg(b, p):
    AS = 46.
    s, k = bau(b, p, -.30, 16.); D = DA['weg']; strasse(saat=3, laenge=230, y0=-60); B_ = Bau(); K = list(ROEM)
    for i, (x, y) in enumerate((x, y) for y in (20, 66, 112, 160, 210) for x in (-118, -76, 76, 118)): roemhaus(B_, x + 4 * math.sin(i * 3), y, 0, 34, K[i % 6], ('s_rot', 's_blau', 's_gruen', 's_gelb')[i % 4], 24 + 7 * (i * 7 % 3), 1, None, i)
    B_.fertig(strassenstoffe(), .1); hi = Himmel(oben=(.34, .38, .48), unten=(.98, .80, .58), wolke=(.95, .80, .66), menge=.60, horizont=(.50, .22, .12)); so = sonne((-70, 60, 34), 2.6, (1, .76, .50), 3.); fl_ = licht((20, -40, 110), (0, 60, 20), 200000, (.80, .84, 1.), 60); vesuv(30, 520, 92, 240, True, .72); g_ = 90; Xg, Yg = np.meshgrid(np.linspace(-420, 420, g_), np.linspace(-120, 700, g_)); Zg = 1.6 * np.sin(Xg * .043 + 1) * np.cos(Yg * .037) + .9 * np.sin(Xg * .11 + Yg * .07); a = netz('asche', np.stack([Xg, Yg, Zg], -1).reshape(-1, 3), [[j * g_ + i, j * g_ + i + 1, (j + 1) * g_ + i + 1, (j + 1) * g_ + i] for j in range(g_ - 1) for i in range(g_ - 1)], glatt('asche33', (.43, .41, .41), .98, .10, .05)); fl = ascheflocken(260, ((-40, 40), (-40, 60), (30, 90)), 8, (.06, .15)); sb = sonnenball(-150, 690, 74, 34, 3.6, (1., .66, .30)); ki = kissen_ding((.62, .016, .010)); w = wort('weg', 'verschwunden')
    def g(t): u = .86 * z_(t, -.25, 1.15) + .14 * z_(t, .8, D + .2); sb.location.z = 58 + 34 * t / D; a.location.z = -2 + AS * u; hi.dunkel(1 - z_(t, .1, 1.25)); so.data.energy = .3 + 2.6 * z_(t, .5, 1.4); fl_.data.energy = 90000 + 110000 * u; fl(t, 9. * (1 - .7 * u) + 1.); ki.location = (3.6, -18, -2 + AS * u + .35 + 20 * (1 - u) ** 2); ki.rotation_euler = (.30, .22, .5); v = t / D; kam(k, np.array([-10 + 12 * v, -66 + 22 * v, 66 - 6 * v]) + wackel(t, .06) + beben(t, 0, .5), (2, 120, 22), 22, 90, hoch=.10)
    return g
def kissen_ding(c, gr=1.5):       # einzelnes Kissen als Gegenstand
    n = 26; V, F = [], []; G = np.linspace(-1, 1, n)
    for s_ in (1, -1):
        for a in G:
            for b_ in G: r = max(abs(a), abs(b_)); V.append((a * 2.15, b_ * 1.65, s_ * .62 * max(1 - r ** 3.2, 0) ** .55))
    for q in range(2):
        for i in range(n - 1):
            for j in range(n - 1): x = q * n * n + i * n + j; f = [x, x + n, x + n + 1, x + 1]; F.append(f if q == 0 else f[::-1])
    o = netz('kissending', np.array(V) * gr, F, glattstoff('kissending', c, .9, .3), True); return o
# ---- 1862: die Ausgrabung
def grabung(**w):
    wa = glatt('ruine', (.66, .42, .20), .95, .22, .25); R = ofen(True, 0., wand=wa, X0=-17, X1=15, Z1=21, **w); r = np.random.default_rng(6); B_ = Bau(); B_.lage(0, OFEN['y'], 0); M = dict(putz=wa, stein=glatt('bruch', (.52, .40, .27), .95, .25, .4), asche=glatt('aschewand', (.60, .55, .49), .98, .16, .10), sockel=glatt('sockel62', (.10, .24, .24), .9, .25), holz=glatt('holz62', (.42, .24, .10), .7, .25, .5)); B_.box('sockel', (-12, .10, 4.3), (9, .4, 8.6)); B_.box('sockel', (11, .10, 4.3), (8, .4, 8.6)); [B_.box('stein', (-16 + 2.5 * i, -1.2, 21.3 + r.uniform(-.3, 1.5)), (2.5, 3.2, r.uniform(1.4, 4.2))) for i in range(13)]; B_.lage(-17, 0, 90); [B_.box('stein', (-20 + 3.6 * i, -1.2, 6 + 1.0 * i * .9), (3.6, 2.4, 12 + 1.8 * i)) for i in range(9)]; B_.lage(0, 60, 0); [B_.box('asche', (-90 + 15 * i, r.uniform(-4, 4), 20), (15.5, 16, 46 + r.uniform(-5, 6))) for i in range(13)]; B_.lage(44, 10, -90); [B_.box('asche', (-60 + 15 * i, r.uniform(-4, 4), 18), (15.5, 16, 42 + r.uniform(-5, 6))) for i in range(9)]; B_.lage(-60, 10, 90); [B_.box('asche', (-60 + 15 * i, r.uniform(-4, 4), 18), (15.5, 16, 42 + r.uniform(-5, 6))) for i in range(9)]
    B_.fertig(M, .25); netz('grabboden', [(-200, -200, 0), (200, -200, 0), (200, 200, 0), (-200, 200, 0)], [(0, 1, 2, 3)], glatt('sand', (.66, .55, .40), .98, .16, .15)); sl = glatt('saeule62', (.80, .74, .62), .8, .14, .5); [dreh('stumpf', [(1.9, 0), (1.9, .8), (1.5, 1.1), (1.45, h), (.0001, h + .3)], sl, 24, (x, y, 0)) for x, y, h in ((22, 14, 17), (30, 2, 11), (25, -14, 14))]
    Himmel(oben=(.07, .30, .74), unten=(.66, .84, .97)); return R
@szene_
def finden(b, p):
    s, k = bau(b, p, .15, 14.); D = DA['finden']; R = grabung(); so = sonne((26, 30, 60), 4.2, (1, .90, .72)); vo = licht((1.5, 7.6, 19), (-1, 1, 14), 2600, (1, .92, .78), 4); vo.visible_camera = False; tu = eisentuer(); T = wort('finden', 'öffnet') - .12; quader((0, -40, 20), (160, 4, 46), glatt('aschewand2', (.60, .55, .49), .98, .16, .10), .3); inn = licht((0, 9.2, 15), (0, 20, 11), 0, (1, .92, .78), 5); inn.visible_camera = False; da = licht((3, R['cy'] - 5, OFEN['z'] + 6.6), (0, R['cy'] + 1, OFEN['z']), 420, (.50, .62, 1.), 5); da.visible_camera = False; sp = [spot((x_, 6.2, OFEN['z'] + z_0), (x_ * .6, 24, OFEN['z'] + .6), 0, (1, .84, .58), 26, .1, .5) for x_, z_0 in ((-4.1, 3.0), (3.9, 3.4))]
    def h(t): u = z_(t, T + .25, T + .85); P = steht(t, -.9, -2.9 + 2.0 * (1 - u), 182, .05 + 1.4 * u, (8 * u, 10 * math.sin(t * 2), 0), 4 + 22 * u); return frei(P, 'L', u, (1.3, 11.9, -7.2), (.1, .15, -1), (-.2, -1, 0), OFFEN, None, (0, 0, .5), t, 6.)
    f = Puppe('forscher', h, D); f2 = Puppe('forscher2', lambda t: steht(t, 4.4, .6, 196, .05, (4, 0, 6 * math.sin(t * 2)), 3), D)
    def g(t):
        f.zeit(t); f2.zeit(t); q = max(t - T, 0); u = z_(t, T, T + .55); j = .10 * math.sin(t * 40) * puls(t, T - .55, T - .45, T - .1, T); tu.location = (j + 12 * u ** 1.4, OFEN['y'] - .22 - 1.6 * z_(t, T, T + .2), OFEN['z'] + .4 * u); tu.rotation_euler = (0, math.radians(-16) * u, 0); inn.data.energy = 5200 * u; da.data.energy = (420 + 480 * z_(t, 0, T)) * (1 - .8 * z_(t, T, T + .5)) + 700 * sum(math.exp(-((t - T - a_) / .05) ** 2) for a_ in (-.95, -.72, -.49)); v = float(weich(t / D)); kam(k, np.array([1.2 - .9 * v, R['cy'] + 4.4 - 2.6 * v, OFEN['z'] + 3.9 - .3 * v]) + wackel(t, .03), (0, 0, OFEN['z'] + 1.6), 21, 14, hoch=.12)
    return g
@szene_
def brote(b, p):
    s, k = bau(b, p, -.80, 14.); D = DA['brote']; leer_ = (52,); R = grabung(leer_=()); sonne((-16, -60, 46), 2.0, (1, .90, .72)); li = licht((0, 9.5, 15.2), (0, 18, 10.4), 1500, (1, .94, .84), 5); li.visible_camera = False; PL_ = np.array(R['platz']); i0 = int(np.argmin(np.hypot(PL_[:, 0] - .2, PL_[:, 1] - (R['cy'] - 8.3)))); br = R['brote'][i0]; p0 = np.array(br.location); W = welt_(0, 2.6, 0); G = lambda t: mische((p0[0], p0[1] - 2.6, p0[2] + .45), (.0, 5.3, 14.3), z_(t, .55, 1.35)) + [0, 0, .5 * math.sin(math.pi * z_(t, .55, 1.35))]
    def h(t): P = ichhaltung(t, 0, 2.6 + .8 * puls(t, -.3, .4, .7, 1.4), 0, .05); q = mische((0, 4.4, 13.6), G(t), z_(t, -.2, .45)); return halt2(P, W, q[0], q[1], q[2], 1.0 + .9 * (1 - z_(t, .15, .50)))
    I = Ich(h, D, 'ich62')
    def g(t): I.zeit(t); q = G(t); br.location = (q[0], 2.6 + q[1], q[2] - .45); br.rotation_euler = (.35 * z_(t, .7, 1.5), 0, .3 + .5 * z_(t, .6, 1.8)); augen(k, 0, 2.6 + .5 * puls(t, -.3, .4, .7, 1.4), 0, -14 + 2 * t / D, 21, 0, .13, dazu=wackel(t, .04) + [0, 0, .1])
    return g
@szene_
def durch(b, p):
    s, k = bau(b, p, -.58, 9.); D = DA['durch']; R = grabung(); sonne((-30, -50, 46), 4.6, (1, .89, .70)); licht((-6, -9, 20), (2, 4, 13), 1600, (.86, .92, 1.), 6); T, T2 = wort('durch', 'Chef'), wort('durch', 'durch'); br = laib(0, 0, 0, 1.28, kohlestoff(), .3); X0, Y0 = 1.0, 5.1; KL = (T2 + .36, T2 + .56)
    def klopf(t): return sum(math.exp(-((t - a) / .05) ** 2) for a in KL)
    def h(t):
        P = steht(t, X0, -Y0, -6, .05, tuple(kv(t, (0, (16, 0, 0)), (T - .05, (12, 0, 0)), (T + .15, (-3, 2, 0)), (T2 - .25, (4, 4, 0)), (T2 + .1, (0, 0, 13)), (D, (3, 0, 12)))), 1, 0); w = P['wurzel']; RR = rot((0, 1, 0), w[3]); g = lambda p_: np.asarray(w[:3]) + RR @ np.array(p_); z = 12.6 + .7 * z_(t, T - .1, T + .25)
        arm(P, 'L', g((1.45, z - 1.35, 2.55)), RR @ ein((-.45, .10, .90)), RR @ ein((-.10, 1., .0)), RR @ np.array([.8, -1, -.4]), {'1': (.2, .2, .1), '2': (.2, .3, .2), '3': (.2, .32, .2), '4': (.24, .34, .2), '5': (.28, .36, .2)}, (0, 0), 7.); return arm(P, 'R', g((-1.75 - .1, z + .1 + .1, 3.2)) + RR @ np.array([-.55 * (1 - klopf(t)) * z_(t, T2, T2 + .3), 0, 0]), RR @ ein((.55, -.1, .6)), RR @ ein((.9, -.1, -.3)), RR @ np.array([-.8, -1, -.3]), faust_mix({'1': (.25, .2, .1), '2': (.25, .35, .2), '3': (.26, .36, .2), '4': (.3, .38, .2), '5': (.34, .4, .2)}, FAUST, z_(t, T2, T2 + .25)), None, 3.)
    f = kissen_auf(Puppe('gehilfe', h, D), glattstoff('kissengrau', (.34, .31, .30), .95, .2), kipp=-3); [setattr(o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', (.46, .36, .22, 1)) for o in f.obj if o.name.startswith(('oberteil', 'schoss', 'bluse')) and not o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'].links]
    def g(t): f.zeit(t); z = 12.6 + .7 * z_(t, T - .1, T + .25); w = math.radians(-6); q = np.array([X0 - .15, z, -Y0]) + rot((0, 1, 0), -6) @ np.array([0, 0, 3.55]); br.location = (q[0], -q[2], q[1] - .55); br.rotation_euler = (math.radians(24), 0, .3); augen(k, .6, -4.6, 2, -3.5, 27 + 3 * t / D, 0, .13, dazu=wackel(t, .04) + [0, .8 * t / D, 0])
    return g
# ---- Titelbild (kein Teil des Films)
DA['titel'] = 1.
@szene_
def titel(b, p):
    s, k = bau(b, p, -.30); strasse(saat=4); Himmel(oben=(.05, .20, .52), unten=(.80, .74, .66)); sonne((-46, -60, 62), 4.4, (1, .86, .64)); licht((-8, -12, 20), (0, 4, 14), 5200, (1, .80, .60), 7); vesuv(66, 440, 104); c, gl = pinie(66, 440, 90, 1.15, 2); gl.default_value = 2.4; f = kissen_auf(Puppe('gehilfe', lambda t: haelt_kissen(steht(t, -1.6, -3, 8, .05, (2, 0, 7)), 0, 1.), 0), kipp=-4)
    def g(t): f.zeit(0); kam(k, (-.6, -9.5, 13.6), (.2, 4, 16.6), 27, 12.5, hoch=.10)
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
