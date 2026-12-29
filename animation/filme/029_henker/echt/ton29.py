# Ton zu „Der Henker von Nürnberg“, Teil 1: Erzähler, Markgraf, selbst erzeugte Geräusche, leise eigene Melodie. ton29.py <Ziel.wav> [Pegel.json]   (MUSIK=0 = ohne Melodie)
import numpy as np, sys, os, json, subprocess
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.ndimage import uniform_filter1d, maximum_filter1d
HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE); TO = HE + '/../ton/'
P = json.load(open(TO + 'plan.json')); SR = 48000; N = int(round(P['dauer'] * SR)); MUSIK = float(os.environ.get('MUSIK', .044)); r = np.random.default_rng(29); T = np.arange(N) / SR; S = {a: b for a, b, _ in P['schnitt']}; E = {a: c for a, _, c in P['schnitt']}
f_ = lambda x, a, b=None, o=2: sosfilt(butter(o, [a, b] if b else a, 'band' if b else 'low', fs=SR, output='sos'), x); hoch = lambda x, a: sosfilt(butter(2, a, 'high', fs=SR, output='sos'), x)
K = lambda d: (int(d * SR), np.arange(int(d * SR)) / SR); tr, gasse, zimmer = np.zeros((N, 2)), np.zeros(N), np.zeros(N)       # trocken, Hall des Platzes, Hall des Zimmers
def rein(a, x, g, h=.5, raum='g', pan=0.):
    i = int(a * SR); j = max(0, -i); i = max(i, 0); x = x[j:]; n = min(len(x), N - i)
    if n <= 0: return
    tr[i:i + n, 0] += g * x[:n] * np.cos((pan + 1) * np.pi / 4) * 1.2; tr[i:i + n, 1] += g * x[:n] * np.sin((pan + 1) * np.pi / 4) * 1.2; (gasse if raum == 'g' else zimmer)[i:i + n] += g * h * x[:n]
# ---- Stimmen
def lesen(datei, von, bis, tempo=1., tief=1.):
    fl = f'atrim={max(0, von - .05):.3f}:{bis + .14:.3f},asetpts=PTS-STARTPTS,aresample={SR}' + (f',asetrate={int(SR * tief)},aresample={SR}' if tief != 1 else '') + (f',atempo={tempo / tief:.5f}' if abs(tempo / tief - 1) > 1e-4 else '')
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', TO + datei + '.mp3', '-af', fl, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); n = int(.06 * SR); x[-n:] *= np.linspace(1, 0, n) ** 2; return x
pegel = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); st, ri = np.zeros(N), np.zeros(N); NT, RT = pegel(lesen('stimme', .1, 44.5)), pegel(lesen('markgraf', .1, 4.2))
for q in P['stimme']:
    d = q['quelle'] == 'markgraf'; x = lesen(q['quelle'], q['von'], q['bis'], q['tempo'], .94 if d else 1.); lp = pegel(x); x = x * (.115 / lp) ** .75 * (.115 / (RT if d else NT)) ** .25; i = int((q['ab'] - .05 / q['tempo']) * SR); n = min(len(x), N - i); (ri if d else st)[i:i + n] += x[:n]
st = hoch(st, 70); ri = hoch(ri, 55);
druck = lambda x: x * np.minimum(1, (.13 / np.maximum(np.sqrt(f_(x ** 2, 12).clip(0)), 1e-5)) ** .45); st, ri = druck(st) * 1.15, druck(ri); ri *= pegel(st) / pegel(ri) * 1.02; stimme = np.stack([st, st], 1) + np.stack([ri, ri], 1)
# ---- Geräusche
def schritt(a, g, pan=0.): n, k = K(.20); rein(a, np.sin(2 * np.pi * 128 * k * (1 + .5 * np.exp(-k * 70))) * np.exp(-k * 38) + .55 * f_(r.normal(0, 1, n), 700, 3200) * np.exp(-k * 90), g, .9, 'g', pan); rein(a + .085, f_(r.normal(0, 1, n), 450, 2300) * np.exp(-k * 50), g * .45, .7, 'g', pan)
def stab(a, g, raum='g', pan=0.): n, k = K(.22); rein(a, (sum(h * np.sin(2 * np.pi * f * k) * np.exp(-k * z) for f, h, z in ((420, 1, 60), (910, .6, 80), (2350, .35, 110))) + .6 * f_(r.normal(0, 1, n), 1500, 6000) * np.exp(-k * 160)) * np.minimum(1, k * 2500), g, .9, raum, pan)       # Stock auf Stein
def pochen(a, g): n, k = K(.55); rein(a, (sum(h * np.sin(2 * np.pi * f * k) * np.exp(-k * z) for f, h, z in ((92, 1., 13), (168, .8, 20), (315, .5, 32), (640, .25, 55))) + .5 * f_(r.normal(0, 1, n), 700, 3500) * np.exp(-k * 120)) * np.minimum(1, k * 1800), g, 1.1)       # an die Holztür
def stoff(a, d, g, raum='g', lo=700, hi=4000): n, k = K(d); rein(a, f_(r.normal(0, 1, n), lo, hi) * np.sin(np.pi * k / d) ** 1.6, g, .3, raum)
def leder(a, d, g, raum='g', f=74): n, k = K(d); v = np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * k / d) + .05 * f_(r.normal(0, 1, n), 9) * 20)) / SR); rein(a, f_(np.sign(v) * r.uniform(.4, 1, n), 260, 1500) * np.sin(np.pi * k / d) ** 2, g, .5, raum)       # Leder knarzt
def bumm(a, g, f=46, d=1.1, raum='g'): n, k = K(d); rein(a, np.sin(2 * np.pi * f * k + 5 * np.exp(-k * 16)) * np.exp(-k * 3.8), g, .6, raum)
def glocke(a, f, g, ab=.9): n, k = K(4.2); rein(a, sum(h * np.sin(2 * np.pi * f * q * k) * np.exp(-k * ab * z) for q, h, z in ((1, 1, 1), (2, .5, 1.3), (2.38, .45, 1.6), (3, .3, 2), (4.0, .2, 2.7))) * np.minimum(1, k * 90), g, 1.)
def wusch(a, d, g, f=(260, 1900), raum='g'): n, k = K(d); rein(a, f_(r.normal(0, 1, n), *f) * np.sin(np.pi * k / d) ** 2, g, .4, raum)
def sog(a, d, g, f0=36, f1=52, raum='g'): n, k = K(d); u = k / d; rein(a, (np.sin(2 * np.pi * (f0 + (f1 - f0) * u) * k) + .5 * f_(r.normal(0, 1, n), 60, 300)) * u ** 1.6 * np.minimum(1, (1 - u) * 11), g, .6, raum)       # schwillt an
def pieps(a, g, f=5200, d=.09, pan=0.): n, k = K(d); rein(a, np.sin(2 * np.pi * np.cumsum(f * (1 + .16 * np.sin(np.pi * k / d) + .02 * np.sin(2 * np.pi * 70 * k))) / SR) * np.sin(np.pi * k / d) ** 1.3, g, .7, 'g', pan)       # Ratte
def trippeln(a, d, g, pan0=0., pan1=0., raum='g', takt=13.): [rein(a + i / takt + r.uniform(-.008, .008), f_(r.normal(0, 1, K(.03)[0]), 2200, 7500) * np.exp(-K(.03)[1] * 190), g * r.uniform(.6, 1), .5, raum, pan0 + (pan1 - pan0) * i / max(1, d * takt)) for i in range(int(d * takt))]
def klinge(a, g, f=1., d=1.6, raum='g', pan=0.): n, k = K(d); rein(a, sum(h * np.sin(2 * np.pi * q * f * k + p) * np.exp(-k * z) for q, h, z, p in ((1870, 1, 3.2, 0), (2893, .7, 4.1, 1), (4310, .55, 5.5, 2), (6120, .35, 8, 3), (7940, .2, 12, 4))) * np.minimum(1, k * 900), g, .8, raum, pan)       # Stahl singt
def zug(a, d, g, f0=500, f1=3600, raum='g', pan=0.):       # etwas Schweres saust heran
    n, k = K(d); u = k / d; x = r.normal(0, 1, n); y = sum(f_(x, lo, hi) * np.exp(-((u - m) / .22) ** 2) for lo, hi, m in ((f0 * .5, f0, .25), (f0, (f0 + f1) / 2, .6), ((f0 + f1) / 2, f1, .9))); rein(a, y * np.minimum(1, (1 - u) * 25), g, .4, raum, pan)
def knarz(a, d, g, f=95, raum='g', pan=0.): n, k = K(d); v = np.cumsum(f * (1 + .30 * np.sin(np.pi * k / d) + .25 * f_(r.normal(0, 1, n), 14) * 12)) / SR; rein(a, f_(np.diff(np.floor(v), prepend=0) * r.uniform(.5, 1, n), 300, 2600) * np.sin(np.pi * k / d) ** 1.2 * 5, g, .8, raum, pan)       # Balken oder Seil unter Zug
def klatsch(a, g, raum='g'): n, k = K(.25); rein(a, (f_(r.normal(0, 1, n), 600, 4200) * np.exp(-k * 55) + .8 * np.sin(2 * np.pi * 150 * k) * np.exp(-k * 32)) * np.minimum(1, k * 3000), g, .8, raum)       # Faust in Hand
def raunen(a, d, g, hell=1.):       # viele Menschen auf einmal, ohne Worte
    n, k = K(d); x = np.zeros(n)
    for _ in range(9): f = r.uniform(110, 230); m = np.clip(f_(r.normal(0, 1, n), 5.) * 60 + .35, 0, 1); x += f_(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .10 * f_(r.normal(0, 1, n), 3) * 20)) / SR)), 330 * hell, 1250 * hell) * m
    rein(a, (x / 9 + .25 * f_(r.normal(0, 1, n), 500, 1800)) * np.sin(np.pi * k / d) ** .8, g, 1.)
def schreck(a, g, pan=0.): n, k = K(.32); rein(a, f_(r.normal(0, 1, n), 900, 3600) * np.sin(np.pi * (k / .32) ** .6) ** 2, g, .8, 'g', pan)       # jemand zieht Luft ein
def zwitscher(a, g, pan=.2, f=3300):       # Vogel im Käfig
    for i, (q, d) in enumerate(((1., .07), (1.22, .06), (.92, .10))): n, k = K(d); rein(a + i * .095, np.sin(2 * np.pi * np.cumsum(f * q * (1 + .22 * np.sin(np.pi * k / d * (1 + i % 2)))) / SR) * np.sin(np.pi * k / d) ** 1.2, g, .7, 'g', pan)
def flattern(a, d, g, pan=.2): [rein(a + i * .055, f_(r.normal(0, 1, K(.045)[0]), 500, 3000) * np.sin(np.pi * K(.045)[1] / .045) ** 2, g * r.uniform(.6, 1), .5, 'g', pan) for i in range(int(d / .055))]
def kratzen(a, d, g):       # Feder auf Papier: kurze Striche
    t = 0.
    while t < d: l = r.uniform(.05, .13); n, k = K(l); rein(a + t, f_(r.normal(0, 1, n), 2600, 8500) * np.sin(np.pi * k / l) ** .8 * (1 + .4 * np.sin(2 * np.pi * 90 * k)), g * r.uniform(.6, 1), .3, 'z', .1); t += l + r.uniform(.01, .05)
def blatt(a, g): n, k = K(.17); rein(a, f_(r.normal(0, 1, n), 900, 7000) * np.sin(np.pi * (k / .17) ** .7) ** 2, g, .4, 'z', r.uniform(-.2, .2)); rein(a + .12, f_(r.normal(0, 1, K(.05)[0]), 300, 2400) * np.exp(-K(.05)[1] * 90), g * 1.1, .4, 'z')
def ein_aus(a, b, l=.12): return np.clip((T - a) / l, 0, 1) * np.clip((b - T) / l, 0, 1)
da = lambda *L: sum(ein_aus(S[a] - .06, E[a] + .06) for a in L).clip(0, 1); tag = da('finger', 'hof', 'will', 'sofort', 'menge', 'duda', 'vater', 'kaefig', 'nein', 'mit', 'tut', 'los', 'hand', 'ehrlos', 'sohn'); abend = da('hieb', 'franz', 'nie', 'koepfen'); still = da('keiner'); drin = da('flickt', 'baecker', 'buch', 'jahre', 'frage')
wind = f_(r.normal(0, 1, N), 70, 320) * .050 * (1 + .3 * np.sin(2 * np.pi * .3 * T)) + f_(r.normal(0, 1, N), 400, 900) * .006; luft = f_(r.normal(0, 1, N), 200, 1500) * .012; brumm = sum(a * np.sin(2 * np.pi * f * T) for f, a in ((36.7, .030), (55.0, .016)))
tr += (wind * (abend + .5 * still) + brumm * (.8 * abend + .5 * drin) + luft * tag + f_(r.normal(0, 1, N), 60, 240) * .014 * drin)[:, None]
a = S['hof'] - 1.4; raunen(a, 4.6, .055); raunen(S['menge'] - .1, 1.5, .06); raunen(S['hand'], 1.5, .035)       # Leben auf dem Markt; bei „keinen Henker“ wird es still
a = S['hieb']; klinge(a + .02, .030, 1., 1.3); stoff(a + .30, .5, .07); leder(a + .45, .4, .020); sog(a + .35, .95, .20); zug(a + .98, .42, .34); klinge(a + 1.24, .040, 1.12, .9); bumm(a + 1.40, .36, 44, 1.0)
a = S['flickt']; [stoff(a + t, .30, .055, 'z', 500, 3200) for t in (.10, .48, .86)]; knarz(a + 1.18, .22, .040, 210, 'z'); stoff(a + 1.34, .22, .13, 'z', 500, 4200); bumm(a + 1.38, .17, 72, .4, 'z')
a = S['franz']; bumm(a + .02, .34, 41, 1.3); klinge(a + .05, .034, .92, 1.8); glocke(a + .06, 146.8, .050, .6); wusch(a + .3, 1.2, .035); sog(a + 1.2, .85, .10)
a = S['nie']; [stoff(a + t, .20, .055, lo=500, hi=2600) for t in (.22, .52, .82)]; leder(a + .5, .4, .014)
a = S['finger']; zug(a - .06, .62, .16, 300, 2200); bumm(a + .62, .28, 48, .9); knarz(a + .7, .5, .018, 60)
a = S['hof']; bumm(a + .02, .16, 50, .8); glocke(a + .58, 146.8, .060, .5); bumm(a + .59, .26, 41, 1.1); knarz(a + .2, .7, .030, 82, pan=-.4); knarz(a + 1.05, .6, .026, 74, pan=.4)
a = S['will']; stoff(a + .05, .55, .07, lo=350, hi=2600); [schritt(a + t, .13) for t in (.14, .50)]; [rein(a + .55 + i * .06, np.sin(2 * np.pi * r.uniform(2600, 5200) * K(.12)[1]) * np.exp(-K(.12)[1] * 40), .010, .6) for i in range(9)]; stoff(a + 1.2, .35, .05); knarz(a + 1.3, .3, .022, 90, pan=-.3)
a = S['sofort']; zug(a + .02, .18, .12, 400, 2400); klatsch(a + .195, .42); bumm(a + .20, .24, 58, .5)
a = S['keiner']; knarz(a + .30, .55, .034, 70, pan=-.35); knarz(a + 1.02, .40, .026, 88, pan=.35); stoff(a + .85, .35, .050); stoff(a + 1.28, .22, .035)
a = S['menge']; sog(a + .1, 1.25, .22); [(stoff(a + t, .28, .085, lo=400, hi=3000), schreck(a + t - .03, .045, p)) for t, p in ((.36, .7), (.50, .4), (.64, .1), (.78, -.2), (.92, -.5), (1.04, -.8))]
a = S['duda']; stoff(a + .02, .3, .06); zug(a + .56, .22, .14, 400, 2600); bumm(a + .77, .46, 43, 1.0); klatsch(a + .77, .10)
a = S['vater']; schreck(a + .03, .06); [schritt(a + t, .12, p) for t, p in ((.22, -.6), (.36, .5), (.52, -.7), (.66, .7))]; zwitscher(a + .62, .020); stoff(a + .86, .32, .05); zwitscher(a + 1.24, .016, f=3600)
a = S['kaefig']; stoff(a, .3, .05); [rein(a + .06 + i * .11, np.sin(2 * np.pi * (1650 + 240 * i) * K(.3)[1]) * np.exp(-K(.3)[1] * 16), .020, .7, 'g', .25) for i in range(3)]; flattern(a + .22, .4, .06); zwitscher(a + .42, .034, f=3500); zwitscher(a + .78, .026)
a = S['nein']; stoff(a + .02, .35, .07); flattern(a + .30, .5, .05); zwitscher(a + .50, .026, f=3800); [stoff(a + t, .13, .035) for t in (.36, .55, .74)]
a = S['mit']; zug(a + .24, .32, .20, 300, 2600); stoff(a + .54, .16, .14, lo=250, hi=2200); bumm(a + .56, .40, 45, .9); knarz(a + .62, .5, .055, 78, pan=.25); schreck(a + .58, .05)
a = S['tut']; knarz(a + .18, .50, .075, 105); stoff(a + .2, .4, .05); bumm(a + .62, .34, 40, 1.0); knarz(a + .66, .3, .04, 70)
a = S['los']; [stoff(a + i / 5.4 + .02, .17, .060 * (1 if i < 6 else .5), lo=700, hi=3600) for i in range(7)]; sog(a + .4, 1.1, .16, 34, 40)
a = S['hand']; stoff(a + .02, .3, .045); schreck(a + .32, .05, .3); [schritt(a + t, .15, .5) for t in (.50, .74, .94)]; stoff(a + .34, .4, .06)
a = S['ehrlos']; stoff(a + .15, .6, .035); sog(a + .30, .66, .22, 38, 54); bumm(a + .96, .34, 47, 1.0); rein(a + .96, np.sin(2 * np.pi * 660 * K(1.3)[1]) * np.exp(-K(1.3)[1] * 5) * np.minimum(1, K(1.3)[1] * 60), .014, 1.); stoff(a + 1.4, .4, .05); schreck(a + 1.95, .05, -.5); schreck(a + 2.05, .045, .6); [schritt(a + t, .13, p) for t, p in ((2.08, -.6), (2.2, .6), (2.36, -.7), (2.46, .7))]
a = S['sohn']; stoff(a + .1, .4, .05); [stoff(a + .22 + i * .36, .2, .030) for i in range(3)]; sog(a + .80, 1.15, .24, 34, 50); bumm(a + 1.96, .26, 42, .9); glocke(a + .02, 146.8, .032, .6)
a = S['baecker']; rein(a + .42, (np.sin(2 * np.pi * 105 * K(.25)[1]) * np.exp(-K(.25)[1] * 26) + .4 * f_(r.normal(0, 1, K(.25)[0]), 300, 1800) * np.exp(-K(.25)[1] * 45)), .22, .6, 'z'); [rein(a + r.uniform(0, 1.6), f_(r.normal(0, 1, K(.02)[0]), 1500, 7000) * np.exp(-K(.02)[1] * 300), r.uniform(.02, .06), .5, 'z', -.5) for _ in range(22)]; stoff(a + .95, .35, .04, 'z'); rein(a + 1.05, np.sin(2 * np.pi * 1318 * K(.8)[1]) * np.exp(-K(.8)[1] * 6) * np.minimum(1, K(.8)[1] * 400), .020, .8, 'z')
a = S['koepfen']; sog(a, .56, .10); stoff(a + .2, .35, .05); zug(a + .50, .24, .30, 500, 4200); klatsch(a + .74, .28); bumm(a + .74, .46, 52, .7); [rein(a + .74 + r.uniform(0, .10), f_(r.normal(0, 1, K(.03)[0]), 1800, 7500) * np.exp(-K(.03)[1] * 180), .10, .5) for _ in range(9)]; klinge(a + .75, .030, .85, .7)
a = S['buch']; kratzen(a + .06, 1.5, .075); bumm(a, .10, 52, .8, 'z')
a = S['jahre']; [blatt(a + .02 + i * .118, .070 + .003 * i) for i in range(11)]; [rein(a + .06 + i * .118, np.sin(2 * np.pi * (2100 if i % 2 else 1750) * K(.05)[1]) * np.exp(-K(.05)[1] * 170), .022, .5, 'z') for i in range(9)]; glocke(a + 1.08, 146.8, .055, .8); bumm(a + 1.08, .22, 44, 1.0, 'z')
a = S['frage']; kratzen(a + .02, .5, .07); stoff(a + .62, .35, .035, 'z'); [bumm(a + t, g, 52, .32, 'z') for t, g in ((.86, .16), (1.04, .10), (2.02, .18), (2.20, .11), (2.52, .20), (2.68, .12))]; klatsch(a + 1.655, .20, 'z'); bumm(a + 1.66, .30, 56, .6, 'z'); sog(a + 1.85, .92, .22, 34, 46, 'z'); q = [w[1] for b in P['worte'] for w in b['worte'] if w[0] == 'Teil'][0]; [bumm(q - x, g, 52, .32, 'z') for x, g in ((.62, .16), (.44, .10))]; bumm(q + .02, .34, 46, .9, 'z')
def hall_(x, d, lo, hi, vor, s): i = np.arange(int(d[0] * SR)); H = np.stack([f_(np.random.default_rng(s + j).normal(0, 1, len(i)) * np.exp(-i / SR * d[1]), lo, hi) for j in (0, 1)], 1); H[:int(vor * SR)] = 0; H /= np.sqrt((H ** 2).sum(0)); return np.stack([fftconvolve(x, H[:, j])[:N] for j in (0, 1)], 1)
x = tr + .55 * hall_(gasse, (1.6, 4.2), 200, 3600, .018, 3) + .30 * hall_(zimmer, (.7, 9.), 250, 4200, .008, 5); hs = hall_(ri, (1.3, 4.6), 200, 3200, .030, 7) * .26 + hall_(st, (.5, 11.), 250, 4000, .006, 9) * .06
hk = uniform_filter1d(np.abs(st) + np.abs(ri), int(.30 * SR)); duck = 1 - .52 * np.clip(hk / .05, 0, 1); x = x * duck[:, None] + stimme + hs
if MUSIK:
    from melodie29 import melodie; me = melodie(N, SR, S, E) * (MUSIK * (1 - .38 * np.clip(hk / .05, 0, 1)))[:, None]; x += me; m = np.abs(st + ri) > .02; print('Stimme gegen Melodie dB', round(20 * np.log10(np.sqrt(((st + ri)[m] ** 2).mean()) / np.sqrt((me[m] ** 2).mean())), 1))
m = np.abs(st + ri) > .02; g_ = x - stimme - hs; print('Stimme gegen alles andere dB', round(20 * np.log10(np.sqrt(((st + ri)[m] ** 2).mean()) / np.sqrt((g_[m] ** 2).mean())), 1), 'Erzähler/Markgraf dB', round(20 * np.log10(pegel(st) / pegel(ri)), 1)); x *= np.interp(T, [0, .015, P['dauer'] - .10, P['dauer']], [0, 1, 1, 0])[:, None]
def laut(y): o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); return float(o.split('I:')[-1].split('LUFS')[0])
def begrenzen(y, g=.80, vor=.004, ab=.09): p = maximum_filter1d(np.abs(y).max(1), int(2 * vor * SR) + 1); z = np.minimum(1, g / np.maximum(p, 1e-9)); z = -maximum_filter1d(-z, int(ab * SR)); z = uniform_filter1d(z, int(.012 * SR)); return np.clip(y * np.minimum(z, 1)[:, None], -g * 1.03, g * 1.03)       # Spitzen weich abfangen
for _ in range(3): x = begrenzen(x * 10 ** ((-14.2 - laut(x)) / 20))
W_ = np.zeros(N, bool)
for b in P['worte']: W_[int(b['worte'][0][1] * SR):int(b['worte'][-1][2] * SR)] = True
r_ = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9); print('beim Sprechen', round(r_(x[W_]), 1), 'dB, in den Pausen', round(r_(x[~W_]), 1), 'dB, Lautheit', laut(x), 'Spitze dB', round(20 * np.log10(np.abs(x).max()), 2))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[1]], input=x.astype(np.float32).tobytes(), check=True); print('Ton', round(P['dauer'], 2), 's ->', sys.argv[1])
if len(sys.argv) > 2: json.dump([[round(i * .25, 2), round(r_(x[int(i * .25 * SR):int((i + 1) * .25 * SR)]), 1)] for i in range(int(P['dauer'] * 4))], open(sys.argv[2], 'w'))
