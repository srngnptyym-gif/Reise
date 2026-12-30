# Bewegungen des Pestdoktors. Der Stock führt die Hand: erst die Lage des Stocks, daraus die Hand (arm_am_stock), so rutscht nichts
import doktor as DK; from doktor import *
VORLAUF, HINDER = {}, {}
def aufrecht(t, vor=0.): return dict(spine05=(2 + vor * .3, 0, 0), spine04=(3 + sw(t, 2.9, .5) + vor * .35, 0, 0), spine02=(5 + sw(t, 2.9, .7) + vor * .35, 0, 0), neck01=(8, 0, 0), head=(-5, 0, 0))
STAND = dict(beinL=dict(ziel=(1.02, .69, .25), pol=(.1, 0, 1), fuss=(0, 10, 0)), beinR=dict(ziel=(-1.02, .69, -.35), pol=(-.1, 0, 1), fuss=(0, -14, 0)))
RUHELINKS = lambda t: dict(ziel=(2.55, 9.35 + sw(t, 3.3, .05), .75), pol=(.6, -.1, -1), finger=(-.05, -.95, .25), flaeche=(-.93, .02, -.15))
def mit_stock(h):       # h(t) gibt Haltung ohne rechten Arm und den Stock (Griff, Richtung zum Knauf, Handrichtung) in Körper-Achsen
    def f(t): P, (g, d, v) = h(t); P['armR'] = arm_am_stock(g, d, v); P['faustR'] = GRIFF_L; P['daumenR'] = GRIFF_D; P['spreizR'] = 0.; return P
    return f
# ---- 1: klopft an die Tür (Knauf voran), dann dreht er langsam den Schnabel zu uns
TUER = 6.15; KLOPF = (.12, .46, .80)       # Türfläche vor ihm, Aufschläge
def h_klopft(t):
    an = max(max(0., 1 - abs(t - a) / .13) ** 2 for a in KLOPF); ho = float(kv(t, (.95, 1), (1.55, 0))); d = ein(np.array([.06, .60 + .25 * (1 - an) * .6, .80]) * ho + np.array([0., 1., .06]) * (1 - ho)); top = TUER - .20 - .75 * (1 - an) - 0. ; gz = (top - d[2] * (OBEN + .12)) * ho + 2.9 * (1 - ho); g = np.array([-1.75 * ho - 2.35 * (1 - ho), (11.5 + .15 * (1 - an)) * ho + (UNTEN * d[1] + .03) * (1 - ho), gz])
    k = kv(t, (.0, (-7, 0, 0)), (1.05, (-7, 0, 0)), (1.85, (-9, 62, 0)), (2.25, (-6, 66, -4)), (2.60, (-5, 67, 11)), (3.4, (-4, 68, 12)))
    P = {**aufrecht(t, 3 * ho), **STAND}; P.update(wurzel=(.06 * math.sin(t * 1.3), -.06, .10 * an * ho, 14 * float(kv(t, (1.0, 0), (2.0, 1)))), neck01=(8 + k[0] * .4, k[1] * .38, k[2] * .4), head=(k[0] * .6, k[1] * .62, k[2] * .6), armL=RUHELINKS(t), faustL={'1': .30, '2': .26, '3': .33, '4': .38, '5': .42}, spreizL=2.5); P['spine02'] = (P['spine02'][0], k[1] * .10, 0); return P, (g, d, (0, .0, 1))
def fest_z(P): return P
# ---- 2: geht mit dem Stock (Stock setzt mit dem linken Fuß auf)
wer.S_, wer.V_ = .64, 5.0; wer.L_S = wer.V_ * wer.S_; SG, VG = wer.S_, wer.V_; wer.T_BREMS = 1e6; wer.HALT = lambda t: 0.; ABG = .4
def gangplan():
    P = {'L': [], 'R': []}
    for k in range(-6, 12): P['L' if k % 2 == 0 else 'R'].append([k * SG, k * SG + 1.2 * SG, VG * k * SG + .6 * wer.L_S])
    return P
wer.PLAN = gangplan()
def stockspitze(t):       # Spitze: steht 58 % der Zeit, dann vor (z in der Welt, Höhe)
    T2 = 2 * SG; k = math.floor(t / T2 + .04); u = t / T2 + .04 - k; z = lambda n: VG * n * T2 + 2.75
    if u < .58: return z(k), 0.
    w = (u - .58) / .42; return z(k) + (z(k + 1) - z(k)) * float(weich(w)), .55 * math.sin(math.pi * w) ** 1.1
def h_geht(t):
    ph = (t / (2 * SG)) % 1; wi = -math.cos(2 * math.pi * ph + .35); bo = .10 * math.cos(4 * math.pi * ph); zw = VG * t; zs, hs = stockspitze(t); y_ = -.24 + bo
    P = dict(wurzel=(.12 * wi, y_, zw, 3. * wi), spine05=(2, 0, 0), spine04=(5 + sw(t, 2.7, .4), -2.3 * wi, 1.3 * wi), spine02=(7 + sw(t, 2.7, .6), -4 * wi, -1.4 * wi), neck01=(9 + .8 * bo * 10, 1.5 * wi, 0), head=(-9 - .8 * bo * 10, 2.0 * wi + 4 * math.sin(t * 1.1), 2.5 * math.sin(t * 1.7)))
    s = -wi; P['armL'] = dict(ziel=(2.62, 9.35 + .22 * abs(s), .55 + 1.05 * s), pol=(.6, -.1, -1), finger=(-.05, -.95, .22 + .16 * s), flaeche=(-.93, .02, -.12 + .1 * s)); P['faustL'] = {'1': .30, '2': .24, '3': .32, '4': .38, '5': .42}; P['spreizL'] = 2.5
    R = rot((0, 1, 0), 3. * wi); sp_ = np.array([-2.75, hs - y_, zs - zw]); gz = 2.35 + .62 * (zs - zw - 2.6) * .55; o = np.array([-2.55, 0, gz]); d = o - sp_; d[1] = math.sqrt(max(UNTEN ** 2 - d[0] ** 2 - d[2] ** 2, 1)); g = R.T @ (sp_ + d); d = ein(R.T @ d); return P, (g, d, (0, -.05, 1))
# ---- 3: am Bett. 0 bis 2,3 beugt er sich über den Kranken; ab 3,2: will anfassen, zieht zurück, nimmt den Stock und stupst
BETT_AB = 3.2; STUPS = (BETT_AB + 2.30, BETT_AB + 2.66); ZIEL_ST = np.array([-.55, 7.42, 7.6])       # wohin die Stockspitze auf der Decke trifft
def h_bett(t):
    b = float(kv(t, (.0, .45), (1.15, 1), (2.45, 1), (3.0, .10))); u = t - BETT_AB; re = float(kv(u, (-.25, 0), (.30, 1), (.62, 1), (.98, 0))); zu = float(kv(u, (.62, 0), (.95, 1), (1.5, 1), (1.9, .3))); st = float(kv(u, (1.55, 0), (2.18, 1))); an = max(max(0., 1 - abs(t - a) / .16) ** 1.5 for a in STUPS)
    k = kv(t, (.0, (10, 22, 0)), (.75, (13, 30, 3)), (1.0, (14, 30, 16)), (1.55, (15, 30, 17)), (1.75, (15, 28, -9)), (2.4, (15, 28, -10)), (3.1, (6, 6, 0)), (BETT_AB + .5, (12, 8, 5)), (BETT_AB + .85, (2, 14, 0)), (BETT_AB + 1.1, (0, -14, 0)), (BETT_AB + 1.35, (2, 12, 0)), (BETT_AB + 1.7, (6, 0, 0)), (BETT_AB + 2.3, (10, -2, 7)), (BETT_AB + 3.2, (11, -3, 9)))
    P = {**STAND}; P.update(wurzel=(.0, -.08 - .10 * b, .25 * b - .35 * zu * (1 - st) + .1 * st, 10 * b), spine05=(2 + 9 * b, 0, 0), spine04=(3 + 13 * b + sw(t, 2.9, .5) + 3 * re - 4 * zu, 4 * b, 0), spine02=(5 + 13 * b + sw(t, 2.9, .7) + 5 * re - 4 * zu + 3 * st, 7 * b - 5 * st, 0), neck01=(8 + k[0] * .5, k[1] * .4, k[2] * .4), head=(k[0] * .5, k[1] * .6, k[2] * .6))
    P['beinL'] = dict(P['beinL'], ziel=tuple(rot((0, 1, 0), -10 * b) @ (np.array([1.02, .69, .25]) - np.array(P['wurzel'][:3])))); P['beinR'] = dict(P['beinR'], ziel=tuple(rot((0, 1, 0), -10 * b) @ (np.array([-1.02, .69, -.35]) - np.array(P['wurzel'][:3]))))
    li = kv(t, (.0, (2.5, 9.4, 1.1)), (1.2, (2.35, 9.2, 1.9)), (2.45, (2.35, 9.2, 1.9)), (BETT_AB - .25, (2.5, 9.6, 1.3)), (BETT_AB + .30, (1.75, 10.9, 4.9)), (BETT_AB + .60, (1.75, 10.85, 5.0)), (BETT_AB + .95, (2.35, 13.0, 2.7)), (BETT_AB + 1.5, (2.45, 12.8, 2.7)), (BETT_AB + 2.1, (2.6, 9.6, .9)), (BETT_AB + 3.2, (2.6, 9.5, .8))); fi = kv(t, (.0, (0, -.95, .3)), (2.45, (0, -.93, .35)), (BETT_AB + .30, (-.12, -.18, .97)), (BETT_AB + .60, (-.12, -.22, .97)), (BETT_AB + .95, (-.12, .93, .30)), (BETT_AB + 1.5, (-.12, .93, .30)), (BETT_AB + 2.1, (-.05, -.95, .22))); fl = kv(t, (.0, (-.93, 0, -.15)), (2.45, (-.93, 0, -.15)), (BETT_AB + .30, (-.12, -.97, -.18)), (BETT_AB + .60, (-.12, -.97, -.2)), (BETT_AB + .95, (-.15, -.28, .95)), (BETT_AB + 1.5, (-.15, -.28, .95)), (BETT_AB + 2.1, (-.93, 0, -.15)))
    P['armL'] = dict(ziel=li, pol=(.9, -.7, -.5), finger=ein(fi), flaeche=ein(fl)); o = max(re, zu); P['faustL'] = {'1': .30 * (1 - o) + .02, '2': .26 * (1 - o) + .05, '3': .33 * (1 - o) + .08, '4': .38 * (1 - o) + .12, '5': .42 * (1 - o) + .15}; P['spreizL'] = 2.5 + 5 * o
    w = np.array(P['wurzel'][:3]); R = rot((0, 1, 0), P['wurzel'][3]); sp0 = np.array([-2.9, 0., 2.5]); g0 = np.array([-2.55, UNTEN - .02, 2.75])       # Stock: steht auf dem Boden, dann zeigt er auf den Kranken
    sp1 = ZIEL_ST + np.array([0, .75, -.45]) * (1 - an); dr = ein(np.array([-.36, .44, -.60])); g1 = sp1 + dr * UNTEN; zw_ = float(np.sin(math.pi * st)); sp_ = sp0 * (1 - st) + sp1 * st + np.array([-.6, 1.3, .3]) * zw_; g = g0 * (1 - st) + g1 * st + np.array([-.3, .5, 0]) * zw_; d = ein(g - sp_); g = sp_ + d * UNTEN; v = ein(np.array([0, 0, 1.]) * (1 - st) + np.array([.25, .85, .5]) * st); return P, (R.T @ (g - w), R.T @ d, R.T @ v)
# ---- 4: „Der Nächste, bitte.“ Er steht vor uns, neigt den Kopf wie ein Vogel und winkt mit der offenen Hand
def h_bitte(t):
    e = float(kv(t, (.45, 0), (1.15, 1))); wi = float(kv(t, (1.45, 0), (1.70, 1), (1.98, 0), (2.25, 1), (2.6, .2))); k = kv(t, (0, (-6, 0, 0)), (.35, (-6, 0, 0)), (.62, (-4, -3, 14)), (1.35, (-4, -3, 15)), (1.62, (-2, 4, -8)), (3., (0, 4, -9)))
    P = {**aufrecht(t, 5 * e), **STAND}; P.update(wurzel=(.05 * math.sin(t * 1.4), -.06, .0, 5 * e), neck01=(8 + k[0] * .4, k[1] * .4, k[2] * .4), head=(k[0] * .6, k[1] * .6, k[2] * .6)); z = np.array([2.55, 9.35, .75]) * (1 - e) + np.array([1.75, 11.9, 4.75]) * e + np.array([.5, .2, .2]) * math.sin(math.pi * e); f = ein(np.array([-.05, -.95, .25]) * (1 - e) + np.array([-.12, .20 + .25 * wi, .97]) * e); p = ein(np.array([-.93, .02, -.15]) * (1 - e) + np.array([-.20, .96, -.12]) * e); P['armL'] = dict(ziel=z, pol=(.8, -.8, -.6), finger=f, flaeche=p); P['faustL'] = {'1': .30 - .2 * e, **{q: .10 * j * (1 - e) + (.10 + .03 * j) + e * wi * (.42 + .05 * j) for j, q in enumerate('2345')}}; P['spreizL'] = 2.5 + 4 * e * (1 - wi); w = P['wurzel']; R = rot((0, 1, 0), w[3]); g = np.array([-2.45, UNTEN - .02, 2.7]); sp_ = np.array([-2.75, 0, 2.6]); d = ein(g - sp_); return P, (R.T @ (sp_ + d * UNTEN - np.array(w[:3])), R.T @ d, R.T @ np.array([0, 0, 1.]))
FEST = ('armR', 'faustR', 'daumenR')
def fuesse_bett(P): return P
DAU_ = dict(klopft=3.45, geht=4.4, bett=6.45, bitte=3.15)
def folge_geht(): P = lebendig(mit_stock(lambda t: h_geht(t - ABG)), DAU_['geht'], exakt=FEST + ('wurzel',)); return [fuesse(p, i / FPS - ABG) for i, p in enumerate(P)]
BEW = dict(klopft=lambda: lebendig(mit_stock(h_klopft), DAU_['klopft'], exakt=FEST + ('wurzel',)), geht=folge_geht, bett=lambda: lebendig(mit_stock(h_bett), DAU_['bett'], exakt=FEST + ('wurzel',)), bitte=lambda: lebendig(mit_stock(h_bitte), DAU_['bitte'], exakt=FEST + ('wurzel',)))
