# Ton zum ganzen Film im echten Stil, Geräusche passend zu den Bewegungen (Stimme wie ton8.py). echt/ton9.py -> ton/mischung9.wav
import json, subprocess, os, sys, numpy as np
from scipy.signal import butter, sosfilt
from PIL import ImageFont
MUSIK = float(os.environ.get('MUSIK', 0))       # Anteil der Melodie, 0 = ohne
SR = 48000; D = 36.0; N = int(D * SR); r = np.random.default_rng(7); os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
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
# ---------- Geräusche ----------
t = np.arange(N) / SR; bed = np.zeros(N); f_ = lambda x, a, b=None: sosfilt(butter(2, [a, b] if b else a, 'band' if b else 'low', fs=SR, output='sos'), x); ku = lambda P_: np.interp(t, *zip(*P_))
rau = r.normal(0, 1, N); dr = sum(a * np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * .07 * t * k)) for k, (f, a) in enumerate(((43.65, 1), (65.4, .55), (87.3, .35), (103.8, .16), (130.8, .10)), 1)); gr = f_(rau, 60, 240)
bed += dr * .050 * ku([(0, .5), (2.3, .9), (4.7, .55), (8.8, .8), (15.4, .5), (19.8, .8), (20.8, 1.2), (24.8, 1.3), (25.2, .8), (31.8, 1.), (34, 1.1), (36, 0)]); bed += gr * .05 * ku([(0, .6), (8, .5), (21, 1), (25, .6), (36, 0)])
gl = sum(np.sin(2 * np.pi * f * t + p) * (1 + .4 * np.sin(2 * np.pi * v * t)) for f, p, v in ((523.25, 0, .31), (784, 1, .23), (1046.5, 2, .41), (1244.5, 3, .19))); bed += gl * .0050 * ku([(0, .9), (4.6, 1), (4.8, .15), (8.8, .15), (9.2, 1.2), (10.7, 1), (10.9, .1), (19.8, .1), (20.1, 1.3), (24.9, 1.3), (25.2, .6), (27.3, .4), (31.8, .3), (32.4, 1.2), (34.5, 1), (36, 0)])
def rein(a, x, g=1.): i = int(a * SR); n = min(len(x), N - i); bed[i:i + n] += g * x[:n]
def klick(h=2600, d=.012): n = int(d * SR); return np.exp(-np.arange(n) / (n * .18)) * np.sin(2 * np.pi * h * np.arange(n) / SR) * r.uniform(.6, 1)
ra = ku([(0, 0), (.8, 0), (1.0, 7), (4.6, 12), (4.7, 0), (9.6, 0), (9.8, 6), (10.7, 6), (10.8, 0), (19.6, 0), (19.8, 9), (20.8, 9), (22.8, 26), (24.9, 30), (25.0, 14), (26.65, 16), (26.72, 0), (33.08, 0), (33.12, 9), (33.3, 14), (33.85, 48), (34.8, 60), (35.5, 40), (35.95, 0), (36, 0)])       # Geigerzähler, Klicks je Sekunde
for i in np.where(r.random(N) < ra / SR)[0]: rein(i / SR, klick(r.uniform(1900, 3300)), .085)
def schalter(a): n = int(.05 * SR); rein(a, f_(r.normal(0, 1, n), 900, 5200) * np.exp(-np.arange(n) / 260), .55); rein(a + .055, f_(r.normal(0, 1, n), 500, 3000) * np.exp(-np.arange(n) / 420), .35); n = int(.7 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * 52 * k * (1 + .5 * np.exp(-k * 18))) * np.exp(-k * 6), .34)
def bumm(a, g=.5, f0=46): n = int(1.3 * SR); k = np.arange(n) / SR; rein(a, np.sin(2 * np.pi * f0 * k + 7 * np.exp(-k * 16)) * np.exp(-k * 4.2) + .5 * f_(r.normal(0, 1, n), 80, 900) * np.exp(-k * 20), g)
def wisch(a, d=.5, g=.10): n = int(d * SR); k = np.linspace(0, 1, n); rein(a - d * .6, f_(r.normal(0, 1, n), 300, 2600) * np.sin(np.pi * k) ** 2 * k, g)

def K_(d): n = int(d * SR); return n, np.arange(n) / SR
def glocke(a, f0, g, ab=6.): n, k = K_(.9); rein(a, (np.sin(2 * np.pi * f0 * k) + .45 * np.sin(2 * np.pi * f0 * 2.01 * k) + .2 * np.sin(2 * np.pi * f0 * 3.02 * k)) * np.exp(-k * ab), g)
def holz(a, f0=420, g=.2, ab=45): n, k = K_(.22); rein(a, (np.sin(2 * np.pi * f0 * k * (1 + .25 * np.exp(-k * 60))) + .4 * f_(r.normal(0, 1, n), 600, 3200)) * np.exp(-k * ab), g)
def tritt(a, g=.12): n, k = K_(.16); rein(a, f_(r.normal(0, 1, n), 90, 900) * np.exp(-k * 38), g * 2.2); rein(a + .045, f_(r.normal(0, 1, n), 400, 2200) * np.exp(-k * 60), g * .6)
def surren(a, d, g): n, k = K_(d); fl = np.where(k < .22, np.array([.3, 1, .2, 1, .5, 1])[np.minimum(5, (k * 26).astype(int))], np.exp(-(k - .22) * 4)); rein(a, np.tanh(3 * np.sin(2 * np.pi * 100 * k)) * fl * .10 + f_(r.normal(0, 1, n), 3000, 9000) * fl * .08, g)
def strich(a, g=.05): n, k = K_(.26); rein(a, f_(r.normal(0, 1, n), 2000, 6500) * np.sin(np.pi * k / .26) ** 2, g)
def grollen(a, d, g, f0=38): n, k = K_(d); u = k / d; rein(a, (np.sin(2 * np.pi * f0 * k + 5 * np.sin(2 * np.pi * 7 * k)) + .7 * f_(r.normal(0, 1, n), 40, 260)) * u ** 2 * np.minimum(1, (1 - u) * 14), g)
# Uhrticken als Spannungsfaden; setzt aus, wenn das Radium kommt
for j in range(72):
    a = j * .5
    if 20.7 < a < 25.0 or a > 33.0 or 13.8 < a < 15.9: continue
    n, k = K_(.05); rein(a, np.sin(2 * np.pi * (2100 if j % 2 else 1650) * k) * np.exp(-k * 120) + .5 * f_(r.normal(0, 1, n), 2500, 7000) * np.exp(-k * 160), .10 if a < 25 else .13)
# 1 Straße
schalter(.78); surren(.78, .7, .45); [glocke(.88 + j * .07, 523.25 * 2 ** (q / 12), .035) for j, q in enumerate((0, 5, 8, 12, 17, 20) if MUSIK else (0, 7, 12, 16, 19, 24))]; grollen(2.4, 1.5, .34); wisch(3.86, .5, .16)
n, k = K_(.8); rein(3.86, sum(np.sin(2 * np.pi * f0 * k) for f0 in (2317, 3480, 5210)) * np.exp(-k * 6), .028); bumm(3.93, .62, 44)
# 2 Fabrik
n, k = K_(.75); rein(4.84, (np.sin(2 * np.pi * 587 * k) + np.sin(2 * np.pi * 740 * k) + .5 * f_(r.normal(0, 1, n), 800, 3000)) * np.minimum(1, k * 14) * np.exp(-np.maximum(0, k - .5) * 16), .032)
wisch(6.2, .5, .10)
# 3 Werkstatt
glocke(7.78, 1568, .05, 7); glocke(7.86, 2093, .04, 7); n, k = K_(.2); rein(8.72, np.sin(2 * np.pi * (300 + 900 * k / .2) * k) * np.exp(-k * 22), .10)
schalter(9.38); [glocke(9.68 + j * .045, (622.25 if MUSIK else 659.25) * 2 ** (q / 12), .030) for j, q in enumerate((0, 5, 9, 12, 17, 21, 24, 29, 33) if MUSIK else (0, 3, 7, 10, 12, 15, 19, 22, 24, 27))]; bumm(9.72, .22, 55)
def stoff(a, d=.35, g=.05): n, k = K_(d); rein(a, f_(r.normal(0, 1, n), 700, 4200) * np.sin(np.pi * k / d) ** 1.5 * (.6 + .4 * f_(r.normal(0, 1, n), 5, 30) * 8), g)
def atem(a, d=.38, g=.10): n, k = K_(d); u = k / d; e = u ** .7 * (1 - u) ** .35; x = r.normal(0, 1, n); rein(a, (f_(x, 900, 1900) + .6 * f_(x, 2400, 4200)) * e, g)
HAMMER = 28.85 + .52       # Schläge laut rollen.h_richter bei 0,52 und 0,74
# 4 Pinsel in den Mund (Bild ab 10,85)
wisch(10.86, .35, .06); [strich(q, .035) for q in (11.05, 11.45, 11.9)]; wisch(12.18, .4, .06); stoff(12.55, .4, .05)
n, k = K_(.26); rein(13.17, np.sin(2 * np.pi * (520 - 260 * k / .26) * k) * np.sin(np.pi * k / .26), .06); glocke(13.24, 2349, .06, 6); glocke(13.32, 3136, .04, 6)
# Akkord: alle im selben Takt, die Uhr rast
wisch(13.82, .5, .13)
for a in (13.97, 14.83):
    for d_, f0 in ((0, 520), (.10, 700), (.24, 420), (.43, 560), (.55, 480)): holz(a + d_, f0, .12)
    strich(a + .3, .05); strich(a + .5, .05)
a = 13.82
while a < 15.44: rein(a, klick(2500, .012), .10); a += .115 - .045 * (a - 13.82) / 1.6
glocke(15.30, 1318, .05, 5); wisch(15.50, .5, .15)
# 6 Chefs
for a in (16.0, 16.12): glocke(a, 3300, .012, 18)
grollen(16.55, .85, .46, 42); bumm(16.98, .62, 60); holz(16.98, 180, .5, 22); n, k = K_(1.0); rein(17.2, sum(np.sin(2 * np.pi * f0 * k) for f0 in (65.4, 92.5, 98.0)) * np.sin(np.pi * k) ** 1.5, .10)
wisch(17.80, .5, .14)
# 7 Zähne (17,79): malen, dann Licht aus bei 19,46
for a in (17.95, 18.25, 18.52, 18.80, 19.05): strich(a, .055)
schalter(19.46); surren(19.60, .6, .30); [glocke(19.62 + j * .05, (830.61 if MUSIK else 783.99) * 2 ** (q / 12), .036) for j, q in enumerate((0, 4, 7, 12, 16, 19))]; bumm(19.52, .24, 52)
# 8 Radium (20,70): das Glas dreht sich, bei 21,98 steht das Schild richtig
bumm(20.74, .55, 40); grollen(20.95, 1.02, .32, 36); bumm(21.99, .60, 46); n, k = K_(1.0); rein(20.95, f_(r.normal(0, 1, n), 1800, 5200) * np.sin(np.pi * k) ** 1.2 * (.6 + .4 * np.sin(2 * np.pi * 9 * k)), .035)       # Glas schleift auf Holz
for a, g in ((21.98, .05), (22.45, .03)):
    for f0 in (2640, 4180, 6350): n, k = K_(.7); rein(a, np.sin(2 * np.pi * f0 * k) * np.exp(-k * 9), g * .5)       # Glas klingt
# 9 Knochen leuchten auf (22,85 bis 24,95)
wisch(22.86, .45, .12); stoff(22.9, .35, .05)
for j in range(12): holz(23.08 + j * .098, 940 - j * 42, .07, 60)
[glocke(23.10 + j * .10, 392 * 2 ** (q / 12), .026) for j, q in enumerate((0, 1, 6, 7, 12, 13, 18, 19, 24, 25))]
for a in np.arange(23.40, 24.9, .72):
    for dt, g in ((0, .36), (.23, .24)): n, k = K_(.3); rein(a + dt, np.sin(2 * np.pi * 48 * k + 3 * np.exp(-k * 30)) * np.exp(-k * 14), g)
# 10 Blei (24,95): Zange, dann schwerer Deckel bei 26,71
def metall_(a, g, fs=(210, 337, 523), ab=5): [rein(a, np.sin(2 * np.pi * f0 * K_(1.3)[1]) * np.exp(-K_(1.3)[1] * ab), g) for f0 in fs]
wisch(24.97, .45, .13); metall_(25.12, .018, (1870, 2930, 4410), 16); metall_(25.72, .014, (1990, 3120, 4700), 18); stoff(25.3, .4, .05); wisch(26.36, .35, .09); stoff(26.40, .28, .07); bumm(26.71, .78, 40); metall_(26.71, .085); metall_(26.86, .03, (240, 371, 560), 9); holz(26.71, 150, .5, 24)
# 11 Gericht (27,35): Schritte, Stöcke, Hammer
for j, (v_, g) in enumerate(((0, .13), (.13, .09), (.21, .10), (.36, .07), (.47, .08))):
    a = 27.38 + v_
    while a < 28.80: tritt(a, g); j in (1, 4) and holz(a + .20, 260, .07, 50); a += .66
n, k = K_(2.2); rein(27.40, sum(np.sin(2 * np.pi * f0 * k + .6 * np.sin(2 * np.pi * 5 * k)) for f0 in (130.8, 155.6, 196.0)) * (k / 2.2) * np.minimum(1, (2.2 - k) * 5), .034); wisch(28.87, .45, .11)
for q in (HAMMER, HAMMER + .015): holz(q, 330, .75, 26)
bumm(HAMMER, .55, 74); holz(HAMMER + .22, 320, .5, 28); bumm(HAMMER + .22, .28, 78)
# 12 Zahlen (29,90): Geld wird geschoben, die Schatten wachsen, das Schild fällt
wisch(29.92, .45, .10); grollen(29.95, .85, .40, 40); stoff(30.22, .50, .11); stoff(30.55, .42, .09); holz(31.08, 260, .30, 34); metall_(31.08, .030, (880, 1390, 2210), 12); holz(31.50, 210, .85, 20); bumm(31.50, .50, 70); metall_(31.50, .075, (760, 1240, 1985, 3170), 6); metall_(31.62, .04, (790, 1275, 2030), 9); metall_(31.70, .022, (800, 1290, 2060), 12)
# 13 Friedhof (31,80), Messgerät ab 33,10
wi = f_(r.normal(0, 1, N), 250, 900); bed += wi * .05 * (1 + .6 * np.sin(2 * np.pi * .4 * t)) * ku([(0, .5), (2.4, .5), (4.6, 0), (31.7, 0), (32.4, 1), (34.8, .9), (36, .3)]); bumm(32.28, .30, 50)
for a in np.arange(31.95, 33.1, .62):
    for q in range(3): n, k = K_(.04); rein(a + q * .055, np.sin(2 * np.pi * 4300 * k) * np.sin(np.pi * k / .04), .010)       # Grillen
stoff(33.10, .35, .06); klickl = holz(33.12, 620, .10, 50); grollen(33.15, 1.1, .34, 38); bumm(34.25, .40, 44)
# ---------- passend zu den Bewegungen der ersten Szenen ----------
stoff(1.28, .42, .06); stoff(1.50, .42, .05); stoff(2.25, .5, .04); atem(3.12, .34, .16); stoff(3.18, .22, .09); atem(3.95, .5, .05); atem(4.35, .4, .05)
for a, b in ((.10, .70), (.95, 1.65), (2.05, 3.00), (3.25, 4.15)):
    for j in range(int((b - a) * 5.8)): strich(4.75 + a + j / 5.8, .030 if a < 2 else .060)
stoff(4.75 + 4.5, .4, .04); stoff(16.30, .30, .07); wisch(16.92, .32, .07); stoff(16.80, .35, .06); wisch(17.45, .3, .05); holz(15.62, 300, .06, 60); holz(16.0, 330, .05, 60)
hk = np.convolve(np.abs(aus), np.ones(4800) / 4800, 'same'); bed *= 1 - .45 * np.clip(hk / .05, 0, 1)       # unter der Stimme leiser
ha = np.zeros(N); 
for d_, g in ((.031, .10), (.047, .07), (.071, .05)): k = int(d_ * SR); ha[k:] += g * aus[:-k]
L = aus + ha * .5 + bed; R_ = aus + ha * .5 + np.roll(bed, 420); x = np.stack([L, R_], 1)
if MUSIK:       # leise Melodie: unter der Stimme zurück, in den Pausen und am Ende etwas vor
    sys.path.insert(0, 'echt'); from melodie import melodie; me = melodie(N, SR); hk2 = np.convolve(np.abs(aus), np.ones(int(.35 * SR)) / int(.35 * SR), 'same'); me *= (MUSIK * (1 - .38 * np.clip(hk2 / .04, 0, 1)) * ku([(0, 1), (33.6, 1), (34.2, 1.25), (36, 1.25)]))[:, None]; x += me; me.astype(np.float32).tofile('/tmp/claude-0/s/943395051818/scratchpad/b3d/melodie.f32'); print('Stimme/Melodie dB', round(20 * np.log10(np.sqrt((aus[aus != 0] ** 2).mean()) / np.sqrt((me[aus != 0] ** 2).mean())), 1))
x[-int(.06 * SR):] *= np.linspace(1, 0, int(.06 * SR))[:, None]; x /= max(1, np.abs(x).max() / .95)
print('Stimme/Bett dB', round(20 * np.log10(np.sqrt((aus[aus != 0] ** 2).mean()) / np.sqrt((bed ** 2).mean())), 1))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', str(SR), 'ton/mischung9' + ('m' if MUSIK else '') + '.wav'], stdin=subprocess.PIPE); p.communicate(x.astype(np.float32).tobytes())
