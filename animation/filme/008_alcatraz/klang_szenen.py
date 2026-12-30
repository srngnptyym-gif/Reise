# Alcatraz 1962: Geräusche (G) und Musik (M). Kino-Format, Kurzfassung: Melodie bis 4,5 s, Stille bis 5,0 s, Drop genau bei 5,0 s (der Kopf schlägt auf), danach Techno mit derselben Melodie, keine Stimme mehr.
sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])       # Szenen hier ab 0 gezählt, wie in szenen.js und ton/szenen.json (in klang.py zählen sie ab 1)
# ---------- Klänge dieses Films ----------
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
schritte = lambda a, n, v=1.3, d=.24, p=.15: [G.an(tritt(v, 380), a + k * d, .85, p * (-1) ** k, .15) for k in range(n)]
def wellen(d, v=1): t = zt(d); return tp(rau(d), 900) * (.45 + .55*np.sin(2*np.pi*.7*t + .6)**2) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.2) * .30 * v
def kratz(d=.4, v=1): t = zt(d); return bp(rau(d), 1800, 5200) * (.6 + .4*np.sin(2*np.pi*9*t)) * np.sin(np.pi*np.minimum(1, t/d)) * .22 * v       # Pinsel, Stift
def schaben(d=.2, v=1): t = zt(d); return (bp(rau(d), 900, 2600) * .5 + bp(rau(d), 3800, 6800) * .35) * np.sin(np.pi*np.minimum(1, t/d))**.6 * .34 * v       # Löffel auf Beton
def tick(v=1): return klack(1.3) * v
def blubb(v=1): return plopp(rnd.uniform(260, 620), v)
def dumpf(v=1): t = zt(.5); return (np.sin(2*np.pi*(62 + 70*np.exp(-t*38))*t) * np.exp(-t*11) * .9 + tp(rau(.5), 700) * np.exp(-t*26) * .9) * v       # Pappe trifft Beton
def rollen(d, v=1): t = zt(d); return tp(rau(d), 380) * (.5 + .5*np.sin(2*np.pi*7*t)**2) * np.minimum(1, t/.05) * np.minimum(1, (d-t)/.1) * .4 * v       # Papierrolle dreht sich
def puste(d=.3, v=1): t = zt(d); return bp(rau(d), 500, 2600) * np.sin(np.pi*np.minimum(1, t/d)) * .3 * v       # Balg drückt Luft
def balg(t, n, v=1): [G.an(akkordeon((62, 65, 69, 65)[k % 4], TB * .45, 1.0), t + k * TB / 2, v, .1 * (-1) ** k, .15) for k in range(n)]; [G.an(akkordeon((50, 57)[k % 2], TB * .4, .9), t + k * TB, v * .8, 0, .1) for k in range(n // 2)]
L = lambda k: ez(k) - sz(k)
# ---------- 0 bis 5 s (Szenen 0 bis 5: kleben, malen, Taschenlampe, abhaken, Griff, Stille) ----------
G.an(rollen(.8, .8), .02, .6, .4, .1); [G.an(futter(.2, .9), .1 + k * .3, .6, .2, .1) for k in range(3)]; [G.an(kratz(.16, 1.0), sz(1) + .05 + k * .2, .6, -.2, .1) for k in range(4)]
schritte(sz(2) + .72, 2, .8, .3); G.an(kratz(.14, 1.6), sz(3) + .28, .9, .2, .1); G.an(futter(.3, 1.0), sz(4) + .02, .8, -.2, .1); G.an(wisch(.2, .7), sz(4) + .28, .6, -.2, .1)
# ---------- ab dem Drop ----------
G.an(boom(1.5), sz(6), 1.0, 0, .3); G.an(dumpf(1.6), sz(6), 1.1, 0, .1); G.an(reissen(.2, 1.0), sz(6) + .03, .7, .2, .1); G.an(dumpf(.7), sz(6) + .34, .7, .1, .1); G.an(holz(.9), sz(6) + .56, .5, .4, .2)
[G.an(metall(330, .5, .9), sz(7) + q, .8, p, .3) for q, p in ((.02, -.3), (.05, .3))]; G.an(seufzer(.5, 2.0), sz(7) + .04, 1.0, 0, .2); [G.an(herz(1.4), sz(7) + .2 + k * .36, .8, 0, .1) for k in range(2)]; [G.an(tick(1.6), sz(8) + k * TB / 4, .8, .15 * (-1) ** k, .3) for k in range(7)]; G.an(wind(L(8), 1.2), sz(8), .6, .3, .4)
[G.an(schaben(.13, 1.6), sz(9) + .02 + k * TB / 3, .9, .2 * (-1) ** k, .15) for k in range(9)]; [G.an(schaben(.13, 1.3), sz(10) + .02 + k * TB / 3, .7, .3, .2) for k in range(9)]; [G.an(kratz(.08, 1.5), sz(10) + .04 + k * TB / 4, .7, -.4, .2) for k in range(12)]
balg(sz(11), 6, 1.0); balg(sz(12), 6, .8); [G.an(schaben(.13, 1.2), sz(12) + .05 + k * TB / 3, .6, .3, .1) for k in range(9)]
[G.an(futter(.14, 1.3), sz(13) + .12 + k * .085, .8, .4 * (-1) ** k, .15) for k in range(12)]; [G.an(futter(.3, 1.0), sz(14) + .1 + k * .4, .6, .2, .1) for k in range(3)]; G.an(puste(.5, .7), sz(14) + .1, .6, .3, .1)
[G.an(puste(TB * .8, 1.6), sz(15) + k * TB, .9, .2 * (-1) ** k, .1) for k in range(3)]; balg(sz(15), 6, .5); [G.an(puste(TB * .8, 1.5), sz(16) + k * TB, .9, -.3, .1) for k in range(3)]; [G.an(knarren(.25, .9), sz(16) + .25 + k * TB, .6, .3, .1) for k in range(2)]; G.an(wellen(L(16), .7), sz(16), .5, .4, .2)
[G.an(metall(410, .3, 1.1), sz(17) + k * TB / 2, .8, .3 * (-1) ** k, .2) for k in range(6)]; G.an(seufzer(.5, 1.6), sz(17) + .3, .8, 0, .2); [G.an(metall(620, .2, .8), sz(18) + .05 + k * TB / 2, .6, .4, .3) for k in range(6)]; G.an(murmeln(.8, 1.5), sz(18) + .1, .6, -.5, .3)
schritte(sz(19) + .03, 6, 1.4, .21); G.an(wind(L(19), 1.6), sz(19), .8, 0, .4); G.an(wellen(L(20) + L(21), 1.5), sz(20), .9, 0, .2); [G.an(puste(.3, 1.2), sz(20) + .1 + k * TB, .7, .3 * (-1) ** k, .2) for k in range(3)]
G.an(holz(.9), sz(21) + .3, .6, .2, .4); G.an(vogel(1.2), sz(21) + .2, .5, .5, .5); G.an(wellen(L(22), .9), sz(22), .6, -.3, .3); [G.an(blubb(.9), sz(22) + .1 + k * .24, .5, -.4, .2) for k in range(5)]
G.an(futter(.25, 1.3), sz(23) + .02, .8, 0, .1); G.an(holz(2.0), sz(23) + .42, 1.0, 0, .3); G.an(boom(.9), sz(23) + .42, .7, 0, .3); [G.an(blubb(1.1), sz(24) + .05 + k * .13, .7, rnd.uniform(-.5, .5), .4) for k in range(12)]; G.an(wellen(L(24), .5), sz(24), .5, 0, .6)
G.an(futter(.3, 1.4), sz(25) + .25, .9, 0, .1); G.an(holz(1.2), sz(25) + .45, .8, 0, .2); G.an(seufzer(.5, 1.4), sz(25) + .8, .7, 0, .2); [G.an(kratz(.1, 1.6), sz(26) + .02 + k * .11, .8, -.2 + .04 * k, .1) for k in range(12)]
[G.an(tick(1.4), sz(27) + k * TB / 2, .7, .1 * (-1) ** k, .3) for k in range(6)]; G.an(pling(988, 1.0), sz(27) + .5, .5, .3, .4); G.an(holz(1.9), sz(28) + .47, 1.0, 0, .3); G.an(pling(740, 1.0), sz(28) + .04, .6, 0, .4)
G.an(wellen(L(29), 1.1), sz(29), .7, 0, .4); G.an(vogel(1.1), sz(29) + .3, .5, -.5, .5); G.an(rollen(L(30), .8), sz(30), .6, .4, .1); [G.an(futter(.2, .9), sz(30) + .2 + k * .4, .6, .2, .1) for k in range(4)]
w = sz(30) - 2 * TB       # Schlusslogo: vier Schläge bis zum Grundton
# ---------- Musik: die Erkennungsmusik, um takt0 verschoben, damit ihr Drop (Schlag 11) genau auf 5,0 s liegt. Alle Zeiten hier in Musikzeit = Filmzeit - takt0 ----------
T0 = Z["takt0"]; dr = 11 * TB; SF_AB[:] = [0, 11]; mz = lambda k: sz(k) - T0; ende = w - T0; v = .85
A_, B_ = Spur(), Spur(); n = [(a, min(l, 40 - a), m) for a, l, m in SF_LIED[0] if a < 40]       # Melodie allein, laut genug zum Mitsummen, zum Ende hin etwas leiser; ab 4,5 s schneidet "stille" in pausen.json alles ab
A_.an(boom(.8, 1.8), 0, .6 * v, 0, .4); singe(B_, 0, n, 1.15 * v); A_.an(np.sin(2*np.pi*midi(38)*zt(dr)) * .07 * np.minimum(1, zt(dr) / .3), 0, v)
for k in range(0, 11, 4): m = min(4, 11 - k); A_.an(flaeche(SF_FLAECHE[k // 4 % 4], m * TB + .15, .9 * v, 900), k * TB, 1, 0, .5)
x = np.arange(len(A_.l)) / SR; g = 10 ** (np.interp(x, [4.5 - T0 - 3 * TB, 4.5 - T0], [4.5, -2]) / 20) * np.clip((4.55 - T0 - x) / .05, 0, 1)
for ziel, q in ((M, A_), (LEIT, B_)):
    for a in "lrh": getattr(ziel, a)[:] += getattr(q, a) * g
M.an(boom(1.5, 1.9), dr, 1.1 * v, 0, .3); M.an(sf_becken(), dr, 1.1 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), dr, .9 * v, 0, .4)
teile = [(dr, mz(8), "voll"), (mz(8), mz(11), "druck"), (mz(11), mz(13), "voll"), (mz(13), mz(17), "druck"), (mz(17), mz(19), "ruhig"), (mz(19), mz(21), "voll"), (mz(21), mz(25), "ruhig"), (mz(25), mz(27), "druck"), (mz(27), ende, "voll")]
thema(teile, ende, .95); logo(ende, 1.0)
for x_ in (7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29): M.an(sf_becken(1.2), mz(x_), .5 * v, .2, .3)
i = int(round(T0 * SR))
for s_ in (M, LEIT):
    for a in "lrh": y = getattr(s_, a); y[i:] = y[:-i].copy(); y[:i] = 0
