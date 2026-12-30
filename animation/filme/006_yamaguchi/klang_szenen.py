# Yamaguchi: Geräusche (G) und Musik (M). Kino-Format: Melodie bis 4,5 s, Stille bis 5,0 s, Drop genau bei 5,0 s, danach Techno mit derselben Melodie bis zum Schluss, keine Stimme mehr.
# ---------- Klänge dieses Films ----------
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def donner(d=3.0, v=1): t = zt(d); return aus((tp(rau(d), 140) * 3.2 + tp(rau(d), 420) * .8) * np.exp(-t*1.1) * np.minimum(1, t/.03) * .5 * v, .1)       # Grollen der Explosion
def pfeif(d=2.6, v=1): t = zt(d); return (np.sin(2*np.pi*3150*t) + .4*np.sin(2*np.pi*3162*t)) * np.minimum(1, t/.02) * np.minimum(1, (d-t)/1.2) * .06 * v       # Klingeln in den Ohren
def brand(d, v=1): t = zt(d); return (tp(rau(d), 500) * (.6 + .4*np.sin(2*np.pi*3.3*t) * np.sin(2*np.pi*1.7*t)) * .35 + knistern(d, 1.6)) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.2) * v
def propeller(d, v=1): t = zt(d); return tp(saege(58, t, 9) + saege(58.9, t, 9) + saege(87.4, t, 7) * .5, 420) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.2) * .15 * v
def schiene(v=1): return klack(1.1) * v
def dampf(d=.3, v=1): t = zt(d); return bp(rau(d), 400, 3800) * np.exp(-t*11) * np.minimum(1, t/.01) * .5 * v
def pfiff(d=1.0, v=1): t = zt(d); return sum(np.sin(2*np.pi*f*t + 3*np.sin(2*np.pi*5*t)*.05) for f in (466, 554, 698)) * np.minimum(1, t/.08) * np.minimum(1, (d-t)/.3) * .07 * v
def kratz(d=.4, v=1): t = zt(d); return bp(rau(d), 1800, 5200) * (.6 + .4*np.sin(2*np.pi*9*t)) * np.sin(np.pi*np.minimum(1, t/d)) * .22 * v       # Bleistift
def tick(v=1): return klack(1.3) * v
L = lambda k: ez(k) - sz(k)
fahrt = lambda a, n, v=1: [G.an(schiene((1.0, .7)[k % 2] * v), a + k * TB / 2 + (.09 if k % 2 else 0), .6, .2 * (-1) ** k, .2) for k in range(n)]
def fall(d, v=1): t = zt(d); f = np.interp(t, [0, d], [1250, 620]); return np.sin(2*np.pi*np.cumsum(f)/SR) * np.minimum(1, t/.12) * np.minimum(1, (d-t)/.04) * .05 * v       # die Bombe fällt, leise
# ---------- 0 bis 5 s (Szenen 0 bis 4: Flucht, Hiroshima, Zug, Nagasaki, Stille) ----------
G.an(donner(2.4, .9), 0, .7, .2, .5); G.an(boom(1.2), 0, .7, 0, .4); [G.an(tritt(1.5, 360), .04 + k * .24, .8, .15 * (-1) ** k, .1) for k in range(5)]; G.an(wisch(.5, 1.3), WT("mann", 3) - .42, .8, 0, .3)
G.an(boom(1.4), WT("mann", 3) + .02, .8, 0, .4); G.an(brand(sz(2) - sz(1) + .1, 1.0), sz(1), .6); G.an(seufzer(.5, .9), sz(1) + .5, .5, 0, .2)
fahrt(sz(2) + .02, 6, 1.1); G.an(pfiff(.9, .8), sz(2) + .1, .5, .3, .6)
G.an(propeller(4.5 - sz(3), 1.6), sz(3), .8, .2, .2); G.an(fall(4.5 - sz(3) - .28, 1.0), sz(3) + .28, .7, .1, .3); G.an(boom(1.3), WT("naga", 1) + .15, .7, 0, .4)
# ---------- ab dem Drop (Szene 5: Uhr läuft rückwärts, 6: Hiroshima am Morgen) ----------
G.an(boom(1.4), sz(5), 1.0, 0, .3); [G.an(tick(1.3), sz(5) + .03 + k * TB / 6, .7, .15 * (-1) ** k, .3) for k in range(11)]; G.an(glocke(294, 1.6, .7), sz(5) + .78, .6, 0, .5); G.an(wisch(.7, 1.0), sz(5) + .02, .6, -.3, .3)
[G.an(vogel(1.2), sz(6) + q, .6, p, .4) for q, p in ((.12, .5), (.45, -.5), (.62, .2))]; G.an(wind(ez(6) - sz(6), .7), sz(6), .5, 0, .3)
_sz, _ez = sz, ez; sz, ez = (lambda k: _sz(k + 2)), (lambda k: _ez(k + 2))       # ab hier zählen die Szenen zwei weiter, seit der Anfang am 25.12. neu gebaut wurde
[G.an(kratz(.3, .7), sz(5) + .2 + k * TB, .5, .4, .2) for k in range(2)]; [G.an(kratz(.42, 1.6), sz(6) + k * TB, .9, .1, .1) for k in range(3)]
G.an(futter(.2, 1.1), sz(7), .7); G.an(kratz(.5, 2.0), sz(7) + .25, 1.0, 0, .1); [G.an(tritt(1.2, 380), sz(8) + k * TB / 2, .8, .3 * (-1) ** k, .15) for k in range(6)]; [G.an(vogel(1.2), sz(8) + q, .5, p, .4) for q, p in ((.2, .6), (.75, -.5))]
G.an(futter(.5, 1.3), sz(9) + .05, .9, 0, .1); G.an(seufzer(.5, 1.4), sz(9) + .35, .8, 0, .2); G.an(holz(1.5), sz(10) + .03, .9, 0, .4); G.an(pling(1568, 1.0), sz(10) + .1, .5, 0, .5); [G.an(tritt(1.3, 380), sz(11) + k * TB / 2, .9, -.2, .15) for k in range(4)]
G.an(propeller(L(12) + L(13), 1.3), sz(12), .8, .4, .3); G.an(wind(L(13), 1.4), sz(13), .8, 0, .3); G.an(vogel(1.0), sz(12) + .2, .4, -.6, .4)
[G.an(tick(1.6), sz(14) + k * TB / 4, .9, .1 * (-1) ** k, .3) for k in range(5)]; G.an(glocke(294, 1.0, .9), sz(14) + TB, .8, 0, .4)
G.an(blitz(1.1), sz(15) - .03, .7, .2, .4); G.an(pfeif(3.2, 1.3), sz(15), .9, 0, .3); G.an(donner(3.4, 1.7), sz(16) - .04, 1.1, 0, .5); G.an(boom(1.8, 2.2), sz(16), 1.1, 0, .5); G.an(wisch(.9, 1.8), sz(16) + .05, .9, .5, .3); G.an(holz(1.4), sz(16) + 1.1, .8, -.5, .4)
G.an(brand(L(17), 1.3), sz(17), .8); G.an(seufzer(.7, 1.5), sz(17) + .15, .9, 0, .4); [G.an(herz(1.5), sz(17) + k * 1.5 * TB, .8, 0, .1) for k in range(2)]
G.an(donner(3.0, 1.0), sz(18), .9, 0, .5); G.an(brand(L(18) + L(19) + L(20), 1.4), sz(18), .8, -.2); G.an(knarren(.6, 1.1), sz(19) + .2, .7, .3, .4); G.an(wind(L(19), 1.3), sz(19), .8, 0, .4)
G.an(seufzer(.9, 1.6), sz(20) + .2, .9, 0, .3); G.an(futter(.3, 1.0), sz(21) + .04, .7, .1, .2); G.an(glocke(587, 2.0, .5), sz(21) + .2, .6, 0, .6)
G.an(pfiff(1.0, 1.4), sz(22) + .1, .7, .3, .7); [G.an(tritt(1.0, 300), sz(22) + k * TB / 2, .6, -.2, .2) for k in range(4)]; [G.an(dampf(.32, 1.8), sz(23) + k * TB / 2, .9, .2 * (-1) ** k, .3) for k in range(6)]; G.an(metall(180, 1.2, .9), sz(23) + .05, .6, 0, .4)
fahrt(sz(24), 6, 1.4); G.an(wind(L(24), .9), sz(24), .6); [G.an(plopp(420 + 45 * k, .8), sz(25) + .05 + k * TB / 3, .6, .5 - .12 * k, .2) for k in range(8)]; G.an(pling(1174, 1.2), sz(25) + 1.05, .8, -.5, .4)
G.an(holz(1.3), sz(26) + .25, .9, 0, .4); G.an(knarren(.4, .8), sz(26), .7, 0, .3); G.an(wind(L(26), 1.5), sz(26), .9, 0, .5); G.an(seufzer(.5, 2.0), sz(27) + .03, 1.0, 0, .4); [G.an(herz(1.4), sz(27) + (.4 + k) * 1.3 * TB, .8, 0, .1) for k in range(2)]
G.an(reissen(.45, 1.5), sz(28) + .2, 1.0, 0, .2); G.an(futter(.4, 1.2), sz(28) + .5, .8, .5, .2); [G.an(tritt(1.2, 380), sz(29) + k * TB / 2, .8, .1, .2) for k in range(6)]; G.an(metall(240, .9, .7), sz(29) + .5, .5, .6, .5)
G.an(holz(1.6), sz(30) + .03, .8, 0, .2); G.an(seufzer(.6, 1.2), sz(30) + .5, .6, 0, .2); G.an(murmeln(L(31), 1.8), sz(31), .8, -.4, .2); G.an(holz(1.2), sz(31) + .05, .6)
G.an(metall(520, .8, .9), sz(32) + .1, .7, -.4, .3); G.an(knarren(.5, .7), sz(32) + .5, .6, .2, .2); G.an(murmeln(L(33), 2.2), sz(33), .9, .1, .2); [G.an(holz(1.2), sz(33) + k * TB, .7, .2, .2) for k in range(3)]
G.an(murmeln(L(34) - .1, 1.6), sz(34), .7, -.4, .2); G.an(blitz(1.1), sz(35) - .03, .7, 0, .4); G.an(pfeif(1.6, 1.1), sz(35), .8, 0, .3)
G.an(donner(3.6, 1.8), sz(36) - .04, 1.1, 0, .5); G.an(boom(1.8, 2.2), sz(36), 1.1, 0, .5); [G.an(tick(1.4), sz(36) + k * TB / 4, .7, .1, .3) for k in range(8)]; G.an(metall(150, 1.6, 1.0), sz(36) + .04, .7, 0, .5); G.an(donner(3.0, 1.2), sz(37), .9, 0, .6); G.an(brand(L(37), 1.0), sz(37), .6)
[G.an(plopp(300 + 40 * k, .9), sz(38) + .05 + k * TB / 4, .6, -.5 + .12 * k, .1) for k in range(8)]; G.an(pling(988, 1.0), sz(38) + .82, .8, .4, .4); G.an(holz(1.8), sz(39) + .15, .9, -.2, .3); G.an(knarren(.4, 1.0), sz(39) + .1, .8, .2, .3); G.an(seufzer(.7, 1.8), sz(39) + .5, .9, 0, .2)
[G.an(tritt(1.6, 360), sz(40) + k * TB / 4, .9, .2 * (-1) ** k, .15) for k in range(16)]; [G.an(seufzer(.3, 1.6), sz(40) + .1 + k * TB, .7, 0, .1) for k in range(4)]; G.an(brand(L(40), .8), sz(40), .5)
G.an(boom(1.4), sz(41), 1.0, 0, .4); G.an(holz(1.5), sz(41) + .4, .8, .5, .4); G.an(knarren(.8, 1.1), sz(41) + .8, .7, .4, .4); G.an(wind(L(41), 1.3), sz(41), .8, 0, .4)
G.an(wind(L(42) + L(43), 1.2), sz(42), .8, 0, .5); G.an(glocke(440, 2.4, .5), sz(42) + .1, .7, .2, .6); G.an(knarren(.5, .7), sz(42) + .7, .6, 0, .4); [G.an(herz(1.7), sz(43) + k * TB, 1.0, 0, .1) for k in range(2)]
[G.an(pling(f, .5), sz(44) + q, .35, p, .3) for f, q, p in ((1318, .3, .4), (1568, .75, .5))]; G.an(murmeln(.5, .8), sz(44) + .1, .5, -.2, .2); G.an(plopp(520, 1.3), sz(45) + .04, .9, 0, .2); G.an(pling(1760, 1.0), sz(45) + .12, .6, 0, .4)
G.an(donner(2.6, 1.3), sz(46), .9, 0, .7); G.an(wind(L(46), 1.0), sz(46), .6, 0, .6); [G.an(knistern(.5, 1.4), sz(47) + k * .5, .6, .3 * (-1) ** k, .3) for k in range(2)]; [G.an(herz(1.2), sz(47) + k * 1.5 * TB, .7, 0, .1) for k in range(2)]
[G.an(plopp(320 + 14 * k, .8), sz(48) + k * .95 / 22, .5, ((k % 5) - 2) * .25, .1) for k in range(22)]; G.an(pling(1174, 1.2), sz(48) + .97, .7, 0, .4); G.an(wind(L(49), 1.2), sz(49), .7, 0, .5); G.an(boom(1.0), sz(49), .7, 0, .4)
G.an(futter(.25, 1.0), sz(50) + .02, .7); G.an(holz(2.4), sz(50) + TB, 1.1, 0, .3); G.an(boom(1.3), sz(50) + TB, .9, 0, .3); G.an(plopp(300, 1.0), sz(50) + TB + .16, .6, .1, .1); G.an(metall(700, 1.2, .9), sz(51) + .05, .6, 0, .5); G.an(boom(1.0), sz(51), .7, 0, .4)
[G.an(vogel(1.0), sz(52) + q, .4, p, .5) for q, p in ((.2, .6), (.6, -.4), (1.0, .3))]; G.an(wind(L(52) + L(53), .8), sz(52), .6, 0, .4); G.an(holz(.9), sz(52) + .3, .5, .2, .1); G.an(glocke(587, 2.2, .5), sz(53) + .05, .6, 0, .6)
G.an(boom(1.3), sz(54), .9, 0, .4); G.an(donner(2.8, .9), sz(54), .7, 0, .6); G.an(brand(L(55), .7), sz(55), .5); G.an(boom(1.2), sz(55), .7, 0, .5)
w = sz(55)       # Schlusslogo: vier Schläge bis zum Grundton
# ---------- Musik: die Erkennungsmusik, um takt0 verschoben, damit ihr Drop (Schlag 11) genau auf 5,0 s liegt. Alle Zeiten hier in Musikzeit = Filmzeit - takt0 ----------
T0 = Z["takt0"]; dr = 11 * TB; SF_AB[:] = [0, 11]; mz = lambda k: sz(k) - T0; ende = w - T0; v = .85
A_, B_ = Spur(), Spur(); n = [(a, min(l, 40 - a), m) for a, l, m in SF_LIED[0] if a < 40]       # Melodie allein, laut genug zum Mitsummen, zum Ende hin etwas leiser; ab 4,5 s schneidet "stille" in pausen.json alles ab
A_.an(boom(.8, 1.8), 0, .6 * v, 0, .4); singe(B_, 0, n, 1.15 * v); A_.an(np.sin(2*np.pi*midi(38)*zt(dr)) * .07 * np.minimum(1, zt(dr) / .3), 0, v)
for k in range(0, 11, 4): m = min(4, 11 - k); A_.an(flaeche(SF_FLAECHE[k // 4 % 4], m * TB + .15, .9 * v, 900), k * TB, 1, 0, .5)
x = np.arange(len(A_.l)) / SR; g = 10 ** (np.interp(x, [4.5 - T0 - 3 * TB, 4.5 - T0], [4.5, -2]) / 20) * np.clip((4.55 - T0 - x) / .05, 0, 1)
for ziel, q in ((M, A_), (LEIT, B_)):
    for a in "lrh": getattr(ziel, a)[:] += getattr(q, a) * g
M.an(boom(1.5, 1.9), dr, 1.1 * v, 0, .3); M.an(sf_becken(), dr, 1.1 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), dr, .9 * v, 0, .4)
teile = [(dr, mz(9), "voll"), (mz(9), mz(15), "druck"), (mz(15), mz(18), "trauer"), (mz(18), mz(20), "druck"), (mz(20), mz(22), "ruhig"), (mz(22), mz(26), "voll"), (mz(26), mz(28), "druck"), (mz(28), mz(34), "voll"), (mz(34), mz(35), "druck"), (mz(35), mz(36), "trauer"), (mz(36), mz(42), "druck"), (mz(42), mz(44), "trauer"), (mz(44), mz(48), "voll"), (mz(48), mz(50), "druck"), (mz(50), ende, "voll")]
thema(teile, ende, .95); logo(ende, 1.0)
for x_ in (9, 12, 18, 22, 24, 26, 28, 30, 32, 36, 38, 40, 44, 46, 48, 50, 52, 54): M.an(sf_becken(1.2), mz(x_), .5 * v, .2, .3)
i = int(round(T0 * SR))
for s_ in (M, LEIT):
    for a in "lrh": y = getattr(s_, a); y[i:] = y[:-i].copy(); y[:i] = 0
