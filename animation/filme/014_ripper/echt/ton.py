# Geräusche der Probe, selbst erzeugt (keine Stimme, keine Musik): Nacht, ferne Glocke, Schritte auf nassem Stein, Stoff, der Schatten. ton.py <Ziel.wav>
import numpy as np, sys
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; D = 5.0; N = int(D * SR); r = np.random.default_rng(14); t = np.arange(N) / SR; aus = np.zeros(N); hall = np.zeros(N)
f_ = lambda x, a, b=None: sosfilt(butter(2, [a, b] if b else a, 'band' if b else 'low', fs=SR, output='sos'), x)
K = lambda d: (int(d * SR), np.arange(int(d * SR)) / SR)
def rein(a, x, g, h=.5): i = int(a * SR); n = min(len(x), N - i); aus[i:i + n] += g * x[:n]; hall[i:i + n] += g * h * x[:n]
def schritt(a, g):       # Ledersohle auf nassem Kopfstein: harter Absatz, dann die Sohle
    n, k = K(.20); rein(a, np.sin(2 * np.pi * 145 * k * (1 + .5 * np.exp(-k * 70))) * np.exp(-k * 42) + .55 * f_(r.normal(0, 1, n), 900, 3800) * np.exp(-k * 95), g, .9); rein(a + .075, f_(r.normal(0, 1, n), 500, 2600) * np.exp(-k * 55), g * .45, .7)
def stoff(a, d, g): n, k = K(d); rein(a, f_(r.normal(0, 1, n), 700, 4000) * np.sin(np.pi * k / d) ** 1.6, g, .3)
aus += f_(r.normal(0, 1, N), 70, 320) * .055 * (1 + .25 * np.sin(2 * np.pi * .3 * t)); aus += sum(a * np.sin(2 * np.pi * f * t) for f, a in ((41.2, .045), (61.7, .025), (82.4, .012))) * np.interp(t, [0, .4, 3.3, 4.3, 5], [.3, 1, 1, 2.6, 2.2])
for a, g in ((.02, .16), (.58, .22), (1.16, .27), (1.74, .30), (2.40, .13)): schritt(a, g)
n, k = K(4.6); rein(.25, sum(a * np.sin(2 * np.pi * f * k) * np.exp(-k * z) for f, a, z in ((164.8, 1, .8), (329.6, .5, 1.1), (392.0, .45, 1.3), (493.9, .3, 1.6), (659.3, .22, 2.2))) * np.minimum(1, k * 90), .034, 1.)       # ferne Turmglocke
stoff(1.95, .55, .035); stoff(2.55, .22, .045); n, k = K(.09); rein(2.60, f_(r.normal(0, 1, n), 300, 1500) * np.exp(-k * 50), .12); stoff(2.80, .45, .05); stoff(3.35, .75, .05)
n, k = K(1.55); u = k / 1.55; rein(3.35, (np.sin(2 * np.pi * (34 + 10 * u) * k) + .5 * f_(r.normal(0, 1, n), 50, 240)) * u ** 1.6 * np.minimum(1, (1 - u) * 9), .30)       # der Schatten richtet sich auf
n, k = K(.9); rein(4.28, np.sin(2 * np.pi * 39 * k + 5 * np.exp(-k * 14)) * np.exp(-k * 3.6), .34); n, k = K(.7); rein(4.05, sum(np.sin(2 * np.pi * f * k * (1 + .004 * np.sin(2 * np.pi * 6 * k))) for f in (622, 659, 698)) * np.sin(np.pi * k / .7) ** 2, .010, 1.)
i = np.arange(int(1.6 * SR)); imp = r.normal(0, 1, len(i)) * np.exp(-i / SR * 4.2); imp = f_(imp, 200, 3600); imp[:int(.018 * SR)] = 0; imp /= np.sqrt((imp ** 2).sum()); M = 1 << 19; ha = np.fft.irfft(np.fft.rfft(hall, M) * np.fft.rfft(imp, M), M)[:N]       # Hall der engen Gasse
x = aus + .55 * ha; x *= np.interp(t, [0, .02, 4.75, 5], [0, 1, 1, 0]); x = np.tanh(x * 1.3) ; x *= .50 / np.abs(x).max(); wavfile.write(sys.argv[1], SR, (x * 32767).astype(np.int16)); print('Ton', D, 's, Spitze', round(20 * np.log10(np.abs(x).max()), 1), 'dB')
