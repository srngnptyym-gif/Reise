"""Musik „Uhrwerk“: harter Techno im Aufbau der viralen Vorbilder (Nutzer am 26.12.2026: „Mach möglichst genau die gleiche Melodie Bass Geschwindigkeit und alles“).

Wie im Vorbild sind Tempo (136), Tonart (d-Moll), Aufbau, Geigenklang mit gleitenden Tönen, tickende Uhr, Bassdrum bei 50 Hz und die Lautheit der Bänder. Die Melodie ist eine eigene: ihr Kopf F E F D E C D ist der
Totengesang „Dies irae“ aus dem 13. Jahrhundert (gemeinfrei), der Rest ist neu geschrieben. Die fremde Melodie (auf TikTok als „Radium Girls“ bekannt) ist nicht übernommen.
Ablauf in Schlägen zu 60/136 s: 0 Melodie allein, 10,5 leise, 12 Drop (5,29 s), 76 kurze Pause mit Zug nach oben, 80 Melodie eine Oktave höher, 112 zweite Pause, 120 alles, 144 Ausklang ohne Beat, 152 Ende (67,06 s).
Benutzen: in klang_szenen.py  exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk()   mit "bpm": 136, ohne takt0, dauer 67.06.
"""
# Melodie in Achteln: (Beginn, Länge, Ton), je Zeile 16 Achtel = 8 Schläge
UW = {
 "A1": ((0, 1, 65), (1, 1, 64), (2, 1, 65), (3, 1, 62), (4, 1, 64), (5, 1, 60), (6, 2, 62), (8, 1, 65), (9, 1, 69), (10, 1, 67), (11, 1, 65), (12, 1, 64), (13, 1, 65), (14, 2, 62)),
 "A2": ((0, 1, 65), (1, 1, 64), (2, 1, 65), (3, 1, 62), (4, 1, 64), (5, 1, 60), (6, 2, 62), (8, 1, 65), (9, 1, 67), (10, 1, 64), (11, 1, 61), (12, 1, 62), (13, .5, 64), (13.5, .5, 61), (14, 2, 62)),
 "B1": ((0, 1, 69), (1, 1, 67), (2, 1, 69), (3, 1, 65), (4, 1, 67), (5, 1, 64), (6, 2, 65), (8, 1, 70), (9, 1, 69), (10, 1, 67), (11, 1, 65), (12, 1, 64), (13, 1, 65), (14, 2, 61)),
 "B2": ((0, 1, 69), (1, 1, 67), (2, 1, 69), (3, 1, 65), (4, 1, 67), (5, 1, 64), (6, 1, 65), (7, 1, 62), (8, 1, 64), (9, 1, 67), (10, 1, 61), (11, 1, 64), (12, 2, 62), (14, 2, 57)),
 "C1": ((0, 3, 77), (3, 1, 76), (4, 1, 77), (5, 1, 74), (6, 2, 76), (8, 1, 72), (9, 3, 74), (12, 1, 77), (13, 1, 79), (14, 2, 81)),
 "C2": ((0, 3, 82), (3, 1, 81), (4, 1, 79), (5, 1, 77), (6, 2, 76), (8, 1, 77), (9, 1, 79), (10, 1, 76), (11, 1, 73), (12, 4, 74)),
 "C3": ((0, 3, 86), (3, 1, 84), (4, 1, 82), (5, 1, 81), (6, 2, 79), (8, 1, 81), (9, 1, 79), (10, 1, 77), (11, 1, 76), (12, 1, 73), (13, 1, 76), (14, 2, 81))}
UW_FOLGE = ((12, "A1"), (20, "A2"), (28, "A1"), (36, "A2"), (44, "B1"), (52, "B2"), (60, "A1"), (68, "A2"), (80, "C1"), (88, "C2"), (96, "C1"), (104, "C3"), (120, "C1"), (128, "C2"), (136, "C3"))
UW_GRUND = {"A1": (38, 38, 38, 36), "A2": (38, 38, 34, 33), "B1": (38, 36, 34, 33), "B2": (38, 36, 33, 38), "C1": (38, 33, 36, 34), "C2": (34, 36, 33, 38), "C3": (34, 36, 38, 33)}       # Grundton je zwei Schläge
UW_KLANG = {38: (50, 57, 62, 65), 36: (48, 55, 60, 64), 34: (46, 58, 62, 65), 33: (45, 57, 61, 64)}; UW_ENDE = 152
def uw_kurve(noten, glatt=.028):       # Tonhöhe und Lautstärke einer Geige: Töne gleiten ineinander, lange Töne schwingen
    n = int((max(a + l for a, l, _ in noten) * TB / 2 + .5) * SR); t = np.arange(n) / SR; ziel, env, vib = np.full(n, float(noten[0][2])), np.zeros(n), np.zeros(n)
    for i, (a, l, m) in enumerate(noten):
        x0 = int(a * TB / 2 * SR); x1 = int(noten[i+1][0] * TB / 2 * SR) if i + 1 < len(noten) else n; s = t[x0:x1] - t[x0]; d = l * TB / 2
        ziel[x0:x1] = m; env[x0:x1] = (1 - .34 * np.exp(-s * 38)) * (1.06 - .2 * np.minimum(1, s / .6)) * np.exp(-np.maximum(0, s - d * .96) * 24); vib[x0:x1] = .17 * np.clip((s - .16) / .25, 0, 1)
    k = np.exp(-1 / (glatt * SR)); ziel = _lf([1 - k], [1, -k], ziel, zi=[ziel[0] * k])[0]; k = np.exp(-1 / (.005 * SR)); env = _lf([1 - k], [1, -k], env)
    return ziel + vib * np.sin(2 * np.pi * 5.4 * t), env
def geige(noten, okt=0, v=1.0, hell=1.0, q=1.0, seed=3):       # Leitklang: viele Obertöne, Holzkörper, etwas Bogenrauschen
    h, e = uw_kurve(noten); p = 2 * np.pi * np.cumsum(midi(h + okt) * q) / SR; m = midi(np.median(h) + okt); x = sum(np.sin(p * k + k * k * .3) * (1 if k == 1 else .92 if k == 2 else 1.25 / k ** .9) * (1 if k * m < 9000 else 0) for k in range(1, 26))
    x = tp(x, 1700, 1) * .62 + bp(x, 380, 620, 1) * .3 + bp(x, 950, 2100, 1) * .75 * hell + bp(x, 2300, 3800, 1) * .6 * hell; r = np.random.default_rng(seed).standard_normal(len(x)); x += bp(r, 1800, 6000) * .05 * hell
    return hart(x * e * .42, 1.2) * .4 * v
def zupf(m, d=.2, v=1): t = zt(d); f = midi(m); return aus(sum(np.sin(2*np.pi*f*k*t + k) * np.exp(-t * (11 + 4 * k)) / k ** .8 for k in range(1, 12)) * np.minimum(1, t / .0015), .03) * .22 * v
def ticken(hoch=1, v=1): t = zt(.05); f = 4700 if hoch else 3930; return (np.sin(2*np.pi*f*t) * np.exp(-t * 130) + .7 * np.sin(2*np.pi*f*.69*t) * np.exp(-t * 160) + bp(rau(.05), 2500, 8000) * np.exp(-t * 420) * .8) * .3 * v
def uw_kick(v=1):       # Bassdrum mit langem Nachdruck bei 50 Hz
    t = zt(.44); p = 2 * np.pi * (49.5 * t + 2.3 * (1 - np.exp(-t * 26)) + .8 * (1 - np.exp(-t * 240))); x = hart(np.sin(p) * np.exp(-t * 3.6) * 1.8, 2.2) * .8; biss = bp(hart(np.sin(p) * np.exp(-t * 9) * 3, 4), 120, 2600) * np.exp(-t * 15) * .8
    return aus((x + biss + bp(rau(.44), 1500, 7000) * np.exp(-t * 190) * 1.2) * np.minimum(1, t / .0008) * np.exp(-np.maximum(0, t - .34) * 26), .04) * .74 * v
def uw_bass(m, d=.12): t = zt(d); f = midi(m); x = saege(f, t, 30); x = tp(x, 700) + .7 * np.sin(2*np.pi*f*t) + bp(x, 700, 2600, 1) * .9 * np.exp(-t * 14); return aus(hart(x * np.exp(-t * 8), 1.9), .02) * np.minimum(1, t / .002) * .34
def uw_schnarr(v=1): t = zt(.2); return (bp(rau(.2), 900, 5200) * np.exp(-t * 20) * .7 + hp(rau(.2), 6500) * np.exp(-t * 17) * .95 + np.sin(2*np.pi*190*t) * np.exp(-t * 32) * .4) * .4 * v
def uw_zug(d, v=1): t = zt(d); x = rau(d); u = t / d; return (bp(x, 400, 1600) * (1 - u) + bp(x, 1500, 7000) * u) * u ** 1.8 * .5 * v       # Rauschen, das anschwillt
def uhrwerk(v=.95, leise=0.0, kurz=0):       # leise: um so viel dB leiser beim Sprechen (macht sonst mischen.py). kurz=1: Film endet auf Schlag 80 (35,29 s), die Pause ab 76 ist der Schluss, ohne Zug nach oben
    T, L = Spur(), Spur(); pump = np.ones(len(T.l)); b = lambda k: k * TB; D = lambda m, d, g: flaeche((m, m + 12), d, g, 260)
    for k in range(0, UW_ENDE, 8): M.an(D(38, b(8) + .8, 1.5), b(k), 1.15 * v); M.an(tp(np.sin(2*np.pi*73.4*zt(b(8) + .4)), 200) * np.clip(zt(b(8) + .4) / .4, 0, 1) * np.clip((b(8) + .4 - zt(b(8) + .4)) / .4, 0, 1), b(k), (.13 if k < 8 or k in (112, 144) else .05) * v)       # tiefer Dauerton, der nie abreißt
    for q in range(0, UW_ENDE * 2): M.an(fest(("tick", q % 2), lambda: ticken(q % 2)), q * TB / 2, (.8 if q < 24 or 152 <= q < 160 or 224 <= q < 240 or q >= 288 else .42) * v, (-.3, .3)[q % 2], .12)
    # Anfang: Geige allein, tief und warm; bei Schlag 10,5 ist sie weg, nur Uhr und Dauerton bleiben
    n = UW["A1"] + ((16, 1, 65), (17, 1, 64), (18, 1, 61), (19, 2, 62)); L.an(geige(n, 0), 0, 1.05 * v, 0, .5); L.an(geige(n, -12, 1, .5, 1.003, 5), 0, .5 * v, .2, .4); M.an(flaeche((50, 57, 62), b(10.5), .8, 600), 0, .55 * v, 0, .4)
    # Beat
    for a, e in ((12, 76), (80, 112), (120, 144)):
        M.an(boom(1.5, 1.8), b(a), .8 * v, 0, .3); M.an(sf_becken(), b(a), 1.1 * v, 0, .4)
        for q in range(a * 4, e * 4):
            t = q * TB / 4; r = q % 4; ph, nm = next((x, y) for x, y in reversed(UW_FOLGE) if x * 4 <= q); g = UW_GRUND[nm][min(3, (q - ph * 4) // 8)]
            if r == 0:
                M.an(fest("uwkick", uw_kick), t, .98 * v); i = min(int(t * SR), len(pump)); m_ = min(int(TB * SR), len(pump) - i); pump[i:i+m_] = 1 - .62 * np.exp(-zt(TB)[:m_] * 9.5)
                if q // 4 % 2: M.an(fest("uwsn", uw_schnarr), t, .95 * v, 0, .18); M.an(fest("klatsch", tklatsch), t, .8 * v, 0, .2)
            else: T.an(fest(("uwb", g, r), lambda: uw_bass(g + (12 if r == 3 else 0))), t, (0, .75, 1.05, 1.0)[r] * v)
            M.an(fest("hc", lambda: hat(1.1, .03)), t, (.3, .75, .75, .7)[r] * v, -.3); r == 2 and M.an(fest("ho", lambda: hat(1.4, .08)), t, .4 * v, .25)
            if q % 8 == 0: T.an(flaeche(UW_KLANG[g], b(2) + .15, .5, 900), t, .8 * v, 0, .4); T.an(sf_stab(UW_KLANG[g]), t, .34 * v, 0, .3)
        if e - 1 > a: [M.an(fest("uwsn", uw_schnarr), b(e - 1 + i / 4), (.35 + .16 * i) * v, 0, .15) for i in range(4)]
    for k, nm in UW_FOLGE:
        n = UW[nm]; hoch = nm[0] == "C"; L.an(fest(("ge", nm), lambda: geige(n)), b(k), (1.0 if hoch else 1.12) * v, 0, .32)
        L.an(fest(("gl", nm), lambda: geige(n, 0, 1, 1.2, .9955, 7)), b(k), .42 * v, -.45, .25); L.an(fest(("gr", nm), lambda: geige(n, 0, 1, 1.2, 1.0045, 9)), b(k), .42 * v, .45, .25); L.an(fest(("gt", nm), lambda: geige(n, -12, 1, .5, 1.0, 5)), b(k), (.75 if hoch else .5) * v, 0, .15)
        for a, l, m in n: T.an(zupf(m), b(k + a / 2), .9 * v, .1, .15); hoch and T.an(zupf(m - 12), b(k + a / 2 + .25), .5 * v, -.3, .15)
        if k >= 120 and nm != "C3": L.an(fest(("ho", nm), lambda: geige(n, -5 if nm == "C2" else -7, 1, .8, 1.002, 11)), b(k), .3 * v, -.3, .3)
        if k % 16 == 12 or k in (80, 96, 120, 136): M.an(glocke(146.8, 3.0, 1.0), b(k), .45 * v, 0, .5)
    # erste Pause: ein Ton, Stille der Trommeln, dann zieht die Geige eine Oktave hoch
    L.an(geige(((0, 3.2, 62),)), b(76), .95 * v, 0, .4); h = zt(b(1.9)); f = midi(62 + 12 * np.clip(h / b(.85), 0, 1)); p = 2 * np.pi * np.cumsum(f) / SR
    zug = tp(sum(np.sin(p * k + k) / k ** .9 for k in range(1, 18)), 5200) * np.minimum(1, h / .03) * np.minimum(1, (b(1.9) - h) / .04) * .17; M.an(boom(1.2, 2.2), b(76), .7 * v, 0, .4) if kurz else (L.an(zug, b(78.1), 1.0 * v, 0, .3), M.an(uw_zug(b(2)), b(78), .8 * v, 0, .2))
    # zweite Pause: Melodie nur mit Uhr und Fläche, zum Schluss Wirbel
    n = UW["B1"]; L.an(geige(n, 0), b(112), 1.0 * v, 0, .55); L.an(geige(n, -12, 1, .5, 1.003, 5), b(112), .55 * v, .2, .4); [M.an(flaeche(UW_KLANG[g], b(2) + .3, .9, 800), b(112 + 2 * i), .7 * v, 0, .5) for i, g in enumerate(UW_GRUND["B1"])]
    M.an(uw_zug(b(3)), b(117), 1.0 * v, 0, .25); [M.an(fest("uwsn", uw_schnarr), b(118 + i / 4), (.12 + .06 * i) * v, 0, .2) for i in range(8)]
    # Ausklang
    n = ((0, 1, 65), (1, 1, 64), (2, 1, 65), (3, 1, 62), (4, 1, 64), (5, 1, 61), (6, 9, 62)); L.an(geige(n, 0), b(144), 1.05 * v, 0, .55); L.an(geige(n, -12, 1, .5, 1.003, 5), b(144), .6 * v, .2, .4); M.an(boom(1.2, 2.2), b(144), .8 * v, 0, .4); M.an(glocke(146.8, 3.4, 1.2), b(144), .7 * v, 0, .6); M.an(flaeche((50, 57, 62, 65), b(8), .8, 700), b(144), .6 * v, 0, .5)
    for a in "lrh": getattr(M, a)[:] += getattr(T, a) * pump; getattr(LEIT, a)[:] += getattr(L, a) * (.55 + .45 * pump)
