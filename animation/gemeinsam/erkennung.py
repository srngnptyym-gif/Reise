"""Erkennungsmusik von Schattenfakten: dasselbe Stück in jedem Film, damit man den Kanal am Klang erkennt. Wird von bau/ton.py nach klang.py geladen.

Fest und in jedem Film gleich: 136 BPM, d-Moll mit Gis, Akkorde D D B A, die gesungene Melodie SF_LIED (ihr Anfang D A Gis F liegt im Rhythmus von „Schat-ten-fak-ten“), Leitklang, Bass, Schlagzeug.
Ablauf, auch immer gleich: Die Melodie allein, ohne Beat -> Spannung -> Drop auf der Titelkarte -> dieselbe Melodie von vorn mit Techno-Beat, der bis zum Schluss bleibt.
Pro Film anders ist nur, wo welcher Teil läuft: erkennung(titel, akte, [(von, bis, art), ...]).
"""
from scipy.signal import lfilter as _lf
SF_GRUND = (38, 38, 34, 33); SF_FLAECHE = ((50, 57, 62, 65), (50, 57, 62, 65), (46, 58, 62, 65), (45, 57, 61, 64))
SF_MEL = ((0, 74), (3, 81), (6, 80), (10, 77))       # das Wasserzeichen, der Anfang der Melodie
SF_LIED = (((0, 3, 74), (3, 3, 81), (6, 4, 80), (10, 2, 77), (12, 2, 76), (14, 2, 77), (16, 3, 74), (19, 3, 77), (22, 6, 81), (28, 2, 79), (30, 2, 77), (32, 3, 82), (35, 3, 81), (38, 4, 79), (42, 2, 77), (44, 2, 79), (46, 2, 77), (48, 3, 76), (51, 3, 77), (54, 4, 76), (58, 6, 73)),
           ((0, 3, 81), (3, 3, 84), (6, 6, 86), (12, 2, 84), (14, 2, 81), (16, 3, 80), (19, 3, 81), (22, 6, 77), (28, 2, 76), (30, 2, 77), (32, 3, 79), (35, 3, 82), (38, 4, 81), (42, 2, 79), (44, 2, 77), (46, 2, 76), (48, 3, 77), (51, 3, 76), (54, 4, 73), (58, 6, 69)))       # zwei Strophen zu vier Takten: (Sechzehntel, Länge, Ton)
SF_FOLGE = (0, 1, 0, 0, 1, 0)       # Reihenfolge der Strophen ab dem Drop
SF_BASS = (None, 0, 0, 12, None, 0, 0, 12, None, 0, 12, 0, None, 0, 7, 12); SF_AB = [0]; LEIT = Spur()       # LEIT: eigene Spur der Melodie, mischen.py senkt sie unter der Stimme stärker ab als den Beat. SF_AB: Schläge, auf denen die Melodie neu beginnt (Filmanfang und Drop)
# ---------- Klänge, die nur diese Musik hat ----------
def sf_kurve(noten, biegen=0):       # eine Stimme singt die ganze Zeile: Töne gleiten ineinander, lange Töne schwingen. Gibt Phase und Lautstärke zurück
    n = int((max(a + l for a, l, _ in noten) * TB / 4 + .45) * SR); t = np.arange(n) / SR; ziel, env, vib = np.full(n, float(noten[0][2])), np.zeros(n), np.zeros(n)
    for i, (a, l, m) in enumerate(noten):
        x0 = int(a * TB / 4 * SR); x1 = int(noten[i+1][0] * TB / 4 * SR) if i + 1 < len(noten) else n; s = t[x0:x1] - t[x0]; d = l * TB / 4
        ziel[x0:x1] = m; env[x0:x1] = (1 - .5 * np.exp(-s * 34)) * (1.08 - .3 * np.minimum(1, s / .7)) * np.exp(-np.maximum(0, s - d) * 20); vib[x0:x1] = .2 * np.clip((s - .14) / .22, 0, 1)
        if biegen and i == len(noten) - 1: ziel[x0:x1] += biegen * np.clip(s / d, 0, 1) ** 2.2
    k = np.exp(-1 / (.02 * SR)); ziel = _lf([1 - k], [1, -k], ziel, zi=[ziel[0] * k])[0]; k = np.exp(-1 / (.004 * SR)); env = _lf([1 - k], [1, -k], env)
    return 2 * np.pi * np.cumsum(midi(ziel + vib * np.sin(2 * np.pi * 5.6 * t))) / SR, env
def sf_gesang(noten, biegen=0):       # Leitklang allein: hohl und hauchig wie ein Blasinstrument
    p, e = sf_kurve(noten, biegen); x = sum(np.sin(p * k + k * .4) * g for k, g in enumerate((1, .2, .42, .13, .2, .07, .1, .04, .05), 1)); return hart(x * e, 1.15) * .3 + bp(rnd.standard_normal(len(p)), 1400, 5200) * e * .016
def sf_saegen(noten, q, biegen=0): p, e = sf_kurve(noten, biegen); p = p * q; return tp(sum(np.sin(p * k + k * .9) / k for k in range(1, 13)), 4200) * e * .17       # dazu ab dem Drop breite Sägezähne, links und rechts verstimmt
def sf_unter(noten): p, e = sf_kurve(noten); return (np.sin(p / 2) + .35 * np.sin(p * 1.5)) * e * .2       # und dieselbe Melodie eine Oktave tiefer
def sf_glas(m, d=1.5, v=1): t = zt(d); f = midi(m); return aus((np.sin(2*np.pi*f*t + 1.4*np.exp(-t*7)*np.sin(2*np.pi*f*3.5*t)) * np.exp(-t*2.8) + .3*np.sin(2*np.pi*f*2.003*t) * np.exp(-t*5)) * np.minimum(1, t/.003), .1) * .3 * v
def sf_bass(m, d=.13, v=1): t = zt(d); f = midi(m); x = tp(saege(f, t, 16), 750) + .8*np.sin(2*np.pi*f*t); return aus(hart(x * np.exp(-t*9), 1.7), .02) * np.minimum(1, t/.003) * .34 * v
def sf_stab(ms, v=1): t = zt(.5); x = sum(saege(midi(m) * q, t, 14) for m in ms for q in (.993, 1.0, 1.007)) / len(ms) / 1.5; return aus(hart(hp(tp(x, 3400), 220) * np.exp(-t*8), 1.5), .06) * .34 * v
def sf_kick(v=1):       # harte Techno-Bassdrum: tiefer Schlag, stark angezerrt, mit Knall vorn und langem Nachdruck. Nutzer am 24.12.2026: „Mach den Beat noch bisschen härter“
    t = zt(.42); p = 2 * np.pi * (50 * t + 5.4 * (1 - np.exp(-t * 34)) + .9 * (1 - np.exp(-t * 260))); x = hart(np.sin(p) * np.exp(-t * 7) * 1.9, 2.6) * .78
    biss = bp(hart(np.sin(p) * np.exp(-t * 9) * 3, 4), 130, 3200) * np.exp(-t * 14) * .9; knall = bp(rau(.42), 1500, 7000) * np.exp(-t * 170) * 1.5
    return aus((x + biss + knall) * np.minimum(1, t / .0008) * np.exp(-np.maximum(0, t - .27) * 22), .04) * .74 * v
def sf_becken(d=1.6, v=1): t = zt(d); return hp(rau(d), 4500) * np.exp(-t*3.2) * .2 * v
# ---------- Das Stück ----------
def singe(s, t, noten, v, voll=0.0, name=None, biegen=0):       # eine Zeile der Melodie ab t, mit leisem Echo. voll: Anteil der Techno-Schichten
    f = (lambda n, bau: fest(("sf", name, n), bau)) if name is not None else (lambda n, bau: bau())
    x = f("g", lambda: sf_gesang(noten, biegen)); s.an(x, t, v, 0, .38); s.an(x, t + .75 * TB, .13 * v, -.7, .3); s.an(x, t + 1.5 * TB, .06 * v, .7, .3)
    if voll: s.an(f("l", lambda: sf_saegen(noten, .9945, biegen)), t, voll * v, -.55, .25); s.an(f("r", lambda: sf_saegen(noten, 1.0055, biegen)), t, voll * v, .55, .25); s.an(f("u", lambda: sf_unter(noten)), t, voll * v, 0, .1)
def thema(teile, ende, v=1.0):       # alles ab dem Drop. art: voll (alles), druck (Gefahr, Flucht), ruhig (Beat ohne Klatschen und Bass, Melodie nur gesungen), trauer (Beat dumpf wie hinter einer Wand, Melodie nur gesungen, leise)
    b0 = SF_AB[-1]; T, L, W = Spur(), Spur(), Spur(); pump, zart, breit = np.ones(len(T.l)), np.zeros(len(T.l)), np.zeros(len(T.l)); u = .8 * v; q1 = int(round(ende / TB * 4))
    for x, y, art in teile: i, j = int(x * SR), int(y * SR); zart[i:j] = {"voll": 1.0, "druck": .8, "ruhig": .95, "trauer": .75}[art]; breit[i:j] = {"voll": 1.0, "druck": .7, "ruhig": 0, "trauer": 0}[art]
    for k in range(b0, q1 // 4 + 1, 16):       # die Melodie läuft durch, je Teil wechselt nur ihre Klangfarbe
        nr = SF_FOLGE[(k - b0) // 16 % len(SF_FOLGE)]; n = [(a, min(l, q1 - k * 4 - a), m) for a, l, m in SF_LIED[nr] if a < q1 - k * 4]
        if n: na = nr if len(n) == len(SF_LIED[nr]) else None; singe(L, k * TB, n, .68 * v, 0, na); [W.an(x, k * TB, .72 * v, p, .25) for x, p in ((sf_saegen(n, .9945), -.55), (sf_saegen(n, 1.0055), .55), (sf_unter(n), 0))]
    for q in range(b0 * 4, q1):
        t = q * TB / 4; art = next((c for x, y, c in teile if x - .06 <= t < y - .06), teile[-1][2]); r = q - b0 * 4; k, tk = r % 16, r // 16 % 4; g = SF_GRUND[tk]; dumpf = art == "trauer"; laut = art in ("voll", "druck")
        if r % 4 == 0:
            M.an(fest("kick_dumpf", lambda: tp(tkick(), 130) * 1.25) if dumpf else fest("sfkick", sf_kick), t, {"voll": 1.12, "druck": 1.16, "ruhig": .88, "trauer": .68}[art] * u)
            i = int(t * SR); n = min(int(TB * SR), len(pump) - i); pump[i:i+n] = 1 - (.3 if dumpf else .78) * np.exp(-zt(TB)[:n] * 9.5)
            if not dumpf: T.an(fest(("sfg", g), lambda: tgroll(midi(g - 12))), t + TB * .22, (.56 if laut else .4) * u)
            if laut and k in (4, 12): M.an(fest("klatsch", tklatsch), t, 1.4 * u, 0, .22)
        if laut:
            if SF_BASS[k] is not None: b = g + SF_BASS[k]; T.an(fest(("sfb", b), lambda: sf_bass(b)), t, 1.02 * u)
            if art == "druck" and r % 4: T.an(tsaeure(g + 12 + (0, 0, 1, 0, 0, 3, 0, 1)[r % 8], 480 + 700 * (.5 + .5*np.sin(q * .05)) + 160 * (r % 4)), t, 1.0 * u, .15, .08)
        if not dumpf:
            M.an(fest("hc", lambda: hat(1.1, .03)), t, (.4, .6, 0, .6)[r % 4] * u, -.35)
            if r % 4 == 2: M.an(fest("ho", lambda: hat(1.4, .09)), t, (2.2 if laut else 1.0) * u, .25)
        if k == 0: d = min(16, q1 - q) * TB / 4; T.an(flaeche(SF_FLAECHE[tk], d + .25, (.55 if laut else .95) * v, 800), t, 1, 0, .5)
    k = np.exp(-1 / (.05 * SR)); zart, breit = (_lf([1 - k], [1, -k], x) for x in (zart, breit)); sanft = .55 + .45 * pump
    for a in "lrh": getattr(M, a)[:] += getattr(T, a) * pump; getattr(LEIT, a)[:] += (getattr(L, a) * zart + getattr(W, a) * breit) * sanft
def logo(t, v=1.0):       # Schluss: das Wasserzeichen frei und groß, endet auf dem Grundton
    M.an(boom(.9), t, .6 * v, 0, .3); M.an(sf_stab((50, 62, 65, 69)), t, .7 * v, 0, .5); singe(M, t, [(0, 3, 74), (3, 3, 81), (6, 4, 80), (10, 6, 77), (16, 7, 74)], 1.15 * v, 1.0)
    for p, m in SF_MEL: M.an(fest(("sf", "glas", m + 12), lambda: sf_glas(m + 12)), t + p * TB / 4, .4 * v, 0, .6)
    e = t + 4 * TB; [M.an(fest("sfkick", sf_kick), t + b * TB, .7 * v) for b in range(4)]; M.an(boom(1.1, 2.0), e, .9 * v, 0, .4); M.an(sf_stab((38, 50, 57, 62, 65), 1.2), e, 1.1 * v, 0, .7); M.an(sf_glas(86, 2.0), e, .5 * v, 0, .7)
def auftakt(t1, v=1.0):       # Anfang bis zum Drop bei t1: die Melodie allein über einem liegenden Klang, die letzten zwei Schläge bleiben auf einem Ton stehen, der hochgezogen wird
    b = int(round(t1 / TB)); h = (b - 2) * 4; n = [(a, min(l, h - a), m) for a, l, m in SF_LIED[0] if a < h] + [(h, 7, 81)]
    M.an(boom(.8, 1.8), 0, .6 * v, 0, .4); singe(LEIT, 0, n, 1.05 * v, 0, None, 5); M.an(np.sin(2*np.pi*midi(38)*zt(t1)) * .07 * np.minimum(1, zt(t1) / .3), 0, v)
    for k in range(0, b, 4): m = min(4, b - k); M.an(flaeche(SF_FLAECHE[k // 4 % 4] if k < b - 2 else SF_FLAECHE[3], m * TB + .15, .9 * v, 900), k * TB, 1, 0, .5)
    e = t1 - TB / 4; w = 3 * TB; M.an(ansteig(w, 1.5), e - w, .8 * v, 0, .25)
    for i in range(8): M.an(fest("klatsch", tklatsch), e - 2 * TB + i * TB / 4, (.1 + .05 * i) * v, 0, .15)       # dichter werdendes Klatschen
    i, j = int(e * SR), int(t1 * SR); f = int(.012 * SR)
    for s in (M.l, M.r, M.h, LEIT.l, LEIT.r, LEIT.h): s[i:i+f] *= np.linspace(1, 0, f); s[i+f:] = 0       # ein Atemzug Stille, dann der Drop
def erkennung(titel, akte, teile, v=1.0):       # titel: Beginn der Titelkarte = Drop, akte: Zeitpunkt des Schlussstempels, teile: [(von, bis, art), ...] lückenlos ab der Titelkarte bis zur Schlussszene. Vor allen anderen M.an(...) aufrufen
    b = int(round(titel / TB)); w = int(np.ceil(max(akte / TB + .15, Z["saetze"][-1]["b"] / TB - .1 if Z["saetze"] else 0))) * TB; SF_AB[:] = [0, b]; titel = b * TB
    if w + 4 * TB + .9 > D: print(f"ACHTUNG: Das Schlusslogo braucht nach dem Stempel mehr Platz, 'ende' in pausen.json um {w + 4 * TB + .9 - D:.2f} s erhöhen")
    if not 8 <= b <= 16: print(f"ACHTUNG: Der Drop liegt auf Schlag {b} ({titel:.1f} s), gut sind 9 bis 14 (4 bis 6,2 s)")
    for (_, y, _), (x, _, _) in zip(teile, teile[1:]):
        if abs(x - y) > .05: print(f"ACHTUNG: Musiklücke von {y:.1f} bis {x:.1f} s, der Beat soll nach dem Drop durchlaufen")
    auftakt(titel, .85 * v); M.an(boom(1.3, 1.9), titel, 1.0 * v, 0, .35); M.an(sf_becken(), titel, 1.0 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), titel, .8 * v, 0, .5)
    teile = [(max(x, titel) if i else titel, y, art) for i, (x, y, art) in enumerate(teile)]; e = teile[-1][1]
    if e < w - .05: teile.append((e, w, "ruhig"))       # Schlussszene: ruhiger Beat bis zum Logo
    thema(teile, w, .85 * v); logo(w, 1.1 * v)
    for x, _, art in teile[1:-1]:
        if art != "trauer": M.an(sf_becken(1.2), int(round(x / TB)) * TB, .45 * v, .2, .3)
