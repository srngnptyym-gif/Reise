# Sarajevo, 28. Juni 1914: Geräusche (G) und Musik (M). Zwei Fassungen: mit eigener Musik (gemeinsam/uhrwerk.py) und ohne Musik (Stimme und Geräusche, für den Sound in TikTok). Alles liegt auf dem Raster 136 Schläge je Minute ab 0 s.
SCHL_ = 60 / 136
sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])       # Szenen hier ab 0 gezählt, wie in szenen.js und ton/szenen.json (in klang.py zählen sie ab 1)
L = lambda k: ez(k) - sz(k)
# ---------- Klänge dieses Films ----------
rand = lambda d, a=.25, b=.25: np.minimum(1, zt(d)/a) * np.minimum(1, (d-zt(d))/b)
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * rand(d, .3, .3) * .16 * v
def dumpf(v=1): t = zt(.5); return (np.sin(2*np.pi*(62 + 70*np.exp(-t*38))*t) * np.exp(-t*11) * .9 + tp(rau(.5), 700) * np.exp(-t*26) * .9) * v
def donner(d=1.8, v=1): t = zt(d); return tp(rau(d), 130) * np.minimum(1, t/.05) * np.exp(-t*1.7) * 1.5 * v
def brummen(d, v=1, f=50): t = zt(d); return sum(np.sin(2*np.pi*f*k*t + k) * g for k, g in ((1, .5), (2, .7), (4, .28), (6, .12))) * rand(d, .12, .12) * .2 * v       # Trafos und Schalttafeln, 50 Hz
def knall(d=1.6, v=1): t = zt(d); return (tp(rau(d), 420) * np.exp(-t*4.2) * 2.2 + tp(rau(d), 95) * np.exp(-t*1.9) * 2.6 + bp(rau(d), 500, 3800) * np.exp(-t*13) * .7 + np.sin(2*np.pi*(38 + 60*np.exp(-t*20))*t) * np.exp(-t*4) * .9) * np.minimum(1, t/.004) * v
def dampf(d, v=1): t = zt(d); return bp(rau(d), 1800, 8500) * rand(d, .1, .3) * (.7 + .3*np.sin(2*np.pi*6*t)) * .2 * v
lerp_ = lambda a, b, x: a + (b - a) * x
def feuer(d, v=1): return (bp(rau(d), 120, 900) * (.6 + .4*np.sin(2*np.pi*3.1*zt(d))) * .3 + np.resize(knistern(d, 1.2), int(d*SR))) * rand(d, .15, .2) * v
# Klänge nur dieses Films
def tuckern(d, v=1, f=24): t = zt(d); p = np.cumsum(f * (1 + .03*np.sin(2*np.pi*.8*t)))/SR; return (np.abs(np.sin(np.pi*p))**6 * (bp(rau(d), 90, 900) * 1.5 + np.sin(2*np.pi*58*t) * .8) + np.sin(2*np.pi*4*p) * .06) * rand(d, .1, .15) * .5 * v       # alter Automotor
def menge(d, v=1): t = zt(d); return bp(rau(d), 380, 1900) * (.6 + .25*np.sin(2*np.pi*1.7*t) + .15*np.sin(2*np.pi*3.9*t + 1)) * rand(d, .2, .25) * .42 * v       # jubelnde Menge
def hupe(v=1): t = zt(.42); return hart(np.sin(2*np.pi*(228 + 34*np.minimum(1, t/.09))*t), 3.2) * np.minimum(1, t/.02) * np.exp(-t*3.4) * .4 * v
def bremse(d=.8, v=1): t = zt(d); return (bp(np.sin(2*np.pi*np.cumsum(1500 - 700*t/d)/SR) + .8*rau(d), 700, 3200)) * np.minimum(1, t/.04) * np.maximum(0, 1 - t/d)**.7 * .36 * v
def schuss(v=1): t = zt(.9); return (rau(.9) * np.exp(-t*70) * 1.2 + tp(rau(.9), 900) * np.exp(-t*16) * 1.6 + np.sin(2*np.pi*(70 + 160*np.exp(-t*60))*t) * np.exp(-t*20)) * np.minimum(1, t/.003) * v
def fluegel(d, v=1, f=13): t = zt(d); return bp(rau(d), 500, 3600) * np.maximum(0, np.sin(2*np.pi*f*t))**3 * rand(d, .02, .5) * .5 * v       # Tauben
def platsch(v=1): t = zt(.9); return (bp(rau(.9), 500, 5200) * np.exp(-t*7) * np.minimum(1, t/.02) + tp(rau(.9), 260) * np.exp(-t*14) * 1.3) * v
def wasser(d, v=1): t = zt(d); return bp(rau(d), 380, 1700) * (.6 + .4*np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*.7*t)) * rand(d, .2, .2) * .55 * v
def quak(v=1): t = zt(.2); return bp(hart(saege(1, np.cumsum(230 - 40*t/.2)/SR, 14), 2), 600, 2300) * np.sin(np.pi*t/.2)**.6 * .5 * v
def zisch(d, v=1): t = zt(d); return hp(rau(d), 3200) * rand(d, .05, .1) * (.7 + .3*np.sin(2*np.pi*17*t)) * .16 * v       # Lunte
def rollen(d, v=1): n = int(d*9); y = np.zeros(int(d*SR)); [y.__setitem__(slice(i, i+len(k_)), y[i:i+len(k_)] + k_[:len(y[i:i+len(k_)])]) for j in range(n) for i, k_ in [(int(j*SR/9), tp(rau(.1), 420) * np.exp(-zt(.1)*40) * (1 if j % 2 else .7))]]; return y * rand(d, .05, .1) * v       # Marschtrommel
A = lambda y, t, v=1, p=0, h=.1: G.an(y, t, v, p, h)
# ---------- 0 bis 5,3 s: der Fahrer, falsch abgebogen, der Kalender, Weltkrieg, Stille ----------
A(tuckern(L(0) + L(1), .9), 0, .8, 0, .1); A(menge(L(0), .5), 0, .5, .3, .3); A(bremse(.7, .8), sz(1) + .1, .6, .3, .2); A(wisch(), sz(1) + .3, .4, .2, .1)
[A(futter(.09, 1.5), sz(2) + .04 + i * L(2) * .82 / 14, .6, (-1) ** i * .4, .1) for i in range(14)]; A(schlag(), sz(2) + L(2) * .84, .5, 0, .2)
A(knall(1.3, .55), sz(3) + .02, .9, 0, .2); A(feuer(L(3), 1.2), sz(3), .8, .2, .2); A(dumpf(1.2), sz(3) + .02, .9, 0, .1); A(knall(.9, .35), sz(3) + .32, .7, .5, .3); A(knall(.8, .3), sz(3) + .56, .7, -.4, .3)
A(plopp(), sz(4) + .32, .5, .2, .2); A(plopp(), sz(4) + .62, .4, -.2, .2); A(tuckern(L(4), .3), sz(4), .4)
# ---------- 5,3 bis 13,7 s: Titelkarte, Fahrt am Kai, Franz Ferdinand ----------
A(boom(1.5), sz(5), 1.0, 0, .3); A(knall(1.6, .5), sz(5), .7, 0, .3); [A(klack(1.4), sz(5) + i * TB * .5, .8, (i - 1.5) * .3, .15) for i in range(4)]
A(tuckern(L(6) + L(7), 1.3), sz(6), .9, 0, .1); A(menge(L(6) + L(7) + L(8) + L(9), 1.2), sz(6), .8, .2, .4); A(hupe(1.0), sz(6) + .5, .6, -.3, .3); A(hupe(1.0), sz(6) + .95, .6, -.3, .3); A(hupe(.9), sz(7) + .9, .5, .2, .3)
A(tuckern(L(8) + L(9), .8), sz(8), .6); [A(glocke(f, 1.6, .6), sz(8) + a, .4, .5, .6) for f, a in ((392, .1), (330, .9))]; A(menge(L(9), 1.0), sz(9), .8, -.3, .3)
# ---------- 13,7 bis 22,9 s: sechs Attentäter, die Bombe, der Wagen dahinter ----------
[A(dumpf(1.1), sz(10) + i * TB * .5, .8, (i - 2.5) * .25, .2) for i in range(6)]; A(menge(L(10), .6), sz(10), .6, 0, .4); A(zisch(L(11), 1.6), sz(11), .9, .1, .1); [A(herz(1.6), sz(11) + .05 + k * TB, .9, 0, .1) for k in range(3)]
A(zisch(L(12), 1.3), sz(12), .7, 0, .1); A(wisch(), sz(12) + L(12) * .34, 1.0, .2, .1); A(murmeln(.4, 1.8), sz(12) + .1, .7, -.3, .2)
A(tuckern(L(13), 1.6), sz(13), .9, 0, .1); A(metall(240, .6, 2.0), sz(13) + L(13) * .32, 1.1, -.3, .2); A(dumpf(1.2), sz(13) + L(13) * .32, .9, -.3, .1); A(wisch(), sz(13) + L(13) * .4, .6, -.5, .1); A(zisch(L(13), 1.2), sz(13), .6, -.4, .1)
A(knall(1.9, 1.5), sz(14), 1.3, 0, .3); A(boom(1.4), sz(14), 1.0, 0, .3); [A(holz(1.1), sz(14) + .45 + k * .15, .7, .6 * np.sin(k * 2.4), .3) for k in range(6)]; A(metall(130, .8, 1.4), sz(14) + .1, .8, .3, .3)
A(feuer(L(15), .8), sz(15), .6, .3, .3); A(menge(L(15), 1.7), sz(15), .8, 0, .5); A(seufzer(.6, 1.6), sz(15) + .2, .7, -.2, .2); A(tuckern(L(15), 1.0), sz(15), .6)
# ---------- 22,9 bis 29,1 s: Gift, Sprung, zehn Zentimeter ----------
A(plopp(), sz(16) + .12, 1.0, .3, .1); [A(plopp(), sz(16) + .75 + k * .2, .8, .1, .1) for k in range(4)]; A(wasser(L(16), 1.0), sz(16), .6, 0, .3); A(menge(L(16) + L(17), .7), sz(16), .5, -.4, .5)
A(wisch(), sz(17) + .1, .9, -.2, .2); A(seufzer(.7, 2.0), sz(17) + .3, .8, .1, .3); A(wasser(L(17), 1.2), sz(17), .7, 0, .2)
A(platsch(1.6), sz(18), 1.2, -.1, .2); A(plopp(), sz(18) + .62, .9, .3, .2); A(klack(1.4), sz(18) + .9, .8, .4, .1); A(wasser(L(18) + L(19), 1.6), sz(18), .8, 0, .2)
A(quak(1.4), sz(19) + .35, .8, .5, .2); A(quak(1.4), sz(19) + .62, .8, .4, .2); A(quak(1.2), sz(19) + 1.2, .7, .1, .2); [A(plopp(), sz(19) + .15 + k * .5, .5, (-1) ** k * .4, .2) for k in range(3)]
# ---------- 29,1 bis 35,3 s: Rathaus, neue Strecke, Musikpause ----------
[A(murmeln(.3, 2.4), sz(20) + .04 + k * .32, .9, 0, .5) for k in range(3)]; A(schlag(), sz(20) + .5, .7, .2, .4); A(dumpf(1.3), sz(20) + .5, .8, .2, .3); [A(futter(.12, 1.4), sz(21) + .06 + k * .13, .7, .2, .2) for k in range(8)]; A(herz(1.4), sz(21) + .5, .8, 0, .1)
A(futter(.4, 1.4), sz(22) + .05, .7, 0, .2); A(kritzeln(1.1) * 1.6, sz(22) + .3, .9, .1, .2); A(schlag(), sz(22) + L(22) * .64, .8, 0, .2); A(schlag(), sz(22) + L(22) * .7, .8, 0, .2); A(murmeln(L(22), 1.1), sz(22), .5, -.3, .4)
A(tuckern(L(23), 1.2), sz(23), .8, .1, .1); [A(murmeln(.34, 1.4), sz(23) + .08 + k * .45, .5, -.5, .4) for k in range(4)]; [A(np.sin(2*np.pi*np.cumsum(f * (1 + .012*np.sin(2*np.pi*6*zt(.2))))/SR) * np.sin(np.pi*zt(.2)/.2)**.7 * .3, sz(23) + a, .6, .3, .4) for f, a in ((880, .12), (988, .34), (1175, .56), (988, .8), (880, 1.02), (784, 1.24))]
# ---------- 35,3 bis 44,1 s: falsch abgebogen, Halt, gebremst, Princip ----------
A(tuckern(L(24) + L(25), 1.6), sz(24), 1.0, 0, .1); A(bremse(.8, 1.0), sz(24) + .35, .7, .3, .2); A(wisch(), sz(24) + .5, .6, .2, .1); A(murmeln(.34, 3.0), sz(25) + .03, 1.0, .3, .2); A(murmeln(.5, 2.8), sz(25) + .5, 1.0, .3, .2); A(hupe(1.2), sz(25) + 1.1, .7, 0, .3)
A(bremse(1.0, 2.0), sz(26) + .02, 1.1, 0, .2); A(knarren(.5, 1.6), sz(26) + .7, .8, .2, .2); A(tuckern(.7, 1.6, 17), sz(26) + .5, .9, 0, .1); A(menge(L(26) + L(27), .6), sz(26), .5, 0, .5); [A(herz(1.7), sz(27) + .05 + k * TB, 1.0, -.2, .1) for k in range(3)]; A(tuckern(L(27), .8, 13), sz(27), .7, .3, .1)
[A(herz(1.9), sz(28) + .04 + k * TB, 1.0, 0, .1) for k in range(6)]; A(wind(L(28) + L(29), 1.2), sz(28), .7, 0, .3); A(futter(.4, 1.6), sz(29) + .15, .8, .2, .1); A(klack(2.4), sz(29) + .75, 1.1, .3, .2); A(metall(420, .3, 1.0), sz(29) + .76, .6, .3, .2)
# ---------- 44,1 bis 52,9 s: zwei Schüsse, die Hüte, die Kinder ----------
for a in (.04, 2): A(schuss(1.5), sz(30) + SCHL_ * a, 1.2, 0, .6); A(donner(1.6, 1.1), sz(30) + SCHL_ * a + .05, .8, 0, .6)
A(fluegel(L(30) - .1, 2.2), sz(30) + .06, 1.0, -.2, .3); A(fluegel(L(30) - .9, 2.0, 15), sz(30) + .92, .9, .3, .3); A(menge(L(30), 1.6), sz(30) + .3, .7, 0, .6)
A(wind(L(31), 5.0), sz(31), .9, 0, .4); A(glocke(147, 2.6, 1.0), sz(31) + .02, .7, 0, .6); A(glocke(131, 2.6, .9), sz(31) + TB * 3, .7, 0, .6); [A(herz(1.4 - .4 * k), sz(31) + .3 + k * TB * 2, .8, 0, .2) for k in range(3)]
A(wind(L(32) + L(33), 4.0), sz(32), .8, 0, .5); [A(klack(.9), sz(32) + k * TB, .5, .4 * (-1) ** k, .4) for k in range(8)]; A(glocke(110, 3.0, 1.0), sz(32) + .02, .7, 0, .7); A(glocke(98, 3.0, .9), sz(33) + .02, .7, 0, .7); A(seufzer(.7, 1.4), sz(32) + .7, .6, -.3, .4); A(feuer(L(33), .3), sz(33), .4, 0, .2)
# ---------- 52,9 bis 63,5 s: Kriegserklärung, Marsch, Dominosteine, vier Jahre ----------
A(boom(1.5), sz(34) + TB, 1.1, 0, .3); A(dumpf(1.8), sz(34) + TB, 1.1, .2, .2); A(futter(.3, 1.2), sz(34) + .05, .6, 0, .2); A(menge(L(35), 1.5), sz(35), .8, 0, .4); A(rollen(L(34) - .5 + L(35), 1.8), sz(34) + .5, .8, -.2, .3); [A(tritt(1.9), sz(35) + k * TB, 1.0, .3 * (-1) ** k, .3) for k in range(4)]
[A(holz(2.0), sz(36) + .02 + i * TB * .5 + .28, 1.0, (i - 2.5) * .28, .2) for i in range(6)]; [A(dumpf(1.2), sz(36) + .02 + i * TB * .5 + .3, .8, (i - 2.5) * .28, .1) for i in range(6)]; A(feuer(L(37), 2.4), sz(37), 1.0, 0, .3); A(knall(1.4, .8), sz(37) + .5, .8, .2, .4)
for a, p in ((1, -.5), (3, .5)): A(knall(1.7, 1.2), sz(38) + TB * a, 1.0, p, .5)
A(donner(L(38), 1.4), sz(38), .8, 0, .4); [A(schuss(.35), sz(38) + .2 + k * .13, .5, .6 * np.sin(k * 5), .6) for k in range(11)]; [A(tritt(1.4), sz(38) + k * TB, .8, .2 * (-1) ** k, .2) for k in range(4)]
A(wind(L(39), 6.0), sz(39), 1.0, 0, .4); A(glocke(110, 3.0, 1.3), sz(39) + .02, .9, 0, .7); [A(vogel(1.1), sz(39) + a, .5, p, .4) for a, p in ((.5, -.5), (1.3, .5))]
# ---------- 63,5 bis 67,1 s: das Gasthaus, zurück ans Steuer ----------
A(menge(L(40) + L(41), 1.3), sz(40), .7, 0, .3); [A(plopp(), sz(40) + .06 + k * TB, .8, .4 * (-1) ** k, .2) for k in range(3)]; [A(metall(1250 + 90 * k, .3, .8), sz(40) + .25 + k * TB, .6, .4 * (-1) ** k, .2) for k in range(4)]; [A(murmeln(.4, 1.0), sz(40) + .2 + k * .5, .4, .5 * (-1) ** k, .3) for k in range(5)]
A(seufzer(.8, 1.8), sz(41) + .35, .8, -.2, .3); A(knarren(.5, .8), sz(41) + .2, .5, .5, .3); A(tuckern(.5, .8), 66.5, .6)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(6) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk()
