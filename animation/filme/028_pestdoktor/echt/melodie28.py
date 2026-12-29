# Eigene leise Melodie zum Pestdoktor: alte Laute, dumpfe Trommel, tiefe Gamben, in e-phrygisch. melodie(N, SR, Szenenanfänge, Szenenenden) -> Stereo
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
N_ = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11); hz = lambda m: 440 * 2 ** ((m - 69) / 12); ton = lambda s: N_[s[:-1]] + 12 * (int(s[-1]) + 1)
def melodie(N, SR, S, E, seed=5):
    r = np.random.default_rng(seed); L = {k: np.zeros((N, 2)) for k in ('laute', 'gambe', 'trom', 'glas')}; tief = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output='sos'), x)
    def hin(k, a, x, g, pan=0.):
        i = int(a * SR); n = min(len(x), N - i)
        if n > 0 and i >= 0: L[k][i:i + n, 0] += x[:n] * g * np.cos((pan + 1) * np.pi / 4); L[k][i:i + n, 1] += x[:n] * g * np.sin((pan + 1) * np.pi / 4)
    def laute(a, s, g=1., l=2.2):       # gezupfte Saite: Rauschstoß in einer Verzögerungsschleife
        f = hz(ton(s)); n = int(l * SR); d = SR / f - .5; m = int(d); u = d - m; x = np.zeros(n); x[:m] = tief(r.uniform(-1, 1, m), 3200); q = .9965 if f < 200 else .994; b = np.zeros(m + 3); b[0] = 1; b[m] = -q * .5 * (1 - u); b[m + 1] = -q * .5; b[m + 2] = -q * .5 * u; y = lfilter([1.], b, x); y = y / (np.abs(y).max() + 1e-9) * np.clip((l - np.arange(n) / SR) / .3, 0, 1); hin('laute', a + r.uniform(-.006, .006), y, g, .30 * np.sin(ton(s) * .7))
    def gambe(a, b, A, g0, g1, hell=560):
        n = int((b - a + .8) * SR); k = np.arange(n) / SR; u = np.clip(k / (b - a), 0, 1); e = (g0 + (g1 - g0) * u) * np.clip(k / .55, 0, 1) * np.clip((b - a + .8 - k) / .8, 0, 1)
        for j, s in enumerate(A):
            for v, p in ((-5, -.6), (4, .6)): f = hz(ton(s)) * 2 ** (v / 1200); ph = 2 * np.pi * np.cumsum(f * (1 + .003 * np.sin(2 * np.pi * (4.4 + .3 * j) * k + r.uniform(0, 6)))) / SR + r.uniform(0, 6); hin('gambe', a, tief(sum(np.sin(ph * q) / q for q in range(1, 10)), hell) * e, .4, p)
    def trom(a, g=1.): n = int(.7 * SR); k = np.arange(n) / SR; hin('trom', a, (np.sin(2 * np.pi * (62 + 40 * np.exp(-k * 30)) * k) * np.exp(-k * 9) + .15 * tief(r.normal(0, 1, n), 900) * np.exp(-k * 40)) * np.minimum(1, k * 600), g)
    def glas(a, s, g=1.): f = hz(ton(s)); n = int(2.6 * SR); k = np.arange(n) / SR; hin('glas', a, sum(h * np.sin(2 * np.pi * f * q * k) * np.exp(-k * d) for q, h, d in ((1, 1, 1.8), (2.76, .25, 4.), (5.4, .08, 9.))) * np.minimum(1, k * 300), g, -.25)
    def reihe(a, T_, W, g=1.): [laute(a + s * T_, n, q * g) for s, n, q in W]
    # Klopfen: nur ein tiefer Ton, dann das Thema
    a = S['klopf']; gambe(a + .9, a + 3.0, ('E2', 'B2'), .2, .9); laute(a + 2.23, 'E2', 1., 2.5); laute(a + 2.23, 'E3', .6)
    T_ = .46; TH = [(0, 'E4', .9), (1, 'F4', .7), (1.5, 'E4', .6), (2, 'D4', .8), (3, 'E4', .9), (4, 'B3', .8), (5, 'C4', .7), (6, 'B3', .9)]       # Thema: kreist eng um den Halbton E–F
    a = S['rom']; reihe(a + .10, T_, TH); [laute(a + .10 + i * 1.38, n, .8, 2.6) for i, n in enumerate(('E2', 'A2', 'G2'))]; [trom(a + .10 + i * 1.38, .8) for i in range(3)]; gambe(a, S['doktor'], ('E2', 'B2', 'G3'), .25, .6)
    a = S['doktor']; [trom(a + .49 + i * .64, .9) for i in range(4)]; reihe(a + .17, .32, [(0, 'E3', .8), (1, 'G3', .7), (2, 'B3', .8), (3, 'E4', 1.), (3.6, 'F4', 1.), (5, 'E4', .8), (6, 'C4', .7), (7, 'B3', .7)]); laute(a + 1.31, 'C2', 1., 2.6); gambe(a + .3, E['doktor'], ('C2', 'G2', 'E3'), .3, .8)
    a = S['schnabel']; reihe(a + .10, .345, [(0, 'A3', .8), (1, 'C4', .7), (2, 'E4', .8), (3, 'A4', .8), (4, 'G4', .7), (5, 'E4', .7), (6, 'F4', .7)], .85); laute(a + .10, 'A2', .8, 2.4); [glas(a + .95 + i * .26, n, .8) for i, n in enumerate(('E6', 'A6', 'C7', 'B6'))]
    a = S['gestank']; gambe(a, E['gestank'] - .3, ('F2', 'C3', 'B3'), .3, 1.1, 480); [laute(a + .12 + i * .60, n, .8) for i, n in enumerate(('F3', 'E3', 'F3', 'E3'))]; trom(a + 1.95, 1.1)
    a = S['atmen']; gambe(a + .1, E['atmen'] - .1, ('E2', 'F3'), .5, .4, 380); laute(a + 1.25, 'E2', .6)
    a = S['stock']; reihe(a + .08, .375, [(0, 'E4', .7), (.5, 'F4', .7), (2, 'D4', .7), (2.5, 'E4', .7), (4.2, 'B3', .8), (5, 'C4', .8), (5.92, 'A3', .9), (6.9, 'A3', .7)], .95); [laute(a + .08 + i * 1.12, n, .7) for i, n in enumerate(('A2', 'G2', 'F2'))]
    a = S['ratte']; [trom(a + .30 + i * .64, .9) for i in range(5)]; reihe(a + .10, .32, [(0, 'E3', .8), (1, 'E3', .5), (2, 'F3', .8), (3, 'E3', .6), (4, 'G3', .8), (5, 'F3', .7), (6, 'A3', .8), (7, 'Bb3', .9), (8, 'B3', .9)]); gambe(a + 1.2, a + 3.2, ('E2', 'Bb2', 'F3'), .3, 1.3, 700); laute(a + 3.01, 'E2', 1.1, 2.6); trom(a + 3.01, 1.3)
    a = S['floh']; [laute(a + .05 + i * .145, n, .55, .8) for i, n in enumerate(('E5', 'F5', 'E5', 'F5', 'G5', 'F5', 'E5', 'F5', 'E5', 'D5', 'E5'))]; laute(a + .36, 'E2', .7)
    a = S['spaeter']; [laute(a + .10 + i * .16, n, .60 + .02 * i, 1.4) for i, n in enumerate(('E3', 'G3', 'B3', 'E4', 'G4', 'B4', 'E5', 'D5', 'B4', 'G4'))]; glas(a + 1.70, 'E6', 1.); glas(a + 1.72, 'B5', .7); gambe(a + .1, E['spaeter'], ('E2', 'B2'), .3, .6)
    a = S['mantel']; [trom(a + .18 + i * .64, 1.) for i in range(2)]; reihe(a + .10, .26, [(0, 'A3', .9), (1, 'C4', .8), (2, 'E4', .9), (3, 'F4', .9)]); laute(a + .10, 'A2', .9)
    a = S['wachs']; reihe(a + .06, .32, [(0, 'E4', .9), (1, 'D4', .7), (2, 'C4', .8), (3, 'B3', .8), (5.12, 'C5', 1.), (6.8, 'B4', .8), (7.3, 'A4', .7), (7.8, 'G4', .7), (8.3, 'F4', .7), (8.8, 'E4', .8)]); [laute(a + .06 + i * 1.28, n, .8) for i, n in enumerate(('A2', 'F2', 'E2'))]; gambe(a, E['wachs'], ('A2', 'E3', 'C4'), .3, .5)
    a = S['geht']; reihe(a + .05, .32, [(0, 'E4', .9), (2, 'F4', .7), (3, 'E4', .6), (4, 'D4', .8), (6, 'E4', .9), (7.6, 'B3', .9), (9, 'C4', .7), (10, 'B3', .9)]); [trom(a + .05 + i * 1.28, .9) for i in range(3)]; [laute(a + .05 + i * 1.28, n, .8, 2.4) for i, n in enumerate(('E2', 'F2', 'E2'))]; gambe(a + .8, a + 3.4, ('E2', 'F2', 'B2'), .3, 1.1, 620)
    a = S['bitte']; gambe(a + .05, a + 2.5, ('E2', 'B2', 'F3'), .5, .7, 420); laute(a + .62, 'E3', .8); laute(a + 1.50, 'F3', .9); trom(a + .62, .8); laute(a + 2.45, 'B2', .7, 1.2)       # bleibt offen; das Klopfen am Anfang schließt den Kreis
    n = int(2.4 * SR); k = np.arange(n) / SR; H = np.stack([tief(r.normal(0, 1, n), 3400) * np.exp(-k * 2.6) * np.minimum(1, k / .02) for _ in 'LR'], 1); H /= np.sqrt((H ** 2).sum(0)); hall = lambda x: np.stack([fftconvolve(x[:, j], H[:, j])[:N] for j in (0, 1)], 1); ru = lambda x: x / np.sqrt((x ** 2).mean()); l, g, t, q = [ru(L[k]) for k in ('laute', 'gambe', 'trom', 'glas')]
    x = 1.0 * l + .42 * hall(l) + .52 * g + .20 * hall(g) + .42 * t + .16 * hall(t) + .22 * q + .25 * hall(q); x = sosfilt(butter(2, 55, 'high', fs=SR, output='sos'), x, axis=0); return x / np.sqrt((x ** 2).mean())
