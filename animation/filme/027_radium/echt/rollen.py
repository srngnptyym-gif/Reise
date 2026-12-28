# Wer spielt mit: Kleidung und Bewegung der Figuren im echten Stil. rollen.py <Rolle> rechnet den Stoff und legt ihn unter $LAGER ab.
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE + '/../../../drei_d')
from orte_echt import *
CHEF = {'macrodetails/caucasian-male-old': 1, 'macrodetails/universal-male-old-averagemuscle-maxweight': 1., 'stomach/stomach-pregnant-incr': .5}
CHEM = {'macrodetails/caucasian-male-young': 1, 'macrodetails/universal-male-young-averagemuscle-averageweight': 1.}       # schlanker Mann
LAGER = os.environ.get('LAGER', '/tmp/claude-0/s/943395051818/scratchpad/b3d/lager'); os.makedirs(LAGER, exist_ok=True)
sw = lambda t, p, a, ph=0.: a * math.sin(2 * math.pi * t / p + ph)       # kleines Schwanken, damit niemand starr steht
def h_stehen(t):       # Laternenszene: Licht aus, sie merkt es, hebt erst die eine, dann die andere Hand, dreht sie und staunt; dann erschrickt sie vor dem Schatten hinter sich
    u = lambda *p: kv(t, *p); z_ = 1 if t < 3. else math.exp(-(t - 3.) * 3) + .8
    hl = u((.95, (2.55, 8.75, .35)), (1.70, (1.30, 11.7, 3.3)), (2.55, (1.55, 11.9, 3.3)), (3.05, (1.50, 11.8, 3.2)), (3.38, (1.42, 12.5, 2.25)), (4.7, (1.5, 12.2, 2.35))); hr = u((1.15, (-2.55, 8.75, .35)), (1.95, (-1.25, 11.5, 3.4)), (2.7, (-1.5, 11.8, 3.4)), (3.10, (-1.45, 11.7, 3.2)), (3.42, (-1.30, 12.2, 2.35)), (4.7, (-1.38, 11.9, 2.4)))
    fl = u((.95, (.05, -1, .15)), (1.70, (-.35, .55, .72)), (2.25, (-.25, .90, .35)), (2.75, (-.05, 1., .15)), (3.05, (-.05, 1., .15)), (3.38, (-.38, .92, .12)), (4.7, (-.34, .92, .16))); pl = u((.95, (-1, 0, -.1)), (1.70, (-.10, .75, -.62)), (2.10, (-.85, .30, -.30)), (2.45, (-1., 0, .25)), (2.80, (-.45, -.1, .9)), (3.05, (-.40, -.1, .9)), (3.38, (-.75, -.2, .55)), (4.7, (-.75, -.2, .55)))
    fr = u((1.15, (-.05, -1, .15)), (1.95, (.35, .55, .75)), (2.4, (.25, .9, .35)), (2.9, (.05, 1., .15)), (3.10, (.05, 1., .15)), (3.42, (.38, .92, .12)), (4.7, (.34, .92, .16))); pr = u((1.15, (1, 0, -.1)), (1.95, (.10, .75, -.62)), (2.25, (.85, .30, -.30)), (2.60, (1., 0, .25)), (2.95, (.45, -.1, .9)), (3.10, (.40, -.1, .9)), (3.42, (.75, -.2, .55)), (4.7, (.75, -.2, .55)))
    k = u((.70, (3, 0, 0)), (1.00, (10, 3, 0)), (1.65, (19, 13, 4)), (2.05, (18, -9, -3)), (2.60, (14, 4, 2)), (3.02, (13, 3, 2)), (3.28, (-4, 12, 0)), (3.75, (2, 40, 5)), (4.7, (0, 46, 6))); ko = np.array([sw(t, 3.1, .10), sw(t, 2.6, .025), 0]) + u((3.0, (0, 0, 0)), (3.4, (-.12, -.10, .28))); sch = float(u((3.02, 0), (3.25, 1), (4.2, .55))); q = float(u((3.2, 0), (4.0, 1)))
    zi = .05 * math.exp(-max(t - 3.3, 0) * 1.) * math.sin(t * 55) if t > 3.3 else 0
    cl = u((.95, .30), (1.70, .34), (2.0, .10), (2.75, .02), (3.05, .03), (3.40, .42), (4.7, .36)); cr = u((1.15, .30), (1.95, .34), (2.3, .12), (2.9, .03), (3.10, .03), (3.44, .46), (4.7, .38)); sl = u((1.70, 2), (2.6, 9), (3.05, 9), (3.4, 3)); sr = u((1.95, 2), (2.8, 9), (3.1, 9), (3.4, 3)); fi = lambda c: {'1': .55 * c + .05, '2': c, '3': c * 1.1 + .03, '4': c * 1.2 + .06, '5': c * 1.25 + .08}
    return dict(wurzel=(ko[0], ko[1], -ko[2], sw(t, 4.3, 1.2) + 7 * q), spine04=(2 + sw(t, 2.6, .6) - 3 * sch, q * 5, 0), spine02=(3 + sw(t, 2.6, .8) - 5 * sch, q * 8, sw(t, 3.1, .6) - 2 * q), neck01=(k[0] * .35, k[1] * .35, k[2] * .4), head=(k[0] * .65, k[1] * .65, k[2] * .6), **{'clavicle.L': (0, 0, 7 * sch), 'clavicle.R': (0, 0, -7 * sch)}, armL=dict(ziel=hl + ko * [1, 1, 0] + [zi, 0, 0], pol=(1, -.9, -.8), finger=fl, flaeche=pl), armR=dict(ziel=hr + ko * [1, 1, 0] - [zi, 0, 0], pol=(-1, -.9, -.8), finger=fr, flaeche=pr), faustL=fi(float(cl)), faustR=fi(float(cr)), spreizL=float(sl), spreizR=float(sr), beinL=dict(ziel=(.95, .69, .25), pol=(.1, 0, 1), fuss=(0, 8, 0)), beinR=dict(ziel=(-.95, .69, -.1), pol=(-.1, 0, 1), fuss=(0, -8, 0)))
TISCH = 7.6; UHR_ORT = (.12, -4.1, TISCH + .20); UHR_DREH = (.16, 0, .25); UHR_GR = .62; MAL = [(.10, .70, 7), (.95, 1.65, 8), (2.05, 3.00, 9), (3.25, 4.15, 10)]
def ziffer(i, u=0., v=0., z=.13): a = i * math.pi / 6; p = rot((0, 0, 1), math.degrees(UHR_DREH[2])) @ rot((1, 0, 0), math.degrees(UHR_DREH[0])) @ (np.array([math.sin(a) * .69 + u, math.cos(a) * .69 + v, z]) * UHR_GR) + UHR_ORT; return np.array([p[0], p[2], -p[1]])       # Punkt auf dem Zifferblatt (Figur-Achsen)
def spitze(t):       # Weg der Pinselspitze: Ziffer für Ziffer mit kleinen Strichen, dazwischen hebt sie ab; am Ende (Licht aus) bleibt der Pinsel in der Luft
    P = lambda a, b, i, s: ziffer(i, (-.13 + .26 * s) * (1.25 if i == 10 else 1), .125 * math.sin(2 * math.pi * 2.9 * (s * (b - a))), .125)
    for a, b, i in MAL:
        if a <= t <= b: return P(a, b, i, (t - a) / (b - a))
    L = [(-1., -.5, 6)] + MAL + [(4.75, 99, 11)]
    for (a, b, i), (c, d, j) in zip(L, L[1:]):
        if b < t < c: w = float(weich((t - b) / (c - b))); e = P(c, d, j, 0) + ([-.35, .85, -.35] if j == 11 else [0, 0, 0]); return P(a, b, i, 1) * (1 - w) + e * w + [0, .30 * math.sin(math.pi * w), 0]
    return P(4.75, 99, 11, 0) + [-.35, .85, -.35]
PINSEL_F = {'1': (.60, .20, .25), '2': (.58, .50, .30), '3': (.70, .62, .45), '4': (.85, .85, .7), '5': (.90, .95, .8)}       # Daumen und Zeigefinger berühren den Stiel
GRIFF = np.array([-1.02, .95, -1.12])       # Handgelenk gegenüber der Pinselspitze
AN_UHR = dict(ziel=np.array([2.41, TISCH + .555, 4.25]), finger=(-.97, -.10, .06), flaeche=(-.10, -.99, 0)); UHR_F = {'1': .03, '2': 0., '3': 0., '4': .06, '5': .21}
def h_malen(t, ph=0., lecken=None, runter=-3.2):       # sitzt am Tisch, links hält sie die Uhr, rechts malt sie Ziffer für Ziffer; geht das Licht aus, hebt sie den Kopf und sieht sich um
    s = t + ph; sp_ = spitze(t); ru = sum(np.asarray(spitze(max(t + d, 0))) for d in np.linspace(-.22, .22, 9)) / 9; aus = float(kv(t, (4.45 + .06 * ph, 0), (5.0 + .06 * ph, 1)))
    hr = ru * .55 + sp_ * .45 + GRIFF; hl = AN_UHR['ziel'] + aus * np.array([.10, .45, -.35]); f = np.array([.50, -.34, .80]); p = np.array([.66, -.62, -.25]); k = np.array([17 + sw(s, 3.7, 1.0), 4 + sw(s, 5.1, 2.5) + 3 * math.sin(t * 1.5 + ph), -4 + sw(s, 4.4, 1.6)]) * (1 - aus) + np.array([2, 24 * math.sin(max(t - 4.6, 0) * 2.2) * (1 if ph == 0 else -1), 3]) * aus
    return dict(wurzel=(0, runter, 0, 0), spine05=(3 - 2 * aus, 0, 0), spine04=(4 + sw(s, 2.7, .5) - 4 * aus, -2, 0), spine03=(4 - 2 * aus, 0, 0), spine02=(5 + sw(s, 2.7, .7) - 6 * aus, -3, sw(s, 5, .8)), neck01=(k[0] * .5, k[1] * .4, k[2] * .4), head=(k[0] * .5, k[1] * .6, k[2] * .6), armL=dict(AN_UHR, ziel=hl - [0, runter, 0], pol=(1, -.5, -.6)), armR=dict(ziel=hr - [0, runter, 0], pol=(-1, -.6, -.7), finger=f, flaeche=p), faustL={a: b + .25 * aus for a, b in UHR_F.items()}, daumenL=(-15, 0), faustR=PINSEL_F, spreizL=1., spreizR=0.)
def h_chef(t, runter=-4.1):       # sitzt am Schreibtisch und redet mit den Händen: „völlig“ holt aus, „harmlos“ winkt ab, dazu zuckt er mit den Schultern
    u = lambda *p: kv(t, *p); w = u((.10, (-2.0, TISCH + .9, 3.6)), (.45, (-1.9, TISCH + 1.5, 4.1)), (.70, (-2.0, TISCH + 1.2, 4.0)), (1.08, (-2.35, TISCH + 4.0, 3.5)), (1.22, (-2.30, TISCH + 4.1, 3.5)), (1.50, (-3.55, TISCH + 3.0, 3.8)), (1.78, (-3.05, TISCH + 3.7, 3.6)), (2.05, (-3.45, TISCH + 3.1, 3.8)), (2.6, (-3.15, TISCH + 3.2, 3.8)))
    f = u((.10, (.55, -.1, .8)), (.45, (.35, .10, .9)), (1.08, (.30, .92, .20)), (1.22, (.32, .92, .15)), (1.50, (-.55, .45, .70)), (1.78, (-.05, .90, .40)), (2.05, (-.50, .50, .70)), (2.6, (-.35, .65, .65))); p = u((.10, (.1, -1, -.1)), (.45, (.85, -.45, -.1)), (1.08, (.55, -.25, .80)), (1.50, (-.10, -.75, .60)), (1.78, (.15, -.35, .90)), (2.05, (-.10, -.72, .62)))
    l = u((.95, (2.1, TISCH + .53, 3.6)), (1.42, (2.75, TISCH + 1.9, 4.0)), (1.9, (2.85, TISCH + 1.75, 4.0)), (2.5, (2.6, TISCH + 1.2, 4.0))); lf = u((.95, (-.62, -.08, .78)), (1.42, (.38, .22, .88)), (2.5, (.30, .10, .92))); lp = u((.95, (-.05, -1, -.08)), (1.20, (-1, .05, .35)), (1.45, (-.35, .92, .05)), (2.5, (-.35, .92, .0))); sch = float(u((1.12, 0), (1.46, 1), (1.75, .9), (2.15, .1)))
    k = u((.0, (8, 0, 0)), (.35, (3, 6, 0)), (.70, (5, 3, 0)), (1.05, (-3, -3, -2)), (1.50, (3, 9, 9)), (1.80, (1, 3, 7)), (2.1, (3, 6, 4)), (2.6, (2, 2, 2))) + [sum(3.4 * math.exp(-((t - x) / .08) ** 2) for x in (.14, .30, .52, 1.14, 1.32, 1.50, 1.76)), 0, 0]
    return dict(wurzel=(0, runter, 0, 0), spine04=(3 + sw(t, 2.8, .5) - 4 * sch, 0, 0), spine02=(4 + sw(t, 2.8, .7) - 5 * sch, k[1] * .3, k[2] * .4), neck01=(k[0] * .4, k[1] * .4, k[2] * .3), head=(k[0] * .6, k[1] * .6, k[2] * .7), **{'clavicle.L': (0, 0, 9 * sch), 'clavicle.R': (0, 0, -9 * sch)}, armL=dict(ziel=l - [0, runter, 0], pol=(.8, -.9, -.45), finger=lf, flaeche=lp), armR=dict(ziel=w - [0, runter, 0], pol=(-.55, -1, -.35), finger=f, flaeche=p), faustL={'1': .27 - .12 * sch, '2': -.03 + .09 * sch, '3': -.06 + .20 * sch, '4': -.03 + .27 * sch, '5': -.03 + .31 * sch}, daumenL=(-30 * (1 - sch), 0), faustR={'1': .35, '2': (.35, .55, .45), '3': (.35, .55, .45), '4': (.7, .8, .6), '5': (.8, .9, .7)}, spreizL=2. + 7 * sch, spreizR=8.)
# ---- zweite Hälfte des Films
_K = {}
def koerper_(g): n = 'c' if g is CHEF else 'm' if g is CHEM else 'f'; _K[n] = _K.get(n) or Koerper(g); return _K[n]
def kopfweg(g, h, p, dauer, beine=False):       # wo ein Punkt des Kopfes (z. B. der Mund) im Lauf der Haltung h(t) ist, als schnelle Funktion
    k = koerper_(g); T = np.arange(-.1, dauer + .6, 1 / 48); X = np.array([k.starr(k.pose({a: b for a, b in h(max(x, 0)).items() if not a.startswith(('arm', 'faust', 'spreiz', 'bein'))}), 'head', p) for x in T]); return lambda t: np.array([np.interp(t, T, X[:, i]) for i in range(3)])
MUND = np.array([0, 14.46, 1.50]); mal_ = lambda c: PINSEL_F
G_MAL = dict(w=GRIFF, f=(.50, -.34, .80), p=(.66, -.62, -.25)); G_MUND = dict(w=np.array([-.92, -1.30, 1.10]), f=(.46, .72, -.52), p=(.74, -.14, -.66)); G_ZEIG = dict(w=np.array([-.95, -1.55, -.75]), f=(.42, .80, .42), p=(.80, -.30, -.52))
def griff(*p):       # Mischung aus Pinselgriffen: (Anteil, Griff) …
    s = sum(a for a, _ in p); return [sum(a * np.asarray(g[q], float) for a, g in p) / s for q in 'wfp']
M_ZEIT = (2.30, 3.12, 3.98, 4.84)       # Pinsel an den Lippen
def lecken_kopf(t, runter=-3.2):
    n = max(math.exp(-((t - m) / (.34 if m < 3 else .16)) ** 2) for m in M_ZEIT); v = kv(t, (0, (9, -9, -3)), (1.1, (7, -7, -4)), (1.9, (2, -4, -2)), (2.9, (5, -3, -2)), (3.2, (6, -3, -1))); b = float(kv(t, (2.85, 0), (3.1, 1))) * (1 - n); return dict(wurzel=(0, runter, 0, 0), spine04=(5 + sw(t, 2.7, .5) + 2 * b, -2, 0), spine02=(5 + sw(t, 2.7, .7) + 2 * b, -3, 0), neck01=((v[0] + 9 * b - 2 * n) * .5, v[1] * .4, v[2] * .4), head=((v[0] + 9 * b - 3 * n) * .5, v[1] * .6, v[2] * .6))
_mw = {}
def mundweg(name, g, h, dauer): _mw[name] = _mw.get(name) or kopfweg(g, h, MUND, dauer); return _mw[name]
def spitze_l(t):       # Pinselspitze: erst zeigen, dann an die Lippen, danach im Akkord zwischen Uhr und Mund
    m = mundweg('l', FRAU, lecken_kopf, 5.4)(t) + [0, -.03, .10]; z = np.array([-.55 + sw(t, 1.9, .05), 11.0 + sw(t, 1.3, .03), 4.35]); u = ziffer(9, 0, 0, .125)
    if t < 2.85: w = float(kv(t, (1.15, 0), (2.18, 1), (2.52, 1), (2.85, .80))); return z * (1 - w) + m * w + [0, -.35 * math.sin(math.pi * min(w, 1)), .55 * math.sin(math.pi * min(w, 1))]
    c = .5 + .5 * math.cos(2 * math.pi * (t - M_ZEIT[1]) / .86); c = float(weich(c)) if t > M_ZEIT[1] else float(kv(t, (2.85, .80), (M_ZEIT[1], 1))); return u * (1 - c) + m * c + [0, -.2 * math.sin(math.pi * c), .9 * math.sin(math.pi * c)]
def h_lecken(t, runter=-3.2):
    P = lecken_kopf(t, runter); s = spitze_l(t)
    if t < 2.85: w = float(kv(t, (1.10, 0), (2.10, 1))); g = griff((1 - w + 1e-6, G_ZEIG), (w, G_MUND))
    else: c = float(weich(.5 + .5 * math.cos(2 * math.pi * (t - M_ZEIT[1]) / .86))) if t > M_ZEIT[1] else 1.; g = griff((1 - c + 1e-6, G_MAL), (c, G_MUND))
    return dict(P, armL=dict(AN_UHR, ziel=AN_UHR['ziel'] - [0, runter, 0], pol=(1, -.5, -.6)), armR=dict(ziel=s + g[0] - [0, runter, 0], pol=(-.62, -1, -.25), finger=g[1], flaeche=g[2]), faustL=UHR_F, daumenL=(-15, 0), faustR=mal_(0), spreizL=1., spreizR=0.)
lach = lambda t, a, ph=0.: float(kv(t, (a, 0), (a + .25, 1))) * (.5 + .5 * math.sin(2 * math.pi * 4.6 * t + ph))
def zahn_kopf(t): q = float(kv(t, (1.45, 0), (1.95, 1))); l = lach(t, 1.75); return dict(wurzel=(sw(t, 3, .08) - .25 * q, 0, .1, 6 * q), spine04=(5 * (1 - q) - 3 * q + 2 * l, -3 * q, 0), spine02=(5 * (1 - q) - 2 * q + 2.5 * l, -5 * q, 3 * q), neck01=(3 * (1 - q) - 1.5 * q, 2 * math.sin(t * 2.1) * (1 - q) - 3 * q, 5 * q), head=(-6 * (1 - q) - 3 * q - 4 * l, 4 * math.sin(t * 2.1) * (1 - q) - 3 * q, 7 * q), **{'clavicle.L': (0, 0, 5 * l), 'clavicle.R': (0, 0, -5 * l)})
def spitze_z(t): m = mundweg('z', FRAU, zahn_kopf, 3.4)(t); w = float(kv(t, (1.48, 0), (1.85, 1))); return (m + [.36 * math.cos(math.pi * min(max(t, 0) / 1.45, 1)) * -1, .07 * math.sin(2 * math.pi * 4.2 * t), .13 - .10 * abs(math.cos(math.pi * min(max(t, 0) / 1.45, 1)))]) * (1 - w) + np.array([-1.35, 13.9, 3.6]) * w
BEINE = dict(beinL=dict(ziel=(.95, .69, .15), pol=(.1, 0, 1), fuss=(0, 8, 0)), beinR=dict(ziel=(-.95, .69, .0), pol=(-.1, 0, 1), fuss=(0, -8, 0)))
def h_zahn1(t):       # malt sich vor dem Spiegel die Zähne an, dreht sich um und lacht
    s = spitze_z(t); w = float(kv(t, (1.48, 0), (1.85, 1))); g = griff((1 - w + 1e-6, G_MUND), (w, G_ZEIG)); l = kv(t, (1.4, (1.55, 10.4, 3.3)), (1.95, (1.75, 12.7, 2.9)), (3., (1.65, 12.6, 3.0))); lf = kv(t, (1.4, (-.5, .1, .85)), (1.95, (-.1, .98, .15))); lp = kv(t, (1.4, (-.3, -.95, 0)), (1.95, (-.30, -.10, .95)))
    return dict(zahn_kopf(t), armR=dict(ziel=s + g[0], pol=(-.65, -1, -.25), finger=g[1], flaeche=g[2]), armL=dict(ziel=l, pol=(1, -.9, -.5), finger=lf, flaeche=lp), faustR=mal_(0), faustL=float(kv(t, (1.4, .35), (1.95, .12))), spreizL=float(kv(t, (1.4, 2), (1.95, 9))), spreizR=0., **BEINE)
def um_arm(t):       # linke Hand liegt flach auf dem Rücken der anderen (gerechnet mit greifen.py) und geht mit, wenn die sich umdreht
    q = float(kv(t, (1.38, 0), (1.74, 1))); m = lambda x, y: np.asarray(x) * (1 - q) + np.asarray(y) * q; w = np.array([2.865, 12.823 - .115 * q, float(np.interp(t, np.array([31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 45, 48, 60]) / 24, [-.110, -.113, -.124, -.151, -.197, -.262, -.347, -.461, -.573, -.666, -.740, -.792, -.811, -.785, -.800, -.785]))])
    return w, ein(m((.955, .294, .039), (.949, .310, -.057))), ein(m((.056, -.308, .950), (.076, -.048, .996))), {'1': .63 - .54 * q, '2': .18 * q, '3': -.06 + .18 * q, '4': -.03 + .18 * q, '5': .03 + .15 * q}, (-45 + 30 * q, 0)
def haften(p, t): w, wd = np.asarray(p['wurzel'], float)[:3], p['wurzel'][3]; rz = rot((0, 1, 0), -wd); uw, uf, up, _, _ = um_arm(t); return {**p, 'armL': dict(ziel=rz @ (uw - w), pol=(.1, -.8, -1.), finger=rz @ uf, flaeche=rz @ up)}       # nach dem Federn: die Hand genau auf den Rücken setzen
def h_zahn2(t):       # die Freundin: Hand vor dem Mund, dann lacht sie mit und lehnt sich an
    q = float(kv(t, (1.4, 0), (1.95, 1))); l = lach(t, .2, 1.) * (.45 + .55 * q); r = kv(t, (1.35, (-.55, 13.3, 2.75)), (1.95, (-.95, 11.2, 2.6)), (3., (-.90, 11.1, 2.6))) + [0, .1 * l, 0]; wx, wd = sw(t, 3.4, .1) + .30 * q, 14 - 14 * q; rz = rot((0, 1, 0), -wd); uw, uf, up, ufa, uda = um_arm(t)       # der Arm bleibt auf dem Rücken der anderen liegen, auch wenn sie sich dreht
    return dict(wurzel=(wx, 0, 0, wd), spine04=(3 + 3 * l, 4, 0), spine02=(4 + 3 * l + 3 * q, 6 * q, -5 * q), neck01=(2, 4 * (1 - q), -5 * q), head=(-2 - 5 * l * q + 3 * l, 6 * (1 - q) + 3 * q, -7 * q - 3), **{'clavicle.L': (0, 0, 5 * l), 'clavicle.R': (0, 0, -5 * l)}, armR=dict(ziel=r, pol=(-1, -.9, -.4), finger=kv(t, (1.35, (.55, .80, -.25)), (1.95, (.90, .05, .35))), flaeche=kv(t, (1.35, (.25, .1, -.95)), (1.95, (.15, -.1, -.95)))), armL=dict(ziel=rz @ (uw - [wx, 0, 0]), pol=(.1, -.8, -1.), finger=rz @ uf, flaeche=rz @ up), faustR=float(kv(t, (1.35, .30), (1.95, .20))), faustL=ufa, daumenL=uda, spreizR=3., spreizL=4., **BEINE)
GLAS = np.array([.35, TISCH, 4.55]); GLAS_R = .72
glasdreh = lambda t: float(kv(t, (.25, -45), (1.22, 0))); GLAS_H, FARBE_H = 1.62, 1.36; TAUCH = np.array([-1.05, 1.62, -1.05])
def spitze_h(t): u = kv(t, (0, (0, 2.7, -.1)), (.45, (-.05, 1.27, 0)), (.75, (.12, 1.30, .1)), (1.25, (-.30, 3.1, .3)), (2.0, (-.5, 3.2, .4))); return GLAS + u
def h_hand(t, runter=-3.2):       # taucht den Pinsel ein, dreht das Glas zur Kamera (Etikett), danach hebt sie die Hand: die Knochen leuchten
    a = rot((0, 1, 0), glasdreh(t)); q = float(kv(t, (1.75, 0), (2.25, 1))); v = float(kv(t, (2.12, 0), (2.45, 1))); s = spitze_h(t); hl = GLAS + a @ np.array([1.25, .95, -.95]); hl = hl * (1 - v) + np.array([2.3, TISCH + .56, 3.5]) * v; lf = a @ np.array([-.08, .03, 1.]) * (1 - v) + np.array([-.62, -.08, .78]) * v; lp = a @ np.array([-1., 0, -.08]) * (1 - v) + np.array([-.05, -1, -.08]) * v
    r2 = kv(t, (2.0, (-1.5, 10.2, 3.3)), (2.5, (-1.2, 10.9, 3.15)), (3.4, (-1.12, 11.05, 3.1)), (4.4, (-1.10, 11.0, 3.15))); rf = kv(t, (2.0, (.1, .9, .3)), (2.6, (.16, .98, .05)), (4.4, (.12, .98, .12))); rp = kv(t, (2.4, (.10, -.05, -1)), (3.2, (.42, 0, -.90)), (4.2, (.62, 0, -.78))); f0 = mal_(0); auf = lambda t: kv(t, (1.8, .8), (2.3, .15), (3.4, .05), (4.4, .12)); k = kv(t, (0, (16, 0, -3)), (1.0, (18, 3, -3)), (1.7, (14, -2, 0)), (2.4, (9, -7, -2)), (3.4, (8, -6, -4)), (4.4, (13, -6, -5)))
    return dict(wurzel=(0, runter, 0, 0), spine04=(5 + sw(t, 2.7, .5) - 3 * q, -2, 0), spine02=(6 + sw(t, 2.7, .7) - 3 * q, -3, 0), neck01=(k[0] * .5, k[1] * .4, k[2] * .4), head=(k[0] * .5, k[1] * .6, k[2] * .6), armL=dict(ziel=hl - [0, runter, 0], pol=(1, -.6, -.5), finger=lf, flaeche=lp), armR=dict(ziel=(s + TAUCH) * (1 - q) + r2 * q - [0, runter, 0], pol=(-1 + .4 * q, -.75 - .25 * q, -.4 + .65 * q), finger=np.asarray(G_MAL['f']) * (1 - q) + rf * q, flaeche=np.asarray(G_MAL['p']) * (1 - q) + rp * q), faustL={'1': .3, '2': .12 - .15 * v, '3': .15 - .21 * v, '4': .15 - .18 * v, '5': .18 - .21 * v}, daumenL=(15 - 45 * v, 45 * (1 - v)), faustR={k_: tuple(np.asarray(v) * (1 - q) + float(auf(t)) * q * (1 if k_ != '1' else .7) for v in f0[k_]) for k_ in f0}, spreizL=3., spreizR=9. * q)
BANK_L = 10.2; DOSE = np.array([-2.5, BANK_L, 4.4])
def ampulle(t): return kv(t, (0, (-2.75, 12.9, 4.9)), (.55, (-2.35, 14.0, 4.9)), (1.05, (-2.55, 13.6, 4.9)), (1.45, (-2.5, 12.6, 4.4)), (1.72, (-2.5, 11.2, 4.4)))
DECKEL = np.array([-.30, 1.63, -.78])       # Handgelenk gegenüber der Unterkante des Deckels, Bügel 1,12 darüber
deckel = lambda t: kv(t, (0, (-4.1, 11.75, 2.95)), (.55, (-4.0, 11.95, 3.0)), (1.05, (-4.0, 11.8, 3.05)), (1.42, (-2.95, 12.45, 4.05)), (1.72, (-2.5, BANK_L + 1.20, 4.4)), (1.78, (-2.5, BANK_L + 1.16, 4.4)))
def zange(t):       # Handgelenk, Fingerrichtung, Handfläche, Griffstelle: der Stab läuft quer durch die Faust genau auf die Ampulle zu
    a = ampulle(t); l = np.array([.95, 11.75, 2.75]) + (a - [-2.5, 13.6, 4.9]) * [.20, .25, .25]; d = ein(a - l)
    for _ in range(3): p = np.array([-.2, -.95, 0]); p = ein(p - d * (p @ d)); q = np.cross(p, d); f = ein(.469 * d + .883 * q); f = f if np.cross(p, f) @ d > 0 else ein(.469 * d - .883 * q); c = l + .90 * f + .40 * p; d = ein(a - c)
    return l, f, p, c
def h_chemiker(t):       # hält die leuchtende Ampulle mit langer Zange weit weg von sich, steht hinter Blei, dann kommt der Deckel drauf
    l, f, p, _ = zange(t); r = deckel(t) + DECKEL; z = float(kv(t, (1.5, 0), (1.72, 1))); k = kv(t, (0, (4, 8, -4)), (.55, (-2, 10, -7)), (1.1, (5, 11, -5)), (1.7, (12, 12, -3)), (2.6, (11, 10, -2)))
    return dict(wurzel=(0, 0, 0, 0), spine04=(2 + sw(t, 2.6, .5) - 3 * math.exp(-((t - .55) / .4) ** 2), 4, 0), spine02=(4 + sw(t, 2.6, .7) - 5 * math.exp(-((t - .55) / .4) ** 2) + 5 * z, 6, -2), neck01=(k[0] * .4, k[1] * .4, k[2] * .4), head=(k[0] * .6, k[1] * .6, k[2] * .6), armL=dict(ziel=l, pol=(1, -.9, -.5), finger=f, flaeche=p), armR=dict(ziel=r, pol=(-1, -.9, -.4), finger=(.35, -.10, .93), flaeche=(0, -.99, -.10)), faustL={'1': (0., 0., 1.29), '2': (.33, .33, 1.23), '3': .69, '4': .72, '5': .69}, daumenL=(75, 15), faustR={'1': .78, '2': (.45, .45, .84), '3': .66, '4': .66, '5': .57}, daumenR=(75, 30), spreizL=0., spreizR=0., **BEINE)
SCHRITT, TEMPO = .66, 6.2       # Sekunden je Schritt, Dezimeter je Sekunde
def h_gehen(t, stock=False):       # langsamer, müder Gang; der Kopf hängt
    T2 = 2 * SCHRITT; ph = (t / T2) % 1; L = TEMPO * T2; bob_ = .10 * math.cos(4 * math.pi * ph); wi = math.sin(2 * math.pi * ph)
    def fuss(p):       # Stand 60 %, Schwung 40 %
        p %= 1
        if p < .6: return L * (.30 - p), .69, 0. + 14 * max(0, (p - .45) / .15)
        u = (p - .6) / .4; return L * (-.30 + .60 * float(weich(u))), .69 + .75 * math.sin(math.pi * u) ** 1.3, 14 * (1 - u) + 10 * math.sin(math.pi * u)
    a, b = fuss(ph), fuss(ph + .5); st = ph + .5
    P = dict(wurzel=(.14 * wi, -.32 + bob_, TEMPO * t, 3 * wi), spine04=(6, -2.5 * wi, 1.5 * wi), spine02=(9 + .8 * math.cos(4 * math.pi * ph), -3 * wi, -1.5 * wi), neck01=(9, 0, 0), head=(12 + 1.5 * math.cos(4 * math.pi * ph + 1), 3 * wi, 2 * wi), beinL=dict(ziel=(.80, a[1] + .32 - bob_, a[0] + .15), pol=(.05, 0, 1), fuss=(a[2], 4, 0)), beinR=dict(ziel=(-.80, b[1] + .32 - bob_, b[0] + .15), pol=(-.05, 0, 1), fuss=(b[2], -4, 0)))
    arm = lambda v: dict(ziel=(2.55 * v, 9.0 + .10 * wi * v, .35 - .85 * wi * v), pol=(.5 * v, 0, -1), finger=(-.02 * v, -.97, .20 - .12 * wi * v), flaeche=(-.95 * v, 0, .15))
    if stock: P.update(armR=dict(ziel=(-2.45, 8.95 + .22 * math.sin(2 * math.pi * ph + 1.2), 1.55 + .65 * math.sin(2 * math.pi * ph + .3)), pol=(-1, -.2, -.9), finger=(.10, -.62, .75), flaeche=(.25, -.75, -.55)), faustR=.85, armL=arm(1), faustL=.40)       # Stock
    else: P.update(armR=arm(-1), faustR=.40, armL=arm(1), faustL=.40)
    return P
def h_richter(t, runter=-4.1):       # Hammer hoch, Schlag
    w = kv(t, (.0, (-2.2, TISCH + 3.6, 3.4)), (.30, (-2.3, TISCH + 4.6, 3.0)), (.52, (-2.1, TISCH + 1.25, 4.1)), (.62, (-2.1, TISCH + 1.55, 4.05)), (.74, (-2.1, TISCH + 1.25, 4.1)), (1.4, (-2.1, TISCH + 1.4, 4.1))); f = kv(t, (0, (.35, .75, .55)), (.30, (.30, .95, .10)), (.52, (.35, -.10, .93)), (1.4, (.35, 0, .93))); k = kv(t, (0, (2, 0, 0)), (.3, (-3, 0, 0)), (.55, (9, 0, 0)), (1.4, (6, 2, 0)))
    return dict(wurzel=(0, runter, 0, 0), spine04=(3, 0, 0), spine02=(4 + .5 * k[0], 0, 0), neck01=(k[0] * .4, 0, 0), head=(k[0] * .6, k[1], 0), armR=dict(ziel=w - [0, runter, 0], pol=(-1, -.9, -.4), finger=f, flaeche=(.93, -.05, -.35)), armL=dict(ziel=(2.1, TISCH + .83 - runter, 3.6), pol=(.8, -.9, -.45), finger=(-.62, -.08, .78), flaeche=(-.05, -1, -.08)), faustR=.88, faustL={'1': .27, '2': -.03, '3': -.06, '4': -.03, '5': -.03}, daumenL=(-30, 0), spreizL=3., spreizR=0.)
geldweg = lambda t: float(kv(t, (.30, 0), (1.10, 1.45), (1.9, 1.6)))
def h_zahlt(t, runter=-4.1):       # der Chef sinkt zusammen und schiebt das Geld über den Tisch
    g = geldweg(t); s = float(kv(t, (.0, 0), (.9, 1))); k = kv(t, (0, (6, 0, 0)), (.35, (-2, 5, -2)), (.95, (20, 2, 0)), (1.35, (24, -5, 3)), (2.1, (22, 4, 2))); h = lambda v: np.array([v * 1.75, TISCH + .47, 4.08 + g])
    return dict(wurzel=(0, runter, .0, 0), spine05=(5 * s, 0, 0), spine04=(6 + 7 * s, 0, 0), spine02=(7 + 9 * s, 0, 0), neck01=(k[0] * .5, k[1] * .4, 0), head=(k[0] * .5, k[1] * .6, k[2]), **{'clavicle.L': (0, 0, 6 * s), 'clavicle.R': (0, 0, -6 * s)}, armL=dict(ziel=h(1) - [0, runter, 0], pol=(1, -.5, -.6), finger=(-.06, .94, .30), flaeche=(0, -.30, .95)), armR=dict(ziel=h(-1) - [0, runter, 0], pol=(-1, -.5, -.6), finger=(.06, .94, .30), flaeche=(0, -.30, .95)), **{a + q: b for q in 'LR' for a, b in (('faust', {'1': 0., '2': (.09, .51, .51), '3': (-.06, .78, .78), '4': .33, '5': (0., 0., .99)}), ('daumen', (-15, 45)), ('spreiz', 3.))})
MESS = np.array([1.50, 9.6, 4.3]); sonde = lambda t: kv(t, (0, (-2.35, 9.6, 4.5)), (.8, (-1.85, 9.0, 5.3)), (1.7, (-2.15, 8.9, 5.4)), (2.8, (-1.80, 8.9, 5.4)))
def h_geiger(t):       # von oben gesehen: links das Messgerät am Griff, rechts die Sonde über dem Grab
    z = .015 * math.sin(t * 13) + .02 * math.sin(t * 7.3); m = MESS + [z, sw(t, 2.7, .05), z]; r = sonde(t); return dict(wurzel=(0, 0, 0, 0), spine04=(6, 0, 0), spine02=(10 + sw(t, 2.7, .5), 0, 0), armL=dict(ziel=m, pol=(1, -.8, -.4), finger=(-.14, -.42, .90), flaeche=(-.05, -.90, -.42)), armR=dict(ziel=r, pol=(-1, -.8, -.4), finger=(.22, -.92, .28), flaeche=(.95, .20, -.10)), daumenL=(40, 0), daumenR=(60, -20), faustL={'1': .7, '2': .95, '3': .97, '4': .97, '5': .95}, faustR={'1': 1.2, '2': .92, '3': .95, '4': .97, '5': .97}, spreizL=0., spreizR=0., **BEINE)
def anzug(k):       # Jackett
    n1 = k.kopf('neck01')[1]; y0 = k.kopf('root')[1]; wr = abs(k.kopf('wrist.L')[0]); wahl = lambda c: ((c[1] > y0 - .3 and abs(c[0]) < 2.3) or abs(c[0]) > 2.3 and c[1] > y0 + .6) and abs(c[0]) < wr - .12 and not (c[1] > n1 + .12 + .25 * abs(c[0]) and abs(c[0]) < .9)
    t = Kleid(k, 'helper-tights', wahl, lambda p: .16 + .08 * weich((np.abs(p[:, 0]) - 2.0) / .8), 2, name='jackett'); t.rand(lambda p: (p[:, 1] < y0 + .6) & (np.abs(p[:, 0]) < 2.4), 1).rand(lambda p: np.abs(p[:, 0]) > wr - .6, 1).fest(lambda p: (p[:, 1] > n1 - .45) & (np.abs(p[:, 0]) < 1.5), .8); t.art = dict(masse=.42, zug=40, scher=16, biege=5., guete=9, schrumpf=-.012); return t
def zeiten(d): return [i / FPS for i in range(int(round(d * FPS)))]
ROLLEN = dict(
    steht=lambda: (FRAU, lambda k: [bluse(k), rock(k)], lebendig(h_stehen, 4.8)),
    malt1=lambda: (FRAU, lambda k: [bluse(k)], lebendig(h_malen, 6.2, ruhig=('armR',), exakt=('armL', 'faustL'))),
    malt2=lambda: (FRAU, lambda k: [bluse(k, puff=.24)], lebendig(lambda t: h_malen(t, 1.7), 6.2, ruhig=('armR',), exakt=('armL', 'faustL'))),
    chef=lambda: (CHEF, lambda k: [anzug(k)], lebendig(h_chef, 2.6, exakt=("faustR",))),
    leckt=lambda: (FRAU, lambda k: [bluse(k)], lebendig(h_lecken, 4.9, ruhig=('armR',), exakt=('armL', 'faustL'))),
    zahn1=lambda: (FRAU, lambda k: [bluse(k)], lebendig(h_zahn1, 3.0, ruhig=('armR',))),
    zahn2=lambda: (FRAU, lambda k: [bluse(k, puff=.24)], [haften(p, i / FPS) for i, p in enumerate(lebendig(h_zahn2, 3.0, exakt=('armL', 'faustL')))]),
    hand=lambda: (FRAU, lambda k: [bluse(k)], lebendig(h_hand, 4.4, ruhig=('armR',), exakt=('armL', 'faustL'))),
    chemiker=lambda: (CHEM, lambda k: [anzug(k)], lebendig(h_chemiker, 2.6, exakt=('armL', 'faustL', 'armR', 'faustR'))),
    geht=lambda: (FRAU, lambda k: [bluse(k, aermel=5.), rock(k)], [h_gehen(i / FPS) for i in range(92)]),
    stock=lambda: (FRAU, lambda k: [bluse(k, aermel=5.), rock(k)], [h_gehen(i / FPS, True) for i in range(92)]),
    richter=lambda: (CHEF, lambda k: [anzug(k)], lebendig(h_richter, 1.3)),
    zahlt=lambda: (CHEF, lambda k: [anzug(k)], lebendig(h_zahlt, 2.1, exakt=('armL', 'faustL', 'armR', 'faustR'))),
    geiger=lambda: (CHEM, lambda k: [anzug(k)], lebendig(h_geiger, 2.8)))
def rechne(name, nur=None):
    g, kl, P = ROLLEN[name](); k = Koerper(g); 
    if nur is not None: P = [P[int(nur * FPS)]] * 3
    M, E = simuliere(k, kl(k), P, f'{LAGER}/{name}_tmp{"" if nur is None else "p"}', vor=30, ruhe=12, sprich=True); pickle.dump((M, [e.astype(np.float32) for e in E]), open(f'{LAGER}/{name}{"" if nur is None else "_p"}.pkl', 'wb')); print(name, 'fertig', [e.shape for e in E], flush=True)
if __name__ == '__main__': rechne(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else None)
