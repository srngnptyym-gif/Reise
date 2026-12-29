# Eigene leise Melodie zum Film: düsterer Spieluhr-Walzer in d-Moll, Filzklavier, Streicher. melodie(N, SR, Szenenanfänge) -> Stereo
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
N_ = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11); hz = lambda m: 440 * 2 ** ((m - 69) / 12); ton = lambda s: N_[s[:-1]] + 12 * (int(s[-1]) + 1)
def melodie(N, SR, S, lampen, seed=8):
    r = np.random.default_rng(seed); L = {k: np.zeros((N, 2)) for k in ('uhr', 'klav', 'str')}; tief = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output='sos'), x)
    def hin(k, a, x, g, pan=0.):
        i = int(a * SR); n = min(len(x), N - i)
        if n > 0 and i >= 0: L[k][i:i + n, 0] += x[:n] * g * np.cos((pan + 1) * np.pi / 4); L[k][i:i + n, 1] += x[:n] * g * np.sin((pan + 1) * np.pi / 4)
    def uhr(a, s, g=1., verst=0., ab=2.0):
        f = hz(ton(s)) * 2 ** (verst / 1200); n = int(2.8 * SR); k = np.arange(n) / SR; x = np.zeros(n)
        for q, h, d in ((1, 1., 1.), (2.0, .26, 1.6), (3.01, .10, 2.6), (5.42, .13, 7.), (8.9, .04, 16.)):
            if f * q < 15000: x += h * np.sin(2 * np.pi * f * q * k + r.uniform(0, 6)) * np.exp(-k * ab * d)
        x += .08 * tief(r.normal(0, 1, n), 4800) * np.exp(-k * 420); x *= np.minimum(1, k / .0018); hin('uhr', a + r.uniform(-.008, .008), x, g, .28 * np.sin(ton(s) * .9))
    def klav(a, s, g=1., l=2.0):
        f = hz(ton(s)); n = int((l + .5) * SR); k = np.arange(n) / SR; x = np.zeros(n)
        for q in range(1, 8):
            fq = f * q * np.sqrt(1 + .0004 * q * q)
            for v in (-.6, .6): x += .5 / q ** 1.75 * np.sin(2 * np.pi * (fq + v * .35) * k + r.uniform(0, 6)) * np.exp(-k * (.9 + .55 * q))
        x += .05 * tief(r.normal(0, 1, n), 700) * np.exp(-k * 60); x *= np.minimum(1, k / .012) * np.clip((l + .5 - k) / .5, 0, 1); hin('klav', a + r.uniform(-.008, .008), x, g, -.2 + .008 * (ton(s) - 50))
    def streich(a, b, A, g0, g1, hell=700):
        n = int((b - a + .9) * SR); k = np.arange(n) / SR; u = np.clip(k / (b - a), 0, 1); e = (g0 + (g1 - g0) * u) * np.clip(k / .7, 0, 1) * np.clip((b - a + .9 - k) / .9, 0, 1)
        for j, s in enumerate(A):
            for v, p in ((-5, -.7), (0, 0), (6, .7)): f = hz(ton(s)) * 2 ** (v / 1200); ph = 2 * np.pi * np.cumsum(f * (1 + .0025 * np.sin(2 * np.pi * (4.6 + .3 * j) * k + r.uniform(0, 6)))) / SR + r.uniform(0, 6); x = sum(np.sin(ph * q) / q for q in range(1, 9)); hin('str', a, tief(x, hell) * e, .33, p)
    def walzer(a, takte, T, g=1., mel=True):       # takte: (Bass, Akkord, Akkord, [Melodie je Achtel])
        for b, (ba, c1, c2, M) in enumerate(takte):
            t = a + b * 3 * T; klav(t, ba, .85 * g); klav(t + T, c1, .42 * g, 1.2); klav(t + T, c2, .36 * g, 1.2); klav(t + 2 * T, c1, .34 * g, 1.); klav(t + 2 * T, c2, .30 * g, 1.)
            if mel: [uhr(t + s * T, n, q * g) for s, n, q in M]
    D_ = ('D2', 'F3', 'A3'); G_ = ('G2', 'D3', 'Bb3'); A_ = ('A2', 'E3', 'Db4'); B_ = ('Bb2', 'D3', 'F3')
    # ---- Gasse: das Thema zum ersten Mal, allein
    a = S['gasse']; walzer(a + .05, [(*D_, [(0, 'D5', .9), (1, 'A5', .8), (2, 'F5', .9)]), (*A_, [(0, 'E5', .9), (1.5, 'Db5', .7), (2, 'E5', .8)]), (*D_, [(0, 'A5', 1.), (2, 'Bb5', .6)])], .48, .9)
    # ---- Laternen: mit jedem Licht fällt ein Ton
    a = S['lampen']; streich(a, a + 2.4, ('D3', 'A3'), .2, .7); [uhr(t, n, 1.05, 0, 1.4) for t, n in zip(lampen, ('A5', 'G5', 'F5', 'E5', 'Db5'))]; [klav(t, n, .6, 2.) for t, n in zip(lampen, ('D3', 'C3', 'Bb2', 'A2', 'A1'))]; streich(lampen[-1], S['wache'] - .3, ('A2', 'E3', 'Bb3'), .7, .3, 520)
    # ---- Polizei: Schritte im Bass
    a = S['wache']; [klav(a + .10 + i * .58, n, .8 if i % 2 == 0 else .5, 1.) for i, n in enumerate(('D2', 'A2', 'D2', 'Bb2', 'A2', 'Ab2'))]; streich(a + 1., S['brief'] - .2, ('D3', 'F3', 'B3'), .15, .8, 620)
    # ---- Brief
    a = S['brief']; klav(a + .50, 'D2', .9, 2.6); klav(a + .50, 'A2', .5, 2.6); uhr(a + .95, 'A5', .7); uhr(a + 1.45, 'Bb5', .75); uhr(a + 1.95, 'A5', .7); uhr(a + 2.45, 'E5', .6)
    # ---- Er spricht: tief und verstimmt
    a = S['spricht']; streich(S['boss'], a + 3.1, ('D2', 'A2', 'Eb3'), .35, .95, 480); [uhr(a + t, n, .5, v) for t, n, v in ((1.35, 'Ab5', -18), (2.55, 'D5', 14), (4.75, 'Db5', -22))]; streich(a + 3.1, S['name'], ('D2', 'Ab2', 'F3'), .8, .5, 520); a = S['name']; klav(a + .05, 'D2', 1., 2.2); klav(a + .05, 'D3', .5, 2.2); [uhr(a + .1 + i * .26, n, .65) for i, n in enumerate(('D5', 'F5', 'Ab5', 'D6'))]
    # ---- Zeitungen: der Walzer läuft los
    a = S['zeitung']; walzer(a + .04, [(*D_, [(0, 'D5', .8), (1, 'A5', .8), (2, 'F5', .8), (2.5, 'A5', .6)]), (*G_, [(0, 'Bb5', .9), (1, 'G5', .7), (2, 'D6', .9)]), (*A_, [(0, 'Db6', .9), (1, 'A5', .7), (1.5, 'Bb5', .6), (2, 'G5', .8)]), (*D_, [(0, 'F5', .8), (1, 'E5', .7), (2, 'D5', .8)])], .325, .95)
    # ---- Schreibhand: alles hält den Atem an, dann der Reporter mit dem Zylinder-Schatten
    a = S['hand']; streich(a, S['rep'] + .1, ('D3', 'F3', 'A3'), .25, .85, 640); [klav(a + .15 + i * .82, n, .6, 1.4) for i, n in enumerate(('D3', 'E3', 'F3', 'Ab3'))]
    a = S['rep']; klav(a + .95, 'Bb1', .9, 2.4); streich(a + .3, a + 3.7, ('Bb2', 'F3', 'D4'), .5, .9, 820); [uhr(a + 1.62 + i * .30, n, .9) for i, n in enumerate(('D5', 'A5', 'F5', 'E5', 'Db5', 'E5'))]; klav(a + 1.62, 'A2', .7); klav(a + 2.52, 'A1', .8, 2.)
    # ---- Leere Gasse: das Werk läuft aus und bleibt auf dem Leitton stehen; der erste Ton des Films löst ihn auf
    a = S['leer']; walzer(a + .05, [(*D_, [(0, 'D5', .95), (1, 'A5', .85), (2, 'F5', .9)])], .52, .9); streich(a + .1, a + 4.1, ('D2', 'A2', 'F3'), .5, .25, 520)
    for t, n, v in ((1.68, 'E5', -4), (2.30, 'F5', -7), (3.02, 'E5', -10), (3.85, 'Db5', -14)): uhr(a + t, n, .85, v, 1.7)
    klav(a + 1.68, 'Bb1', .6, 2.); klav(a + 3.02, 'A1', .7, 1.6)
    n = int(2.6 * SR); k = np.arange(n) / SR; H = np.stack([tief(r.normal(0, 1, n), 3800) * np.exp(-k * 2.4) * np.minimum(1, k / .02) for _ in 'LR'], 1); H /= np.sqrt((H ** 2).sum(0)); hall = lambda x: np.stack([fftconvolve(x[:, j], H[:, j])[:N] for j in (0, 1)], 1)
    ru = lambda x: x / np.sqrt((x ** 2).mean()); u, p, s = ru(L['uhr']), ru(L['klav']), ru(L['str']); x = 1.0 * u + .60 * hall(u) + .80 * p + .28 * hall(p) + .48 * s + .20 * hall(s); x = sosfilt(butter(2, 65, 'high', fs=SR, output='sos'), x, axis=0); return x / np.sqrt((x ** 2).mean())
