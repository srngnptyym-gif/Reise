"""Erkennungsmusik von Schattenfakten: dasselbe Stück in jedem Film, damit man den Kanal am Klang erkennt. Wird von bau/ton.py nach klang.py geladen.

Fest und in jedem Film gleich: 132 BPM, d-Moll, Akkorde D D B A, die Vier-Ton-Melodie im Rhythmus von „Schat-ten-fak-ten“ (D A Gis F), Leitklang, Bass, Schlagzeug.
Pro Film anders ist nur, wo welcher Teil läuft: erkennung(titel, akte, [(von, bis, art), ...]).
"""
SF_GRUND = (38, 38, 34, 33); SF_AKK = ((62, 65, 69), (62, 65, 69), (62, 65, 70), (61, 64, 69)); SF_FLAECHE = ((50, 57, 62, 65), (50, 57, 62, 65), (46, 58, 62, 65), (45, 57, 61, 64))
SF_MEL = (((0, 74), (3, 81), (6, 80), (10, 77)), ((0, 74), (3, 81), (6, 80), (10, 81)), ((0, 74), (3, 82), (6, 81), (10, 77)), ((0, 73), (3, 81), (6, 79), (10, 76)))       # je Takt vier Töne: (Sechzehntel, Ton)
SF_BASS = (None, 0, 0, 12, None, 0, 0, 12, None, 0, 12, 0, None, 0, 7, 12); SF_AB = [0]       # SF_AB: Schläge, auf denen die Melodie neu beginnt (Filmanfang und Titelkarte)
# ---------- Klänge, die nur diese Musik hat ----------
def sf_ton(m, d=.3, v=1):       # Leitklang: breite Sägezähne, die den Ton von unten anschneiden, dazu ein gläserner Anschlag
    t = zt(d + .3); f = midi(m) * 2 ** (-.95 / 12 * np.exp(-t * 75)); p = 2 * np.pi * np.cumsum(f) / SR; n = range(1, 15)
    x = sum(sum(np.sin(p * k * q + k * j) / k for k in n if midi(m) * k < 9000) for j, q in enumerate((.9945, 1.0, 1.0055))) / 3 + .5 * sum(np.sin(p * k / 2) / k for k in (1, 3, 5, 7))
    x = tp(x, 5200) * np.exp(-t * 13) + tp(x, 1500) * .85; g = np.sin(2 * p + 2.2 * np.exp(-t * 14) * np.sin(7 * p)) * np.exp(-t * 9) * .4
    return aus(hart((x + g) * np.exp(-t * 4.2) * np.minimum(1, t / .003) * np.where(t > d, np.exp(-(t - d) * 14), 1), 1.5), .05) * .3 * v
def sf_glas(m, d=1.5, v=1): t = zt(d); f = midi(m); return aus((np.sin(2*np.pi*f*t + 1.4*np.exp(-t*7)*np.sin(2*np.pi*f*3.5*t)) * np.exp(-t*2.8) + .3*np.sin(2*np.pi*f*2.003*t) * np.exp(-t*5)) * np.minimum(1, t/.003), .1) * .3 * v
def sf_bass(m, d=.13, v=1): t = zt(d); f = midi(m); x = tp(saege(f, t, 16), 750) + .8*np.sin(2*np.pi*f*t); return aus(hart(x * np.exp(-t*9), 1.7), .02) * np.minimum(1, t/.003) * .34 * v
def sf_stab(ms, v=1): t = zt(.5); x = sum(saege(midi(m) * q, t, 14) for m in ms for q in (.993, 1.0, 1.007)) / len(ms) / 1.5; return aus(hart(hp(tp(x, 3400), 220) * np.exp(-t*8), 1.5), .06) * .34 * v
# ---------- Das Stück ----------
def sf_leit(s, t, m, v, art="leit", tief=0):       # ein Melodieton mit Echo auf den nächsten Achteln, links und rechts im Wechsel
    x = fest(("sf", art, m - tief), lambda: sf_ton(m - tief) if art == "leit" else sf_glas(m - tief)); s.an(x, t, v, 0, .35)
    for k, (e, p) in enumerate(((.26, -.7), (.12, .7), (.05, -.4)), 1): s.an(x, t + k * TB / 2, v * e, p, .3)
def thema(t0, t1, art="voll", v=1.0):       # art: voll (alles), druck (Gefahr, Flucht), ruhig (ohne Bassdrum), trauer (kein Beat)
    q0, q1 = int(np.ceil(t0 / TB * 4 - .05)), int(np.ceil(t1 / TB * 4 - .05)); T = Spur(); pump = np.ones(len(T.l)); u = .8 * v
    for q in range(q0, q1):
        t = q * TB / 4; r = q - max(a for a in SF_AB if a * 4 <= q) * 4; k, tk = r % 16, r // 16 % 4; g = SF_GRUND[tk]; beat = r % 4 == 0
        if art in ("voll", "druck"):
            if beat:
                M.an(fest("kick", tkick), t, .86 * u); T.an(fest(("sfg", g), lambda: tgroll(midi(g - 12))), t + TB * .22, .5 * u); i = int(t * SR); n = min(int(TB * SR), len(pump) - i); pump[i:i+n] = 1 - .62 * np.exp(-zt(TB)[:n] * 11)
                if k in (4, 12): M.an(fest("klatsch", tklatsch), t, 1.3 * u, 0, .2)
            if SF_BASS[k] is not None: b = g + SF_BASS[k]; T.an(fest(("sfb", b), lambda: sf_bass(b)), t, .95 * u)
            if k in (12, 14): T.an(fest(("sfs", tk), lambda: sf_stab(SF_AKK[tk])), t, (1.25 if k == 12 else .9) * u, (-.3, .3)[k == 14], .4)       # Antwort auf die vier Töne
            if art == "druck" and r % 4: T.an(tsaeure(g + 12 + (0, 0, 1, 0, 0, 3, 0, 1)[r % 8], 480 + 700 * (.5 + .5*np.sin(q * .05)) + 160 * (r % 4)), t, 1.25 * u, .15, .08)
        if art != "trauer":
            M.an(fest("hc", lambda: hat(1.1, .03)), t, (.4, .65, 0, .65)[r % 4] * u, -.35)
            if r % 4 == 2: M.an(fest("ho", lambda: hat(1.4, .09)), t, (2.0 if art != "ruhig" else 1.1) * u, .25)
            for p, m in SF_MEL[tk]:
                if p == k: sf_leit(T, t, m, {"voll": .8, "druck": .62, "ruhig": .62}[art] * v, "glas" if art == "ruhig" else "leit", 12 if art == "druck" else 0)
        else:
            k, tk = r % 32, r // 32 % 4       # halbes Tempo
            for p, m in SF_MEL[tk]:
                if p * 2 == k: sf_leit(T, t, m, .5 * v, "glas", 12)
            if k % 16 == 0: M.an(fest("herz", lambda: herz(.8)), t, .5 * v)
        if art in ("ruhig", "trauer") and (k == 0 or q == q0): d = min((32 if art == "trauer" else 16) - k, q1 - q) * TB / 4; T.an(flaeche(SF_FLAECHE[tk], d + .25, 1.05 * v, 800), t, 1, 0, .5)
    for a in "lrh": x = getattr(T, a); x *= pump; getattr(M, a)[:] += x
def logo(t, v=1.0, schluss=False):       # das Wasserzeichen: die vier Töne frei und groß. schluss: endet auf dem Grundton
    M.an(boom(.9), t, .6 * v, 0, .3); M.an(sf_stab((50, 62, 65, 69)), t, .9 * v, 0, .5)
    for p, m in SF_MEL[0]: sf_leit(M, t + p * TB / 4, m, 1.35 * v); sf_leit(M, t + p * TB / 4, m, .6 * v, "leit", 12); M.an(fest(("sf", "glas", m + 12), lambda: sf_glas(m + 12)), t + p * TB / 4, .5 * v, 0, .6)
    if schluss: e = t + 4 * TB; [M.an(fest("kick", tkick), t + b * TB, .7 * v) for b in range(4)]; M.an(boom(1.1, 2.0), e, .9 * v, 0, .4); M.an(sf_stab((38, 50, 57, 62, 65), 1.2), e, 1.2 * v, 0, .7); M.an(sf_ton(74, .9), e, 1.1 * v, 0, .6); M.an(sf_glas(86, 2.0), e, .6 * v, 0, .7)
def erkennung(titel, akte, teile, v=1.0):       # titel: Beginn der Titelkarte, akte: Zeitpunkt des Schlussstempels, teile: [(von, bis, art), ...] lückenlos ab der Titelkarte bis zur Schlussszene
    b = int(round(titel / TB)); w = (int(np.ceil(akte / TB + .15))) * TB; SF_AB[:] = [0, b]; titel = b * TB
    if w + 4 * TB + .9 > D: print(f"ACHTUNG: Das Schlusslogo braucht nach dem Stempel mehr Platz, 'ende' in pausen.json um {w + 4 * TB + .9 - D:.2f} s erhöhen")
    M.an(boom(1.0), 0, .7 * v, 0, .3); thema(0, titel - TB, "voll", .8 * v); logo(0, .4 * v); anlauf(titel - TB, titel, .8 * v); logo(titel, v)
    for x, y, art in teile: thema(max(x, titel), y, art, .8 * v)       # unter der Stimme etwas leiser als die freien Logos
    M.an(flaeche(SF_FLAECHE[0], max(.5, w - teile[-1][1] + .2), 1.2 * v, 800), teile[-1][1], 1, 0, .4); logo(w, 1.15 * v, schluss=True)
