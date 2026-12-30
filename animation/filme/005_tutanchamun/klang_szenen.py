# Tutanchamun: Geräusche (G) und Musik (M). Sonderformat wie Goiânia: Melodie bis 4,5 s, Stille bis 5,0 s, Drop genau bei 5,0 s, danach Techno mit derselben Melodie bis zum Schluss, keine Stimme mehr.
# ---------- Klänge dieses Films ----------
def schimmer(d, v=1): t = zt(d); return sum(np.sin(2*np.pi*f*t + p) * (.5 + .5*np.sin(2*np.pi*q*t + p)) for f, q, p in ((1175, .7, 0), (1760, .9, 1), (2349, 1.3, 2), (3520, 1.7, 3))) * np.minimum(1, t/.25) * np.minimum(1, (d-t)/.3) * .05 * v       # Gold
def brumm(d, v=1): t = zt(d); return tp(saege(55, t) + saege(110.6, t) * .5, 420) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.2) * .16 * v
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def stein(d, v=1): t = zt(d); return (tp(rau(d), 260) * 2.2 + bp(rau(d), 300, 900) * .35 * (rnd.random(len(t)) > .4)) * (.7 + .3*np.sin(2*np.pi*11*t)) * np.minimum(1, t/.06) * np.minimum(1, (d-t)/.15) * .5 * v       # schwere Platte schleift
def feder_(d=.3, v=1): t = zt(d); return bp(rau(d), 2200, 7000) * np.sin(np.pi * np.minimum(1, t/d)) ** 2 * .3 * v       # Pinsel im Sand
def muecke_(d, v=1): t = zt(d); f = 590 + 50*np.sin(2*np.pi*3.1*t) + 26*np.sin(2*np.pi*7.3*t); return tp(saege(1, np.cumsum(f)/SR, 8), 3200) * (.55 + .45*np.sin(2*np.pi*2.2*t)) * np.minimum(1, t/.1) * np.minimum(1, (d-t)/.03) * .16 * v
def heulen(d=1.5, v=1): t = zt(d); f = np.interp(t, [0, .3, d*.7, d], [330, 620, 590, 400]) * (1 + .012*np.sin(2*np.pi*5.5*t)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p) + .5*np.sin(2*p) + .25*np.sin(3*p)) * np.minimum(1, t/.18) * np.minimum(1, (d-t)/.4) * .2 * v
def geist_(d=1.2, v=1): t = zt(d); f = 520 + 170*np.sin(2*np.pi*1.4*t - 1); return np.sin(2*np.pi*np.cumsum(f)/SR) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.35) * .13 * v
def zisch(d=.7, v=1): t = zt(d); return hp(rau(d), 2600) * np.exp(-t * 4) * .4 * v
L = lambda k: ez(k) - sz(k)
# ---------- 0 bis 5 s ----------
G.an(boom(1.1), .02, .7, 0, .3); G.an(wind(2.8, 1.3), 0, .5, 0, .3); G.an(stein(.85), WT("grab", 1) - .02, .8, 0, .2); G.an(boom(1.2), WT("grab", 1) + .45, .6, 0, .3); G.an(schimmer(1.5, 1.2), WT("grab", 1) + .1, .5, 0, .5)
G.an(boom(1.2), sz(2), .6, 0, .3); G.an(brumm(1.4), sz(2) + .05, .5); G.an(boom(1.3), WT("tot", 1), .7, 0, .3)
# ---------- ab dem Drop ----------
G.an(boom(1.4), sz(4), 1.0, 0, .3); [G.an(holz(1.1 + k * .15), sz(4) + .06 + k * TB / 4, .8, 0, .25) for k in range(4)]; G.an(funkeln(.8, 1.2, 18), sz(4) + .3, .5, 0, .5)
G.an(wind(L(5), 1.2), sz(5), .8); [(G.an(futter(.22, 1.4), sz(5) + k * TB + .02, .9, .2, .1), G.an(metall(420, .2, .6), sz(5) + k * TB + .03, .4, .2, .1)) for k in range(5)]
[G.an(metall(900 + 130 * (k % 3), .25, .7), sz(6) + .15 + k * TB / 2, .45, -.2 + .1 * k, .2) for k in range(6)]; G.an(seufzer(.7, 1.2), sz(6) + 2 * TB, .8, .3, .2)
[G.an(feder_(.34, 1.6), sz(7) + k * TB, .9, .3 * (-1) ** k, .1) for k in range(4)]; G.an(holz(1.4), sz(7) + 2.4 * TB, .9, 0, .3); G.an(pling(1760, 1.0), sz(7) + 2.4 * TB, .5, 0, .4)
[G.an(tritt(1.2, 300 + 12 * k), sz(8) + k * TB / 4, .8, .25 * (-1) ** k, .35) for k in range(16)]
G.an(brumm(L(9), 1.0), sz(9), .7); G.an(boom(1.2), sz(9) + .05, .8, 0, .4); G.an(boom(1.0), sz(9) + 2 * TB, .6, 0, .4); G.an(schimmer(L(9), .9), sz(9), .5, 0, .5)
[G.an(futter(.16, 1.1), sz(10) + k * .13, .8, 0, .2) for k in range(4)]; [G.an(holz(.8), sz(10) + .5 + k * .11, .5, .3 * (-1) ** k, .3) for k in range(3)]; G.an(knistern(L(10) - .5, 1.2), sz(10) + .4, .6, -.2, .2); G.an(schimmer(3 * TB, 1.5), sz(10) + 2 * TB, .9, 0, .5)
G.an(murmeln(.5, 1.4), sz(11) + .1, .6, -.4, .3); G.an(funkeln(1.3, 1.8, 30), sz(11) + TB, .9, 0, .5); G.an(schimmer(L(11), 1.5), sz(11), .9, 0, .5)
[G.an(klack(.9), sz(12) + k * TB / 4, .5, .4 * (-1) ** k, .1) for k in range(13)]; G.an(funkeln(1.2, 2.2, 40), sz(12), .9, 0, .5); [G.an(metall(520 + 90 * (k % 4), .5, .8), sz(12) + k * TB, .5, .4 * (-1) ** k, .3) for k in range(6)]; G.an(pling(2349, 1.4), sz(12) + 3.2 * TB, .7, 0, .5)
G.an(muecke_(2 * TB + .02, 1.5), sz(13), 1.0, .5, .1); G.an(zapp(1.1), sz(13) + 2 * TB, .9, .2, .1); G.an(muecke_(2 * TB - .05, .8), sz(13) + 2 * TB, .5, .5, .1); G.an(seufzer(.5, 1.4), sz(13) + 2 * TB + .06, .8, -.1, .2)
[G.an(feder_(.36, 1.2), sz(14) + k * TB, .8, .2, .1) for k in range(2)]; G.an(metall(1500, .5, 1.0), sz(14) + 2 * TB, .8, .2, .3); G.an(seufzer(.5, 1.6), sz(14) + 2 * TB + .05, .8, 0, .2)
[G.an(herz(1.5), sz(15) + k * 2 * TB, .9, 0, .1) for k in range(2)]; G.an(seufzer(.9, 1.2), sz(15) + .3, .8, 0, .3); G.an(gaehnen(.9, .6), sz(15) + 2.3 * TB, .5, 0, .3)
G.an(glocke(147, 3.4, .8), sz(16) + .05, .8, 0, .6); G.an(wind(L(16), 1.0), sz(16), .6, 0, .3); G.an(zisch(.8, 1.2), sz(16) + 2.5 * TB, .8, .4, .3); G.an(glocke(147, 3.0, .7), sz(16) + 2.5 * TB, .5, 0, .6)
[G.an(klack(1.2), sz(17) + (k + .9) * TB / 2, .7, -.6 + .2 * k, .3) for k in range(7)]; G.an(brumm(L(17), .8), sz(17), .6)
G.an(heulen(1.55, 1.5), sz(18) + .05, 1.0, -.2, .6); G.an(wind(L(18), 1.0), sz(18), .6, 0, .3)
[(G.an(schlag(1.2), sz(19) + k * TB + .14, .8, (-.4, .4, 0)[k], .2), G.an(futter(.3, 1.2), sz(19) + k * TB + .02, .7, (-.4, .4, 0)[k], .1)) for k in range(3)]; G.an(murmeln(L(19), 1.8), sz(19), .6, 0, .3)
G.an(murmeln(L(20), 2.6), sz(20), 1.0, -.2, .3); [G.an(blitz(.8), sz(20) + (1 + 2 * k) * TB, .5, -.3 + .5 * k, .2) for k in range(2)]; G.an(pling(1568, .8), sz(20) + .3, .6, .4, .3)
[G.an(klack(1.0 + .3 * (k % 4 == 0)), sz(21) + k * TB / 4, .8, .3 * (-1) ** k, .08) for k in range(16)]; G.an(pling(2637, .8), sz(21) + 2 * TB, .7, .3, .3); G.an(geist_(1.1, 1.5), sz(21) + TB, .9, .4, .5)
[G.an(geist_(1.3, 1.5), sz(22) + .3 + k * TB, .9, (-.6, .6, -.4)[k], .5) for k in range(3)]; G.an(knistern(L(22), 1.0), sz(22), .5, -.3, .2); G.an(schimmer(L(22), .8), sz(22), .6, 0, .5)
[(G.an(holz(1.6), sz(23) + k * TB / 2 + .16, .9, (-.6, .6, 0, -.3, .3)[k], .2), G.an(futter(.15, 1.0), sz(23) + k * TB / 2 + .16, .6, (-.6, .6, 0, -.3, .3)[k], .1)) for k in range(5)]; G.an(seufzer(.6, 1.4), sz(23) + 2.5 * TB, .8, 0, .2)
G.an(boom(1.0), sz(24), .8, 0, .3); [G.an(pling(1318 + 200 * k, .5), sz(24) + .15 + k * TB / 2, .4, -.3 + .15 * k, .3) for k in range(4)]; G.an(holz(2.4), sz(24) + 2.5 * TB, 1.0, 0, .35); G.an(boom(1.3), sz(24) + 2.5 * TB, .9, 0, .3)
G.an(metall(220, 1.8, 1.3), sz(25) + .05, .9, 0, .5); G.an(funkeln(1.2, 2.0, 34), sz(25), .8, 0, .5); [G.an(klack(.7), sz(25) + k * TB / 4, .45, .2 * (-1) ** k, .05) for k in range(9)]; G.an(boom(1.2), sz(25) + 2.2 * TB, .9, 0, .3)
G.an(schimmer(L(26), 1.6), sz(26), 1.0, 0, .5); G.an(metall(165, 2.0, .9), sz(26) + .05, .6, 0, .6); G.an(funkeln(.8, 1.4, 20), sz(26) + 2 * TB, .5, 0, .5)
[G.an(metall(660, .3, .8), sz(27) + .1 + k * TB, .5, .4 * (-1) ** k, .3) for k in range(4)]; G.an(plopp(560, 1.2), sz(27) + .2, .8, 0, .2); G.an(funkeln(.7, 1.2, 16), sz(27) + 2 * TB, .5, 0, .4)
G.an(wisch(1.6 * TB, 1.8), sz(28), 1.0, .4, .3); G.an(boom(1.6, 1.8), sz(28) + 1.6 * TB, 1.0, 0, .4); G.an(metall(740, 1.6, 1.3), sz(28) + 1.6 * TB + .03, .9, 0, .5); G.an(funkeln(.9, 1.2, 20), sz(28) + 2 * TB, .6, .2, .5)
[G.an(zisch(.6, 1.3), sz(29) + .1 + k * TB, .8, .3 * (-1) ** k, .2) for k in range(5)]; G.an(brumm(L(29), 1.1), sz(29), .8); G.an(knarren(.6, 1.0), sz(29) + 2 * TB, .6, 0, .3)
[G.an(plopp(360 + 22 * k, .9), sz(30) + k * TB / 8, .55, ((k % 5) - 2) * .25, .1) for k in range(25)]; G.an(pling(1976, 1.0), sz(30) + 25 * TB / 8, .7, 0, .4)
[G.an(klack(.7), sz(31) + k * TB / 4, .45, .2 * (-1) ** k, .05) for k in range(10)]; G.an(boom(1.0), sz(31) + 2.4 * TB, .7, 0, .3); G.an(futter(.5, 1.5), sz(31) + 2.4 * TB, .9, -.3, .2); G.an(murmeln(L(31), 2.0), sz(31), .8, 0, .4); G.an(funkeln(.9, 1.6, 22), sz(31) + 2.4 * TB, .7, 0, .5)
G.an(schimmer(2 * TB, 1.2), sz(32), .7, -.3, .4); G.an(wisch(.4, 1.3), sz(32) + 2 * TB - .02, .9, .3, .2); G.an(pling(1760, 1.0), sz(32) + 2 * TB + .15, .7, .3, .4); G.an(vogel(1.0), sz(32) + 3 * TB, .6, .5, .4)
[G.an(futter(.12, .9), sz(33) + k * 2.6 * TB / 16, .6, .3 * (-1) ** k, .1) for k in range(16)]; [G.an(tritt(1.0, 260), sz(33) + k * TB, .7, 0, .1) for k in range(4)]
G.an(feder_(.4, 1.0), sz(34) + .1, .6, -.3, .1); G.an(holz(1.8), sz(34) + 1.5 * TB, 1.0, 0, .2); G.an(knarren(.25, 1.3), sz(34) + 1.5 * TB - .1, .8, 0, .2); G.an(metall(300, 1.2, 1.4), sz(34) + 1.5 * TB + .42, .9, .1, .4); G.an(seufzer(.7, 1.6), sz(34) + 2.6 * TB, .9, 0, .3)
[G.an(plopp(240 + 40 * (k % 2), 1.3), sz(35) + .1 + k * TB, .8, .3, .1) for k in range(3)]; G.an(zisch(.5, .8), sz(35) + .2, .5, .3, .1); G.an(holz(1.8), sz(35) + 2 * TB, .7, 0, .3)
G.an(stein(1.0, 1.1), sz(36), .9, 0, .3); G.an(boom(1.4), sz(36), .9, 0, .3); G.an(schimmer(L(36), 1.7), sz(36), .9, 0, .5); G.an(plopp(620, 1.2), sz(36) + 2.5 * TB, .8, 0, .2)
w = SZ[-1]["von"] + 2 * TB; G.an(wisch(.4), sz(37) + .15, .6); G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .6, 0, .4); G.an(schimmer(1.6, 1.4), w + .85, .7, .3, .4); G.an(holz(1.0), w + 2.3, .5, 0, .3)
# ---------- Musik: die Erkennungsmusik, um takt0 verschoben, damit ihr Drop (Schlag 11) genau auf 5,0 s liegt. Alle Zeiten hier in Musikzeit = Filmzeit - takt0 ----------
T0 = Z["takt0"]; dr = 11 * TB; SF_AB[:] = [0, 11]; mz = lambda k: sz(k) - T0; ende = w - T0; v = .85
A_, B_ = Spur(), Spur(); n = [(a, min(l, 40 - a), m) for a, l, m in SF_LIED[0] if a < 40]       # Melodie allein, laut genug zum Mitsummen, zum Ende hin etwas leiser; ab 4,5 s schneidet "stille" in pausen.json alles ab
A_.an(boom(.8, 1.8), 0, .6 * v, 0, .4); singe(B_, 0, n, 1.15 * v); A_.an(np.sin(2*np.pi*midi(38)*zt(dr)) * .07 * np.minimum(1, zt(dr) / .3), 0, v)
for k in range(0, 11, 4): m = min(4, 11 - k); A_.an(flaeche(SF_FLAECHE[k // 4 % 4], m * TB + .15, .9 * v, 900), k * TB, 1, 0, .5)
x = np.arange(len(A_.l)) / SR; g = 10 ** (np.interp(x, [4.5 - T0 - 3 * TB, 4.5 - T0], [4.5, -2]) / 20) * np.clip((4.55 - T0 - x) / .05, 0, 1)
for ziel, q in ((M, A_), (LEIT, B_)):
    for a in "lrh": getattr(ziel, a)[:] += getattr(q, a) * g
M.an(boom(1.5, 1.9), dr, 1.1 * v, 0, .3); M.an(sf_becken(), dr, 1.1 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), dr, .9 * v, 0, .4)
teile = [(dr, mz(9), "voll"), (mz(9), mz(12), "druck"), (mz(12), mz(15), "voll"), (mz(15), mz(16), "druck"), (mz(16), mz(18), "trauer"), (mz(18), mz(19), "druck"), (mz(19), mz(22), "voll"), (mz(22), mz(24), "druck"), (mz(24), mz(29), "voll"), (mz(29), mz(30), "druck"), (mz(30), mz(34), "voll"), (mz(34), mz(36), "druck"), (mz(36), ende, "voll")]
thema(teile, ende, .95); logo(ende, 1.0)
for x_ in (9, 12, 15, 19, 22, 24, 26, 28, 30, 32, 34, 36): M.an(sf_becken(1.2), mz(x_), .5 * v, .2, .3)
i = int(round(T0 * SR))
for s_ in (M, LEIT):
    for a in "lrh": y = getattr(s_, a); y[i:] = y[:-i].copy(); y[:i] = 0
