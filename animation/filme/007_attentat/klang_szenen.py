# Attentat vom 20. Juli 1944: Geräusche (G) und Musik (M). Kino-Format: Melodie bis 4,5 s, Stille bis 5,0 s, Drop genau bei 5,0 s, danach Techno mit derselben Melodie bis zum Schluss, keine Stimme mehr.
sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])       # Szenen hier ab 0 gezählt, wie in szenen.js und ton/szenen.json (in klang.py zählen sie ab 1)
# ---------- Klänge dieses Films ----------
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def donner(d=3.0, v=1): t = zt(d); return aus((tp(rau(d), 140) * 3.2 + tp(rau(d), 420) * .8) * np.exp(-t*1.1) * np.minimum(1, t/.03) * .5 * v, .1)       # Grollen der Explosion
def pfeif(d=2.6, v=1): t = zt(d); return (np.sin(2*np.pi*3150*t) + .4*np.sin(2*np.pi*3162*t)) * np.minimum(1, t/.02) * np.minimum(1, (d-t)/1.2) * .06 * v       # Klingeln in den Ohren
def brand(d, v=1): t = zt(d); return (tp(rau(d), 500) * (.6 + .4*np.sin(2*np.pi*3.3*t) * np.sin(2*np.pi*1.7*t)) * .35 + knistern(d, 1.6)) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.2) * v
def propeller(d, v=1): t = zt(d); return tp(saege(58, t, 9) + saege(58.9, t, 9) + saege(87.4, t, 7) * .5, 420) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.2) * .15 * v
def kratz(d=.4, v=1): t = zt(d); return bp(rau(d), 1800, 5200) * (.6 + .4*np.sin(2*np.pi*9*t)) * np.sin(np.pi*np.minimum(1, t/d)) * .22 * v       # Bleistift
def tick(v=1): return klack(1.3) * v
L = lambda k: ez(k) - sz(k)
def blubb(v=1): return plopp(rnd.uniform(260, 620), v)
def tuten(v=1, d=.42): t = zt(d); return np.sin(2*np.pi*425*t) * np.minimum(1, t/.02) * np.minimum(1, (d-t)/.03) * .12 * v       # Telefon
def rauschen(d, v=1): t = zt(d); return bp(rau(d), 900, 3400) * (.6 + .4*np.sin(2*np.pi*1.3*t) * np.sin(2*np.pi*3.7*t)) * np.minimum(1, t/.05) * np.minimum(1, (d-t)/.1) * .14 * v       # Radio
def fernschreiber(d, v=1): x = np.zeros(int((d + .3) * SR)); [x.__setitem__(slice(q := int(k * .073 * SR), q + len(p := klack(rnd.uniform(.5, 1.0)))), x[q:q+len(p)] + p) for k in range(int(d / .073)) if rnd.random() < .8]; return x * v
schritte = lambda a, n, v=1.3, d=.24, p=.15: [G.an(tritt(v, 380), a + k * d, .85, p * (-1) ** k, .15) for k in range(n)]
# ---------- 0 bis 5 s (Szenen 0 bis 4: er kommt, Kartentisch, Explosion, Hose, Stille) ----------
schritte(.03, 4, 1.6, .33); [G.an(tick(1.5), .1 + k * TB / 2, .7, .1 * (-1) ** k, .2) for k in range(8)]; G.an(wind(1.1, .8), 0, .5, .3, .3); G.an(vogel(1.0), .3, .4, .5, .4)
G.an(schieben(.42, 1.3) if "schieben" in globals() else kratz(.42, 1.2), sz(1) + .02, .8, .3, .2); G.an(holz(1.1), sz(1) + .42, .7, .2, .2); [G.an(herz(1.3), sz(1) + .1 + k * .42, .7, 0, .1) for k in range(2)]
G.an(donner(.75, 1.4), sz(2) - .02, .8, 0, .15); G.an(boom(1.7, .8), sz(2), .9, 0, .2); [G.an(holz(.8), sz(2) + .25 + k * .1, .35, (-.6, .5, -.2)[k], .4) for k in range(3)]; G.an(brand(.6, .7), sz(2), .3)
G.an(reissen(.42, 1.7), WT("hose", 5) + .2, 1.0, 0, .1)
# ---------- ab dem Drop ----------
G.an(boom(1.4), sz(5), 1.0, 0, .3); G.an(reissen(.3, .9), sz(5) + .04, .6, .2, .2); [G.an(tick(1.3), sz(6) + k * TB / 6, .7, .15 * (-1) ** k, .3) for k in range(11)]; G.an(wisch(.7, 1.0), sz(6) + .02, .6, -.3, .3)
G.an(propeller(L(7) + L(8), 1.5), sz(7), .8, .2, .2); G.an(futter(.25, 1.0), sz(7) + .1, .7, 0, .1); G.an(wind(L(8), 1.5), sz(8), .8, 0, .3)
G.an(boom(1.2), sz(9), .8, 0, .4); G.an(glocke(294, 1.8, .6), sz(9) + .05, .6, 0, .5); G.an(futter(.35, 1.2), sz(10) + .1, .8, .2, .1); [G.an(knarren(.2, .7), sz(10) + .35 + k * .3, .5, .3, .1) for k in range(3)]
G.an(metall(620, .5, .9), sz(11) + .45, .7, -.3, .2); G.an(knacken(1.2) if "knacken" in globals() else klack(1.8), sz(11) + .6, 1.0, -.2, .2); G.an(seufzer(.5, 1.5), sz(11) + .75, .7, 0, .2); [G.an(blubb(1.0), sz(12) + .05 + k * .12, .6, rnd.uniform(-.4, .1), .3) for k in range(10)]; G.an(knarren(L(12) - .2, .8), sz(12) + .1, .5, .3, .3)
[G.an(holz(1.5), sz(13) + .02 + k * .1, .9, .2, .3) for k in range(2)]; G.an(knarren(.6, 1.3), sz(13) + .22, .9, -.2, .4); G.an(seufzer(.4, 2.0), sz(14) + .04, 1.0, 0, .3); [G.an(herz(1.5), sz(14) + .2 + k * .4, .8, 0, .1) for k in range(2)]
G.an(futter(.4, 1.3), sz(15) + .2, .9, -.2, .1); G.an(holz(1.0), sz(15) + .85, .8, .3, .2); G.an(klack(1.8), sz(15) + 1.05, .9, .3, .2); [G.an(tick(1.5), sz(16) + k * TB / 2, .8, 0, .3) for k in range(6)]; G.an(boom(1.0), sz(16), .7, 0, .4)
G.an(murmeln(L(17), 1.8), sz(17), .7, -.4, .2); G.an(holz(1.2), sz(17) + .8, .9, .3, .2); [G.an(tick(1.6), sz(18) + k * TB / 2, .9, .1, .3) for k in range(6)]; [G.an(herz(1.4), sz(18) + k * TB * 1.5, .8, 0, .1) for k in range(2)]
schritte(sz(19) + .03, 5, 1.6, .25); G.an(knarren(.5, .9), sz(19) + .6, .6, .2, .4); G.an(murmeln(L(19), 1.2), sz(19), .5, -.4, .2); G.an(klack(1.6), sz(20) + .04, .8, .1, .1); [G.an(tuten(1.3), sz(20) + .15 + k * .62, .8, 0, .15) for k in range(2)]
[G.an(tick(1.9), sz(21) + k * TB / 2, 1.0, .1 * (-1) ** k, .3) for k in range(6)]; G.an(glocke(220, 1.4, .8), sz(21) + .9, .7, 0, .5)
G.an(donner(3.4, 1.8), sz(22) - .04, 1.1, 0, .5); G.an(boom(2.0, 2.2), sz(22), 1.1, 0, .5); [G.an(holz(1.3), sz(22) + .2 + k * .16, .6, (-.6, .5, -.2, .4)[k], .4) for k in range(4)]; G.an(futter(.6, 1.2), sz(22) + .4, .5, .3, .3)
G.an(brand(L(23) + L(24), .9), sz(23), .6, .3); G.an(wind(L(23), 1.1), sz(23), .6, 0, .3); G.an(donner(2.4, .6), sz(23), .6, .4, .7); G.an(seufzer(.8, 1.6), sz(24) + .5, .9, 0, .3)
G.an(propeller(L(25), 1.6), sz(25), .9, .3, .2); G.an(pling(1174, 1.0), sz(25) + 1.1, .6, -.3, .4); G.an(fernschreiber(L(26), .8), sz(26), .6, .4, .2); G.an(murmeln(L(26), 2.0), sz(26), .8, -.2, .2); [G.an(klingel(.35, .5) if "klingel" in globals() else pling(1500, .3, .8), sz(26) + k * .6, .4, -.4, .3) for k in range(2)]
G.an(rauschen(L(27), 1.5), sz(27), .8, 0, .2); G.an(murmeln(L(27) - .2, 1.6), sz(27) + .15, .8, 0, .1); G.an(boom(1.4), sz(28), .9, 0, .4); G.an(seufzer(.5, 1.8), sz(28) + .05, .9, 0, .3); [G.an(herz(1.5), sz(28) + .3 + k * .5, .8, 0, .1) for k in range(2)]
G.an(boom(1.3), sz(29), .9, 0, .4); G.an(pling(988, 1.0), sz(29) + .05, .6, 0, .4); [G.an(plopp(320 + 40 * k, .8), sz(29) + .15 + k * .1, .5, -.4 + .1 * k, .2) for k in range(9)]
[G.an(holz(1.1), sz(30) + q, .9, .1, .2) for q in (.48, .95)]; G.an(futter(.2, .9), sz(30) + .5, .6, .2, .1); G.an(seufzer(.5, 1.3), sz(31) + .2, .7, 0, .2); G.an(murmeln(L(31), 1.4), sz(31), .6, -.4, .2)
G.an(kratz(.8, 1.8), sz(32) + .18, 1.0, 0, .2); G.an(holz(1.7), sz(32) + 1.0, 1.0, -.1, .3); G.an(wisch(.5, 1.0), sz(33) + .1, .7, .2, .2); G.an(pling(1318, 1.0), sz(33) + .65, .7, .3, .4)
[G.an(boom(.9), sz(34) + k * TB, .8, .2, .4) for k in range(3)]; G.an(wisch(.8, 1.4), sz(34) + .05, .7, .4, .3); G.an(donner(2.0, 1.5), sz(35) - .02, 1.0, -.3, .4); G.an(boom(1.6), sz(35), .9, -.2, .3); [G.an(holz(2.0), sz(35) + q, 1.0, 0, .3) for q in (.06, .22, .3)]; G.an(knarren(.6, 1.3), sz(35) + .3, .9, 0, .3)
G.an(wind(L(36) + L(37), 2.0), sz(36), .9, 0, .4); G.an(wisch(.9, 1.4), sz(36) + .05, .8, 0, .3); [G.an(wisch(.4, 1.0), sz(37) + .1 + k * .4, .7, (-.6, .6, -.6)[k], .3) for k in range(3)]
G.an(wind(L(38), 1.0), sz(38), .7, 0, .5); G.an(glocke(220, 3.0, .7), sz(38) + .05, .7, 0, .6); G.an(boom(1.2), sz(39), .9, 0, .5); G.an(knarren(.6, .7), sz(39) + .4, .5, .3, .4)
G.an(wind(L(40) + L(41), 1.2), sz(40), .7, 0, .5); G.an(glocke(196, 3.2, .8), sz(40) + .05, .7, 0, .6); G.an(klack(2.0), sz(41) + .12, .8, 0, .6); G.an(donner(2.4, .5), sz(41) + .2, .6, 0, .7)
[G.an(futter(.12, 1.0), sz(42) + .02 + k * .12, .8, .15 * (-1) ** k, .1) for k in range(10)]; G.an(donner(3.0, 1.0), sz(43), .8, 0, .6); G.an(brand(L(43), 1.2), sz(43), .7)
G.an(knistern(L(44), .8), sz(44), .4); G.an(glocke(294, 3.0, .6), sz(44) + .05, .7, 0, .6); G.an(wind(L(45), 1.2), sz(45), .7, 0, .6); G.an(glocke(220, 2.4, .5), sz(45) + .05, .6, 0, .6)
[G.an(tick(1.7), sz(46) + k * TB / 2, .9, .1 * (-1) ** k, .3) for k in range(8)]; [G.an(herz(1.4), sz(46) + k * 2 * TB, .8, 0, .1) for k in range(2)]; schritte(sz(47) + .05, 8, 1.4, .33); G.an(vogel(1.0), sz(47) + .4, .4, .5, .4)
w = sz(47)       # Schlusslogo: vier Schläge bis zum Grundton
# ---------- Musik: die Erkennungsmusik, um takt0 verschoben, damit ihr Drop (Schlag 11) genau auf 5,0 s liegt. Alle Zeiten hier in Musikzeit = Filmzeit - takt0 ----------
T0 = Z["takt0"]; dr = 11 * TB; SF_AB[:] = [0, 11]; mz = lambda k: sz(k) - T0; ende = w - T0; v = .85
A_, B_ = Spur(), Spur(); n = [(a, min(l, 40 - a), m) for a, l, m in SF_LIED[0] if a < 40]       # Melodie allein, laut genug zum Mitsummen, zum Ende hin etwas leiser; ab 4,5 s schneidet "stille" in pausen.json alles ab
A_.an(boom(.8, 1.8), 0, .6 * v, 0, .4); singe(B_, 0, n, 1.15 * v); A_.an(np.sin(2*np.pi*midi(38)*zt(dr)) * .07 * np.minimum(1, zt(dr) / .3), 0, v)
for k in range(0, 11, 4): m = min(4, 11 - k); A_.an(flaeche(SF_FLAECHE[k // 4 % 4], m * TB + .15, .9 * v, 900), k * TB, 1, 0, .5)
x = np.arange(len(A_.l)) / SR; g = 10 ** (np.interp(x, [4.5 - T0 - 3 * TB, 4.5 - T0], [4.5, -2]) / 20) * np.clip((4.55 - T0 - x) / .05, 0, 1)
for ziel, q in ((M, A_), (LEIT, B_)):
    for a in "lrh": getattr(ziel, a)[:] += getattr(q, a) * g
M.an(boom(1.5, 1.9), dr, 1.1 * v, 0, .3); M.an(sf_becken(), dr, 1.1 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), dr, .9 * v, 0, .4)
teile = [(dr, mz(7), "voll"), (mz(7), mz(11), "druck"), (mz(11), mz(13), "voll"), (mz(13), mz(15), "ruhig"), (mz(15), mz(19), "druck"), (mz(19), mz(21), "ruhig"), (mz(21), mz(25), "voll"), (mz(25), mz(27), "druck"), (mz(27), mz(29), "ruhig"), (mz(29), mz(34), "druck"), (mz(34), mz(38), "voll"), (mz(38), mz(42), "trauer"), (mz(42), mz(44), "druck"), (mz(44), mz(46), "trauer"), (mz(46), ende, "voll")]
thema(teile, ende, .95); logo(ende, 1.0)
for x_ in (7, 9, 11, 15, 17, 21, 22, 25, 29, 32, 34, 36, 42, 46): M.an(sf_becken(1.2), mz(x_), .5 * v, .2, .3)
i = int(round(T0 * SR))
for s_ in (M, LEIT):
    for a in "lrh": y = getattr(s_, a); y[i:] = y[:-i].copy(); y[:i] = 0
