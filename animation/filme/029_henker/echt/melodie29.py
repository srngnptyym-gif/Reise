# Eigene leise Melodie zum Henker-Film: Hackbrett, Drehleier, tiefe Streicher, Rahmentrommel, in d-moll mit erhöhter siebter Stufe. melodie(N, SR, Szenenanfänge, Szenenenden) -> Stereo
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
N_ = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11); hz = lambda m: 440 * 2 ** ((m - 69) / 12); ton = lambda s: N_[s[:-1]] + 12 * (int(s[-1]) + 1)
def melodie(N, SR, S, E, seed=9):
    r = np.random.default_rng(seed); L = {k: np.zeros((N, 2)) for k in ('hack', 'leier', 'bass', 'trom')}; tief = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output='sos'), x)
    def hin(k, a, x, g, pan=0.):
        i = int(a * SR); n = min(len(x), N - i)
        if n > 0 and i >= 0: L[k][i:i + n, 0] += x[:n] * g * np.cos((pan + 1) * np.pi / 4); L[k][i:i + n, 1] += x[:n] * g * np.sin((pan + 1) * np.pi / 4)
    def hack(a, s, g=1.):       # angeschlagene Saiten, je zwei leicht gegeneinander verstimmt
        f = hz(ton(s)); n = int(1.9 * SR); k = np.arange(n) / SR; x = sum(h * np.sin(2 * np.pi * f * q * k * (1 + v) + p) * np.exp(-k * d) for q, h, d in ((1, 1, 2.6), (2, .55, 3.6), (3, .35, 5.), (4.02, .20, 7.), (5.05, .12, 10.)) for v, p in ((-.0012, 0), (.0012, 1))); hin('hack', a + r.uniform(-.004, .004), (x + .5 * tief(r.normal(0, 1, n), 3500) * np.exp(-k * 160)) * np.minimum(1, k * 900), g, .35 * np.sin(ton(s)))
    def leier(a, b, s, g=1.):       # Drehleier: schnarrender Halteton
        f = hz(ton(s)); n = int((b - a + .12) * SR); k = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .0035 * np.sin(2 * np.pi * 5.1 * k))) / SR; x = sum(np.sin(ph * q) / q ** .8 for q in range(1, 12)); hin('leier', a, tief(x, 1700) * np.clip(k / .05, 0, 1) * np.clip((b - a + .12 - k) / .12, 0, 1) * (1 + .18 * np.sin(2 * np.pi * 9.2 * k)), g, -.25)
    def bass(a, b, s, g0, g1): f = hz(ton(s)); n = int((b - a + .5) * SR); k = np.arange(n) / SR; u = np.clip(k / (b - a), 0, 1); hin('bass', a, tief(sum(np.sin(2 * np.pi * f * q * k * v) / q for q in range(1, 8) for v in (.998, 1.002)), 520) * (g0 + (g1 - g0) * u) * np.clip(k / .25, 0, 1) * np.clip((b - a + .5 - k) / .5, 0, 1), 1.)
    def trom(a, g=1.): n = int(.5 * SR); k = np.arange(n) / SR; hin('trom', a, (np.sin(2 * np.pi * (74 + 46 * np.exp(-k * 34)) * k) * np.exp(-k * 11) + .22 * tief(r.normal(0, 1, n), 1500) * np.exp(-k * 50)) * np.minimum(1, k * 700), g)
    T_ = .5; rh = lambda a, W, g=1.: [hack(a + s * T_, n, q * g) for s, n, q in W]       # Grundschlag 120 je Minute
    A1 = [(0, 'D4', 1.), (.5, 'A3', .6), (1, 'D4', .8), (1.5, 'E4', .7), (2, 'F4', 1.), (3, 'E4', .8), (3.5, 'D4', .6)]; A2 = [(0, 'Db4', .9), (.5, 'E4', .7), (1, 'A3', .9), (2, 'Bb3', .8), (2.5, 'A3', .7), (3, 'G3', .7), (3.5, 'A3', .8)]; B1 = [(0, 'A4', 1.), (.5, 'G4', .7), (1, 'F4', .8), (1.5, 'E4', .7), (2, 'F4', .9), (2.5, 'D4', .7), (3, 'E4', .8), (3.5, 'Db4', .8)]
    a = S['hieb']; hack(a + .06, 'D3', .9); hack(a + .06, 'D4', .7); hack(a + .56, 'E4', .7); hack(a + .81, 'F4', .8); bass(a + .1, a + 1.40, 'D2', .1, .9)
    a = S['flickt']; [hack(a + .06 + i * .25, n, .55) for i, n in enumerate(('F4', 'A4', 'D5', 'A4', 'F4'))]; hack(a + 1.38, 'Db4', .9)
    a = S['franz']; bass(a, S['finger'], 'D2', .9, .6); leier(a + .02, S['nie'], 'D3', .7); leier(a + .02, S['nie'], 'A3', .4); rh(a + .02, A1); [trom(a + .02 + i * T_, g) for i, g in enumerate((1.1, .4, .7, .4))]; rh(S['nie'], A2[:3], .8)
    a = S['finger']; bass(a, S['hof'], 'Bb1', .4, 1.); [hack(a + i * .25, n, .5 + .06 * i) for i, n in enumerate(('Bb3', 'D4', 'F4', 'Bb4', 'A4', 'G4'))]
    a = S['hof']; bass(a, S['sofort'], 'D2', .7, .8); leier(a, S['sofort'], 'D3', .6); leier(a, S['sofort'], 'A3', .35); rh(a, A1); rh(a + 4 * T_, B1[:7], .9); [trom(a + i * T_, (1., .4, .75, .4)[i % 4]) for i in range(7)]
    a = S['sofort']; hack(a + .20, 'D3', 1.2); hack(a + .20, 'Ab3', .9); trom(a + .20, 1.4)       # Schlag, danach Stille
    a = S['keiner']; hack(a + .55, 'F4', .5); hack(a + 1.05, 'E4', .45)
    a = S['menge']; [hack(a + i * .125, n, .35 + .05 * i) for i, n in enumerate(('A3', 'Bb3', 'A3', 'Bb3', 'Db4', 'Bb3', 'Db4', 'D4', 'Db4', 'E4', 'Db4'))]; bass(a, S['duda'] + .7, 'A1', .3, 1.2); [trom(a + i * .25, .35 + .10 * i) for i in range(6)]
    a = S['duda']; hack(a + .77, 'D3', 1.2); hack(a + .77, 'D4', .9); trom(a + .77, 1.5)
    a = S['vater']; leier(a, S['nein'], 'D3', .5); bass(a, S['nein'], 'Bb1', .6, .7); rh(a, [(0, 'F4', .8), (1, 'D4', .7), (1.5, 'E4', .6), (2, 'F4', .8), (3, 'A4', .8), (3.5, 'G4', .7), (4.5, 'F4', .7)])
    a = S['nein']; hack(a + .38, 'A4', .9); hack(a + .38, 'Db4', .7)
    a = S['mit']; hack(a + .56, 'D3', 1.2); hack(a + .56, 'Eb4', .8); trom(a + .56, 1.4); bass(a + .6, S['los'], 'D2', .7, 1.1)
    a = S['tut']; [trom(a + i * .25, .7) for i in range(3)]; hack(a + .62, 'Bb3', .9); hack(a + .62, 'D3', .9)
    a = S['los']; bass(a, S['hand'], 'G1', .9, .7); leier(a, S['hand'], 'G3', .45); rh(a + .05, [(0, 'Bb3', .8), (1, 'A3', .7), (2, 'G3', .8)], .9)
    a = S['hand']; bass(a, S['sohn'], 'D2', .7, .8); leier(a, S['sohn'], 'D3', .55); rh(a, A1, .9); rh(a + 4 * T_, A2, .9); [trom(a + i * T_, (.9, .35, .65, .35)[i % 4]) for i in range(8)]
    a = S['sohn']; bass(a, S['baecker'], 'Bb1', .7, 1.); leier(a, S['baecker'], 'F3', .45); rh(a, [(0, 'D4', .9), (1, 'F4', .8), (2, 'E4', .8), (3, 'D4', .8), (3.9, 'Db4', .9)])
    a = S['baecker']; [hack(a + .02 + i * .25, n, .6) for i, n in enumerate(('F4', 'A4', 'C5', 'F5', 'C5', 'A4'))]; bass(a, S['koepfen'], 'F2', .5, .4)       # kurz hell
    a = S['koepfen']; bass(a, a + .72, 'A1', .5, 1.2); hack(a + .74, 'D3', 1.3); hack(a + .74, 'Ab3', .9); trom(a + .74, 1.5)
    a = S['buch']; leier(a, S['frage'], 'D3', .4); bass(a, S['frage'], 'D2', .5, .9); rh(a, A1, .7); [hack(a + 1.78 + i * .118, n, .45 + .03 * i) for i, n in enumerate(('D4', 'E4', 'F4', 'G4', 'A4', 'Bb4', 'Db5', 'D5', 'E5'))]; hack(S['jahre'] + 1.08, 'F5', .9); hack(S['jahre'] + 1.08, 'D3', 1.)
    a = S['frage']; hack(a + .14, 'D4', .7); hack(a + .64, 'F4', .7); hack(a + 1.14, 'E4', .7); hack(a + 1.66, 'Db4', .9); hack(a + 1.66, 'A2', 1.); bass(a + 1.0, a + 2.7, 'A1', .3, 1.1)       # bleibt auf dem Leitton stehen
    q = E['frage'] - 1.07; hack(q, 'D3', 1.2); hack(q, 'D4', .8); hack(q, 'Ab3', .6); trom(q, 1.2)       # Schlag auf „Teil zwei“
    n = int(1.9 * SR); k = np.arange(n) / SR; H = np.stack([tief(r.normal(0, 1, n), 3800) * np.exp(-k * 3.2) * np.minimum(1, k / .015) for _ in 'LR'], 1); H /= np.sqrt((H ** 2).sum(0)); hall = lambda x: np.stack([fftconvolve(x[:, j], H[:, j])[:N] for j in (0, 1)], 1); ru = lambda x: x / np.sqrt((x ** 2).mean()); h, l, b, t = [ru(L[q]) for q in ('hack', 'leier', 'bass', 'trom')]
    x = 1.0 * h + .38 * hall(h) + .34 * l + .16 * hall(l) + .50 * b + .46 * t + .14 * hall(t); x = sosfilt(butter(2, 55, 'high', fs=SR, output='sos'), x, axis=0); return x / np.sqrt((x ** 2).mean())
