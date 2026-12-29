# Bewegungen. Jede Funktion gibt für eine Zeit die Haltung; Hände und Füße werden in Bühnenkoordinaten angegeben (x, hoch, vorn) und in die Figur umgerechnet.
from figuren import *; from scipy.interpolate import PchipInterpolator
PL = json.load(open(HE + '/../ton/plan.json')); DAU = {a: c - b_ for a, b_, c in PL['schnitt']}
def bahn(*p): T = [a for a, _ in p]; I = PchipInterpolator(T, np.array([np.asarray(b, float) for _, b in p])); return lambda t: I(float(np.clip(t, T[0], T[-1])))
def lok(w, p): return rot((0, 1, 0), w[3]).T @ (np.asarray(p, float) - np.asarray(w[:3]))
def dirl(w, d): return rot((0, 1, 0), w[3]).T @ np.asarray(d, float)
def rumpf(t, vor=0., dreh=0., kipp=0., kopf=(0, 0, 0), at=1., ph=0.):       # Atmen, Vorbeugen, Drehen; kopf = (nicken, drehen, neigen)
    return dict(spine05=(2 + vor * .3, dreh * .2, kipp * .3), spine04=(2 + sw(t + ph, 2.9, .5) * at + vor * .35, dreh * .3, kipp * .3), spine02=(3 + sw(t + ph, 2.9, .8) * at + vor * .35, dreh * .5, kipp * .4), neck01=(4 + kopf[0] * .4, kopf[1] * .4, kopf[2] * .4), head=(-3 + kopf[0] * .6, kopf[1] * .6, kopf[2] * .6))
def beine(P, L=(1.02, .25), R=(-1.02, -.35), hL=0., hR=0., aus=12):       # Füße stehen in der Welt fest (x, vorn) relativ zum Standort P['ort']
    w = P['wurzel']; o = P.get('ort', w)
    for q, (x, z), h, v in (('L', L, hL, 1), ('R', R, hR, -1)): p = np.array([o[0], 0, o[2]]) + rot((0, 1, 0), o[3]) @ np.array([x, .69 + h, z]); P['bein' + q] = dict(ziel=lok(w, p), pol=(.1 * v, 0, 1), fuss=(0, aus * v + o[3] - w[3], 0))
    return P
def haengt(v, t=0., ph=0., vor=.75, hoch=9.35, aus=2.55): return dict(ziel=(v * aus, hoch + sw(t + ph, 3.3, .05), vor), pol=(.6 * v, -.1, -1), finger=(-.05 * v, -.95, .25), flaeche=(-.93 * v, .02, -.15))
LOCKER = {'1': .30, '2': .26, '3': .33, '4': .38, '5': .42}; OFFEN = {'1': .02, '2': .04, '3': .06, '4': .10, '5': .14}; FAUST = {'1': (.9, .9, .9), '2': 1.12, '3': 1.12, '4': 1.12, '5': 1.12}; ZEIGT = {'1': (.9, .9, .9), '2': (-.06, -.12, -.08), '3': 1.10, '4': 1.12, '5': 1.12}
def steht(t, x=0., z=0., dreh=0., tief=.05, kopf=(0, 0, 0), vor=0., rd=0., kipp=0., ph=0.):
    P = rumpf(t, vor, rd, kipp, kopf, ph=ph); P['ort'] = (x, 0, z, dreh); P['wurzel'] = (x + .04 * math.sin(t * 1.3 + ph), -tief, z, dreh); P.update(armL=haengt(1, t, ph), armR=haengt(-1, t, ph + 1), faustL=LOCKER, faustR=LOCKER, daumenL=(0, 0), daumenR=(0, 0), spreizL=2.5, spreizR=2.5); return beine(P)
def arm(P, q, ziel, finger, flaeche, pol=None, faust=None, daumen=None, spreiz=None):       # alles in Bühnenkoordinaten
    w = P['wurzel']; v = 1 if q == 'L' else -1; P['arm' + q] = dict(ziel=lok(w, ziel), pol=(.7 * v, -.9, -.4) if pol is None else dirl(w, pol), finger=ein(dirl(w, finger)), flaeche=ein(dirl(w, flaeche)))
    if faust is not None: P['faust' + q] = faust
    if daumen is not None: P['daumen' + q] = daumen
    if spreiz is not None: P['spreiz' + q] = spreiz
    return P
def am_stab(P, q, g, d, v, pol=None):       # Hand um einen Griff: g Griffmitte, d Richtung zur Daumenseite, v wohin die Knöchel zeigen (Bühnenkoordinaten)
    d = ein(d); v = np.asarray(v, float); v = ein(v - d * (v @ d)); f = .469 * d + .883 * v; p = np.cross(d, v) * (1 if q == 'R' else -1); P = arm(P, q, np.asarray(g, float) - .90 * f - .40 * p, f, p, pol); P['faust' + q] = GRIFF_L; P['daumen' + q] = GRIFF_D; P['spreiz' + q] = 0.; return P
ARME = ('armR', 'faustR', 'daumenR', 'armL', 'faustL', 'daumenL'); FUSS = ('beinL', 'beinR', 'ort')
def folge(h, name, vorlauf=0., exakt=(), nach=.1): return lebendig(lambda t: h(t - vorlauf), DAU[name] + vorlauf + nach, exakt=tuple(exakt) + ('wurzel',) + FUSS)
# ---- hieb: ausholen, dann waagerecht auf uns zu
ZWEI = -1.02
HB = [bahn(*[(t, w[j]) for t, w in ((-.5, ((-1.7, 14.6, 1.7), (-.20, .93, -.30), (.05, .33, .94))), (.0, ((-1.8, 14.8, 1.5), (-.25, .90, -.36), (.05, .36, .93))), (.62, ((-2.25, 15.0, .55), (-.50, .62, -.60), (.10, .72, .68))), (.95, ((-2.3, 14.7, .75), (-.66, .48, -.57), (.15, .72, .68))), (1.15, ((-1.9, 13.9, 2.7), (-.98, .10, .15), (.18, .05, .98))), (1.30, ((-.9, 13.1, 4.1), (-.62, -.20, .75), (.76, -.05, .62))), (1.42, ((.2, 12.6, 4.2), (-.15, -.24, .96), (.97, -.02, .20))), (1.6, ((1.9, 12.0, 3.2), (.72, -.30, .55), (.60, -.1, -.78)))) for w in [w]]) for j in range(3)]
def h_hieb(t):
    dr = float(bahn((-.5, -14), (.62, -30), (.95, -31), (1.30, 14), (1.6, 34))(t)); P = steht(t, 0, 0, 0, .12 + .25 * z_(t, .95, 1.35), (8, -dr * .55, 0), 4 + 9 * z_(t, .95, 1.35), dr); P['wurzel'] = (-.15 + .5 * z_(t, .95, 1.4), P['wurzel'][1], -.35 + 1.1 * z_(t, .9, 1.35), dr * .25); beine(P, (1.15, 1.5), (-1.25, -1.0)); g, d, v = [b(t) for b in HB]; d = ein(d); am_stab(P, 'R', g, d, v, (-1, -.7, -.5)); am_stab(P, 'L', g + d * ZWEI, d, v, (1, -.9, .1)); return P
def z_(t, a, b): return float(kv(t, (a, 0), (b, 1)))
# ---- koepft: über Kopf ausholen und senkrecht herunter (auf das Brot)
KP_T = .74       # Klinge trifft
KB = [bahn(*[(t, w[j]) for t, w in ((-.4, ((-.35, 16.6, 1.6), (.05, .75, -.66), (0, .66, .75))), (.40, ((-.35, 16.9, 1.2), (.05, .62, -.78), (0, .78, .62))), (.58, ((-.30, 16.6, 2.4), (.02, .99, .05), (0, -.05, 1.))), (.68, ((-.25, 13.6, 4.2), (0, .55, .83), (0, -.83, .55))), (KP_T, ((-.2, 9.0, 3.6), (0, -.06, 1.), (0, -1., -.06))), (.82, ((-.2, 8.75, 3.55), (0, -.09, 1.), (0, -1, -.09))), (1.6, ((-.2, 8.75, 3.55), (0, -.09, 1.), (0, -1, -.09)))) for w in [w]]) for j in range(3)]
def h_koepft(t):
    u = z_(t, .50, KP_T + .02); P = steht(t, 0, 0, 0, .10 + .85 * u, (4 + 16 * u, 0, 0), -5 + 33 * u, 0); P['wurzel'] = (0, P['wurzel'][1], -.2 - .4 * u, 0); beine(P, (1.35, .9), (-1.35, -.6), aus=18); g, d, v = [b(t) for b in KB]; d = ein(d); am_stab(P, 'R', g, d, v, (-1, -.55, -.35)); am_stab(P, 'L', g + d * ZWEI, d, v, (1, -.55, -.35)); return P
# ---- steht: Schwert steht auf der Spitze, rechte Hand am Griff, linke auf dem Knauf. Kopf hebt sich, später schüttelt er ihn
KL_SPITZE = .62 + 8.1; ST_G = np.array([-.10, KL_SPITZE + .02, 3.0]); ST_AB = 3.0       # Griffmitte bei stehendem Schwert; ab ST_AB die Einstellung „nie“
def h_steht(t):
    u = t - ST_AB; k = kv(t, (0, (17, 0, 0)), (.35, (17, 0, 0)), (1.3, (1, 0, 0)), (2.2, (0, 2, 0)), (ST_AB + .15, (3, 6, 0)), (ST_AB + .42, (2, 24, 2)), (ST_AB + .72, (3, -22, -2)), (ST_AB + 1.02, (2, 16, 1)), (ST_AB + 1.3, (3, 2, 0))); P = steht(t, 0, 0, 0, .05, k, 2, 0); g = ST_G + [.015 * math.sin(t * 1.1), 0, 0]; am_stab(P, 'R', g, (0, 1, 0), (.35, 0, 1), (-1, -.55, -.3))
    kn = g + [0, 1.95 + .33, 0]; f = ein((-.62, -.18, .76)); return arm(P, 'L', kn - f * .72 + [0, .20, 0], f, (-.10, -1, -.18), (1, -.45, -.3), {'1': (.10, .1, .1), '2': (.22, .35, .3), '3': (.24, .38, .3), '4': (.28, .40, .3), '5': (.34, .40, .3)}, (-5, 0), 4.)
# ---- der Finger des Markgrafen
def h_zeigt(t, x=0., z=0., dreh=0., ziel=(-.6, 14.0, 5.0), richtung=(0, 0, 1), kopf=(0, 0, 0), vor=2., rd=6., flaeche=(.35, -1, 0)):
    P = steht(t, x, z, dreh, .05, kopf, vor, rd); f = ein(richtung); return arm(P, 'R', ziel, f, flaeche, (-1, -.9, -.2), ZEIGT, (85, 0), 0.)
def mische(a, b, u): return np.asarray(a, float) * (1 - u) + np.asarray(b, float) * u
def faust_mix(a, b, u): g = lambda c, q: np.broadcast_to(np.asarray(c[q] if isinstance(c, dict) else c, float), 3); return {q: tuple(g(a, q) * (1 - u) + g(b, q) * u) for q in '12345'}
def frei(P, q, u, ziel, finger, flaeche, faust=OFFEN, pol=None, bogen=(0, 0, .5), t=0., spreiz=5., daumen=None):       # Arm wandert aus dem Hängen (u=0) zum Ziel (u=1), im Bogen
    w = P['wurzel']; v = 1 if q == 'L' else -1; h = haengt(v, t); R = rot((0, 1, 0), w[3]); z0 = R @ np.asarray(h['ziel']) + np.asarray(w[:3]); z = mische(z0, ziel, u) + np.asarray(bogen, float) * math.sin(math.pi * u); f = mische(R @ np.asarray(h['finger']), ein(finger), u); p = mische(R @ np.asarray(h['flaeche']), ein(flaeche), u); return arm(P, q, z, ein(f), ein(p), mische(R @ np.asarray(h['pol']), (.7 * v, -.9, -.4) if pol is None else pol, u), faust_mix(LOCKER, faust, u), (85 * u, 0) if faust is ZEIGT else daumen, 2.5 + (spreiz - 2.5) * u)
# ---- flickt: der Henker (links im Bild) verbindet den Unterarm des Nachbarn
FL_F, FL_N = (-3.35, 0., 80), (3.75, 0., -76); FL_ZUG = 1.36; FL_W = np.array([-.25, 11.9, 1.35]); FL_E = np.array([2.35, 11.35, 1.75])       # Handgelenk und ungefähr der Ellbogen des Nachbarn
def fl_ruck(t): return float(kv(t, (FL_ZUG - .03, 0), (FL_ZUG + .10, 1), (FL_ZUG + .55, .55)))
def fl_achse(): return ein(FL_E - FL_W)
def fl_hand(t):       # Weg der roten Hand: von unten vorn um den Arm nach oben, dann mit einem Ruck stramm ziehen
    a = fl_achse(); C = FL_W + a * 1.05; u1 = ein(np.cross(a, [0, 1, 0])); u1 = u1 if u1[2] > 0 else -u1; u2 = ein(np.cross(u1, a)); u2 = u2 if u2[1] > 0 else -u2; phi = math.radians(float(kv(t, (-.2, -95), (.55, 25), (.62, 25), (1.15, 72)))); rho = float(kv(t, (-.2, .95), (.6, 1.25), (1.15, 1.15), (FL_ZUG - .03, 1.05), (FL_ZUG + .10, 2.25), (2.2, 2.05))); return C + rho * (math.cos(phi) * u1 + math.sin(phi) * u2), C, u1, u2
def h_flickt(t):
    k = kv(t, (0, (17, 6, 0)), (FL_ZUG - .1, (18, 5, 3)), (FL_ZUG + .15, (12, 10, -4)), (2.2, (10, 14, 6))); P = steht(t, *FL_F[:2], FL_F[2], .08, k, 4, 0); z, C, u1, u2 = fl_hand(t); r = ein(z - C); am_ = ein(np.array([.86, -.10, .10]) - r * (r @ np.array([.86, -.10, .10]))); arm(P, 'R', z - am_ * .55 + r * .25, am_, -r, (-.35, -1, .55), {'1': (.55, .6, .5), '2': (.85, .85, .6), '3': (.95, .95, .7), '4': 1.0, '5': 1.05}, (25, 15), 0.)
    return arm(P, 'L', FL_W + np.array([-.62, -.62, -.30]), ein((.95, .02, .25)), (0, 1, 0), (.2, -1, -.6), {'1': (.2, .2, .1), '2': .22, '3': .20, '4': .22, '5': .25}, None, 3.)
def h_nachbar(t):
    r = fl_ruck(t); P = steht(t, *FL_N[:2], FL_N[2], .05 + .03 * r, tuple(kv(t, (0, (15, 6, 0)), (FL_ZUG, (13, 6, 0)), (FL_ZUG + .14, (-24, -4, -12)), (2.2, (-15, 0, -8)))), 1 - 9 * r, 0); arm(P, 'L', FL_W + np.array([.0, .16, .10]) * r, (-1, .06 + .15 * r, .05), (0, 1, .10), (.3, -1, .3), faust_mix({'1': .15, '2': .18, '3': .22, '4': .26, '5': .30}, {'1': -.15, '2': -.18, '3': -.15, '4': -.12, '5': -.12}, r), None, 2.5 + 9 * r)
    w = P['wurzel']; h = haengt(-1, t); P['armR'] = dict(h, ziel=tuple(np.array([-2.7, 10.2, 1.2]) + r * np.array([-.5, 1.6, .9]))); P['faustR'] = faust_mix(LOCKER, FAUST, r); return P
# ---- drei Gefangene: Hände vorn zusammengebunden
GEF = [(-5.0, -2.2, 8), (0., -2.6, 0), (5.0, -2.2, -8)]
def h_gefangen(i, t, blick=0.):       # blick: 0 = Kopf hängt, 1 = sie sehen sich an, der mittlere zuckt mit den Schultern
    x, z, d = GEF[i]; ph = i * 1.9; b = blick; k = (16 + 2 * math.sin(t * 1.1 + ph), 5 * math.sin(t * .8 + ph), 3 * math.sin(ph)); sc = 0.
    if b: k0 = np.array(k); zi = [(0, 38, 2), (-3, 0, 0), (0, -38, -2)][i]; u = z_(t, .10 + .10 * i, .55 + .10 * i); k = tuple(mische(k0, zi, u)); sc = float(kv(t, (.80, 0), (1.04, 1), (1.32, 1), (1.52, .15))) if i == 1 else 0.; k = (k[0] - 2 * sc, k[1], k[2] + 15 * sc)
    P = steht(t, x, z, d, .05, k, 4 - 3 * sc, 0, 0, ph); w = P['wurzel']; h = 10.35 + .75 * sc + .03 * math.sin(t * 1.7 + ph); P['clavicle.L'] = (0, 0, 15 * sc); P['clavicle.R'] = (0, 0, -15 * sc)
    for q, v in (('L', 1), ('R', -1)): o = sc; P['arm' + q] = dict(ziel=(v * (.40 + .06 * o), h, 2.75 + .25 * o), pol=(1.1 * v, -.8, -.4), finger=ein((-.12 * v + .42 * v * o, -.75 + .72 * o, .62 + .2 * o)), flaeche=ein((-.95 * v * (1 - o) - .15 * v * o, .05 + .95 * o, -.15))); P['faust' + q] = faust_mix(LOCKER, {'1': .0, '2': .05, '3': .08, '4': .12, '5': .16}, o); P['spreiz' + q] = 2. + 4 * o
    return P
# ---- der Markgraf
def h_will(t):       # dreht sich zu uns, zeigt mit der offenen Hand auf die drei wie auf Ware
    d = float(kv(t, (-.1, 128), (.62, 14), (2., 10))); P = steht(t, 2.5, 6.2, d, .05, tuple(kv(t, (0, (-4, -20, 0)), (.55, (-6, 8, 0)), (.85, (-5, -4, 3)), (1.15, (-7, -26, 5)), (1.6, (-6, 6, 0)))), -5, float(kv(t, (.5, 8), (1.0, -14), (1.7, -10)))); P['ort'] = (2.5, 0, 6.2, d); beine(P)
    u = float(kv(t, (.42, 0), (.92, 1))); a = z_(t, 1.22, 1.42); frei(P, 'R', u, mische((-1.6, 13.0, 7.4), (-1.75, 11.6, 7.6), a), mische((-.86, .20, -.10), (-.80, -.42, .25), a), mische((.10, .75, .55), (-.20, -.80, .3), a), OFFEN, (-.6, -1, .2), (0, .2, .9), t, 6.)
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); arm(P, 'L', R @ np.array([2.15, 10.9, 2.55]) + np.array(w[:3]), R @ ein((-.80, -.05, .58)), R @ ein((-.35, .1, -.9)), R @ np.array([1, -.35, -.4]), FAUST, (85, 0), 0.); return P
def h_sofort(t):       # Faust schlägt in die flache Hand
    s = float(kv(t, (-.15, 0), (.10, .0), (.20, 1), (.30, .95), (.42, 1), (.8, 1))); P = steht(t, 0, 0, 0, .05 + .10 * s, tuple(kv(t, (-.1, (-6, 0, 0)), (.20, (10, 0, 0)), (.42, (2, 0, 5)), (.8, (0, 0, 7)))), 3 + 6 * s, float(kv(t, (-.1, -10), (.2, 4)))); y = 12.0 - .22 * s
    arm(P, 'L', (.95, y - .42, 3.55), ein((-.88, .05, .30)), ein((0, 1, .12)), (1, -.7, -.3), {'1': .05, '2': .10, '3': .12, '4': .15, '5': .2}, None, 3.); return arm(P, 'R', mische((-1.75, 14.9, 3.2), (-.48, y + .40, 3.86), s), ein(mische((.25, .75, .55), (.90, -.10, .22), s)), ein(mische((.9, -.2, -.1), (.12, -1, .10), s)), (-1, -.3, -.4), FAUST, (85, 0), 0.)
SWEEP = ((-.2, 40), (.25, 34), (1.0, -42), (1.42, -47))
def h_menge(t):       # steht mit dem Rücken zu uns, sein Arm fährt über die Leute
    a = float(kv(t, *SWEEP)); u = z_(t, -.25, .22); P = steht(t, -2.5, 0, 180, .05, (-3, -a * .55, 0), 0, -a * .25); w = math.radians(180 + a); r = np.array([math.sin(w), 0, math.cos(w)]); sch = np.array([-2.5 + 1.9, 13.9, .2]); d = ein(np.array([r[0], .02, r[2]])); return frei(P, 'R', u, sch + d * 4.45, d, ein(np.array([-r[2] * .9, -.45, r[0] * .9])), ZEIGT, (.4, -1, .3), (0, 0, -.6), t, 0.)
MENGE = [(-6.6, -9.4, 'c'), (-3.4, -8.2, 'a'), (-.3, -9.4, 'b'), (2.8, -8.0, 'd'), (5.9, -9.2, 'a'), (8.9, -8.2, 'c')]
def duckzeit(x, z):       # wann der Finger an dieser Person vorbeifährt
    w = math.degrees(math.atan2(x + .6, -(z - .2))); T = np.linspace(.2, 1.1, 60); return float(T[np.argmin([abs(float(kv(t, *SWEEP)) - w) for t in T])])
def h_duck(i, t):
    x, z, _ = MENGE[i]; td = duckzeit(x, z); d = float(kv(t, (td - .20, 0), (td + .02, 1), (td + .34, 1), (td + .85, .55))); ph = i * 1.3; P = steht(t, x, z, -x * 3, .05 + 2.6 * d, (12 * d, 0, 0), 38 * d, 0, 0, ph); w = P['wurzel']; R = rot((0, 1, 0), w[3]); K = np.array([0, 16.2 - 5.0 * d, .6 + 3.6 * d])
    for q, v in (('L', 1), ('R', -1)): frei(P, q, float(weich(d)), R @ (K + [v * 1.05, .25, -.2]) + [w[0], 0, w[2]], R @ ein((-.55 * v, .75, -.25)), R @ ein((-.75 * v, -.55, -.1)), {'1': .1, '2': .25, '3': .25, '4': .28, '5': .3}, R @ np.array([1. * v, -.4, .4]), (0, 0, .8), t, 4.)
    return P
def h_duda(t):       # zeigt genau auf uns: „Du“ hebt den Arm, „da“ stößt nach
    u = float(kv(t, (-.05, 0), (.24, 1))); s = float(kv(t, (.66, 0), (.78, 1), (.95, .8))); P = steht(t, 0, 0, 0, .05, tuple(kv(t, (0, (-8, 10, 0)), (.3, (-4, -4, 0)), (.66, (-7, -4, 0)), (.80, (5, -5, 4)))), 0 + 6 * s, 10 + 9 * s); P['wurzel'] = (0, P['wurzel'][1], .35 * s, 0); beine(P, (1.1, .9), (-1.1, -.8)); return frei(P, 'R', u, (-1.95, 13.85 - .05 * s, 4.55 + .75 * s), (.0, .03, 1), (1, -.30, 0), ZEIGT, (-.7, -1, 0), (-.4, .5, .5), t, 0.)
def h_zeigend(t):       # Nahaufnahme der Hand
    P = h_zeigt(t, 0, 0, 0, (-1.95, 14.0 + .04 * math.sin(t * 2.1), 5.0 + .10 * z_(t, .5, 1.)), (.0, .02, 1), (-3, -4, 0), 2., 8., (1, -.30, 0)); return P
# ---- der Vater: links der Käfig
KA = dict(unten=(3.75, 9.6, 1.7))       # Hand am Tragering
def mit_kaefig(P, g, pol=(1, -.6, -.5)): w = P['wurzel']; return am_stab(P, 'L', g, (0, 0, 1), (0, -1, 0), pol)
def h_vater(t):       # sieht nach links und rechts, dann: „Ich?“
    k = kv(t, (0, (4, 0, 0)), (.12, (3, 0, 0)), (.40, (0, 42, 0)), (.55, (0, 42, 0)), (.88, (0, -34, 0)), (1.0, (0, -34, 0)), (1.24, (6, 4, 5)), (1.7, (7, 2, 6))); P = steht(t, 0, 0, 0, .05, k, 0, float(k[1]) * .15); u = z_(t, .82, 1.20); mit_kaefig(P, KA['unten']); return frei(P, 'R', u, (-1.30, 12.55, 2.35), (.93, .28, -.05), (.10, .05, -1), {'1': .10, '2': .12, '3': .16, '4': .2, '5': .25}, (-1, -.6, .1), (-.4, 0, 1.0), t, 5.)
def h_kaefig(t):       # hält den Käfig hoch
    P = steht(t, 0, 0, 0, .05, tuple(kv(t, (0, (6, 18, 0)), (1.1, (2, 30, -6)))), 0, 6); g = np.array([2.35, 15.0 + .55 * z_(t, -.3, .45), 3.2]); mit_kaefig(P, g, (1, -.7, .1)); return P
def h_nein(t):
    sch = math.sin(2 * math.pi * 2.6 * (t - .30)) * float(kv(t, (.25, 0), (.42, 1), (.78, 1), (.95, 0))); u = z_(t, .02, .42); P = steht(t, 0, 0, 0, .05, (2, 26 * sch, 0), -7 * u, 4 * sch); P['wurzel'] = (0, P['wurzel'][1], -.35 * u, 0); beine(P); mit_kaefig(P, KA['unten']); return frei(P, 'R', u, (-1.55 - .30 * sch, 13.2, 4.0), (-.05 - .18 * sch, .98, .10), (.05, -.08, 1), OFFEN, (-1, -1, .1), (-.3, .2, .8), t, 7.)
def h_mit(t):       # das vierte Seil fällt neben ihm herunter, er zuckt zurück
    u = float(kv(t, (.42, 0), (.58, 1), (1.3, .75))); P = steht(t, -.6, 0, 0, .05, tuple(kv(t, (0, (3, -20, 0)), (.42, (2, -20, 0)), (.60, (-6, 30, 6)), (1.2, (-10, 32, 4)))), -10 * u, 0, 7 * u); P['wurzel'] = (-.6 - .55 * u, P['wurzel'][1], -.25 * u, 0); P['ort'] = (-.6, 0, 0, 0); beine(P); return frei(P, 'R', u * .75, (-2.9, 12.6, 2.8), (-.25, .85, .45), (.45, -.1, .85), OFFEN, None, (0, 0, .4), t, 7.)
def h_tut(t):       # greift das Seil und zieht
    z = float(kv(t, (-.2, 0), (.22, .0), (.62, 1), (1., 1.05))); P = steht(t, 0, 0, 0, .05 + .25 * z, (-6 + 14 * z, 6, 0), -4 + 12 * z, 0); g = np.array([-.35, 15.3 - 1.75 * z, 3.7]); am_stab(P, 'R', g, (.03, 1, 0), (.25, 0, 1), (-1, -.8, -.2)); return am_stab(P, 'L', g + [0, -1.35, .02], (.03, 1, 0), (-.25, 0, 1), (1, -.9, -.2))
def h_los(t):       # reibt an der roten Hand, sie bleibt rot
    s = math.sin(2 * math.pi * 2.7 * t) * float(kv(t, (-.1, 1), (1.05, 1), (1.25, 0))); u = z_(t, 1.05, 1.42); P = steht(t, 0, 0, 0, .05, tuple(kv(t, (0, (20, -4, 0)), (1.05, (21, -4, 2)), (1.5, (15, -6, 9)))), 9, 0); z = np.array([-.95, 12.35 + .35 * u, 3.55]); f = ein((.62, .50, .55)); p = ein((.55, -.65, -.05)) * (1 - u) + ein((.25, .35, -1.)) * u; arm(P, 'R', z, f, ein(p), (-1, -.9, -.2), faust_mix({'1': .15, '2': .25, '3': .27, '4': .3, '5': .33}, OFFEN, u), None, 4.); u = z_(t, .96, 1.24)       # die linke Hand geht zuerst weg
    ru = -ein((.55, -.65, -.05)); z = np.array([-.95, 12.35, 3.55]); m = z + f * (.62 + .42 * s) + ru * (.62 + .60 * math.sin(math.pi * u)) + np.array([2.7 * u, -2.5 * u, .1 * u]); g = ein(mische((-.80, .10, .42), (-.62, .50, .50), u)); return arm(P, 'L', m - g * .85, g, ein(-ru - g * (-ru @ g)), (1, -.8, -.2), {'1': .25, '2': .32, '3': .32, '4': .34, '5': .36}, (5, 5), 1.)
HA_V, HA_N = (-3.0, 0., 62), (3.6, -.6, -62)
def h_hand(t):       # bietet die Hand an
    u = z_(t, -.15, .32); P = steht(t, *HA_V[:2], HA_V[2], .05, tuple(kv(t, (0, (0, -6, 0)), (.7, (2, -6, 0)), (1.2, (16, 0, 4)))), 5 * u - 2 * z_(t, .8, 1.2), 0); return frei(P, 'R', u, (.05, 11.9 - .35 * z_(t, .85, 1.3), 2.6), (.97, .05, .12), (.10, .30, -.95), {'1': .0, '2': .06, '3': .08, '4': .12, '5': .16}, (-.4, -1, .5), (0, 0, .6), t, 3.)
def h_weg(t, i=0):       # der Nachbar zieht die Hand zurück und geht einen Schritt rückwärts
    r = z_(t, .30 + .10 * i, .82 + .1 * i); x, z, d = [(3.6, -.6, -62), (6.2, -3.4, -48)][i]; P = steht(t, x + 1.25 * r, z - .2 * r, d, .05 + .12 * math.sin(math.pi * r), tuple(mische((4, 0, 0), (-10, 12, -4), r)), 3 - 13 * r, 0, 0, i); P['ort'] = (x + 1.25 * r, 0, z - .2 * r, d); beine(P, hL=.35 * math.sin(math.pi * min(1, r * 1.6)), hR=.35 * math.sin(math.pi * max(0, r * 1.6 - .6)))
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); o = np.array(w[:3])
    if i == 0: zu = mische(np.array([2.85, 11.8, 1.8]), R @ np.array([1.3, 13.0, 2.7]) + o, r); arm(P, 'L', zu, ein(mische((-.95, .05, .1), R @ np.array([-.35, .92, .25]), r)), ein(mische((.05, .25, .95), R @ np.array([-.05, -.3, .95]), r)), R @ np.array([1, -.9, -.3]), faust_mix(OFFEN, {'1': .1, '2': .2, '3': .25, '4': .3, '5': .35}, r), None, 5.)
    return P
EH_V, EH_N = (-3.1, 0., 78), (3.3, 0., -74); EH_T = .95       # Berührung bei „berührt“
def h_ehr_vater(t): P = steht(t, *EH_V[:2], EH_V[2], .05, (8, 4, 0), 3, 0); return arm(P, 'R', (-.85, 11.35 + .02 * math.sin(t * 2), 2.0), ein((.93, -.16, .22)), ein((-.10, -.98, -.05)), (-.3, -1, .5), {'1': .15, '2': .22, '3': .26, '4': .30, '5': .34}, None, 3.)
def h_ehr_nachbar(t):       # tippt mit dem Finger an, sieht dann seine rote Hand
    a = float(kv(t, (-.1, 0), (EH_T, 1), (EH_T + .32, 1), (EH_T + .50, .55), (EH_T + .9, .55))); h = z_(t, EH_T + .42, EH_T + .98); P = steht(t, EH_N[0] + .35 * h, EH_N[1], EH_N[2], .05, tuple(kv(t, (0, (14, 0, 0)), (EH_T, (18, 0, 0)), (EH_T + .5, (12, 4, 0)), (EH_T + 1.0, (6, 14, 4)), (2.8, (4, 16, 6)))), 6 - 9 * h, 0); P['ort'] = (*[EH_N[0]], 0, EH_N[1], EH_N[2]); beine(P)
    z = mische(mische((2.0, 12.3, 2.0), (1.54, 12.02, 2.22), a), (1.35, 13.1, 2.9), h); f = ein(mische((-.94, -.28, .0), (-.22, .95, .10), h)); p = ein(mische((.25, -.94, .10), (.55, .12, -.80), h)); return arm(P, 'L', z, f, p, (.4, -1, .4), faust_mix({'1': (.6, .5, .4), '2': (.05, .06, .08), '3': .75, '4': .95, '5': 1.0}, {'1': .05, '2': .08, '3': .10, '4': .14, '5': .18}, h), None, 1. + 5 * h)
SO_V, SO_K = (4.25, 0., -84), (-2.35, .15, 82); SO_M = np.array([.10, 8.25, .85])       # Handschlag mit dem Sohn
def h_so_vater(t): P = steht(t, *SO_V[:2], SO_V[2], .75, tuple(kv(t, (0, (18, 2, 0)), (2.2, (21, 2, 4)))), 18, 0); s = .10 * math.sin(2 * math.pi * 1.4 * t) * float(kv(t, (.1, 0), (.4, 1), (1.0, 0))); return arm(P, 'R', SO_M + np.array([.88, .05 + s, -.20]), ein((-.98, -.08, .02)), ein((0, .05, 1)), (.2, -1, -.3), {'1': (.10, .25, .25), '2': (.20, .30, .2), '3': (.25, .34, .25), '4': (.32, .38, .3), '5': (.36, .42, .3)}, (-12, 0), 1.)
def h_so_kind(t): P = steht(t, *SO_K[:2], SO_K[2], .02, tuple(kv(t, (0, (-24, 0, 0)), (.9, (-22, 0, 0)), (1.5, (6, 0, 0)), (2.2, (10, 0, 0)))), 0, 0); s = .10 * math.sin(2 * math.pi * 1.4 * t) * float(kv(t, (.1, 0), (.4, 1), (1.0, 0))); g = k_kind(); P['beinL'] = dict(P['beinL'], ziel=lok(P['wurzel'], g['fL'])); P['beinR'] = dict(P['beinR'], ziel=lok(P['wurzel'], g['fR'])); P['armL'] = dict(ziel=(1.75, 6.9, .5), pol=(.6, -.1, -1), finger=(-.05, -.95, .25), flaeche=(-.93, .02, -.15)); return arm(P, 'R', SO_M + np.array([-.62, -.10 + s, .20]), ein((.98, .06, -.02)), ein((0, -.05, -1)), (-.2, -1, .3), {'1': .05, '2': .15, '3': .18, '4': .22, '5': .26}, None, 1.)
_kk = {}
def k_kind():
    if not _kk: k = koerper('kind'); R = rot((0, 1, 0), SO_K[2]); o = np.array([SO_K[0], 0, SO_K[1]]); _kk.update(fL=o + R @ np.array([.75, k.kopf('foot.L')[1], .2]), fR=o + R @ np.array([-.75, k.kopf('foot.R')[1], -.2]))
    return _kk
# ---- Bäcker legt das Brot hin
BA_T = .42
def h_baecker(t):
    a = float(kv(t, (-.3, 0), (BA_T, 1))); w = z_(t, .95, 1.30); P = steht(t, 0, -.2, 0, .05, tuple(kv(t, (0, (12, 0, 0)), (BA_T, (20, 0, 0)), (1.2, (2, 0, 6)))), 16 * a - 10 * w, 0); y = 10.0 - 1.05 * a
    for q, v in (('L', 1), ('R', -1)): z = mische((v * 1.62, y - .55 + .35, 4.55 - .2), (v * 3.1, 11.6, 3.3), w); arm(P, q, z, ein(mische((-.30 * v, -.10, .95), (.45 * v, .55, .70), w)), ein(mische((-.90 * v, .10, -.25), (-.25 * v, .85, .3), w)), (1. * v, -.7, -.3), OFFEN, None, 4.)
    return P
def ba_brot(t): a = float(kv(t, (-.3, 0), (BA_T, 1))); return 8.65 - 1.05 * a

# ---- am Schreibtisch: schreibt das Datum; hebt den Kopf und deckt die Seite mit der Hand zu
from reporter import Bahn, schreibarm, F_FAUST, F_DAUMEN, FF, FP, FW, T_OBEN, T_KANTE, BLATT, RUNTER, ZUR
DATUM = Bahn('5. Juni 1573', 1.55, (-.30, 4.55), .06, 1.62); LINKS = dict(ziel=np.array([2.35, T_OBEN + .56, 3.75]) - [0, RUNTER, ZUR], pol=(1, -.12, -.35), finger=(-.62, -.06, .78), flaeche=(-.03, -1, -.06)); FL_ = {'1': .20, '2': -.02, '3': -.03, '4': 0., '5': .04}
def sitzt(t, k, vor=0., arm_=None, faust=F_FAUST, daumen=F_DAUMEN): return dict(wurzel=(0, RUNTER, ZUR, 0), spine05=(4 + vor * .2, 0, 0), spine04=(7 + sw(t, 2.7, .4) + vor * .4, k[1] * .05, 0), spine02=(8 + sw(t, 2.7, .6) + vor * .4, k[1] * .12, 0), neck01=(k[0] * .5, k[1] * .4, k[2] * .4), head=(k[0] * .5, k[1] * .6, k[2] * .6), armR=arm_, ort=(0, 0, ZUR, 0), faustR=faust, daumenR=daumen, spreizR=0., armL=LINKS, faustL=FL_, daumenL=(-35, 0), spreizL=3.)
def h_schreibt(t): a, _ = schreibarm(DATUM, t); return sitzt(t, (24, -4, 0), 0., a)
FR_AUF, FR_ZU = .62, 1.66       # blickt auf ; Hand deckt die Seite zu
FERTIG_ = Bahn('und', .30, (-.62, 3.95), -.6, .55)
def h_frage(t):
    a, _ = schreibarm(FERTIG_, min(t, .55)); q = z_(t, FR_ZU - .42, FR_ZU); w = math.sin(math.pi * q); z = np.array([-.62, T_OBEN + .50, 3.05]) - [0, RUNTER, ZUR]; zi = mische(a['ziel'], z, q) + np.array([0, 1.25, .2]) * w; f = ein(mische(FF, (.18, -.05, 1), z_(t, FR_ZU - .42, FR_ZU - .1))); p = mische(FP, (.02, -1, -.05), z_(t, FR_ZU - .42, FR_ZU - .1)); p = ein(p - f * (p @ f)); k = kv(t, (0, (24, -4, 0)), (FR_AUF, (23, -3, 0)), (FR_AUF + .42, (-6, 2, 0)), (FR_ZU, (-7, 0, 3)), (2.9, (-6, -2, 7)))
    return sitzt(t, k, 5 * z_(t, FR_ZU - .1, FR_ZU + .4), dict(ziel=zi, pol=(-1, -.12, -.35), finger=f, flaeche=p), faust_mix(F_FAUST, {'1': .10, '2': -.02, '3': -.03, '4': 0., '5': .04}, z_(t, FR_ZU - .42, FR_ZU - .08)), tuple(mische(F_DAUMEN, (-30, 0), z_(t, FR_ZU - .42, FR_ZU - .08))))

def sitzend(h, name): return lebendig(h, DAU[name] + .1, exakt=ARME + ('wurzel', 'ort'))
