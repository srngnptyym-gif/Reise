# Titanic: Geräusche (G) und eigene Musik (M). Ein Walzer in d-Moll wie vom Bordorchester, der mit der Geschichte kippt.
# ---------- Instrumente dieses Films ----------
def streicher(m, d, v=1, hell=2300, an=.09, trem=0):
    t = zt(d + .16); f = midi(m) * (1 + .0045 * np.sin(2*np.pi*5.3*t) * np.minimum(1, t / .4)); p = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * q * p + k * j) / k for j, q in enumerate((.9968, 1.0, 1.0034)) for k in range(1, 13) if midi(m) * k < 9000) / 3
    e = np.minimum(1, t / an) * np.minimum(1, (d + .16 - t) / .16); return tp(x, hell) * e * (1 - .45 * (trem > 0) * (.5 + .5 * np.sin(2*np.pi*trem*t))) * .24 * v
def klavier(m, d=1.7, v=1):
    t = zt(d); f = midi(m); return aus(sum(np.sin(2*np.pi*f*k*(1 + .0004*k*k)*t) * np.exp(-t*(1.5 + .8*k)) / k ** 1.15 for k in range(1, 9)) * np.minimum(1, t/.003) + bp(rau(d), 700, 2600) * np.exp(-t*120) * .25, .1) * .3 * v
def spieluhr(m, d=1.6, v=1): t = zt(d); f = midi(m); return aus((np.sin(2*np.pi*f*t) * np.exp(-t*3) + .45*np.sin(2*np.pi*f*3.01*t) * np.exp(-t*7) + .2*np.sin(2*np.pi*f*6.2*t) * np.exp(-t*16)) * np.minimum(1, t/.002)) * .26 * v
MOLL = dict(harm=[(38, (57, 62, 65)), (38, (57, 62, 65)), (43, (58, 62, 67)), (33, (57, 61, 64)), (38, (57, 62, 65)), (34, (58, 62, 65)), (33, (57, 61, 67)), (38, (57, 62, 65))],
    mel=[(0, 81, 2), (2, 77, 1), (3, 76, 1), (4, 77, 1), (5, 74, 1), (6, 79, 2), (8, 82, 1), (9, 81, 1), (10, 79, 1), (11, 76, 1), (12, 77, 2), (14, 74, 1), (15, 74, 1), (16, 77, 1), (17, 82, 1), (18, 81, 1), (19, 79, 1), (20, 73, 1), (21, 74, 3)])
DUR = dict(harm=[(38, (57, 62, 66)), (38, (57, 62, 66)), (43, (59, 62, 67)), (33, (57, 61, 64)), (38, (57, 62, 66)), (43, (59, 62, 67)), (33, (57, 61, 67)), (38, (57, 62, 66))], mel=[(k, {77: 78, 82: 83}.get(m, m), d) for k, m, d in MOLL["mel"]])
def salon(t0, t1, bpm, s=MOLL, v=1.0, geige=1.0, klav=0.0, uhr=0.0, begleit=1.0, start=0, tief=1.0, wirbel=0.0):
    a = 60 / bpm; k = 0
    while t0 + k * a < t1 - .03:
        t = t0 + k * a; q = (k + start) % 24; g, ak = s["harm"][q // 3]
        if q % 3 == 0: M.an(bass(g, a * 1.7), t, .95 * v * tief); M.an(kick(.45), t, .55 * v * tief)
        else: [M.an(streicher(m, a * .3, .75, 2000, .02), t, .6 * v * begleit, -.35, .2) for m in ak]; M.an(klack(.35), t, .3 * wirbel * v, .4)
        if wirbel and q % 3 == 2: M.an(snare(.4), t + a / 2, .4 * wirbel * v, .1, .1)
        for b, m, d in s["mel"]:
            if b != q: continue
            d2 = min(d * a, t1 - t)
            if geige: M.an(streicher(m, d2 * .95, 1.0), t, .95 * v * geige, .22, .35)
            if klav: M.an(klavier(m, 1.5), t, .95 * v * klav, .1, .3); M.an(klavier(m - 12, 1.5), t, .5 * v * klav, -.1, .3)
            if uhr: M.an(spieluhr(m + 12, 1.5), t, .8 * v * uhr, .1, .45)
        k += 1
TIPP = [1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1]
def morse(k, f=620, v=1.0, bis=None, pan=.2):       # Ton genau dann, wenn die Taste im Bild gedrückt ist (tipp in szenen.js)
    d = (bis or ez(k)) - sz(k); t = zt(d); b = np.floor(t * 30) / 30; q = (b + .002) * BPM / 15; an = tp(np.array(TIPP)[q.astype(int) % 16] * (q % 1 < .72).astype(float), 90, 1)
    G.an(tp(saege(f, t, 6), 2600) * an * .2 * np.minimum(1, (d - t) / .03), sz(k), v, pan, .12)
def horn(d=1.3, v=1): t = zt(d); return tp(sum(saege(1, np.cumsum(f * (1 - .03 * np.exp(-t*9))) / SR, 10) for f in (87, 110, 131)), 900) * np.minimum(1, t/.12) * np.minimum(1, (d-t)/.35) * .16 * v
def meer(d, v=1): t = zt(d); return (tp(rau(d), 420) * (.6 + .4*np.sin(2*np.pi*.31*t)) * 1.5 + bp(rau(d), 700, 2600) * .1) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .28 * v
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def abfall(d=.8, f=420, v=1): t = zt(d); return tp(saege(1, np.cumsum(f * np.exp(-t*3.4)) / SR, 8), 1500) * np.minimum(1, (d-t)/.2) * .22 * v
# ---------- Geräusche ----------
G.an(boom(1.1), .02, .8, 0, .3); morse(1, 620, .55); G.an(knistern(2.0, 1.2), .05, .7, .3)
G.an(meer(2.0), sz(2), .7); w = WT("abwuerg", 4) + .25; G.an(holz(2.0), w, 1.0, 0, .3); G.an(boom(.9), w, .8, 0, .3)
G.an(ansteig(.7), sz(3) - .7, .45, 0, .2); G.an(boom(1.2), sz(3), .9, 0, .3); [G.an(holz(.9 + k * .1), sz(3) + .1 + k * TB / 4, .72, 0, .25) for k in range(3)]
G.an(horn(1.2), sz(4) - .1, .6, -.1, .5); G.an(meer(ez(4) - sz(4) + .2), sz(4), .55)
G.an(plopp(300, 1.0), sz(5) + .05, .8); G.an(boom(.7, .9), sz(5) + .44, .6, 0, .2); G.an(wisch(.28), sz(5) + .4, .8, .4); [G.an(klack(.8), sz(5) + .1 + k * .25, .35, -.4, .1) for k in range(8)]
for k in range(6): G.an(holz(.8), sz(6) + .24 + k * .3, .7, (-1) ** k * .35, .15); G.an(futter(.12, .8), sz(6) + .2 + k * .3, .5, (-1) ** k * .35)
w = WT("chef", 6); G.an(futter(.5, 1.0), w - .2, .8, .1); G.an(plopp(700, .8), w + .32, .6, .1, .2); G.an(pling(2093, .7), E("chef") - .08, .45, 0, .4)
for k, a in enumerate((.82, 1.02, 1.22, 1.42)): G.an(holz(.9), sz(8) + a + .12, .75, (-1) ** k * .4, .15); G.an(futter(.14), sz(8) + a, .6, (-1) ** k * .4)
G.an(motor(ez(10) - sz(9), 46, 1.5), sz(9), .45); G.an(meer(ez(9) - sz(9), 1.4), sz(9), .6); G.an(horn(.8, 1.1), sz(9) + .05, .55, 0, .4); [G.an(metall(1250, .5, .7), sz(10) + q, .4, .2, .3) for q in (.03, .2)]
G.an(wind(ez(11) - sz(11)), sz(11), 1.0); G.an(plopp(900, .8), sz(11) + 1.25, .6, .3, .3); G.an(knarren(.7, .5), sz(11) + .4, .3, -.3, .3)
G.an(wind(ez(12) - sz(12)), sz(12), 1.0); [G.an(knarren(.5, .9), sz(12) + q, .5, p, .4) for q, p in ((.1, -.5), (.8, .5))]; [G.an(pling(1568, .5), sz(12) + q, .3, .1, .5) for q in (.05, .3, .55, 1.1, 1.3)]
morse(13, 470, 1.0); morse(14, 620, .85); [G.an(futter(.15), sz(14) + .1 + k * .3, .45, (-1) ** k * .5) for k in range(4)]
for k in range(3): G.an(wisch(.24), max(sz(15) - .05, sz(15) - .16 + k * .54), .7, .4)
morse(16, 620, .95); G.an(knistern(ez(16) - sz(16), 1.6), sz(16), .9, .3); G.an(ansteig(.8), sz(17) - .8, .5, 0, .2)
G.an(boom(1.2), sz(17), 1.0, 0, .35); G.an(holz(1.6), sz(17) + .05, .9, 0, .3); morse(17, 620, .45)
G.an(holz(.8), sz(18) + .03, .7, -.3, .2); [G.an(knarren(.25, .6), sz(18) + .1 + k * .42, .45, -.3, .2) for k in range(3)]; morse(18, 620, .7)
w = WT("ab", 4); G.an(summen(w - sz(19), .8), sz(19), .4, .3); G.an(klack(2.0), w - .02, 1.0, .3, .3); G.an(metall(260, .6, .8), w, .7, .3, .3); G.an(abfall(.8, 380), w, .8, .2, .3)
[G.an(schnarchen(.8), sz(20) + .1 + k * .85, .62, -.2, .2) for k in range(2)]
G.an(wind(ez(21) - sz(21), 1.2), sz(21), 1.0); [G.an(glocke(880, 1.6, 1.3), sz(21) + .52 + k * .33, 1.0, -.4, .35) for k in range(4)]; G.an(schlag(.9), sz(21) + .5, .5)
G.an(boom(1.2), sz(22), .7, 0, .4); G.an(ansteig(1.1), sz(23) - 1.1, .55, 0, .3); G.an(meer(ez(22) - sz(22), 1.3), sz(22), .5)
q = sz(23) + .02; n = E('spaet') + .02; G.an(boom(1.3, .5), q - .06, .9, 0, .3); G.an(blitz(.8), q - .06, .6, -.2, .2); G.an(boom(1.3, 1.6), n, .9, 0, .5); G.an(metall(92, 1.6, 2.0), n, 1.0, -.2, .5); [G.an(knarren(.5, 1.8), n + k * .3, .8, -.4 + k * .3, .4) for k in range(3)]; [G.an(pling(rnd.uniform(1800, 4200), .3), q + .05 + k * .055, .3, rnd.uniform(-.7, .7), .3) for k in range(20)]; G.an(meer(1.7, 1.6), q, .5)
morse(24, 700, .8); [G.an(metall(740, .5, .9), sz(24) + .02 + k * .45, .5, -.4, .3) for k in range(4)]
q = sz(25); G.an(wisch(.7, 1.0), q + .02, .6, -.4, .2); G.an(blitz(1.0), q + .7, .8, -.4, .5); G.an(boom(.6, 1.0), q + .7, .5, -.4, .5); G.an(funkeln(1, .9, 16), q + .75, .45, -.4, .5); G.an(meer(ez(25) - q), q, .7); G.an(plopp(760), q + .42, .6, .5, .2)
G.an(wind(ez(26) - sz(26), .7), sz(26), 1.0, 0, .3); G.an(knarren(.8, .6), sz(26) + .5, .35, -.4, .5); [G.an(klack(.7), sz(26) + .3 + k * .5, .4, .4, .5) for k in range(4)]
[G.an(knarren(.4, 1.0), sz(27) + .05 + k * .45, .6, (-.4, .4, -.4)[k], .3) for k in range(3)]; G.an(holz(1.1), sz(27) + .12, .7, -.4, .3); G.an(holz(1.0), sz(27) + .55, .7, .4, .3); G.an(murmeln(1.3, .8), sz(27), .6, 0, .3)
[G.an(plopp(420 + k * 22 if k < 12 else 260, .55), sz(28) + .06 + k * .035, .55, (k % 6 - 2.5) * .2, .15) for k in range(22)]; G.an(schlag(1.0), sz(28) + .45, .8)
w = WT("strom", 5) + .1; morse(29, 620, .7, w); G.an(summen(w - sz(29), .8), sz(29), .35, .3); G.an(knarren(1.1, 1.3), sz(29) + .2, .6, -.3, .5); G.an(abfall(1.0, 300, 1.2), w, .6, 0, .4); G.an(boom(.7, 1.0), w, .6, 0, .4); G.an(meer(ez(29) - sz(29), 1.2), sz(29), .6)
G.an(meer(ez(31) - sz(30), .7), sz(30), .8, 0, .2); G.an(wind(ez(31) - sz(30), .7), sz(30), .8, 0, .3)
G.an(futter(.3), sz(32) + .05, .6); w = WT("pflicht", 3) + .08; G.an(holz(2.0), w, 1.0, 0, .3); G.an(boom(.8), w, .7, 0, .3)
[G.an(klack(.8), sz(33) + .05 + k * .12, .4, -.4, .1) for k in range(18)]; morse(33, 780, .6); G.an(plopp(900, .7), sz(33) + .3, .5, -.4, .2)
G.an(boom(1.0), sz(34), .8, 0, .35); G.an(plopp(520, 1.1), sz(34) + .18, .8, 0, .3); [G.an(schlag(1.1), sz(k), .8, (-.3, .3)[k - 35], .2) for k in (35, 36)]
G.an(wisch(.4), sz(37) + .15, .6); w = WT("akte", 1) + .13; G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .6, 0, .4)
e = WT("akte", 1) + .75; G.an(knarren(.35, .7), e + .1, .5, 0, .2); G.an(meer(1.6, .8), e + .2, .6, .2); G.an(schlag(1.2), e + 1.83, .9); G.an(holz(1.0), e + 1.83, .7, 0, .3)
# ---------- Musik: Techno, 132 BPM, d-Moll ----------
GRUND = 38; x = round((WT("abwuerg", 4) + .12) / TB * 2) / 2 * TB
techno(0, x, .85, saeure=.55); einsatz(x, .7)                                            # bricht genau mit dem Stempel „ABGEWÜRGT“ ab
anlauf(sz(3) - TB, sz(3), .8); einsatz(sz(3)); techno(sz(3), sz(4), saeure=.4)
L = [(0, 74, 2), (3, 77, 2), (6, 81, 3), (10, 79, 2), (13, 77, 2), (16, 74, 2), (19, 76, 2), (22, 77, 3), (26, 73, 2), (29, 74, 3)]     # Melodie
techno(sz(4), sz(6), .9, klatsch=.6, stab=.5); melodie(sz(4), sz(6), L, 32, .75)
techno(sz(6), sz(9), saeure=.5); techno(sz(9), sz(11), .85, saeure=.9)                                    # Warnungen stapeln sich, das Schiff bremst nicht
techno(sz(11), sz(13), .9, kick_=0, groll=0, klatsch=0, stab=.6); M.an(flaeche([50, 57, 62], ez(12) - sz(11), .8), sz(11), .8, 0, .4)
techno(sz(13), sz(14), .9, klatsch=0, bass_=.6, stab=0); anlauf(sz(14) - 2 * TB, sz(14), .7)
techno(sz(14), sz(16), saeure=.3); melodie(sz(14), sz(16), [(q, {77: 78}.get(m, m) + 12, d) for q, m, d in L], 32, .8)     # fröhliche Privatpost
techno(sz(16), sz(17) - TB / 2, saeure=1.0, klatsch=0); einsatz(sz(17), .9); techno(sz(17), sz(18), .85, saeure=.9); techno(sz(18), sz(19), .9, klatsch=0, stab=0)
w = WT("ab", 4); techno(sz(19), w - .02, .85, klatsch=0, saeure=.4, stab=0); M.an(abfall(.9, 147, 1.2), w, .9, 0, .4)      # Gerät aus, Musik aus
M.f = 1.2; still(sz(20), sz(22), .8, herzen=False); [M.an(spieluhr(m + 12, 1.5), sz(20) + k * TB, .45, .1, .5) for k, m in enumerate((74, 73, 69)) if sz(20) + k * TB < ez(20)]
M.f = 1.0; still(sz(22), sz(23), 1.0, akk=(0, 6, 12, 13)); anlauf(sz(23) - 3 * TB, sz(23), .9); einsatz(sz(23), .9); still(sz(23), sz(24), .8, akk=(0, 1, 7, 12))
SOS = [(0, 86, 1), (1, 86, 1), (2, 86, 1), (4, 81, 2), (6, 81, 2), (8, 81, 2), (11, 86, 1), (12, 86, 1), (13, 86, 1)]
techno(sz(24), sz(26), .95, saeure=.6, stab=.7); melodie(sz(24), sz(26), SOS, 16, .42)                          # Notruf als Melodie
still(sz(26), sz(27), 1.0); techno(sz(27), sz(29), .75, klatsch=0, hats=.5, stab=0)
still(sz(29), sz(30), 1.0); M.f = 1.3; still(sz(30), sz(32) - TB, 1.0, herzen=False)
for k, m in enumerate((78, 76, 74, 74, 71, 71, 69)): M.an(streicher(m, TB * 1.6, 1.0, 1900, .1), sz(30) + (k + .5) * TB * 1.5, .42, .1, .6) if sz(30) + (k + 1) * TB * 1.5 < sz(32) else None       # Choral „Bethany" (1856, gemeinfrei)
M.f = 1.0; anlauf(sz(32) - TB, sz(32), .6); techno(sz(32), sz(34), .8, stab=.6); melodie(sz(32), sz(34), L, 32, .75)
einsatz(sz(34), .45); techno(sz(34), sz(37) - TB, .8, saeure=.6, stab=.6); anlauf(sz(37) - 2 * TB, sz(37), .8)
w = WT("akte", 1) + .13; M.an(flaeche([38, 45, 50], w - sz(37), 1.2), sz(37), 1, 0, .4); einsatz(w, .7); techno(round(w / TB) * TB + TB, D - .5, .55, klatsch=.5, saeure=.5, stab=0)
