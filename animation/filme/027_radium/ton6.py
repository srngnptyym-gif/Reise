# Ton zur Fassung im Hausstil. ton6.py -> ton/mischung6.wav, texte.json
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
K = """Diese:.08 Frau:.40 | leuchtet:.80^ im:1.28/ Dunkeln:1.44^ | Und:2.32 genau:2.64 das:3.04 | bringt:3.36 sie:3.68 um:3.88* | 1917:4.64* bemalen:5.76 | junge:6.16 Frauen:6.40 | in:6.76 New:6.88 Jersey:7.16/ Uhren,:7.52* | mit:8.16 Farbe,:8.32 | die:8.80 nachts:8.987/ leuchtet:9.28^ | Damit:10.32 der:10.56 Pinsel:10.693/ spitz:11.04* bleibt,:11.44 | nehmen:11.92 sie:12.16 ihn:12.32/ in:12.44 den:12.56 Mund:12.68* | Hundertmal:13.40*/ am:14.08 Tag:14.24 | Die:15.168 Chefs:15.28 sagen::15.52 | völlig:16.16 harmlos:16.52* | Also:17.36 malen:17.76 sie:18.04/ sich:18.16 zum:18.373 Spaß:18.56* | die:18.96 Zähne:19.12^ an:19.44 | Doch:20.147 in:20.28 der:20.40 Farbe:20.56/ steckt:20.96 Radium:21.28^ | Es:22.16 setzt:22.32 sich:22.52 in:22.72/ ihren:22.84 Knochen:23.12^ fest:23.52 | Die:24.20 Chemiker:24.32/ schützen:24.80 sich:25.12 | längst:25.333 mit:25.68 Blei:25.80* | Fünf:26.56 todkranke:26.88*/ Frauen:27.52 | ziehen:27.92 vor:28.24/ Gericht:28.40* | Und:29.12 die:29.28 Firma:29.467/ muss:29.72 zahlen:30.04* | Ihre:30.827 Knochen:31.08^ | strahlen:31.64^/ bis:32.0 heute:32.2"""
UT = []
for g in K.split('|'):
    w = []
    for x in g.split(): z, a = x.rsplit(':', 1); nl = a.endswith('/'); a = a.rstrip('/'); f = a[-1] if a[-1] in '*^' else ''; w.append([z, round(t_(float(a.rstrip('*^'))), 3), f, nl])
    UT.append(w)
json.dump(UT, open('ton/worte.json', 'w'), ensure_ascii=False)
json.dump(dict(schnitte=[s / SR for s in S_], versatz=VER), open('ton/schnitt.json', 'w'))
# ---------- Geräusche ----------
t = np.arange(N) / SR; bed = np.zeros(N); f_ = lambda x, a, b=None: sosfilt(butter(2, [a, b] if b else a, 'band' if b else 'low', fs=SR, output='sos'), x); ku = lambda P_: np.interp(t, *zip(*P_))
rau = r.normal(0, 1, N); dr = sum(a * np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * .07 * t * k)) for k, (f, a) in enumerate(((43.65, 1), (65.4, .55), (87.3, .35), (103.8, .16), (130.8, .10)), 1)); gr = f_(rau, 60, 240)
bed += dr * .050 * ku([(0, .5), (2.3, .9), (4.7, .55), (8.8, .8), (15.4, .5), (19.8, .8), (20.8, 1.2), (24.8, 1.3), (25.2, .8), (31.8, 1.), (34, 1.1), (36, 0)]); bed += gr * .05 * ku([(0, .6), (8, .5), (21, 1), (25, .6), (36, 0)])
gl = sum(np.sin(2 * np.pi * f * t + p) * (1 + .4 * np.sin(2 * np.pi * v * t)) for f, p, v in ((523.25, 0, .31), (784, 1, .23), (1046.5, 2, .41), (1244.5, 3, .19))); bed += gl * .0050 * ku([(0, .9), (4.6, 1), (4.8, .15), (8.8, .15), (9.2, 1.2), (10.7, 1), (10.9, .1), (19.8, .1), (20.1, 1.3), (24.9, 1.3), (25.2, .6), (27.3, .4), (31.8, .3), (32.4, 1.2), (34.5, 1), (36, 0)])
def rein(a, x, g=1.): i = int(a * SR); n = min(len(x), N - i); bed[i:i + n] += g * x[:n]
def klick(h=2600, d=.012): n = int(d * SR); return np.exp(-np.arange(n) / (n * .18)) * np.sin(2 * np.pi * h * np.arange(n) / SR) * r.uniform(.6, 1)
ra = ku([(0, 5), (2.3, 9), (4.6, 14), (4.8, 1.5), (8.7, 2), (8.9, 10), (10.7, 8), (10.9, 2), (15.4, 3), (19.7, 4), (20.0, 14), (20.8, 14), (23.8, 42), (24.9, 46), (25.1, 16), (27.3, 14), (27.5, 1.5), (31.8, 2), (32.5, 7), (33.6, 9), (34.2, 48), (35.7, 55), (35.95, 0), (36, 0)])       # Geigerzähler, Klicks je Sekunde
for i in np.where(r.random(N) < ra / SR)[0]: rein(i / SR, klick(r.uniform(1900, 3300)), .085)
def schalter(a): n = int(.05 * SR); rein(a, f_(r.normal(0, 1, n), 900, 5200) * np.exp(-np.arange(n) / 260), .55); rein(a + .055, f_(r.normal(0, 1, n), 500, 3000) * np.exp(-np.arange(n) / 420), .35); n = int(.7 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * 52 * k * (1 + .5 * np.exp(-k * 18))) * np.exp(-k * 6), .34)
schalter(8.80); schalter(19.75); schalter(4.92)
SCH = [z[1] for z in __import__('ast').literal_eval(__import__('re').search(r'FILM = (\[.*?\])\nDAUER', open('szenen6.py').read(), __import__('re').S).group(1))][1:-1]
def bumm(a, g=.5, f0=46): n = int(1.3 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * f0 * k + 7 * np.exp(-k * 16)) * np.exp(-k * 4.2) + .5 * f_(r.normal(0, 1, n), 80, 900) * np.exp(-k * 20), g)
bumm(3.46, .55, 40); bumm(16.92, .60, 62); bumm(26.66, .75, 38); bumm(29.35, .50, 88); bumm(21.2, .40, 44)
for a, f0 in ((26.66, 210), (26.67, 337), (26.68, 523)): n = int(1.6 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * f0 * k) * np.exp(-k * 4), .06)       # Blei schlägt auf
for _ in range(95): a = 30.05 + 1.65 * r.random(); n = int(.35 * SR); k = np.arange(n) / SR; f0 = r.uniform(2600, 5200); rein(a, (np.sin(2 * np.pi * f0 * k) + .6 * np.sin(2 * np.pi * f0 * 1.52 * k)) * np.exp(-k * r.uniform(14, 30)), r.uniform(.008, .028))       # Münzen
n = int(1.1 * SR); k = np.linspace(0, 1, n); rein(2.36, f_(r.normal(0, 1, n), 200, 3000) * k ** 3, .16); n = int(.7 * SR); k = np.linspace(0, 1, n); rein(33.55, f_(r.normal(0, 1, n), 300, 3500) * k ** 3, .10)       # Anlauf
def wisch(a, d=.5, g=.10): n = int(d * SR); k = np.linspace(0, 1, n); rein(a - d * .6, f_(r.normal(0, 1, n), 300, 2600) * np.sin(np.pi * k) ** 2 * k, g)
for b in SCH: wisch(b, .30, .075)
for a in np.arange(7.05, 8.5, .36): n = int(.24 * SR); rein(a, f_(r.normal(0, 1, n), 2200, 6500) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2, .035)       # Pinsel auf dem Blatt
for a, f0 in ((22.8, 36), (32.0, 38)): n = int(2.2 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * f0 * k + 6 * np.exp(-k * 9)) * np.exp(-k * 1.9), .30)
for a in np.arange(22.9, 24.9, .70):       # Herzschlag im Knochenbild
    for dt, g in ((0, .26), (.23, .17)): n = int(.3 * SR); k = np.arange(n) / SR; rein(a + dt, np.sin(2 * np.pi * 48 * k + 3 * np.exp(-k * 30)) * np.exp(-k * 14), g)
wi = f_(r.normal(0, 1, N), 250, 900); bed += wi * .05 * (1 + .6 * np.sin(2 * np.pi * .4 * t)) * ku([(0, 0), (31.7, 0), (32.6, 1), (34.8, .9), (36, 0)])
for a, g in ((.80, .30), (9.72, .30), (19.71, .22)):       # Neonröhre springt an
    n = int(.9 * SR); k = np.arange(n) / SR; fl = np.where(k < .30, np.array([.3, 1, .2, .1, 1, .5, 1, 1])[np.minimum(7, (k * 24).astype(int))], np.exp(-(k - .3) * 5)); rein(a - .04, np.tanh(3 * np.sin(2 * np.pi * 100 * k)) * fl * .10 + f_(r.normal(0, 1, n), 3000, 9000) * fl * .10, g * 1.6)
for j in range(16): a = 2.32 + j * .055; n = int(.35 * SR); k = np.arange(n) / SR; f0 = 620 * 2 ** (r.integers(0, 9) / 6); rein(a, (np.sin(2 * np.pi * f0 * k) + .4 * np.sin(2 * np.pi * f0 * 2.01 * k)) * np.exp(-k * 13), .035 + .002 * j)       # Augen gehen an
for a, g, f0 in ((3.87, .55, 52), (13.17, .30, 60), (13.89, .30, 70), (21.94, .34, 48), (23.79, .30, 52), (27.78, .34, 56), (30.94, .40, 58), (32.78, .30, 50)): bumm(a, g, f0)       # große Wörter
for j in range(34): a = 30.95 + .95 * (j / 34) ** .62; rein(a, klick(1500 + 700 * (j % 2), .02), .16)       # Zeiger rasen rückwärts
n = int(.22 * SR); k = np.arange(n) / SR; rein(31.72, f_(r.normal(0, 1, n), 60, 500) * np.exp(-k * 26), .5)       # der Hut fällt
for j in range(12): a = 35.05 + .20 + j * .05; rein(a, np.sin(2 * np.pi * (900 - 40 * j) * np.arange(int(.12 * SR)) / SR) * np.exp(-np.arange(int(.12 * SR)) / SR * 40), .03)       # Augen gehen aus
hk = np.convolve(np.abs(aus), np.ones(4800) / 4800, 'same'); bed *= 1 - .45 * np.clip(hk / .05, 0, 1)       # unter der Stimme leiser
ha = np.zeros(N); 
for d_, g in ((.031, .10), (.047, .07), (.071, .05)): k = int(d_ * SR); ha[k:] += g * aus[:-k]
L = aus + ha * .5 + bed; R_ = aus + ha * .5 + np.roll(bed, 420); x = np.stack([L, R_], 1); x[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]; x /= max(1, np.abs(x).max() / .95)
print('Stimme/Bett dB', round(20 * np.log10(np.sqrt((aus[aus != 0] ** 2).mean()) / np.sqrt((bed ** 2).mean())), 1))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', str(SR), 'ton/mischung6.wav'], stdin=subprocess.PIPE); p.communicate(x.astype(np.float32).tobytes())
