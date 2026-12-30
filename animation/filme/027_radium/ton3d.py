# Stimme auf die Bilder legen, Untertitel, eigene Geräusche. ton3d.py -> ton/mischung.wav, texte.json
import json, subprocess, os, sys, numpy as np
from scipy.signal import butter, sosfilt
from PIL import ImageFont
SR = 48000; D = 36.0; N = int(D * SR); r = np.random.default_rng(7); os.chdir(os.path.dirname(os.path.abspath(__file__)))
st = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'ton/stimme.mp3', '-af', 'loudnorm=I=-16:TP=-2:LRA=7', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
# (Beginn des Bildes, erstes Wort, letztes Wort davor zu Ende) in der Aufnahme
G = [(0, .08, 0), (2.25, 2.32, 2.08), (4.75, 4.64, 4.28), (8.5, 8.16, 8.08), (10.75, 10.32, 10.24), (15.5, 15.168, 14.8), (17.85, 17.36, 17.2), (20.75, 20.147, 20.08), (25.0, 24.2, 24.16), (27.4, 26.56, 26.48), (31.9, 30.827, 30.8)]
en = np.sqrt(np.convolve(st ** 2, np.ones(480) / 480, 'same')); S_ = [0]
for b, w, e in G[1:]: a, z = int((min(e, w) - .10) * SR), int((w + .06) * SR); S_.append(a + int(np.argmin(en[a:z])))
S_.append(len(st)); aus = np.zeros(N); VER = []
for i, (b, w, e) in enumerate(G):
    q = st[S_[i]:S_[i + 1]].copy(); f = 380; q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f); v = 0 if i == 0 else b + .10 - w; o = S_[i] + int(v * SR); aus[max(o, 0):o + len(q)] += q[:N - o]; VER.append(v); print('Schnitt', i, round(S_[i] / SR, 3), 'dB', round(20 * np.log10(en[S_[i]] + 1e-6)) if i else '', 'versetzt', round(v, 2))
VER = [0 if i == 0 else v for i, v in enumerate(VER)]
def t_(x): i = max(k for k in range(len(G)) if x >= G[k][1] - .05); return x + VER[i]
U = [(.08, 'Diese Frau'), (.80, '^leuchtet^|im Dunkeln'), (2.32, 'Und genau das'), (3.36, 'bringt sie *um*'), (4.64, '1917 bemalen'), (6.16, 'junge Frauen'), (6.76, 'in New Jersey|*Uhren*'), (8.16, 'mit Farbe,'), (8.80, 'die nachts|^leuchtet^'), (10.32, 'Damit der Pinsel|spitz bleibt,'), (11.92, 'nehmen sie ihn|in den *Mund*'), (13.40, '*Hundertmal*|am Tag'), (15.168, 'Die Chefs sagen:'), (16.16, 'völlig *harmlos*'), (17.36, 'Also malen sie|sich zum Spaß'), (18.96, 'die ^Zähne^ an'), (20.147, 'Doch in der Farbe|steckt ^Radium^'), (22.16, 'Es setzt sich in|ihren *Knochen* fest'), (24.20, 'Die Chemiker|schützen sich'), (25.333, 'längst mit *Blei*'), (26.56, 'Fünf *todkranke*|Frauen'), (27.92, 'ziehen vor|*Gericht*'), (29.12, 'Und die Firma|muss *zahlen*'), (30.827, 'Ihre Knochen'), (31.64, '^strahlen^|bis heute')]
B = [round(t_(a), 2) for a, _ in U] + [34.9]; T = [[B[i], round(B[i + 1] - .02, 2), z] for i, (_, z) in enumerate(U)]; T.append([0, 4.7, 'WAHRE GESCHICHTE, 1917', 215, 46]); json.dump(T, open('ton/texte.json', 'w'), ensure_ascii=False, indent=0); F = ImageFont.truetype(os.environ['SCHRIFT'], 78); print('breiteste Zeile', max((F.getlength(l.replace('*', '').replace('^', '')), l) for x in T[:-1] for l in x[2].split('|')))
json.dump(dict(schnitte=[s / SR for s in S_], versatz=VER), open('ton/schnitt.json', 'w'))
# ---------- Geräusche ----------
t = np.arange(N) / SR; bed = np.zeros(N); f_ = lambda x, a, b=None: sosfilt(butter(2, [a, b] if b else a, 'band' if b else 'low', fs=SR, output='sos'), x); ku = lambda P_: np.interp(t, *zip(*P_))
rau = r.normal(0, 1, N); dr = sum(a * np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * .07 * t * k)) for k, (f, a) in enumerate(((43.65, 1), (65.4, .55), (87.3, .35), (103.8, .16), (130.8, .10)), 1)); gr = f_(rau, 60, 240)
bed += dr * .050 * ku([(0, .5), (2.3, .9), (4.7, .55), (8.8, .8), (15.4, .5), (19.8, .8), (20.8, 1.2), (24.8, 1.3), (25.2, .8), (31.8, 1.), (34, 1.1), (36, 0)]); bed += gr * .05 * ku([(0, .6), (8, .5), (21, 1), (25, .6), (36, 0)])
gl = sum(np.sin(2 * np.pi * f * t + p) * (1 + .4 * np.sin(2 * np.pi * v * t)) for f, p, v in ((523.25, 0, .31), (784, 1, .23), (1046.5, 2, .41), (1244.5, 3, .19))); bed += gl * .0050 * ku([(0, .9), (4.6, 1), (4.8, .15), (8.8, .15), (9.2, 1.2), (10.7, 1), (10.9, .1), (19.8, .1), (20.1, 1.3), (24.9, 1.3), (25.2, .6), (27.3, .4), (31.8, .3), (32.4, 1.2), (34.5, 1), (36, 0)])
def rein(a, x, g=1.): i = int(a * SR); n = min(len(x), N - i); bed[i:i + n] += g * x[:n]
def klick(h=2600, d=.012): n = int(d * SR); return np.exp(-np.arange(n) / (n * .18)) * np.sin(2 * np.pi * h * np.arange(n) / SR) * r.uniform(.6, 1)
ra = ku([(0, 5), (2.3, 9), (4.6, 14), (4.8, 1.5), (8.7, 2), (8.9, 10), (10.7, 8), (10.9, 2), (15.4, 3), (19.7, 4), (20.0, 14), (20.8, 14), (23.8, 42), (24.9, 46), (25.1, 16), (27.3, 14), (27.5, 1.5), (31.8, 2), (32.5, 16), (34.4, 26), (35.6, 4), (36, 0)])       # Geigerzähler, Klicks je Sekunde
for i in np.where(r.random(N) < ra / SR)[0]: rein(i / SR, klick(r.uniform(1900, 3300)), .085)
def schalter(a): n = int(.05 * SR); rein(a, f_(r.normal(0, 1, n), 900, 5200) * np.exp(-np.arange(n) / 260), .55); rein(a + .055, f_(r.normal(0, 1, n), 500, 3000) * np.exp(-np.arange(n) / 420), .35); n = int(.7 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * 52 * k * (1 + .5 * np.exp(-k * 18))) * np.exp(-k * 6), .34)
schalter(8.80); schalter(19.80)
def wisch(a, d=.5, g=.10): n = int(d * SR); k = np.linspace(0, 1, n); rein(a - d * .6, f_(r.normal(0, 1, n), 300, 2600) * np.sin(np.pi * k) ** 2 * k, g)
for b, *_ in G[1:]: wisch(b)
for a in np.arange(4.95, 8.3, .42): n = int(.24 * SR); rein(a, f_(r.normal(0, 1, n), 2200, 6500) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2, .035)       # Pinsel auf dem Blatt
for a, f0 in ((2.35, 40), (20.85, 36), (32.0, 38)): n = int(2.2 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * f0 * k + 6 * np.exp(-k * 9)) * np.exp(-k * 1.9), .30)
for a in np.arange(21.2, 24.9, .92):       # Herzschlag im Knochenbild
    for dt, g in ((0, .26), (.23, .17)): n = int(.3 * SR); k = np.arange(n) / SR; rein(a + dt, np.sin(2 * np.pi * 48 * k + 3 * np.exp(-k * 30)) * np.exp(-k * 14), g)
n = int(.9 * SR); k = np.arange(n) / SR; rein(26.55, sum(np.sin(2 * np.pi * f * k) * np.exp(-k * d) for f, d in ((417, 7), (1130, 10), (2210, 14))), .05)       # Zange an Blei
n = int(.5 * SR); k = np.arange(n) / SR
for a in (30.02, 30.42): rein(a, (np.sin(2 * np.pi * 150 * k) + .7 * f_(r.normal(0, 1, n), 300, 1500)) * np.exp(-k * 22), .30)       # Hammer des Richters
wi = f_(r.normal(0, 1, N), 250, 900); bed += wi * .05 * (1 + .6 * np.sin(2 * np.pi * .4 * t)) * ku([(0, 0), (31.7, 0), (32.6, 1), (34.8, .9), (36, 0)])
hk = np.convolve(np.abs(aus), np.ones(4800) / 4800, 'same'); bed *= 1 - .45 * np.clip(hk / .05, 0, 1)       # unter der Stimme leiser
ha = np.zeros(N); 
for d_, g in ((.031, .10), (.047, .07), (.071, .05)): k = int(d_ * SR); ha[k:] += g * aus[:-k]
L = aus + ha * .5 + bed; R_ = aus + ha * .5 + np.roll(bed, 420); x = np.stack([L, R_], 1); x[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]; x /= max(1, np.abs(x).max() / .95)
print('Stimme/Bett dB', round(20 * np.log10(np.sqrt((aus[aus != 0] ** 2).mean()) / np.sqrt((bed ** 2).mean())), 1))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', str(SR), 'ton/mischung.wav'], stdin=subprocess.PIPE); p.communicate(x.astype(np.float32).tobytes())
