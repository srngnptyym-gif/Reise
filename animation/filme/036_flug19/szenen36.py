# Flug 19 in der Ich-Sicht: alle Einstellungen. szenen36.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from bau36 import *; from bau33 import _L
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def w_(sz, w, n=0): return wort(sz, w, n)
TEMPO = 430.       # so schnell zieht das Wasser vorbei (dm je Sekunde)
def bau(b, p, bel=-.30, blende=16.): _L.clear(); Flieger._n.clear(); s = bereit(b, p, bel=bel); rasch(); s.cycles.transparent_max_bounces = 40; s.cycles.min_transparent_bounces = 40; s.cycles.min_light_bounces = 4; s.cycles.use_light_tree = False; s.world.cycles.sampling_method = 'NONE'; k = kamera((0, -30, 12), (0, 0, 12), 21, blende); k.data.clip_end = 300000; k.data.clip_start = .1; return s, k
def sicht(k, blick, nick, t=0., mm=21, roll=0., dazu=(0, 0, 0), hoch=.11, h=AUGE, fokus=14., vor=VOR, w=.03): return augen(k, 0, 0, blick, nick, mm, roll, hoch, h, vor, fokus, np.asarray(dazu) + wackel(t, w))
def vor_(kurs): a = math.radians(90 - kurs); return np.array([-math.sin(a), math.cos(a)])
class Flug:       # unser Flugzeug mit Himmel, Meer, Staffel und Wolken; kurs(t), roll(t), nick(t), hoehe(t)
    def __init__(s, k, Z, D, kurs=lambda t: 90., roll=lambda t: 0., nick=lambda t: 0., hoehe=lambda t: 330., wellen=1., nacht=0., staffel=(), sprit=.75, wolken=(), saat=3, wfarbe=(.93, .93, .95), wst=.18, wleucht=(1., .90, .82), tempo=TEMPO, schaum=1., licht_=0., fuell=900, offen=(), cockpit=True, T0=0.):
        s.Z, s.D, s.f = Z, D, (kurs, roll, nick, hoehe); s.sp = sprit if callable(sprit) else (lambda t: sprit); s.H = himmel36(Z); s.m = Meer(Z, wellen, saat=saat, schaum=schaum); s.c = Cockpit(nacht, fuell=fuell) if cockpit else None; s.M = s.c.M if cockpit else flugstoffe(nacht); s.T0 = T0
        if cockpit: s.c.dazu(k)
        s.St = [(Flieger(s.M, z, licht_=licht_, offen=i in offen), np.array(o, float), i) for i, (z, o) in enumerate(staffel)]; s.W, s.ws = wolkenfeld([w[:4] for w in wolken], wfarbe, wst, wleucht) if wolken else ([], None); s.w0 = [o.location.copy() for o in s.W]; n = int(D * 48) + 3; T = np.arange(n) / 48.; s.P = np.zeros((n, 2))
        for i in range(1, n): s.P[i] = s.P[i - 1] + vor_(kurs(T[i])) * tempo / 48.
        s.leute = []
    def weg(s, t): x = np.clip(t * 48., 0, len(s.P) - 1.001); i = int(x); return s.P[i] + (s.P[i + 1] - s.P[i]) * (x - i)
    def setze(s, t, ruettel=0., knueppel=None, abweich=None, wz=.35):       # abweich(i, t) -> (rechts, voraus, hoch, roll, nick, kurs) zusätzlich für ein Flugzeug der Staffel
        ku, ro, ni, ho = (f(t) for f in s.f); w = s.weg(t); z = t + s.T0
        if s.c: s.c.setze(t, ku, ro, ni, s.sp(t), ruettel, knueppel)
        s.m.setze(z, w + np.array([1000 * s.T0, 0]), ho); v = vor_(ku); r = np.array([v[1], -v[0]])
        for f, o, i in s.St:
            d = np.array(abweich(i, t) if abweich else (0,) * 6, float); q = o + d[:3] + np.array([2.2 * math.sin(z * 1.1 + i * 2), 3 * math.sin(z * .8 + i), 2.6 * math.sin(z * 1.3 + i * 1.7)]); p = r * q[0] + v * q[1]; f.setze((p[0], p[1], q[2]), ku + d[5], ro * .9 + d[3] + 1.6 * math.sin(z * 1.2 + i * 2.1), ni + d[4] + .8 * math.sin(z * 1.0 + i)); f.ort = np.array([p[0], p[1], q[2]])
        for o, l in zip(s.W, s.w0): o.location = (l.x - w[0] * wz, l.y - w[1] * wz, l.z)
STAFFEL = (('28', (16, 205, 30)), ('36', (-150, 330, 52)), ('3', (200, 420, 60)), ('117', (-330, 560, 84)))
HAUFEN = lambda r, n, y=(900, 5200), x=(-3600, 3600), z=(120, 900), g=(28, 80): [(r.uniform(*x), r.uniform(*y), r.uniform(*z), r.uniform(*g)) for _ in range(n)]
def rundum(r, n, d=(1500, 6000), z=(-100, 900), g=(40, 110)): A = np.linspace(0, 2 * math.pi, n, False) + r.uniform(-.2, .2, n); R = r.uniform(*d, n); return [(R[i] * math.cos(A[i]), R[i] * math.sin(A[i]), r.uniform(*z), r.uniform(*g)) for i in range(n)]
# ---- 1: „Meine Kompasse sind kaputt!“ Der Anführer kippt weg, wir hinterher
@szene_
def funk1(b, p):
    s, k = bau(b, p); D = DA['funk1']; T1 = w_('funk1', 'Das'); roll = lambda t: float(kv(t, (-.1, -26), (.5, -30), (1.7, -8), (2.0, 4), (2.9, 24), (3.9, 15), (D, 10))) + 2 * math.sin(t * 5); kurs = lambda t: float(kv(t, (-.1, 4), (1.9, -8), (2.6, -6), (D, 14))); nick = lambda t: float(kv(t, (-.1, -8), (1.3, 1), (2.2, 2), (3.0, -5), (D, -1)))
    F = Flug(k, TAG, D, kurs, roll, nick, lambda t: float(kv(t, (0, 260), (1.6, 300), (D, 330))), 1.15, staffel=STAFFEL, wolken=rundum(np.random.default_rng(4), 15)); I = wir(F, D, zi=1); AW = lambda i, t: (float(kv(t, (0, -24), (1.5, -12), (2.2, -4), (3.2, 40), (D, 26))), float(kv(t, (0, -8), (1.6, 10), (D, 20))), float(kv(t, (0, -18), (1.6, -6), (2.4, -6), (3.3, -28), (D, -20))), float(kv(t, (0, -10), (1.6, -6), (2.2, 10), (3.1, 30), (D, 10))), 0, 0) if i == 0 else (0,) * 6
    def g(t): F.setze(t, 1. - .5 * z_(t, 1.2, 2.), abweich=AW); I.zeit(t); sicht(k, 2.5 * math.sin(t * 1.3) + 3 * z_(t, 2.2, 3.2), -13 + 1.5 * math.sin(t * 1.1), t, roll=-.18 * roll(t), dazu=zittern(t, .035 * (1 - .6 * z_(t, 1.2, 2.))) + beben(t, 0, .16))
    return g
def wir(F, D, h=None, zi=0.):       # unsere Arme im Cockpit; die Beine gehören zum Cockpit
    I = Ich(h or (lambda t: steuert(hand(F, t), t, zi=zi)), D, 'ich36'); [setattr(o, 'hide_render', True) for o in I.obj if o.name.startswith(('hose', 'schoss', 'schuh', 'bein', 'strumpf'))]; F.c.dazu(*I.obj); return I
def hand(F, t): ku, ro, ni, ho = (f(t) for f in F.f); F.c.kn = np.array((ro * .018, -ni * .02)); return F.c
# ---- 2: unter uns nur Wasser, dann die Tankuhr
@szene_
def meer(b, p):
    s, k = bau(b, p); D = DA['meer']; TS = w_('meer', 'Sprit'); TU = w_('meer', 'unter'); roll = lambda t: float(kv(t, (-.1, -4), (.6, -13), (TS - .3, -16), (TS + .3, -3), (D, 2))); F = Flug(k, TAG, D, lambda t: 8 - 3 * t, roll, lambda t: -2 + 1.5 * math.sin(t), lambda t: 340 - 14 * t, 1.1, staffel=(('28', (16, 250, 24)), ('36', (-195, 92, -4)), ('3', (210, 430, 50)), ('117', (-330, 235, 20))), wolken=rundum(np.random.default_rng(6), 12), T0=4.4); I = wir(F, D)
    def g(t):
        F.setze(t, .5); I.zeit(t); sicht(k, dreht(t, (0, 2), (.34, -62), (TU - .1, -58), (TU + .8, -40), (TS - .12, -38), (TS + .24, 22), (D, 24)), dreht(t, (0, -13), (.34, -8), (TU - .1, -10), (TU + .8, -33), (TS - .12, -34), (TS + .24, -25), (D, -27)), t, mm=21 + 6 * z_(t, TS + .05, D), roll=6 * math.sin(math.pi * z_(t, 0, .34)) - 5 * math.sin(math.pi * z_(t, TS - .12, TS + .24)), vor=VOR + .5 * (1 - z_(t, TS - .12, TS + .24)), dazu=zittern(t, .012))
    return g
# ---- 3: dein Kompass geht noch. Dann „Alle nach Osten!“
@szene_
def kompass(b, p):
    s, k = bau(b, p); D = DA['kompass']; TA_, TW, TF = w_('kompass', 'geht'), w_('kompass', 'nach', 1), w_('kompass', 'Alle'); kurs = lambda t: float(kv(t, (-.1, 1), (TF + .15, 0), (TF + 1.25, 86), (D + .2, 91))); roll = lambda t: float(kv(t, (-.1, 1), (TF + .05, 0), (TF + .45, 30), (TF + 1.0, 32), (D + .1, 12)))
    F = Flug(k, TAG, D, kurs, roll, lambda t: 1 * math.sin(t), lambda t: 330., 1.1, staffel=(('28', (-6, 240, 22)), ('36', (-190, 330, 40)), ('3', (205, 420, 50)), ('117', (-330, 560, 74))), wolken=rundum(np.random.default_rng(8), 14), T0=9.8)
    def h(t):
        P = steuert(hand(F, t), t, links=''); u = z_(t, -.15, .30) * (1 - z_(t, 1.25, 1.65)); tipp = sum(math.exp(-((t - a) / .07) ** 2) for a in (TA_ - .22, TA_ + .02, TA_ + .26)); q = st(KO + np.array([-.80, -2.35 - .0 * tipp, -.35])) + np.array([0, -.10 * tipp, -.42 * tipp + .25]); g0 = st(GAS) + np.array([-.15, .55, .95]); arm(P, 'L', mische(g0, q, u) + [0, .5 * math.sin(math.pi * u), 0], ein(mische((.05, -.28, -1), (.30, .36, -1), u)), ein(mische((.15, -1, .25), (.25, -1, -.25), u)), (-1, -.9, .2), faust_mix({'1': (.3, .3, .2), '2': .55, '3': .60, '4': .65, '5': .7}, ZEIGT, u), (20, 8), 2.); return reicht(P)
    I = wir(F, D, h)
    def g(t): F.setze(t, .5); I.zeit(t); v = z_(t, 0, .5); u = z_(t, TW - .1, TW + .35) * (1 - z_(t, TF - .1, TF + .25)); sicht(k, -7 * u + 3 * z_(t, TF, TF + .6), -14 - 1.5 * v + 2 * z_(t, TF, TF + .5), t, mm=24 + 6 * v - 7 * z_(t, TF - .05, TF + .35), roll=-.16 * roll(t), dazu=np.array([0, 1.0 * v * (1 - z_(t, TF - .05, TF + .35)), 0]) + zittern(t, .01) + beben(t, TF, .10))
    return g
# ---- 4: Mittags am Boden. Zwischen den Männern steht einer, der nicht dazugehört
SM = (14.5, 44.)
@szene_
def uebung(b, p):
    s, k = bau(b, p, -.42); D = DA['uebung']; Z = dict(TAG, h=52); himmel36(Z); M = flugstoffe(); flugplatz(M); staffelei(-3.9, 22.5, 0, 7)
    for i, (x, y, ku, z) in enumerate(((62, 150, 215, '28'), (-74, 165, 150, '36'))): o = flugzeug(M, fahrwerk=True); e = leer('geparkt', o); e.location = (x, y, 21.3); e.rotation_euler = (math.radians(7), 0, math.radians(90 - ku)); zahlen(M, z, e)
    _n = {}; HA = dict(steht=lambda t: steht(t, kopf=(-2, 14, 0)), huefte=lambda t: huefte_(steht(t, kopf=(0, -10, 0))), zeigt=lambda t: frei(steht(t, kopf=(-4, 16, 0)), 'L', 1., (4.6, 15.2, 1.8), (.9, .25, .25), (0, -1, .1), ZEIGT))
    def huefte_(P): return [arm(P, q, (v * 2.0, 10.6, .55), ein((-v * .5, -.35, .6)), ein((-v, 0, -.3)), (v, -.1, -.4), {'1': .1, '2': .5, '3': .6, '4': .6, '5': .6}, None, 3.) for q, v in (('L', 1), ('R', -1))][-1]
    for j, (a, h) in enumerate((('kombi2', 'huefte'), ('kombi4', 'steht'), ('kombi', 'zeigt'), ('kombi3', 'steht'))): P = Pilot(a, HA[h], 0); P.zeit(0); _n[j] = einfrieren(P, f'mann{j}'); weg_damit(P)
    for x, y, d, j in ((-15.5, 34, 30, 0), (-20.5, 42, 48, 3), (-10.6, 40, 14, 1), (1.2, 43, -6, 2), (22.5, 45, -28, 0), (23.0, 37, -44, 1), (10.4, 52, -10, 3)): o = bpy.data.objects.new('mann', _n[j]); bpy.context.scene.collection.objects.link(o); o.location = (x, y, 0); o.rotation_euler = (0, 0, math.radians(d))
    L = [Pilot(a, lambda t, x=x, y=y, d=d, i=i: steht(t, x, -y, d, .05, tuple(mische((2, 18 * (-1) ** i, 0), (-3, -d * .7, 0), z_(t, .5 + .25 * i, .9 + .25 * i))), 2, 0, 0, i), D) for i, (a, x, y, d) in enumerate((('kombi', 5.6, 27.5, -14), ('kombi4', -12.6, 26., 34), ('kombi2', 17.6, 30.5, -36)))]
    sm = SchattenFigur(lambda t: steht(t, SM[0], -SM[1], -8, .02, (-3, 0, 5 * z_(t, 1.0, 1.4)), ph=2), D); BL = 1.72
    def h(t): P = ichhaltung(t, 0, -1, 0); W = welt_(0, -1, 0); return reicht(P)
    def g(t): [f.zeit(t) for f in L]; sm.zu(z_(t, BL, BL + .06) - z_(t, BL + .14, BL + .20)); sm.zeit(t); u = t / D; augen(k, 0, -1.5 + 2.6 * u, 3.5 * math.sin(t * .9) - 1.0, -6.5 + .8 * u, 21, .6 * math.sin(t * 2), .11, AUGE, VOR, 24, np.array([.10 * math.sin(t * 4.5), 0, .16 * abs(math.sin(t * 4.5))]))
    return g
# ---- 5: weg vom Land. Die Sonne bleibt hinter uns
OST = (('28', (10, 245, 22)), ('36', (-170, 340, 44)), ('3', (215, 430, 56)))
@szene_
def weg(b, p):
    s, k = bau(b, p, -.25); D = DA['weg']; TN = w_('weg', 'Noch') - .22; F = Flug(k, SPAET, D, lambda t: 91., lambda t: 2 * math.sin(t * 2), lambda t: .8 * math.sin(t * 1.5), lambda t: 320., 1.15, staffel=OST, wolken=rundum(np.random.default_rng(11), 15), wfarbe=(.90, .74, .70), wst=.22, wleucht=(1., .62, .46), sprit=.56, T0=17.8); I = wir(F, D); F.c.fu.data.energy = 620
    def g(t): F.setze(t, .5); I.zeit(t); sicht(k, dreht(t, (0, 170), (TN, 166), (TN + .38, 0), (D, 1)), dreht(t, (0, -7), (TN, -6), (TN + .38, -14), (D, -14)), t, roll=-6 * math.sin(math.pi * z_(t, TN, TN + .36)), vor=VOR - 1.2 * (1 - z_(t, TN, TN + .36)), dazu=zittern(t, .012))
    return g
# ---- 6: der Pilot nebenan zeigt zurück: „Verdammt, nach Westen!“
@szene_
def kamerad(b, p):
    s, k = bau(b, p, -.25); D = DA['kamerad']; TK = w_('kamerad', 'Verdammt'); F = Flug(k, SPAET, D, lambda t: 91., lambda t: 1.5 * math.sin(t * 2), lambda t: .6 * math.sin(t * 1.5), lambda t: 320., 1.15, staffel=(*OST, ('117', (74, 34, 15))), offen=(3,), wolken=rundum(np.random.default_rng(12), 13), wfarbe=(.90, .74, .70), wst=.22, wleucht=(1., .62, .46), sprit=.55, T0=20.); I = wir(F, D); F.c.fu.data.energy = 620; f = F.St[3][0]
    def h(t):
        a = z_(t, TK - .15, TK + .12); w = math.sin((t - TK) * 13) * a * (t > TK); P = steht(t, 0, 0, 180, .05, tuple(mische((0, -18, 0), (-4, 56 + 6 * w, 4), a)), 2, -34 * a, 0, 3); W = welt_(0, 0, 0); arm(P, 'L', W(-2.7 - .2 * w, mische(2.2, -4.2 - .3 * w, a), 11.0 + 4.9 * a + .55 * w), ein(W(-.30, mische(.8, -1, a), .28) - W(0, 0, 0)), ein(W(.2, .0, -1) - W(0, 0, 0)), None, faust_mix(LOCKER, ZEIGT, a)); arm(P, 'R', W(1.1, 3.0, 12.6), ein(W(-.2, .8, -.3) - W(0, 0, 0)), ein(W(-.6, .1, -.8) - W(0, 0, 0)), None, {'1': .6, '2': .8, '3': .9, '4': .9, '5': .9}); return reicht(P)
    so = sonne((-60, -40, 30), 3.0, (1, .80, .58), 3.); K_ = Pilot('kombi2', h, D); [setattr(o, 'parent', f.e) for o in K_.obj]
    def g(t): F.setze(t, .5); I.zeit(t); K_.zeit(t); q = f.ort; bl = math.degrees(math.atan2(q[0] , q[1] - 1)); u = z_(t, .02, .34); sicht(k, dreht(t, (0, 4), (.30, bl - 4)) + 1.2 * z_(t, .3, D) , dreht(t, (0, -13), (.30, 9.0)), t, mm=21 + 74 * u + 9 * z_(t, .3, D), roll=5 * math.sin(math.pi * z_(t, 0, .30)), fokus=14 + 80 * u, dazu=zittern(t, .008))
    return g
# ---- 7: alle legen sich in die Kurve, der Sonne nach
@szene_
def dreht_(b, p):
    s, k = bau(b, p, -.28); D = DA['dreht']; TU = w_('dreht', 'Und') - .10; kurs = lambda t: float(kv(t, (-.1, 91), (TU, 90), (TU + 1.55, -84), (D, -90))); roll = lambda t: float(kv(t, (-.1, 1), (TU - .35, 0), (TU + .35, -38), (TU + 1.1, -36), (TU + 1.75, -3), (D, 1)))
    F = Flug(k, GOLD, D, kurs, roll, lambda t: 1.5 * math.sin(t * 1.3), lambda t: 320., 1.15, staffel=(*OST, ('117', (-330, 560, 74))), wolken=rundum(np.random.default_rng(14), 16), wfarbe=(.86, .58, .52), wst=.22, wleucht=(1., .46, .26), sprit=lambda t: .55 - .17 * z_(t, TU + 1.5, D), T0=22.); I = wir(F, D); F.c.fu.data.energy = 560; AW = lambda i, t: (-14 * z_(t, TU - .5, TU + .3) * (1 - z_(t, TU + .6, TU + 1.5)), 0, 0, -26 * z_(t, TU - .65, TU - .15) * (1 - z_(t, TU, TU + .5)), 0, 0) if i == 0 else (0,) * 6
    def g(t): F.setze(t, .5, abweich=AW); I.zeit(t); u = z_(t, TU + 1.3, D); sicht(k, -5 * z_(t, TU, TU + .5) * (1 - z_(t, TU + .9, TU + 1.7)), -13 + 1.5 * u, t, mm=21 + 1.5 * u, roll=-.20 * roll(t), dazu=zittern(t, .012))
    return g
# ---- 8: „Umdrehen!“ Zurück, hinein in die Nacht
def blitzt(t, *T): return sum(math.exp(-(t - a) * 9) * (1 if t >= a else 0) * (.65 + .35 * math.cos((t - a) * 40)) for a in T)
NWOLKE = dict(wfarbe=(.10, .13, .24), wst=.05, wleucht=(.30, .42, .85))
@szene_
def umkehr(b, p):
    s, k = bau(b, p, -.22); D = DA['umkehr']; TU = .55; TN = w_('umkehr', 'Raus'); kurs = lambda t: float(kv(t, (-.1, -90), (TU, -88), (TU + 1.6, 88), (D, 92))); roll = lambda t: float(kv(t, (-.1, 0), (TU - .2, 0), (TU + .35, 40), (TU + 1.1, 38), (TU + 1.8, 4), (D, -2))) + 2.2 * math.sin(t * 3.1) * z_(t, TU + 1.5, D); nick = lambda t: 1.5 * math.sin(t * 2.3) + 2 * math.sin(t * 3.7) * z_(t, TN, D)
    F = Flug(k, DAEMMER, D, kurs, roll, nick, lambda t: 320 - 30 * t, 1.5, nacht=.8, staffel=(*OST, ('117', (-330, 560, 74))), licht_=9., wolken=[*rundum(np.random.default_rng(16), 10, (2200, 6000), (200, 1100)), *[(x, y, z, g_) for x, y, z, g_ in ((-900, 2600, 260, 120), (500, 2900, 320, 140), (1700, 2500, 260, 120), (-2100, 2800, 360, 130), (-200, 3600, 760, 150), (1100, 3800, 900, 150))]], sprit=lambda t: .36 - .18 * z_(t, TN + .6, D), T0=26.8, schaum=1.4, fuell=420, **NWOLKE); I = wir(F, D, zi=.6); re = Regen36(); F.c.dazu(re.o); bl = sonne((30, 60, 70), 0., (.62, .76, 1.), 3.); E0 = F.H['sonne'].data.energy; BZ = (TN + .55, TN + 1.55); AW = lambda i, t: (16 * z_(t, TU - .5, TU + .2) * (1 - z_(t, TU + .6, TU + 1.5)), 0, 0, 30 * z_(t, TU - .55, TU - .1) * (1 - z_(t, TU, TU + .5)), 0, 0) if i == 0 else (0,) * 6
    def g(t): F.setze(t, .5 + 1.2 * z_(t, TN, TN + .6), abweich=AW); I.zeit(t); v = z_(t, TU + .9, TN + .5); w = blitzt(t, *BZ); F.H['blitz'].default_value = .26 * w; F.ws.default_value = .05 + .42 * w; bl.data.energy = 1.3 * w; F.H['sonne'].data.energy = E0 * (1 - .9 * v); F.c.fu.data.energy = 420 - 250 * v; F.H['ball'].hide_render = False; re.setze(t, z_(t, TN - .3, TN)); s.view_settings.exposure = -.22 + .28 * v; sicht(k, 5 * z_(t, TU, TU + .5) * (1 - z_(t, TU + .9, TU + 1.7)) + 1.5 * math.sin(t * 2), -13, t, roll=-.20 * roll(t), dazu=zittern(t, .012 + .03 * v) + beben(t, TU - .25, .10) + sum(beben(t, a, .08) for a in BZ))
    return g
# ---- 9: die Nadel fast auf leer, unten die Wellen
NSTAFFEL = (('28', (8, 215, 14)), ('36', (-150, 300, 34)), ('3', (185, 380, 40)), ('117', (-60, 470, 66)))
def nachtflug(k, D, T0, hoehe, staffel=NSTAFFEL, kurs=lambda t: 91., roll=None, nick=None, wellen=2.0, sprit=.10, saat=18, Z=NACHT, **w): return Flug(k, Z, D, kurs, roll or (lambda t: 3.5 * math.sin(t * 2.1) + 1.5 * math.sin(t * 3.7)), nick or (lambda t: 2 * math.sin(t * 1.9) + 1.2 * math.sin(t * 3.3)), hoehe, wellen, nacht=1., staffel=staffel, licht_=10., wolken=[*rundum(np.random.default_rng(saat), 12, (1800, 5600), (160, 1000), (70, 150))], sprit=sprit, T0=T0, schaum=1.7, fuell=170, **{**NWOLKE, **w})
@szene_
def sprit(b, p):
    s, k = bau(b, p, .12); D = DA['sprit']; TR = w_('sprit', 'gehen') - .10; F = nachtflug(k, D, 31.7, lambda t: 200 - 75 * z_(t, TR - .1, D), nick=lambda t: 2 * math.sin(t * 1.9) - 17 * z_(t, TR - .15, TR + .55) + 3 * z_(t, TR + .9, D), sprit=lambda t: .13 - .035 * t + .02 * math.sin(t * 17) * (t < TR)); I = wir(F, D, zi=.8); re = Regen36(saat=2); F.c.dazu(re.o); bl = sonne((-40, 50, 60), 0., (.62, .76, 1.), 3.); BZ = (TR + .35,)
    def g(t): F.setze(t, 1.4); I.zeit(t); re.setze(t); w = blitzt(t, *BZ); F.H['blitz'].default_value = .5 * w; F.ws.default_value = .05 + .8 * w; bl.data.energy = 2.4 * w; u = z_(t, TR - .1, TR + .30); sicht(k, 19 * (1 - u) + 1.5 * math.sin(t * 3) * u, -27 * (1 - u) - 11 * u, t, mm=38 - 17 * u, roll=6 * math.sin(math.pi * u), dazu=zittern(t, .035 + .03 * u))
    return g
# ---- 10: A oder B. Vorn die Lichter der anderen, hinter dir der letzte helle Streifen
@szene_
def wahl(b, p):
    s, k = bau(b, p, .10); D = DA['wahl']; A, B_ = w_('wahl', 'A') - .05, w_('wahl', 'B') - .12; roll = lambda t: 2.5 * math.sin(t * 2.1) - 16 * z_(t, B_ + .5, D - .2); F = nachtflug(k, D, 34.8, lambda t: 200., roll=roll, sprit=.06, saat=21, Z=dict(NACHT, w=((1., .42, .12), (.42, .15, .20), (.020, .034, .13)), schein=.7)); I = wir(F, D, zi=.6); re = Regen36(90, 3); F.c.dazu(re.o)
    def g(t): F.setze(t, 1.); I.zeit(t); re.setze(t); x = z_(t, B_, B_ + .42); y = z_(t, B_ + 1.25, B_ + 1.65); sicht(k, 2 * math.sin(t * 1.6) * (1 - x) - 138 * x * (1 - y), -12 + 5 * x * (1 - y), t, mm=21 + 3 * z_(t, A, B_ - .1) * (1 - x), roll=-7 * math.sin(math.pi * x) * (y == 0) + 6 * math.sin(math.pi * y) - .2 * roll(t), vor=VOR - 1.0 * x * (1 - y), dazu=zittern(t, .025))
    return g
# ---- 11: die Lichter verschwinden, eins nach dem anderen
@szene_
def stille(b, p):
    s, k = bau(b, p, .18); D = DA['stille']; TW = (.45, 1.25, 2.05, 2.85); F = nachtflug(k, D, 39.2, lambda t: 260., wellen=1.5, sprit=.05, saat=24, staffel=(('28', (10, 230, 16)), ('36', (-120, 330, 40)), ('3', (150, 420, 44)), ('117', (-40, 520, 84)))); I = wir(F, D); M_ = [o for o in F.St]; RF = {3: 0, 1: 1, 2: 2, 0: 3}; AW = lambda i, t: ((-1, 1, .4, -.6)[1 if i == 3 else i] * 0 + (-150 if i == 1 else 0) * z_(t, .5, 2.2), 260 * z_(t, TW[RF[i]] - .6, TW[RF[i]] + .5), 30 * z_(t, TW[RF[i]] - .6, TW[RF[i]] + .5), -20 * z_(t, .5, 1.) if i == 1 else 0, 0, 0)
    ne = [schleier36(y, a) for y, a in ((185, .0), (330, .0), (560, .0))]
    def g(t):
        F.setze(t, .35, abweich=AW); I.zeit(t); F.ws.default_value = .05
        for f, o, i in F.St: u = 1 - z_(t, TW[RF[i]] - .30, TW[RF[i]] + .25); f.licht(u); zeige_(f.e, u > .03)
        for j, m in enumerate(ne): m.default_value = (.10 + .05 * j) * (.3 + .7 * t / D)
        sicht(k, 1.2 * math.sin(t * .9), -12 + 1.5 * t / D, t, mm=22 + 3 * t / D, dazu=zittern(t, .008))
    return g
def zeige_(e, an): [setattr(o, 'hide_render', not an) for o in e.children_recursive if not o.name.startswith('pos')]
def schleier36(y, a=.1, farbe=(.05, .075, .18)):       # dünner Wolkenschleier quer vor uns
    m, st_ = schein_('schleier', farbe, a); t = m.node_tree; n = N.__new__(N); n.m, n.t, n.b = m, t, None; no = n('TexNoise', n('NewGeometry').outputs[0], Scale=.012, Detail=3., Roughness=.5); v = n('Value'); v.outputs[0].default_value = a; f = n.rechne('MULTIPLY', n.rampe(no, (.25, (0, 0, 0)), (.75, (1, 1, 1))), v.outputs[0]); n.v(n.misch(f, (1, 1, 1), (0, 0, 0)), t.nodes['klar'].inputs[0]); n.v(f, st_); o = netz('schleier', [(-1200, y, -700), (1200, y, -700), (1200, y, 900), (-1200, y, 900)], [(0, 1, 2, 3)], m, False); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return v.outputs[0]
# ---- 12: nur Wasser, ganz ruhig
@szene_
def spur(b, p):
    s, k = bau(b, p, -.30); D = DA['spur']; himmel36(MORGEN); m = Meer(MORGEN, .55, saat=5, schaum=-1.6, ruhig=.7, r0=6.); wolkenfeld(rundum(np.random.default_rng(31), 14, (2500, 7000), (350, 1200)), (.96, .90, .86), .25, (1., .84, .70)); s.view_settings.exposure = -.30
    def g(t): u = t / D; m.setze(t * .8 + 50, np.array([0., 60 * t]), 0.); kam(k, (0 + wackel(t, .2)[0], 0, 78 - 24 * u), (0, 220, 34 - 20 * u), 21, 200, hoch=.10)
    return g
# ---- 13: der rote Kompass auf der Karte. Das W zeigt auf Florida
POS = (-78.75, 29.0)
@szene_
def karte(b, p):
    s, k = bau(b, p, -.34); D = DA['karte']; himmelsbild(amb=(1., .93, .82), ambst=.52); K = Seekarte(); ko = Kompass(.95, sockel=False); ko.e.rotation_euler = (math.radians(-90), 0, 0); P0 = K.p(*POS, .60); TF = w_('karte', 'Im') - .05; spot((-9, -2, 24), (0, 7, 10), 15000, (1, .90, .72), 64, 1.0, .7); licht((10, 12, 20), (0, 6, 10), 1300, (.70, .86, 1.), 6); ro = lack('pfeilrot', KOMPROT, .4, .25); a = P0 + [-1.30, 0, -.36]; e = K.p(-80.78, 29.0, .24); L = leer('pfeil', quader((-.5, 0, 0), (1, .30, .12), ro, .015)); sp_ = netz('spitze', [(0, .44, .06), (0, -.44, .06), (-.74, 0, .06), (0, .44, -.06), (0, -.44, -.06), (-.74, 0, -.06)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], ro, False); quader((0, 24, 6), (80, 1, 50), glattstoff('wandk', (.07, .27, .30), .9, 0.), .1); netz('bodenk', [(-60, -40, 0), (60, -40, 0), (60, 32, 0), (-60, 32, 0)], [(0, 1, 2, 3)], glattstoff('bodenk', (.24, .12, .05), .7, 0.)); bl = lack('bleistift', (.92, .55, .04), .4); o = rohr([(0, 0, 0), (2.9, 0, 0)], .10, bl, 6); o.location = tuple(K.p(-77.6, 31.6, .18)); o.rotation_euler = (0, 0, -.35)
    def h(t):       # die Hand stellt den Kompass ab und zieht sich zurück
        P = ichhaltung(t, 1.5, .35, 0); u = z_(t, -.05, .40); v = z_(t, .60, 1.10); c = P0 + np.array([.7, -1.5, 1.3]) * (1 - u); g_ = st(c + np.array([1.05, -1.30, 1.05]) + np.array([4.6, -3.4, .6]) * v); return arm(P, 'R', g_, ein((-.50, -.42, -1)), ein((-.55, -1, .15)), (1, -.6, .4), faust_mix({'1': (.35, .25, .1), '2': (.55, .45, .2), '3': (.55, .5, .25), '4': (.6, .5, .3), '5': (.65, .5, .3)}, LOCKER, v), (24, 6), 9.)
    I = Ich(h, D, 'ich36'); J = I.obj[0]; p_ = I.t[0].p; bm = bmesh.new(); bm.from_mesh(J.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if any(p_[v.index][0] > -1.95 for v in f.verts)], context='FACES_ONLY'); bm.to_mesh(J.data); bm.free(); [setattr(o, 'hide_render', True) for o in I.obj if o.name.startswith(('hose', 'schoss', 'schuh', 'handL', 'kragen'))]
    def g(t): I.zeit(t); [setattr(o, 'hide_render', t > 1.04) for o in I.obj if o.name.startswith(('jacke', 'handR'))]; u = z_(t, -.05, .40); c = P0 + np.array([.7, -1.5, 1.3]) * (1 - u); ko.e.location = tuple(c); ko.kurs(18 * math.exp(-t * 2.2) * math.sin(t * 7.) - 24 * (1 - u)); q = z_(t, TF, TF + .55); l = (a[0] - e[0]) * q; L.location = tuple(a); L.scale = (max(l - .6, .001), 1, 1); zeige(L, l > .62); sp_.location = (a[0] - max(l - .74, 0), a[1], a[2]); sp_.hide_render = q <= .05; v = z_(t, .2, D); kam(k, np.array([-.2 - .5 * v, 1.9 + .5 * v, 18.4 - .9 * v]) + wackel(t, .03), (-.75 - .55 * v, 6.4, 10), 21 + 1.5 * v, 9.5, hoch=.115)
    return g
# ---- Titelbild (kein Teil des Films)
DA['titel'] = 1.
@szene_
def titel(b, p):
    s, k = bau(b, p, -.22, 9.); Z = dict(GOLD, o=GOLD['w'], w=GOLD['w'], schein=0., ball=0, ambst=.36, sonne=(.5, (1, .6, .35))); himmel36(Z); sonne((30, 80, 34), 4.5, (1, .50, .20), 2.); so = sonnenball(5200, 30000, 3300, 1300., 9., (1., .74, .32)); M = flugstoffe(); m = Meer(Z, 1.1, saat=3); m.setze(3., (0., 0.), 210.); W = [((-66, 320, 92), 62, 12), ((60, 330, 100), 40, 9), ((-8, 620, 190), 50, 6)]; [Flieger(M, z).setze(o, ku, ro) for (o, ku, ro), z in zip(W, ('28', '36', '3'))]; wolkenfeld([(-900, 2600, 420, 60), (1000, 3000, 520, 70), (300, 3600, 780, 60)], (.86, .58, .52), .22, (1., .46, .26)); ko = Kompass(1.02, sockel=False, leucht=.2); C = np.array([-1.42, 15.20, 3.3]); ko.e.location = tuple(B(np.array([C]))[0]); ko.e.rotation_euler = (math.radians(4), math.radians(-7), math.radians(-6)); ko.kurs(270)
    licht((-7, -13, 22), (0, 0, 14), 1250, (1, .84, .66), 4); licht((9, 4, 19), (0, 0, 15), 2600, (1, .42, .14), 3); licht((-9, 4, 20), (0, 0, 15), 1500, (.50, .58, 1.), 3)
    def h(t): P = steht(t, .85, 0, 4, .05, (4, -6, -6)); arm(P, 'R', C + np.array([.10, -2.05, -.95]), ein((-.05, 1, .16)), ein((.10, -.10, 1)), (-1, -.9, -.2), {'1': (.25, .2, .1), '2': .12, '3': .10, '4': .14, '5': .20}, (26, 4), 9.); return P
    HAAR['kombi'] = (.13, .045, .014); f = Pilot('kombi', h, 0); [setattr(q, 'iterations', 40) for o in f.obj if o.name.startswith('weste') for q in o.modifiers if q.type == 'SMOOTH']
    def g(t): f.zeit(0); kam(k, (.0, -10.2, 14.7), (.1, 4, 13.95), 32, 8.5, hoch=.08)
    return g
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
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-6:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
