# Ton des ganzen Films: beide Stimmen, selbst erzeugte Geräusche, leise eigene Melodie. ton14.py <Ziel.wav>   (MUSIK=0 = ohne Melodie)
import numpy as np, sys, os, json, subprocess, pickle
from scipy.signal import butter, sosfilt, fftconvolve
HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE); TO = HE + '/../ton/'
P = json.load(open(TO + 'plan.json')); SR = 48000; N = int(round(P['dauer'] * SR)); MUSIK = float(os.environ.get('MUSIK', .042)); r = np.random.default_rng(14); T = np.arange(N) / SR; S = {a: b for a, b, _ in P['schnitt']}; E = {a: c for a, _, c in P['schnitt']}
f_ = lambda x, a, b=None, o=2: sosfilt(butter(o, [a, b] if b else a, 'band' if b else 'low', fs=SR, output='sos'), x); hoch = lambda x, a: sosfilt(butter(2, a, 'high', fs=SR, output='sos'), x)
K = lambda d: (int(d * SR), np.arange(int(d * SR)) / SR); ku = lambda L: np.interp(T, *zip(*L))
tr, gasse, zimmer = np.zeros((N, 2)), np.zeros(N), np.zeros(N)       # trocken, in den Hall der Gasse, in den Hall des Zimmers
def rein(a, x, g, h=.5, raum='g', pan=0.):
    i = int(a * SR); j = max(0, -i); i = max(i, 0); x = x[j:]; n = min(len(x), N - i)
    if n <= 0: return
    tr[i:i + n, 0] += g * x[:n] * np.cos((pan + 1) * np.pi / 4) * 1.2; tr[i:i + n, 1] += g * x[:n] * np.sin((pan + 1) * np.pi / 4) * 1.2; (gasse if raum == 'g' else zimmer)[i:i + n] += g * h * x[:n]
# ---- Stimmen
def lesen(datei, von, bis, tempo=1., tief=1.):
    fl = f'atrim={von - .05:.3f}:{bis + .14:.3f},asetpts=PTS-STARTPTS,aresample={SR}' + (f',asetrate={int(SR * tief)},aresample={SR}' if tief != 1 else '') + (f',atempo={tempo / tief:.5f}' if abs(tempo / tief - 1) > 1e-4 else '')
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', TO + datei + '.mp3', '-af', fl, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); n = int(.06 * SR); x[-n:] *= np.linspace(1, 0, n) ** 2; return x
pegel = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); st = np.zeros(N); ri = np.zeros(N); NT = pegel(lesen('stimme', .1, 31.9)); RT = pegel(lesen('ripper', .1, 11.2))
for q in P['stimme']:
    er = q['quelle'] == 'ripper'; x = lesen(q['quelle'], q['von'], q['bis'], q['tempo'], .86 if er else 1.); lp = pegel(x); x = x * (.115 / lp) ** .75 * (.115 / (RT if er else NT)) ** .25; i = int((q['ab'] - .05 / q['tempo']) * SR); n = min(len(x), N - i); z = ri if er else st; z[i:i + n] += x[:n] * (.62 if not q['text'] else 1.)
st = hoch(st, 70); ri = hoch(ri, 48); unter = np.tanh(f_(np.abs(ri), 160) * 9) * f_(ri, 60, 180) * .55; ri = ri + unter       # der Ripper bekommt mehr Tiefe
druck = lambda x: x * np.minimum(1, (.13 / np.maximum(np.sqrt(f_(x ** 2, 12).clip(0)), 1e-5)) ** .45); st, ri = druck(st) * 1.15, druck(ri) * 1.10; stimme = np.stack([st, st], 1) + np.stack([ri, ri], 1)
# ---- Geräusche
def schritt(a, g, pan=0.): n, k = K(.20); rein(a, np.sin(2 * np.pi * 145 * k * (1 + .5 * np.exp(-k * 70))) * np.exp(-k * 42) + .55 * f_(r.normal(0, 1, n), 900, 3800) * np.exp(-k * 95), g, .9, 'g', pan); rein(a + .075, f_(r.normal(0, 1, n), 500, 2600) * np.exp(-k * 55), g * .45, .7, 'g', pan)
def stoff(a, d, g, raum='g'): n, k = K(d); rein(a, f_(r.normal(0, 1, n), 700, 4000) * np.sin(np.pi * k / d) ** 1.6, g, .3, raum)
def bumm(a, g, f=46, d=1.1, raum='g'): n, k = K(d); rein(a, np.sin(2 * np.pi * f * k + 5 * np.exp(-k * 16)) * np.exp(-k * 3.8), g, .6, raum)
def glocke(a, f, g, ab=.9): n, k = K(4.2); rein(a, sum(h * np.sin(2 * np.pi * f * q * k) * np.exp(-k * ab * z) for q, h, z in ((1, 1, 1), (2, .5, 1.3), (2.38, .45, 1.6), (3, .3, 2), (4.0, .2, 2.7))) * np.minimum(1, k * 90), g, 1.)
def papier(a, g, raum='z', d=.10): n, k = K(d + .12); rein(a, f_(r.normal(0, 1, n), 380, 3400) * np.exp(-k * 38) + .8 * np.sin(2 * np.pi * 92 * k) * np.exp(-k * 34), g, .5, raum)
def wusch(a, d, g, f=(260, 1900), raum='z'): n, k = K(d); rein(a, f_(r.normal(0, 1, n), *f) * np.sin(np.pi * k / d) ** 2, g, .4, raum)
def ein_aus(a, b, l=.25): return np.clip((T - a) / l, 0, 1) * np.clip((b - T) / l, 0, 1)
nacht = sum(ein_aus(S[a], E[a]) for a in ('gasse', 'lampen', 'wache', 'spricht', 'leer')).clip(0, 1); raum_ = sum(ein_aus(S[a], E[a]) for a in ('brief', 'boss', 'name', 'zeitung', 'hand', 'rep')).clip(0, 1)
wind = f_(r.normal(0, 1, N), 70, 320) * .05 * (1 + .3 * np.sin(2 * np.pi * .3 * T)) + f_(r.normal(0, 1, N), 400, 900) * .006 * (1 + .6 * np.sin(2 * np.pi * .17 * T + 1)); brumm = sum(a * np.sin(2 * np.pi * f * T) for f, a in ((41.2, .034), (61.7, .018))); tr += ((wind + brumm) * nacht + f_(r.normal(0, 1, N), 60, 240) * .012 * raum_)[:, None]
g0 = S['gasse']; [schritt(g0 + a, g) for a, g in ((.02, .15), (.58, .20), (1.16, .25), (1.74, .27), (2.40, .12))]; glocke(g0 + .15, 164.8, .030); stoff(g0 + 1.95, .55, .035); stoff(g0 + 2.55, .22, .045); stoff(g0 + 2.80, .45, .05); bumm(g0 + 3.32, .22, 41); n, k = K(1.0); u = k / 1.0; rein(g0 + 3.32, (np.sin(2 * np.pi * (34 + 10 * u) * k) + .5 * f_(r.normal(0, 1, n), 50, 240)) * u ** 1.6 * np.minimum(1, (1 - u) * 9), .20)
LA = [S['lampen'] + t for t in (2.55, 2.90, 3.25, 3.60, 3.95)]       # Laternen: das Gas verpufft
for i, a in enumerate(LA): n, k = K(.5); rein(a, f_(r.normal(0, 1, n), 180, 1400) * np.exp(-k * 13) * np.minimum(1, k * 120), .10, .9, 'g', (-.4, .4)[i % 2]); bumm(a + .02, .16 + .02 * i, 58 - 3 * i, .8)
z = f_(r.normal(0, 1, N), 2600, 6000) * .0035; z *= np.interp(T, [S['lampen'], S['lampen'] + .3] + LA + [LA[-1] + .2], [0, 1, 1, .8, .6, .4, .2, 0]); tr += z[:, None]
w0 = S['wache']; bumm(w0, .10, 52); [schritt(w0 + a, .24, .15) for a in (.02, .60, 1.18, 1.76, 2.34, 2.95)]; [(lambda n, k: rein(w0 + a, sum(np.sin(2 * np.pi * f * k) * np.exp(-k * z) for f, z in ((1480, 24), (2210, 30), (3350, 40))), .012, .6))(*K(.25)) for a in (.35, .93, 1.52, 2.1)]; stoff(w0 + 2.4, .5, .04); n, k = K(1.4); u = k / 1.4; rein(w0 + 1.7, (np.sin(2 * np.pi * (36 + 8 * u) * k) + .4 * f_(r.normal(0, 1, n), 60, 260)) * u ** 1.5 * np.minimum(1, (1 - u) * 9), .15)
b0 = S['brief']; wusch(b0 + .02, .50, .16); papier(b0 + .50, .30); wusch(b0 + .56, .35, .05, (900, 4200))
def kratzen(sz, bahn, g):       # die Feder kratzt nur, wenn sie das Blatt berührt; Lautstärke folgt dem Tempo
    x = f_(r.normal(0, 1, N), 1900, 6800) + .35 * f_(r.normal(0, 1, N), 700, 1500); h = np.zeros(N)
    for a, b in bahn: m = (T > S[sz] + a) & (T < min(S[sz] + b, E[sz])); u = (T[m] - S[sz] - a) / (b - a); h[m] = .55 + .45 * np.abs(np.sin(u * np.pi * max(1, (b - a) * 9)))
    rein(0, x * f_(h, 60), g, .25, 'z')
B_ = json.load(open(TO + 'bahnen.json')); kratzen('boss', B_['boss'], .050); kratzen('name', B_['name'], .050); kratzen('hand', B_['hand'], .044)
s0 = S['spricht']; bumm(s0, .26, 43, 1.6); stoff(s0 + .2, .45, .05); stoff(s0 + 1.2, .4, .05); stoff(s0 + 1.95, .4, .06); bumm(s0 + 2.72, .13, 60, .5); stoff(s0 + 3.2, .4, .05); bumm(S['name'], .16, 48)
z0 = S['zeitung']; sys.path.insert(0, HE); from stapel import ZT, OBEN
for t in ZT:
    if t > 0: wusch(z0 + t - .22, .24, .07); papier(z0 + t, .27)
C = pickle.load(open(HE + '/muenzen.pkl', 'rb')); p = C[:, :, :3, 3]; v = np.diff(p[..., 2], axis=0) * 24; tw = 0
for j in range(p.shape[1]):       # Münzen klingen genau dann, wenn sie in der Physik aufschlagen
    for i in range(1, len(v)):
        st_ = v[i, j] - v[i - 1, j]
        if st_ > 9 and v[i - 1, j] < -4: n, k = K(.5); hell = p[i, j, 2] < OBEN - .2; ff = 3900 + 420 * (j % 5); rein(z0 + (i + .5) / 24, sum(h * np.sin(2 * np.pi * ff * q * k) * np.exp(-k * d) for q, h, d in ((1, 1, 14), (1.58, .7, 18), (2.31, .4, 26))) * np.minimum(1, k * 900) + .5 * f_(r.normal(0, 1, n), 900, 3000) * np.exp(-k * 90), (.026 if hell else .013) * min(1., st_ / 40), .5, 'z', -.4 + .2 * (j % 5)); tw += 1
print('Münz-Aufschläge', tw)
h0 = S['rep']; a0 = S['hand']; bumm(a0, .12, 50, .9, 'z'); stoff(h0 + .45, .7, .05, 'z'); n, k = K(.5); rein(h0 + .55, f_(np.sign(np.sin(2 * np.pi * 31 * k)) * r.uniform(.3, 1, n), 200, 900) * np.sin(np.pi * k / .5) ** 2, .016, .5, 'z')       # Stuhl knarrt
for i in range(9): n, k = K(.05); rein(a0 + .1 + i * .82, (np.sin(2 * np.pi * (2100 if i % 2 else 1750) * k) + .5 * f_(r.normal(0, 1, n), 1500, 5000)) * np.exp(-k * 160), .020, .5, 'z', .3)       # Wanduhr
n, k = K(.62); u = k / .62; rein(h0 + 1.55, (np.sin(2 * np.pi * (38 + 16 * u) * k) + .5 * f_(r.normal(0, 1, n), 60, 300)) * u ** 1.5 * np.minimum(1, (1 - u) * 12), .30, .6, 'z'); bumm(h0 + 2.14, .34, 40, 1.4, 'z')       # der Zylinder wächst
l0 = S['leer']; bumm(l0, .16, 45, 1.4); glocke(l0 + .2, 130.8, .034, .7); stoff(l0 + 1.95, .5, .04); stoff(l0 + 3.0, .7, .04); bumm(l0 + 4.36, .34, 38, .9)
def hall_(x, d, lo, hi, vor, s): i = np.arange(int(d[0] * SR)); H = np.stack([f_(np.random.default_rng(s + j).normal(0, 1, len(i)) * np.exp(-i / SR * d[1]), lo, hi) for j in (0, 1)], 1); H[:int(vor * SR)] = 0; H /= np.sqrt((H ** 2).sum(0)); return np.stack([fftconvolve(x, H[:, j])[:N] for j in (0, 1)], 1)
dr = np.interp(T, *zip(*sorted([(S[a] + .01, 1. if a in ('spricht', 'leer') else .35) for a in S] + [(E[a] - .01, 1. if a in ('spricht', 'leer') else .35) for a in S])))
x = tr + .55 * hall_(gasse, (1.6, 4.2), 200, 3600, .018, 3) + .30 * hall_(zimmer, (.7, 9.), 250, 4200, .008, 5); hs = hall_(ri * dr, (1.8, 3.4), 180, 2800, .028, 7) * .34 + hall_(st, (.5, 11.), 250, 4000, .006, 9) * .06
from scipy.ndimage import uniform_filter1d; hk = uniform_filter1d(np.abs(st) + np.abs(ri), int(.30 * SR)); duck = 1 - .55 * np.clip(hk / .05, 0, 1); x = x * duck[:, None] * 1.0 + stimme + hs
if MUSIK:
    from melodie14 import melodie; me = melodie(N, SR, S, LA) * (MUSIK * (1 - .40 * np.clip(hk / .05, 0, 1)))[:, None]; x += me; m = np.abs(st + ri) > .02; print('Stimme gegen Melodie dB', round(20 * np.log10(np.sqrt(((st + ri)[m] ** 2).mean()) / np.sqrt((me[m] ** 2).mean())), 1))
m = np.abs(st + ri) > .02; g_ = (x - stimme - hs); print('Stimme gegen alles andere dB', round(20 * np.log10(np.sqrt(((st + ri)[m] ** 2).mean()) / np.sqrt((g_[m] ** 2).mean())), 1), 'Erzähler/Ripper dB', round(20 * np.log10(pegel(st) / pegel(ri)), 1))
x *= np.interp(T, [0, .015, P['dauer'] - .28, P['dauer']], [0, 1, 1, 0])[:, None]
# Feste Verstärkung statt automatischer Regelung: Pausen bleiben leiser als die Stimme
def laut(y): o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); return float(o.split('I:')[-1].split('LUFS')[0])
def begrenzen(y, g=.80, vor=.004, ab=.09):       # Spitzen weich abfangen
    from scipy.ndimage import maximum_filter1d, uniform_filter1d; p = maximum_filter1d(np.abs(y).max(1), int(2 * vor * SR) + 1); z = np.minimum(1, g / np.maximum(p, 1e-9)); z = -maximum_filter1d(-z, int(ab * SR)); z = uniform_filter1d(z, int(.012 * SR)); return np.clip(y * np.minimum(z, 1)[:, None], -g * 1.03, g * 1.03)
for _ in range(3): x = begrenzen(x * 10 ** ((-14.2 - laut(x)) / 20))
W_ = np.zeros(N, bool)
for b in P['worte']: W_[int(b['worte'][0][1] * SR):int(b['worte'][-1][2] * SR)] = True
r_ = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9); print('beim Sprechen', round(r_(x[W_]), 1), 'dB, in den Pausen', round(r_(x[~W_]), 1), 'dB, Lautheit', laut(x))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[1]], input=x.astype(np.float32).tobytes(), check=True); print('Ton', round(P['dauer'], 2), 's ->', sys.argv[1])
if len(sys.argv) > 2: json.dump([[round(i * .25, 2), round(r_(x[int(i * .25 * SR):int((i + 1) * .25 * SR)]), 1)] for i in range(int(P['dauer'] * 4))], open(sys.argv[2], 'w'))
