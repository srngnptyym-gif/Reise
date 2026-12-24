# Goiânia 1987: Geräusche (G) und Musik (M). Sonderfilm: Melodie bis 4,5 s, Stille bis 5,0 s, Drop genau bei 5,0 s, danach Techno mit derselben Melodie bis zum Schluss, keine Stimme mehr.
# ---------- Klänge dieses Films ----------
def geiger(d, je=12, v=1):       # Knacken eines Geigerzählers, je: Knacke pro Sekunde
    x = np.zeros(int((d + .1) * SR)); t = 0
    while t < d: k = hp(rau(.012), 1800) * np.exp(-zt(.012) * 500) + np.sin(2*np.pi*2600*zt(.012)) * np.exp(-zt(.012) * 420) * .6; q = int(t * SR); x[q:q+len(k)] += k * rnd.uniform(.5, 1); t += rnd.exponential(1 / je)
    return x * .7 * v
def geigertakt(a, b, muster=(1, 0, 1, 1, 0, 1, 1, 0), v=1):       # Knacken im Takt, auf Sechzehnteln
    k = 0
    while a + k * TB / 4 < b - .02:
        if muster[k % len(muster)]: G.an(geiger(.03, 60, 1.0), a + k * TB / 4, v * (.8 if k % 4 else 1.1), .3 * (-1) ** k, .08)
        k += 1
def schimmer(d, v=1): t = zt(d); return sum(np.sin(2*np.pi*f*t + p) * (.5 + .5*np.sin(2*np.pi*q*t + p)) for f, q, p in ((1175, .7, 0), (1760, .9, 1), (2349, 1.3, 2), (3520, 1.7, 3))) * np.minimum(1, t/.25) * np.minimum(1, (d-t)/.3) * .05 * v       # das leise Singen des Leuchtens
def brumm(d, v=1): t = zt(d); return tp(saege(55, t) + saege(110.6, t) * .5, 420) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.2) * .16 * v
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def alarm(d, v=1): t = zt(d); return tp(np.sign(np.sin(2*np.pi*880*t)) * ((t % (TB/2)) < TB/4), 4000) * np.minimum(1, (d-t)/.03) * .12 * v
def brummel(d, f=120, v=1): t = zt(d); return bp(saege(1, np.cumsum(f * (1 + .22*np.sign(np.sin(2*np.pi*7*t)) * np.sin(2*np.pi*2.3*t))) / SR, 14), 300, 1500) * (.4 + .6*np.abs(np.sin(2*np.pi*6.5*t))) * np.minimum(1, t/.03) * np.minimum(1, (d-t)/.1) * .3 * v
L = lambda k: ez(k) - sz(k)
# ---------- 0 bis 5 s ----------
G.an(boom(.9), .02, .6, 0, .3); G.an(schimmer(2.8), 0, .7, 0, .4); G.an(geiger(2.7, 5), .1, .28, .2, .1); G.an(funkeln(.5, .6, 10), WT("leuchten", 1), .3, 0, .4); G.an(geiger(1.5, 22), sz(2), .3, -.1, .1); G.an(boom(1.0), WT("radioaktiv", 2), .5, 0, .2)
# ---------- ab dem Drop ----------
G.an(boom(1.4), sz(4), 1.0, 0, .3); [G.an(holz(1.1 + k * .15), sz(4) + .06 + k * TB / 4, .8, 0, .25) for k in range(3)]; G.an(funkeln(.8, 1.2, 18), sz(4) + .3, .5, 0, .5)
G.an(wind(L(5), 1.4), sz(5), 1.0); G.an(knarren(.6, 1.1), sz(5) + .25, .7, .3, .3); G.an(holz(.8), sz(5) + 4 * TB, .6, .2, .4)
G.an(wisch(.4), sz(6), .5); G.an(metall(180, 1.6, 1.0), sz(6) + .1, .7, -.2, .5); G.an(boom(1.0), sz(6) + 2 * TB, .8, 0, .3); geigertakt(sz(6) + 2 * TB, ez(6), (1, 0, 0, 1, 0, 0, 1, 0), .8)
[G.an(pling((1568, 1976, 2349)[k], .7), sz(7) + .35 + k * TB / 2, .6, (k - 1) * .5, .3) for k in range(3)]; G.an(metall(240, .8, 1.0), sz(7) + .05, .7, 0, .2)
[G.an(klack(1.1), sz(8) + k * TB / 2 + .03, .55, (-1) ** k * .4, .1) for k in range(8)]; G.an(knarren(1.4, .9), sz(8) + .1, .5, -.2, .1); G.an(metall(210, .6, .7), sz(8) + 2 * TB, .5, -.3, .2)
G.an(gaehnen(1.0, .9), sz(9) + .25, .7, -.3, .2); G.an(seufzer(.7, 1.3), sz(9) + 2.5 * TB, .8, .3, .2); [G.an(plopp(200 + k * 40, 1.0), sz(9) + 3 * TB + k * .16, .6, .3, .2) for k in range(3)]
G.an(plopp(520, 1.1), sz(10) + .3, .8, .3, .2); G.an(brummel(1.1, 130, 1.0), sz(10) + .15, .6, -.3, .15); [G.an(futter(.2, .8), sz(10) + .5 + k * .3, .5, .3) for k in range(3)]
[G.an(pling(1760 + k * 200, .5), sz(11) + .1 + k * .13, .5, .2, .3) for k in range(4)]; G.an(metall(260, .9, 1.0), sz(11) + TB, .8, 0, .2)
G.an(schimmer(L(12) + L(13), 1.6), sz(12), 1.0, 0, .5); G.an(funkeln(1.0, 1.2, 22), sz(12) + .2, .7, 0, .5); G.an(brumm(L(12)), sz(12), .8); G.an(murmeln(L(13), 1.6), sz(13), .8, 0, .3); [G.an(plopp(380 + k * 60, 1.0), sz(13) + .1 + k * TB / 2, .6, (-.7, .7, -.3, .3)[k], .1) for k in range(4)]
G.an(funkeln(1.2, 2.0, 34), sz(14), .8, 0, .5); G.an(murmeln(L(14), 1.6), sz(14), .7, 0, .3); [G.an(schnipp(1.2), sz(14) + (2 * k + 1) * TB, .6, .4 * (-1) ** k, .2) for k in range(2)]; G.an(futter(.5, 1.0), sz(15) + .12, .8, .2, .1); G.an(funkeln(.8, 1.0, 14), sz(15) + .3, .6, .3, .4)
G.an(pling(2349, 1.4), sz(16) + .05, .8, 0, .5); G.an(pling(3520, 1.2), sz(16) + 2 * TB, .5, .3, .5); G.an(funkeln(.8, 1.6, 20), sz(16), .5, 0, .5)
G.an(boom(1.4), sz(17), 1.0, 0, .3); G.an(schlag(1.4), sz(17) + TB + .1, .9, .3, .2); geigertakt(sz(17) + TB, ez(17), (1, 0, 1, 1, 0, 1, 1, 0), 1.0)
G.an(seufzer(.7, 1.3), sz(18) + .15, .8, -.4, .3); G.an(seufzer(.7, 1.3), sz(18) + 2 * TB, .8, .4, .3); G.an(gaehnen(.9, .7), sz(18) + .5, .5, .2, .3); G.an(brumm(L(18), 1.2), sz(18), .9)
G.an(plopp(700, 1.2), sz(19) + 3 * TB - .05, .9, 0, .3); G.an(schimmer(3 * TB, 2.0), sz(19) + 3 * TB - .1, 1.1, .4, .5); G.an(boom(1.0), sz(19) + 3 * TB, .7, 0, .3)
G.an(motor(L(20) + L(21), 58, 1.5), sz(20), .9, 0, .1); [G.an(klack(.8), sz(20) + .1 + k * TB, .5, .5 * (-1) ** k, .1) for k in range(4)]; G.an(schimmer(L(20), 1.4), sz(20), .8, 0, .4); G.an(wisch(.7, 1.0), sz(21), .8, .4, .2)
geigertakt(sz(22), sz(22) + 2 * TB, (1, 0, 0, 0, 1, 0, 0, 0), 1.0); geigertakt(sz(22) + 2 * TB, ez(22), (1,), 1.3); G.an(alarm(3 * TB - .04), sz(22) + 2 * TB, .9, 0, .1); G.an(schlag(1.4), sz(22) + 2 * TB + .08, .9)
[G.an(metall(330, .35, 1.2), sz(23) + k * TB, .8, .2, .1) for k in range(4)]; [G.an(schlag(1.1), sz(23) + k * TB, .7) for k in range(4)]; geigertakt(sz(23), ez(23), (0, 1, 1, 1), 1.0); G.an(plopp(760, 1.0), sz(23) + .25, .6, .4, .3)
G.an(regen(L(24) + L(25), 1.6), sz(24), .7); G.an(sirene(L(24), 1.2), sz(24), .5, .5, .4); [G.an(wisch(.4, .8), sz(24) + .1 + k * 2 * TB, .6, -.3, .1) for k in range(2)]
G.an(blitz(1.2), sz(25), .8, 0, .2); G.an(holz(2.2), sz(25) + .22, 1.0, 0, .35); G.an(boom(1.2), sz(25) + .22, .8, 0, .3)
G.an(murmeln(L(26), 2.4), sz(26), 1.0, 0, .4); [G.an(klack(.7), sz(26) + k * TB / 4, .45, .2 * (-1) ** k, .05) for k in range(13)]; G.an(boom(1.0), sz(26) + 3.2 * TB, .7, 0, .3)
geigertakt(sz(27), sz(27) + 2 * TB, (1, 0, 0, 1), .9); geigertakt(sz(27) + 2 * TB, ez(27), (1,), 1.3); G.an(alarm(3 * TB - .04), sz(27) + 2 * TB, .8, 0, .1); G.an(boom(1.3), sz(27) + 2 * TB, .9, 0, .3)
[G.an(glocke(196, 3.4, .8), sz(28) + .05 + k * 3 * TB, .6, 0, .6) for k in range(2)]; G.an(wind(L(28) + L(29), 1.0), sz(28), .9, 0, .3); G.an(glocke(147, 3.4, .8), sz(29) + .05, .6, 0, .6)
G.an(motor(L(30), 44, 1.6), sz(30), .8, .3); [(G.an(boom(1.3, 1.1), sz(30) + k * 2 * TB, .9, -.2, .3), G.an(holz(2.0), sz(30) + k * 2 * TB, .9, -.3, .3), G.an(futter(.6, 1.4), sz(30) + k * 2 * TB + .08, .8, -.2, .2)) for k in range(3) if k * 2 * TB < L(30) - .1]
[G.an(metall(150 + 12 * k, .5, 1.1), sz(31) + .17 + k * TB / 4, .6, ((k * 3) % 7 - 3) * .15, .2) for k in range(14)]; geigertakt(sz(31) + 4 * TB, ez(31), (1, 0, 1, 1, 0, 1, 1, 0), 1.0)
G.an(wind(L(32), 1.2), sz(32), 1.0); [G.an(klack(.8), sz(32) + k * TB / 2, .55, .3 * (-1) ** k, .2) for k in range(9)]; [G.an(vogel(1.0), sz(32) + q, .5, .5, .5) for q in (.3, .5, 1.6)]
G.an(schimmer(L(33), 2.0), sz(33), 1.0, 0, .5); G.an(funkeln(1.0, 1.4, 24), sz(33), .6, 0, .5); G.an(plopp(620, 1.2), sz(33) + 2.5 * TB, .8, 0, .2)
w = 5.0 + 11 * 0 + (SZ[-1]["von"] - 5.0) + 2 * TB; G.an(wisch(.4), sz(34) + .15, .6); G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .6, 0, .4); G.an(schimmer(1.6, 1.4), w + .85, .7, .3, .4); G.an(holz(1.0), w + 2.3, .5, 0, .3)
# ---------- Musik: die Erkennungsmusik, um takt0 verschoben, damit ihr Drop (Schlag 11) genau auf 5,0 s liegt. Alle Zeiten hier in Musikzeit = Filmzeit - takt0 ----------
T0 = Z["takt0"]; dr = 11 * TB; SF_AB[:] = [0, 11]; mz = lambda k: sz(k) - T0; ende = w - T0; v = .85
A_, B_ = Spur(), Spur(); n = [(a, min(l, 40 - a), m) for a, l, m in SF_LIED[0] if a < 40]       # Melodie allein, laut genug zum Mitsummen, zum Ende hin etwas leiser; ab 4,5 s schneidet "stille" in pausen.json alles ab
A_.an(boom(.8, 1.8), 0, .6 * v, 0, .4); singe(B_, 0, n, 1.15 * v); A_.an(np.sin(2*np.pi*midi(38)*zt(dr)) * .07 * np.minimum(1, zt(dr) / .3), 0, v)
for k in range(0, 11, 4): m = min(4, 11 - k); A_.an(flaeche(SF_FLAECHE[k // 4 % 4], m * TB + .15, .9 * v, 900), k * TB, 1, 0, .5)
x = np.arange(len(A_.l)) / SR; g = 10 ** (np.interp(x, [4.5 - T0 - 3 * TB, 4.5 - T0], [4.5, -2]) / 20) * np.clip((4.55 - T0 - x) / .05, 0, 1)
for ziel, q in ((M, A_), (LEIT, B_)):
    for a in "lrh": getattr(ziel, a)[:] += getattr(q, a) * g
M.an(boom(1.5, 1.9), dr, 1.1 * v, 0, .3); M.an(sf_becken(), dr, 1.1 * v, 0, .4); M.an(sf_stab((50, 62, 65, 69)), dr, .9 * v, 0, .4)
teile = [(dr, mz(9), "voll"), (mz(9), mz(11), "druck"), (mz(11), mz(17), "voll"), (mz(17), mz(20), "druck"), (mz(20), mz(22), "voll"), (mz(22), mz(26), "druck"), (mz(26), mz(28), "voll"), (mz(28), mz(30), "trauer"), (mz(30), mz(31), "druck"), (mz(31), ende, "voll")]
thema(teile, ende, .95); logo(ende, 1.0)
for x_ in (9, 11, 14, 17, 20, 22, 25, 26, 30, 31, 33): M.an(sf_becken(1.2), mz(x_), .5 * v, .2, .3)
i = int(round(T0 * SR))
for s_ in (M, LEIT):
    for a in "lrh": y = getattr(s_, a); y[i:] = y[:-i].copy(); y[:i] = 0
