# Tschernobyl, 26. April 1986: Geräusche (G) und Musik (M). Zwei Fassungen: mit eigener Musik (gemeinsam/uhrwerk.py) und ohne Musik (Stimme und Geräusche, für den Sound in TikTok). Alles liegt auf dem Raster 136 Schläge je Minute ab 0 s.
sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])       # Szenen hier ab 0 gezählt, wie in szenen.js und ton/szenen.json (in klang.py zählen sie ab 1)
L = lambda k: ez(k) - sz(k)
# ---------- Klänge dieses Films ----------
rand = lambda d, a=.25, b=.25: np.minimum(1, zt(d)/a) * np.minimum(1, (d-zt(d))/b)
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * rand(d, .3, .3) * .16 * v
def dumpf(v=1): t = zt(.5); return (np.sin(2*np.pi*(62 + 70*np.exp(-t*38))*t) * np.exp(-t*11) * .9 + tp(rau(.5), 700) * np.exp(-t*26) * .9) * v
def donner(d=1.8, v=1): t = zt(d); return tp(rau(d), 130) * np.minimum(1, t/.05) * np.exp(-t*1.7) * 1.5 * v
def brummen(d, v=1, f=50): t = zt(d); return sum(np.sin(2*np.pi*f*k*t + k) * g for k, g in ((1, .5), (2, .7), (4, .28), (6, .12))) * rand(d, .12, .12) * .2 * v       # Trafos und Schalttafeln, 50 Hz
def druck(v=1): t = zt(.34); return (np.sin(2*np.pi*(95 + 120*np.exp(-t*50))*t) * np.exp(-t*22) + bp(rau(.34), 900, 4200) * np.exp(-t*95) * 1.1) * .9 * v       # großer Knopf rastet ein
def geiger(d, dichte=20, v=1, seed=2): x = np.zeros(int(d*SR)); r = np.random.default_rng(seed); [x.__setitem__(slice(i, i+90), x[i:i+90] + np.exp(-np.arange(len(x[i:i+90]))/14) * (1 if k % 2 else -1)) for k, i in enumerate(r.integers(0, len(x)-100, max(1, int(d*dichte))))]; return hp(x, 900) * .6 * v       # Zählrohr knackt
def knall(d=1.6, v=1): t = zt(d); return (tp(rau(d), 420) * np.exp(-t*4.2) * 2.2 + tp(rau(d), 95) * np.exp(-t*1.9) * 2.6 + bp(rau(d), 500, 3800) * np.exp(-t*13) * .7 + np.sin(2*np.pi*(38 + 60*np.exp(-t*20))*t) * np.exp(-t*4) * .9) * np.minimum(1, t/.004) * v
def dampf(d, v=1): t = zt(d); return bp(rau(d), 1800, 8500) * rand(d, .1, .3) * (.7 + .3*np.sin(2*np.pi*6*t)) * .2 * v
def stab(d, v=1): t = zt(d); return bp(hart(saege(1, np.cumsum(70 + 46*t/d)/SR, 9), 1.5), 200, 1700) * rand(d, .05, .1) * .2 * v       # Motor zieht einen Stab
def heulen(d, v=1, f0=70, f1=210): t = zt(d); p = np.cumsum(lerp_(f0, f1, 1-np.exp(-t*1.1)))/SR; return (np.sin(2*np.pi*p) + .5*np.sin(2*np.pi*p*3.01) + .3*np.sin(2*np.pi*p*7.02) + bp(rau(d), 300, 2400)*.5) * rand(d, .2, .2) * .24 * v       # Turbine
lerp_ = lambda a, b, x: a + (b - a) * x
def feuer(d, v=1): return (bp(rau(d), 120, 900) * (.6 + .4*np.sin(2*np.pi*3.1*zt(d))) * .3 + np.resize(knistern(d, 1.2), int(d*SR))) * rand(d, .15, .2) * v
def kinder(d, v=1): t = zt(d); x = np.zeros(int(d*SR)); [x.__setitem__(slice(int(a*SR), int(a*SR)+len(y)), x[int(a*SR):int(a*SR)+len(y)] + y[:len(x[int(a*SR):int(a*SR)+len(y)])]) for a in np.arange(.1, d-.3, .42) for y in [np.sin(2*np.pi*np.cumsum(rnd.uniform(620, 900) * (1 + .12*np.sin(2*np.pi*4*zt(.26))))/SR) * np.sin(np.pi*np.minimum(1, zt(.26)/.26))**2]]; return bp(x, 500, 2400) * .22 * v       # Spielplatz in der Ferne
def quietsch(v=1): t = zt(.5); return bp(np.sin(2*np.pi*np.cumsum(880 + 190*np.sin(2*np.pi*2*t))/SR) + .4*rau(.5), 700, 2600) * np.sin(np.pi*t/.5)**2 * .16 * v       # Schaukelkette
A = lambda y, t, v=1, p=0, h=.1: G.an(y, t, v, p, h)
# ---------- 0 bis 5,3 s: der Knopf ----------
A(brummen(2.42, 1.0), 0, .8); A(piep(1180, .05, .5), .33, .4, .5, .2); A(piep(1180, .05, .5), .99, .4, .5, .2); A(wind(L(1), .8), sz(1), .6, 0, .3); A(summen(L(1), .7), sz(1), .4)
A(druck(1.5), sz(2) + L(2) * .5, 1.1, 0, .15); A(knall(1.35, .5), sz(3) + .02, .9, 0, .2); A(dumpf(1.2), sz(3) + .02, .9, 0, .1); [A(holz(.7), 3.75 + k * .13, .45, (-.5, .4, -.2, .6)[k], .3) for k in range(4)]
A(knarren(.5, .6), sz(4) + .02, .4, -.4, .4); A(brummen(.5, .5), sz(4), .5)
# ---------- 5,3 bis 13,7 s: Titelkarte, nur ein Test, Leonid ----------
A(boom(1.5), sz(5), 1.0, 0, .3); A(knall(1.6, .5), sz(5), .7, 0, .3); [A(zapp(1.0, .12), sz(5) + i * TB * .5, .7, (i - 1.5) * .3, .2) for i in range(4)]; [A(klack(1.0), sz(5) + i * TB * .5, .7, (i - 1.5) * .3, .15) for i in range(4)]; A(geiger(L(5) - .3, 16), sz(5) + .3, .7, .2, .2)
A(wind(L(6), 1.2), sz(6), .7, 0, .3); A(summen(L(6), 1.0), sz(6), .5); [A(tritt(1.0), sz(6) + .1 + k * .39, .7, -.4 + .14 * k, .2) for k in range(4)]
A(brummen(L(7) + L(8) + L(9), 1.1), sz(7), .7); A(murmeln(L(7), .9), sz(7), .45, -.3, .4); [A(klack(1.0), sz(7) + a, .7, p, .2) for a, p in ((.2, -.4), (.62, .1), (.95, .4), (1.4, -.1))]; [A(piep(f, .06, .7), sz(7) + a, .5, p, .3) for f, a, p in ((1320, .44, .5), (990, 1.2, -.5))]
[A(piep(1480, .05, .6), sz(8) + k * TB * 2, .45, .4, .3) for k in range(2)]; [A(klack(1.3), sz(9) + .08 + k * TB / 2, .8, .3 * (-1) ** k, .15) for k in range(7)]; [A(piep(1100 + 90 * k, .05, .7), sz(9) + .2 + k * TB, .5, -.3, .2) for k in range(3)]
# ---------- 13,7 bis 22,9 s: die Leistung fällt, der Chef, die Bremsen ----------
A(heulen(L(10), 1.3, 210, 60), sz(10), .7); [A(alarmton(.3, .5), sz(10) + .55 + k * TB, .5, .2, .3) for k in range(2)]; [A(herz(1.4), sz(11) + .05 + k * TB, .8, 0, .1) for k in range(3)]; A(seufzer(.5, 1.4), sz(11) + .3, .6, -.3, .2); A(alarmton(.3, .4), sz(11) + .9, .4, .4, .4)
A(holz(2.0), sz(12) + .06, 1.0, 0, .3); A(dumpf(1.1), sz(12) + .06, .9, 0, .2); [A(murmeln(.34, 1.6), sz(12) + .15 + k * .42, .6, .1, .2) for k in range(3)]; A(futter(.3, 1.4), sz(13) + .05, .7, .4, .2); [A(murmeln(.3, 1.4), sz(13) + .25 + k * .4, .55, .4, .2) for k in range(3)]; A(herz(1.4), sz(13) + 1.0, .8, -.2, .1)
[A(stab(.85, 1.4), sz(14) + .1 + i * .13, .6, (i - 2.5) * .22, .2) for i in range(6)]; [A(metall(220 + 26 * i, .4, .7), sz(14) + .9 + i * .1, .5, (i - 2.5) * .22, .3) for i in range(6)]; [A(klack(.9), sz(15) + a, .6, .5 * np.sin(a * 9), .2) for a in np.arange(.05, 1.35, .085)]; A(boom(.7), sz(15) + 1.3, .6, 0, .3)
# ---------- 22,9 bis 33,5 s: 1:23 Uhr, die Leistung steigt, der Notknopf, die Spitzen ----------
[A(klack(1.8), sz(16) + k * TB, .9, .15 * (-1) ** k, .3) for k in range(4)]; A(glocke(196, 1.6, 1.0), sz(16) + .02, .5, 0, .5)
A(metall(140, .5, 1.4), sz(17) + .1, .8, .4, .2); A(druck(1.2), sz(17) + .2, .8, .4, .1); A(heulen(L(17), 1.8, 60, 190), sz(17), .9, -.2, .2)
A(heulen(L(18) + L(19), 1.6, 70, 320), sz(18), .8); A(ansteig(L(18), .5), sz(18), .4); [A(alarmton(.22, .7), sz(18) + .7 + k * TB, .6, .3 * (-1) ** k, .3) for k in range(2)]; A(brummen(L(19), 2.0, 62), sz(19), .8); A(dampf(L(19), 1.4), sz(19), .7, .3, .2); [A(metall(110 + 30 * k, .5, .9), sz(19) + .15 + k * .4, .6, .4 * (-1) ** k, .3) for k in range(3)]
A(alarmton(L(20), 1.0), sz(20), .55, 0, .3); [A(herz(1.7), sz(20) + .04 + k * TB, .9, 0, .1) for k in range(2)]; A(druck(2.4), sz(21) + L(21) * .28, 1.3, 0, .2); A(boom(.9), sz(21) + L(21) * .28, .8, 0, .3); A(alarmton(L(21) - .3, .8), sz(21) + .3, .45, 0, .3)
A(brummen(L(22), 2.6, 58), sz(22), .9); A(dampf(L(22), 2.0), sz(22), .8, 0, .2); A(stab(1.2, 1.6), sz(22), .7); [A(metall(90 + 24 * k, .5, 1.3), sz(22) + .2 + k * TB / 2, .8, .5 * (-1) ** k, .3) for k in range(8)]; A(donner(L(22), 1.2), sz(22) + .3, .8, 0, .2); A(ansteig(1.2, .6), ez(22) - 1.25, .5)
# ---------- 33,5 bis 41,5 s: Stille, der Deckel, der blaue Himmel ----------
[A(herz(1.7), sz(23) + .1 + k * TB, .9, 0, .2) for k in range(3)]; A(knarren(.6, 1.2), sz(23) + .3, .6, -.4, .5); A(knarren(.6, 1.4), sz(23) + 1.0, .6, .4, .5); [A(holz(.6), sz(23) + a, .4, p, .4) for a, p in ((.5, .6), (.86, -.6), (1.3, .2))]; A(donner(1.7, .9), sz(23), .6)
A(knall(1.9, 1.5), sz(24), 1.3, 0, .3); A(boom(1.6), sz(24), 1.1, 0, .3); A(metall(74, 1.4, 2.2), sz(24) + .03, 1.1, .1, .4); A(metall(131, 1.0, 1.4), sz(24) + .1, .8, -.3, .4); [A(holz(1.1), sz(24) + .5 + k * .15, .7, .6 * np.sin(k * 2.4), .3) for k in range(6)]
A(knall(2.0, 1.4), sz(25), 1.2, 0, .3); A(donner(1.8, 1.6), sz(25), 1.0, 0, .3); [A(metall(160 + 37 * k, .5, .8), sz(25) + .5 + k * .2, .6, .5 * (-1) ** k, .4) for k in range(5)]; [A(dumpf(.8), sz(25) + .6 + k * .23, .7, .5 * np.sin(k * 3), .2) for k in range(4)]
A(brummen(L(26) + L(27), 1.8, 73), sz(26), .8, 0, .3); A(summen(L(26) + L(27), 2.2), sz(26), .8, .2, .3); A(feuer(L(26), .8), sz(26), .6, .2, .2); A(geiger(L(26) + L(27), 34, 1.2), sz(26), .8, -.2, .2); A(seufzer(.7, 1.6), sz(27) + .15, .7, 0, .3)
# ---------- 41,5 bis 49,4 s: Feuerwehr, 28 Kerzen, der leere Stuhl ----------
A(sirene(L(28) + .3, 1.0), sz(28), .5, -.4, .4); A(feuer(L(28) + L(29), 1.6), sz(28), .9, .3, .2); [A(tritt(1.6), sz(28) + .04 + k * TB / 2, .9, .3 * (-1) ** k, .15) for k in range(6)]; A(dampf(L(29), 1.3), sz(29), .6, .4, .2); A(geiger(L(29), 60, 1.5), sz(29), .9, 0, .2); A(seufzer(.6, 1.6), sz(29) + .3, .7, 0, .2)
[A(futter(.12, 1.1), sz(30) + .1 + i * (L(30) - .75) / 28, .6, ((i % 7) - 3) * .2, .2) for i in range(28)]; [A(glocke(147, 2.6, 1.0), sz(30) + a, .7, 0, .6) for a in (.02, 3 * TB)]
A(glocke(110, 3.0, 1.3), sz(31), .9, 0, .7); [A(herz(1.4 - .3 * k), sz(31) + .5 + k * TB * 1.5, .8, 0, .2) for k in range(3)]; A(brummen(L(31), .6), sz(31), .4)
# ---------- 49,4 bis 59,6 s: Pripjat, die Busse, Schweden ----------
A(kinder(L(32) + L(33), 2.4), sz(32), .8, .3, .6); [A(vogel(1.2), sz(32) + a, .6, p, .4) for a, p in ((.15, -.6), (.9, .6), (1.7, -.3), (2.6, .5), (3.1, -.6))]; [A(quietsch(1.6), sz(32) + .1 + k * .68, .7, -.4, .2) for k in range(3)]; A(donner(2.6, .5), sz(33), .5, .5, .4)
A(motor(L(34) + L(35), 44, 1.4), sz(34), .9, .1, .1); A(motor(L(34), 58, .8), sz(34), .5, -.5, .2); A(dampf(.4, 2.4), ez(34) - .45, .8, -.2, .2); A(seufzer(.7, 1.7), sz(35) + .3, .7, -.2, .2); [A(tritt(.8), sz(35) + k * TB, .4, .3, .2) for k in range(3)]
A(dumpf(1.6), sz(36) + TB * 1.45, 1.0, 0, .1); A(tritt(2.4), sz(36) + TB * 1.45, 1.0, 0, .15); [A(alarmton(.26, 1.3), sz(36) + TB * (1.6 + k), .75, .2 * (-1) ** k, .3) for k in range(6)]; A(geiger(L(36) - .6, 70, 1.6), sz(36) + .62, .9, 0, .15); A(seufzer(.5, 1.7), sz(37) + .15, .8, 0, .2)
# ---------- 59,6 bis 67,1 s: Moskau, für immer ----------
A(klack(1.6), sz(38) + .03, .9, .2, .2); A(rau(L(38)) * rand(L(38), .02, .1) * .03, sz(38), .8); [A(murmeln(.4, 1.8), sz(38) + .2 + k * .44, .6, .1, .1) for k in range(8)]; A(summen(L(38) + L(39), .8), sz(38), .4); A(seufzer(.8, 1.8), sz(39) + .3, .7, 0, .3)
A(wind(L(40) + L(41) - .4, 2.2), sz(40), 1.0, 0, .4); [A(quietsch(1.8), sz(40) + .15 + k * .95, .7, -.4, .4) for k in range(3)]; A(knarren(.7, .8), sz(40) + .8, .5, .5, .5); A(glocke(110, 2.0, .8), sz(41), .5, 0, .6); A(brummen(.5, 1.0), 66.5, .7)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(6) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk()
