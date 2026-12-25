"""Zweite Melodie: „Dies irae“ als harter Techno, für den Ritterfilm (Nutzerwunsch 26.12.2026: „Mach aber jetzt eine andere Melodie“, „lasse die ganze Zeit die Musik spielen“).

Der Anfang F E F D E C D D ist der Totengesang aus dem 13. Jahrhundert (gemeinfrei), alles Weitere ist für den Kanal neu geschrieben. Beat, Tempo (136) und Leitklang bleiben wie in erkennung.py.
Benutzen: in klang_szenen.py  exec(open("../../gemeinsam/dies_irae.py").read()),  dann  dies_irae(drop, teile, w)  mit Zeiten in Musikzeit. Vor dem Drop wird es leise, aber nie still.
"""
SF_GRUND = (38, 36, 34, 33); SF_FLAECHE = ((50, 57, 62, 65), (48, 55, 60, 64), (46, 58, 62, 65), (45, 57, 61, 64))       # d-Moll, C, B, A
SF_LIED = (((0, 4, 77), (4, 4, 76), (8, 4, 77), (12, 4, 74), (16, 4, 76), (20, 4, 72), (24, 8, 74), (32, 4, 77), (36, 2, 77), (38, 2, 79), (40, 4, 77), (44, 2, 76), (46, 2, 74), (48, 4, 73), (52, 4, 76), (56, 2, 77), (58, 2, 76), (60, 4, 74)),
           ((0, 4, 81), (4, 4, 79), (8, 4, 81), (12, 4, 77), (16, 4, 79), (20, 4, 76), (24, 8, 77), (32, 4, 82), (36, 2, 81), (38, 2, 82), (40, 6, 86), (46, 2, 84), (48, 6, 85), (54, 2, 82), (56, 8, 81)))
SF_BASS = (None, None, 0, 0, None, None, 0, 0, None, None, 0, 0, None, 12, 7, 0)       # Galopp: Schlag, da-dam, da-dam
def chor(noten, okt=-24, v=1.0, hell=1.0):       # Männerchor: fünf Stimmen, leicht gegeneinander verstimmt, dunkles „oh“
    p, e = sf_kurve(noten); t = np.arange(len(p)) / SR; e = tp(e, 9, 1); x = np.zeros(len(p))
    for i in range(5):
        r = np.random.default_rng(40 + i); q = p * 2 ** (okt / 12) * (1 + (i - 2) * .0022) + .22 * np.sin(2 * np.pi * (4.6 + .35 * i) * t + r.uniform(0, 6)) + r.uniform(0, 6)
        s = int(r.uniform(0, .022) * SR); x += np.roll(sum(np.sin(q * k) / k ** .8 for k in range(1, 23)), s)
    y = tp(x, 260) * .35 + sum(bp(x, f - b, f + b, 1) * g for f, b, g in ((480, 90, 1.0), (860, 110, .75 * hell), (2350, 240, .22 * hell), (2900, 260, .13 * hell))) + bp(rnd.standard_normal(len(x)), 500, 2600) * .05
    return y * e / 5 * .62 * v
def pauke(v=1, m=38): t = zt(.9); f = midi(m); return aus((np.sin(2*np.pi*(f*t + 1.1*(1-np.exp(-t*30)))) * np.exp(-t*5.5) + .4*np.sin(2*np.pi*f*1.5*t) * np.exp(-t*8) + tp(rau(.9), 420) * np.exp(-t*34) * 1.3), .1) * .6 * v
def galopp(t0, t1, v=1.0):       # Pferde: drei Hufe je Schlag
    for q in range(int(round(t0 / TB * 4)), int(round(t1 / TB * 4))):
        r = q % 4
        if r in (0, 2, 3): M.an(fest(("huf", r), lambda: tp(pauke(1, 38 if r == 0 else 45), 900)), q * TB / 4, v * (1, .45, .62)[(0, 2, 3).index(r)], (-.25, .25, .1)[(0, 2, 3).index(r)], .25)
def dies_irae(dr, teile, w, v=.85):
    SF_AB[:] = [0, dr / TB]; SF_AB[-1] = int(round(dr / TB)); b = SF_AB[-1]
    # Anfang: Chor und Leitklang allein über Glocke und leisem Galopp, kurz vor dem Drop leiser, aber es klingt durch
    A_, B_ = Spur(), Spur(); n = [(a, min(l, b * 4 - a), m) for a, l, m in SF_LIED[0] if a < b * 4]
    A_.an(chor(n, -24), 0, 2.1 * v, -.1, .7); A_.an(chor([(a, l, m - 5) for a, l, m in n], -24, .8), 0, .3 * v, .3, .7); A_.an(chor(n, -12, .8), 0, 1.2 * v, .15, .7); singe(B_, 0, n, .85 * v)
    for k in range(0, b, 4): A_.an(glocke(146.8, 3.4, 1.0), k * TB, .8 * v, .1, .6); A_.an(flaeche(SF_FLAECHE[k // 4 % 4], min(4, b - k) * TB + .2, .6 * v, 700), k * TB, 1, 0, .5)
    x = np.arange(len(A_.l)) / SR; g = 10 ** (np.interp(x, [dr - 2.6 * TB, dr - 1.2 * TB, dr], [0, -8, -9]) / 20) * np.clip((dr - x) / .012, 0, 1)
    for ziel, q in ((M, A_), (LEIT, B_)):
        for a in "lrh": getattr(ziel, a)[:] += getattr(q, a) * g
    galopp(0, dr - .5 * TB, .55 * v)
    # Drop und Hauptteil
    M.an(boom(1.6, 2.0), dr, 1.1 * v, 0, .35); M.an(sf_becken(), dr, 1.1 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), dr, 1.0 * v, 0, .5)
    thema(teile, w, .95)
    C = Spur(); q1 = int(round(w / TB * 4))
    for k in range(b, q1 // 4 + 1, 16):
        nr = SF_FOLGE[(k - b) // 16 % len(SF_FOLGE)]; n = [(a, min(l, q1 - k * 4 - a), m) for a, l, m in SF_LIED[nr] if a < q1 - k * 4]
        if n: C.an(chor(n, -24, 1.0, 1.5), k * TB, 1.25 * v, -.2, .5); C.an(chor(n, -12, 1.0, 1.5), k * TB, .95 * v, .2, .5); M.an(glocke(146.8, 3.0, 1.0), k * TB, .8 * v, 0, .5)
    for k in range(b, q1 // 4, 4): M.an(fest(("stoss", (k - b) // 4 % 4), lambda: sf_stab(SF_FLAECHE[(k - b) // 4 % 4])), k * TB, .5 * v, 0, .45)       # Akkordstoß auf jeder Eins
    i = np.arange(len(C.l)) / SR; pump = 1 - .4 * np.exp(-((i - b * TB) % TB) * 9)
    for a in "lrh": getattr(M, a)[:] += getattr(C, a) * pump
    for x_, _, art in teile[1:]:
        if art != "trauer": M.an(sf_becken(1.2), x_, .5 * v, .2, .3)
    # Schluss: die sieben Töne noch einmal schnell und voll, Ende auf dem Grundton
    n = [(0, 2, 77), (2, 2, 76), (4, 2, 77), (6, 2, 74), (8, 3, 76), (11, 5, 72), (16, 7, 74)]; e = w + 4 * TB
    M.an(boom(.9), w, .6 * v, 0, .3); M.an(sf_stab((50, 62, 65, 69)), w, .8 * v, 0, .5); singe(M, w, n, 1.05 * v, 1.0); M.an(chor(n, -24, 1.0, 1.4), w, 1.8 * v, 0, .7); [M.an(fest("sfkick", sf_kick), w + k * TB, .7 * v) for k in range(4)]
    M.an(boom(1.1, 2.0), e, .9 * v, 0, .4); M.an(sf_stab((38, 50, 57, 62, 65), 1.2), e, 1.1 * v, 0, .7); M.an(glocke(146.8, 3.2, 1.2), e, 1.0 * v, 0, .7)
