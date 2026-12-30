# Eigene leise Melodie zum Film: Spieluhr, Filzklavier und Streicher in f-Moll, 120 Schläge je Minute wie das Uhrticken. melodie(N, SR) -> Stereo
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
N_ = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11)
def ton(s): return N_[s[:-1]] + 12 * (int(s[-1]) + 1)
def melodie(N, SR, seed=5):
    r = np.random.default_rng(seed); L = {k: np.zeros((N, 2)) for k in ('uhr', 'klav', 'str')}; tief = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output='sos'), x)
    def hin(k, a, x, g, pan=0.):
        i = int(a * SR); n = min(len(x), N - i)
        if n > 0 and i >= 0: L[k][i:i + n, 0] += x[:n] * g * np.cos((pan + 1) * np.pi / 4); L[k][i:i + n, 1] += x[:n] * g * np.sin((pan + 1) * np.pi / 4)
    def uhr(a, s, g=1., verst=0., ab=2.4):       # Spieluhr: Zunge aus Stahl, heller Anschlag, langes Ausklingen; verst = leicht verstimmt (Cent)
        f = hz(ton(s)) * 2 ** (verst / 1200); n = int(2.6 * SR); k = np.arange(n) / SR; x = np.zeros(n)
        for q, h, d in ((1, 1., 1.), (2.0, .30, 1.6), (3.01, .13, 2.6), (5.42, .16, 7.), (8.9, .05, 16.)):
            if f * q < 15000: x += h * np.sin(2 * np.pi * f * q * k + r.uniform(0, 6)) * np.exp(-k * ab * d)
        x += .10 * tief(r.normal(0, 1, n), 5200) * np.exp(-k * 420); x *= np.minimum(1, k / .0015); hin('uhr', a + r.uniform(-.006, .006), x, g, .28 * np.sin(ton(s) * .9))
    def klav(a, s, g=1., l=2.2):       # Filzklavier: weicher Anschlag, dunkel
        f = hz(ton(s)); n = int((l + .5) * SR); k = np.arange(n) / SR; x = np.zeros(n)
        for q in range(1, 8):
            fq = f * q * np.sqrt(1 + .0004 * q * q)
            for v in (-.6, .6): x += .5 / q ** 1.75 * np.sin(2 * np.pi * (fq + v * .35) * k + r.uniform(0, 6)) * np.exp(-k * (.9 + .55 * q))
        x += .05 * tief(r.normal(0, 1, n), 700) * np.exp(-k * 60); x *= np.minimum(1, k / .012) * np.clip((l + .5 - k) / .5, 0, 1); hin('klav', a + r.uniform(-.008, .008), x, g, -.2 + .008 * (ton(s) - 50))
    def streich(a, b, S, g0, g1, hell=750):       # Streicherfläche, schwillt von g0 nach g1
        n = int((b - a + .9) * SR); k = np.arange(n) / SR; u = np.clip(k / (b - a), 0, 1); e = (g0 + (g1 - g0) * u) * np.clip(k / .7, 0, 1) * np.clip((b - a + .9 - k) / .9, 0, 1)
        for j, s in enumerate(S):
            for v, p in ((-5, -.7), (0, 0), (6, .7)):
                f = hz(ton(s)) * 2 ** (v / 1200); ph = 2 * np.pi * np.cumsum(f * (1 + .0025 * np.sin(2 * np.pi * (4.6 + .3 * j) * k + r.uniform(0, 6)))) / SR + r.uniform(0, 6); x = sum(np.sin(ph * q) / q for q in range(1, 9)); hin('str', a, tief(x, hell) * e, .33, p)
    T = .5       # ein Schlag
    # ---- Spieluhr: (Takt ab 0, Schlag, Ton, Stärke)
    M = [(0, 0, 'F5', .9), (0, 1, 'Ab5', .8), (0, 2, 'C6', 1), (0, 3, 'Bb5', .8), (1, 0, 'Ab5', .9), (1, 1.5, 'G5', .7), (1, 2, 'F5', .9),
         (2, 0, 'C6', .9), (2, 1, 'Db6', 1), (2, 2, 'C6', .9), (2, 3, 'Ab5', .8), (3, 0, 'F5', .9), (3, 2, 'Ab5', .8), (3, 3, 'F5', .7),
         (4, 0, 'C6', .9), (4, 1, 'Eb6', 1), (4, 2, 'C6', .8), (4, 3, 'Bb5', .9), (5, 0, 'G5', .9), (5, 2, 'Bb5', .8), (5, 3, 'G5', .7),
         (6, 0, 'F5', .9), (6, 1, 'Ab5', .8), (6, 2, 'C6', 1), (6, 3, 'Bb5', .8), (7, 0, 'Ab5', .9), (7, 1, 'G5', .8), (7, 2, 'E5', .9),
         # Zähne: kindlich verspielt, bis das Licht ausgeht
         (9, 0, 'Eb6', .8), (9, .5, 'C6', .6), (9, 1, 'Ab5', .7), (9, 1.5, 'C6', .6), (9, 2, 'Eb6', .9), (9, 2.5, 'C6', .6), (9, 3, 'F6', 1.), (10, 0, 'Eb6', .8), (10, .5, 'Ab5', .6),
         # Blei, Gericht, Zahlen: die Melodie kommt voll zurück
         (12, 2, 'F5', .8), (12, 3, 'Ab5', .7), (13, 0, 'Ab5', .8), (13, 1, 'Db6', .9), (13, 2, 'C6', .8), (13, 3, 'Ab5', .8), (14, 0, 'Bb5', .9), (14, 1, 'Db6', .9), (14, 2, 'F6', 1.1), (14, 3, 'Eb6', 1.), (15, 0, 'Db6', 1.), (15, 1, 'C6', .9), (15, 2, 'Bb5', .9), (15, 3, 'G5', .8)]
    for b, s, n, g in M: uhr((b * 4 + s) * T, n, g)
    for b, s, n, g in ((4, 2, 'C7', .30), (4, 3, 'Bb6', .30), (13, 1, 'Db7', .22), (14, 2, 'F7', .22), (14, 3, 'Eb7', .2)): uhr((b * 4 + s) * T, n, g)       # Oktave darüber, wenn die Uhren leuchten
    for a, n, g, v in ((22.50, 'C6', .55, -14), (23.50, 'B5', .60, 16), (24.25, 'F5', .50, -20)): uhr(a, n, g, v)       # Knochen: vereinzelt und verstimmt
    # Grab: das Werk läuft langsam aus und bleibt auf einem offenen Ton stehen (beim Wiederholen löst sich der erste Ton auf)
    for a, n, g, v in ((32.00, 'F5', .95, 0), (32.52, 'Ab5', .85, 0), (33.07, 'C6', 1., -3), (33.66, 'Bb5', .9, -5), (34.32, 'Ab5', .95, -8), (35.05, 'G5', .95, -12)): uhr(a, n, g, v, 2.0)
    # ---- Klavier: Bass auf eins, Akkordtöne dazu
    A = {2: ('F2', 'C3', 'Ab3', 'C4'), 3: ('Db2', 'Ab2', 'F3', 'Ab3'), 4: ('Ab2', 'Eb3', 'C4', 'Eb4'), 5: ('C2', 'G2', 'E3', 'G3'), 6: ('F2', 'C3', 'Ab3', 'C4'), 7: ('C2', 'G2', 'E3', 'Bb3'), 9: ('Ab2', 'Eb3', 'C4', 'Eb4'), 12: ('F2', 'C3', 'Ab3', 'C4'), 13: ('Db2', 'Ab2', 'F3', 'Ab3'), 14: ('Bb1', 'F2', 'Db3', 'F3'), 15: ('C2', 'G2', 'E3', 'Bb3')}
    for b, S in A.items():
        for j, (s, q) in enumerate(zip((0, 1, 2, 3), (S[0], S[2], S[1], S[3]))): klav((b * 4 + s) * T, q, .85 if j == 0 else .55)
        if b >= 13: klav((b * 4 + 2) * T, S[3], .4)
    klav(2.0, 'Db3', .5); klav(3.0, 'Ab3', .4)
    for s, q, g in ((0, 'F2', .9), (1, 'Ab2', .6), (2, 'B2', .8), (3, 'Ab2', .6)): klav(16 + s * T, q, g); klav(16 + s * T, q[:-1] + '3', g * .9); klav(16 + s * T, q[:-1] + '4', g * .35)       # Chef: schleichend, falscher Ton
    klav(20.75, 'F1', .9, 3.5); klav(20.75, 'C2', .6, 3.5); klav(32.0, 'F2', .7, 3.4); klav(34.32, 'Db2', .6, 1.6); klav(34.32, 'F3', .35, 1.6)
    # ---- Streicher: wachsen, wo es ernst wird
    streich(2.2, 4.4, ('F3', 'Ab3', 'Db4'), .15, .8); streich(9.4, 10.6, ('Eb3', 'Ab3', 'C4'), .5, .4); streich(16.0, 17.5, ('F2', 'B2', 'Ab3'), .2, .8, 600); streich(20.8, 22.8, ('F2', 'C3', 'Gb3'), .2, .9, 600); streich(22.8, 24.7, ('F2', 'B2', 'Ab3', 'C4'), .8, 1.0, 700)
    streich(26.0, 27.9, ('Db3', 'F3', 'Ab3'), .2, .7); streich(28.0, 29.9, ('Bb2', 'F3', 'Db4'), .7, 1.0, 900); streich(30.0, 31.7, ('C3', 'G3', 'Bb3', 'E4'), 1.0, 1.1, 950); streich(32.0, 35.1, ('F2', 'C3', 'Ab3'), .7, .15, 600)
    # ---- Raum
    n = int(2.4 * SR); k = np.arange(n) / SR; H = np.stack([tief(r.normal(0, 1, n), 4200) * np.exp(-k * 2.7) * np.minimum(1, k / .02) for _ in 'LR'], 1); H /= np.sqrt((H ** 2).sum(0)); hall = lambda x: np.stack([fftconvolve(x[:, j], H[:, j])[:N] for j in (0, 1)], 1)
    ru = lambda x: x / np.sqrt((x ** 2).mean()); u, p, s = ru(L['uhr']), ru(L['klav']), ru(L['str']); x = 1.0 * u + .55 * hall(u) + .80 * p + .25 * hall(p) + .50 * s + .20 * hall(s)
    x = sosfilt(butter(2, 70, 'high', fs=SR, output='sos'), x, axis=0); return x / np.sqrt((x ** 2).mean())
