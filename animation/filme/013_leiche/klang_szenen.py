# Der Tote, der Hitler reinlegte, 35,3 s: Geräusche (G) und Musik (M). Schluss in der Musikpause (Schlag 76 bis 80).
SCHL_ = 60 / 136
sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])       # Szenen hier ab 0 gezählt, wie in szenen.js und ton/szenen.json (in klang.py zählen sie ab 1)
L = lambda k: ez(k) - sz(k)
# ---------- Klänge dieses Films ----------
rand = lambda d, a=.25, b=.25: np.minimum(1, zt(d)/a) * np.minimum(1, (d-zt(d))/b)
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * rand(d, .3, .3) * .16 * v
def dumpf(v=1): t = zt(.5); return (np.sin(2*np.pi*(62 + 70*np.exp(-t*38))*t) * np.exp(-t*11) * .9 + tp(rau(.5), 700) * np.exp(-t*26) * .9) * v
def donner(d=1.8, v=1): t = zt(d); return tp(rau(d), 130) * np.minimum(1, t/.05) * np.exp(-t*1.7) * 1.5 * v
def brummen(d, v=1, f=50): t = zt(d); return sum(np.sin(2*np.pi*f*k*t + k) * g for k, g in ((1, .5), (2, .7), (4, .28), (6, .12))) * rand(d, .12, .12) * .2 * v
def knall(d=1.6, v=1): t = zt(d); return (tp(rau(d), 420) * np.exp(-t*4.2) * 2.2 + tp(rau(d), 95) * np.exp(-t*1.9) * 2.6 + bp(rau(d), 500, 3800) * np.exp(-t*13) * .7 + np.sin(2*np.pi*(38 + 60*np.exp(-t*20))*t) * np.exp(-t*4) * .9) * np.minimum(1, t/.004) * v
def dampf(d, v=1): t = zt(d); return bp(rau(d), 1800, 8500) * rand(d, .1, .3) * (.7 + .3*np.sin(2*np.pi*6*t)) * .2 * v
def feuer(d, v=1): return (bp(rau(d), 120, 900) * (.6 + .4*np.sin(2*np.pi*3.1*zt(d))) * .3 + np.resize(knistern(d, 1.2), int(d*SR))) * rand(d, .15, .2) * v
def tuckern(d, v=1, f=24): t = zt(d); p = np.cumsum(f * (1 + .03*np.sin(2*np.pi*.8*t)))/SR; return (np.abs(np.sin(np.pi*p))**6 * (bp(rau(d), 90, 900) * 1.5 + np.sin(2*np.pi*58*t) * .8) + np.sin(2*np.pi*4*p) * .06) * rand(d, .1, .15) * .5 * v       # Motor
def menge(d, v=1): t = zt(d); return bp(rau(d), 380, 1900) * (.6 + .25*np.sin(2*np.pi*1.7*t) + .15*np.sin(2*np.pi*3.9*t + 1)) * rand(d, .2, .25) * .42 * v
def hupe(v=1): t = zt(.42); return hart(np.sin(2*np.pi*(228 + 34*np.minimum(1, t/.09))*t), 3.2) * np.minimum(1, t/.02) * np.exp(-t*3.4) * .4 * v
def wasser(d, v=1): t = zt(d); return bp(rau(d), 380, 1700) * (.6 + .4*np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*.7*t)) * rand(d, .2, .2) * .55 * v
def zisch(d, v=1): t = zt(d); return hp(rau(d), 3200) * rand(d, .05, .1) * (.7 + .3*np.sin(2*np.pi*17*t)) * .16 * v
# Klänge nur dieses Films
def glimmer(d, v=1, seed=1):       # feines Glitzern: hohe Glastöne, d-Moll
    r = np.random.default_rng(seed); y = np.zeros(int(d*SR)); t = zt(.7)
    for a in np.arange(.02, d - .1, .13):
        i = int((a + r.random()*.05)*SR); f = r.choice([1174.7, 1396.9, 1760, 2093, 2349.3]); k = np.sin(2*np.pi*f*t) * np.exp(-t*7) * np.minimum(1, t/.004) * (.4 + .6*r.random()); y[i:i+len(k)] += k[:len(y[i:i+len(k)])]
    return y * .16 * v
def tropf(v=1, f=760): t = zt(.22); return np.sin(2*np.pi*(f*t + 900*t*t)) * np.exp(-t*22) * np.minimum(1, t/.004) * .6 * v
def atem_(d, v=1): t = zt(d); return bp(rau(d), 700, 3000) * np.sin(np.pi*t/d)**1.3 * .42 * v
A = lambda y, t, v=1, p=0, h=.1: G.an(y, t, v, p, h)
def naehen(d, v=1, f=13):       # Nähmaschine: schnelles Klacken mit Surren
    y = np.zeros(int(d*SR)); t = zt(.05); r = np.random.default_rng(3)
    for k, a in enumerate(np.arange(0, d - .06, 1/f)):
        i = int(a*SR); q = (bp(rau(.05), 1200 + 500*(k % 2), 5200) * np.exp(-t*110) + np.sin(2*np.pi*(320 + 60*(k % 2))*t) * np.exp(-t*90) * .5) * (.8 + .2*r.random()); y[i:i+len(q)] += q[:len(y[i:i+len(q)])]
    t = zt(d); return (y * .9 + np.sin(2*np.pi*(f*9)*t + .6*np.sin(2*np.pi*f*t)) * .07) * rand(d, .05, .08) * v
def fall(d, v=1): t = zt(d); f = 900 * (1 - .72*t/d) + 90; return (np.sin(2*np.pi*np.cumsum(f)/SR) * .22 + bp(rau(d), 500, 3600) * (.3 + .7*t/d) * .5) * rand(d, .06, .04) * v       # Sturz: fallender Ton und Fahrtwind
def flattern(d, v=1, f=8): t = zt(d); return bp(rau(d), 300, 2600) * np.maximum(0, np.sin(2*np.pi*f*t + 1.6*np.sin(2*np.pi*.7*t)))**2 * rand(d, .06, .1) * .5 * v       # Stoff im Wind
def brenner(d, v=1): t = zt(d); return (tp(rau(d), 520) * 1.0 + bp(rau(d), 700, 2400) * .22) * (.85 + .15*np.sin(2*np.pi*11*t)) * rand(d, .12, .1) * v
A = lambda y, t, v=1, p=0, h=.1: G.an(y, t, v, p, h)
def moewe(v=1): t = zt(.34); f = 1500 + 700*np.sin(np.pi*np.minimum(1, t/.3)) - 900*t; x = np.cumsum(f)/SR; return (np.sin(2*np.pi*x) + .5*np.sin(4*np.pi*x) + .25*np.sin(6*np.pi*x)) * np.sin(np.pi*t/.34)**.7 * (.8 + .2*np.sin(2*np.pi*38*t)) * .13 * v
def kette(d=.5, v=1, seed=5):       # Kettenglieder klirren
    y = np.zeros(int(d*SR)); r = np.random.default_rng(seed); t = zt(.12)
    for a in np.arange(.01, d - .13, .045):
        i = int((a + r.random()*.03)*SR); f = 2300 + 2600*r.random(); q = (np.sin(2*np.pi*f*t) + .6*np.sin(2*np.pi*f*1.47*t)) * np.exp(-t*48) * (.4 + .6*r.random()); y[i:i+len(q)] += q
    return y * .3 * v
def papier(d=.3, v=1): t = zt(d); return hp(rau(d), 1800) * np.maximum(0, np.sin(2*np.pi*9*t + 2*np.sin(2*np.pi*5*t))) * rand(d, .02, .1) * .5 * v
def tippen(d, v=1, f=11):       # Schreibmaschine
    y = np.zeros(int(d*SR)); t = zt(.05); r = np.random.default_rng(8)
    for a in np.arange(0, d - .06, 1/f):
        i = int((a + r.random()*.02)*SR); q = (bp(rau(.05), 1500, 6500) * np.exp(-t*130) + np.sin(2*np.pi*240*t) * np.exp(-t*80) * .6) * (.6 + .4*r.random()); y[i:i+len(q)] += q[:len(y[i:i+len(q)])]
    return y * v
def sonar(v=1): t = zt(1.0); return np.sin(2*np.pi*1180*t) * np.minimum(1, t/.01) * np.exp(-t*4.5) * .34 * v
def ziege(v=1): t = zt(.55); f = 430 - 60*t + 26*np.sin(2*np.pi*13*t); return bp(saege(1, np.cumsum(f)/SR, 14), 500, 3200) * (.55 + .45*np.sin(2*np.pi*13*t)) * np.sin(np.pi*t/.55)**.5 * .5 * v
def happs(v=1): t = zt(.3); return (np.sin(2*np.pi*np.cumsum(260 - 520*t)/SR) * np.exp(-t*12) + tp(rau(.3), 900) * np.exp(-t*22) * 1.4) * v
def blubb(d, v=1, seed=2):
    y = np.zeros(int(d*SR)); r = np.random.default_rng(seed)
    for a in np.arange(.02, d - .2, .09):
        i = int((a + r.random()*.05)*SR); q = plopp(260 + 420*r.random()); y[i:i+len(q)] += q[:len(y[i:i+len(q)])] * (.4 + .6*r.random())
    return y * v
def meissel(v=1): t = zt(.16); return (np.sin(2*np.pi*2900*t) * np.exp(-t*34) * .4 + bp(rau(.16), 1200, 7000) * np.exp(-t*90) * 1.1 + np.sin(2*np.pi*180*t) * np.exp(-t*50) * .6) * v
# Bild 0: Meer am Morgen (leise unter der Stimme)
A(wasser(L(0), .5), 0, .4, 0, .3)
# Bild 1: bei Hitler, der Ausweis fliegt ins Bild
A(brummen(L(1), .5), sz(1), .4)
A(papier(.25, .8), sz(1) + .12, .4, .4, .2)
# Bild 2: Augen zu, die Kamera kippt
A(brummen(L(2), .6, 60), sz(2), .4)
A(wisch(.7, .8), sz(2) + .5, .4, 0, .3)
A(metall(210, 1.0, .5), sz(2) + 1.24, .3, 0, .4)
# Bild 3: Mütze, dann „Psst“
A(brummen(L(3), .6, 60), sz(3), .5)
A(dumpf(.7), sz(3) + .28, .5, -.4, .2)
A(kette(.24, .8), sz(3) + .32, .4, .4, .2)
[A(zisch(.42, 2.2), sz(3) + .68 + k * .07, .5, p, .2) for k, p in ((0, -.35), (1, .35))]
# Bild 4: Titel
A(boom(1.5), sz(4), 1.0, 0, .3)
A(knall(1.6, .5), sz(4), .7, 0, .3)
[A(klack(1.4), sz(4) + i * TB * .5, .8, (i - 1.5) * .3, .15) for i in range(4)]
[A(papier(.3, 1.2), sz(4) + .1 + i * .32, .7, (-1) ** i * .5, .2) for i in range(4)]
# Bild 5: der Fischer
A(wasser(L(5), 1.6), sz(5), .9, 0, .2)
[A(moewe(1.4), sz(5) + a, .8, p, .4) for a, p in ((.08, .5), (.62, .2))]
A(murmeln(.3, 2.6), sz(5) + .32, 1.0, -.3, .2)
# Bild 6: der Ausweis
A(wasser(.4, 2.0), sz(6), .9, 0, .2)
A(boom(.9), sz(6) + .02, .6, 0, .3)
[A(tropf(1.0, 700 + 160 * (k % 3)), sz(6) + .3 + k * .16, .8, (-1) ** k * .3, .3) for k in range(5)]
# Bild 7: die Tasche an der Kette
A(kette(.7, 1.8), sz(7) + .02, 1.0, -.4, .2)
A(wasser(.5, 1.8), sz(7), .9)
A(klack(1.8), sz(7) + .42, 1.0, 0, .2)
A(papier(.3, 1.5), sz(7) + .5, .8, 0, .2)
# Bild 8: GEHEIM, dreimal gestempelt
[A(dumpf(1.7), sz(8) + .1 + k * SCHL_ * .5, 1.1, (k - 1) * .3, .2) for k in range(3)]
[A(papier(.2, 1.2), sz(8) + k * SCHL_ * .5, .7, (k - 1) * .3, .2) for k in range(3)]
# Bild 9: der Liebesbrief
A(papier(.5, 1.6), sz(9) + .08, .9, 0, .2)
A(glimmer(L(9), 1.5, 4), sz(9), .8, 0, .4)
[A(herz(1.2), sz(9) + .04 + k * TB, .8, 0, .1) for k in range(2)]
# Bild 10: Pam zwinkert
[A(wisch(.2, 1.0), sz(10) + a, .8, p, .2) for a, p in ((.1, -.4), (.22, .4))]
A(pling(1568, .8, 1.4), sz(10) + .72, 1.0, .2, .4)
A(plopp(560, 1.4), sz(10) + .72, .8, .2, .1)
# Bild 11: das Foto wird zum Fragezeichen
A(boom(1.2), sz(11) + .4, .9, 0, .4)
A(zapp(1.6, .3), sz(11) + .4, .8, 0, .3)
# Bild 12: Schreibmaschine
A(tippen(L(12), 1.3, 14), sz(12), 1.0, -.3, .1)
A(glocke(1760, .8, .6), ez(12) - .2, .7, -.3, .3)
# Bild 13: London, Winternacht
A(wind(L(13), 3.0), sz(13), .9, 0, .5)
A(glocke(196, 2.4, 1.0), sz(13) + .02, .8, .4, .6)
A(atem_(.7, 1.0), sz(13) + .55, .6, 0, .2)
# Bild 14: verkleiden
A(wisch(), sz(14), .9, 0, .2)
[A(plopp(480 + 60 * k, 1.2), sz(14) + .14 + k * TB * .5, .8, 0, .1) for k in range(4)]
A(papier(.25, 1.3), sz(14) + .62, .8, .3, .2)
# Bild 15: U-Boot taucht auf
A(wasser(L(15), 2.6), sz(15), 1.0, 0, .3)
A(brummen(L(15), 1.4, 46), sz(15), .8)
[A(sonar(1.5), sz(15) + a, .9, 0, .6) for a in (.05, .6)]
# Bild 16: Mützen ab
A(wind(L(16), 2.4), sz(16), .9, 0, .5)
A(glocke(146.8, 2.4, 1.3), sz(16) + .05, .9, 0, .6)
A(wasser(L(16), 1.0), sz(16), .7, 0, .2)
# Bild 17: Lupe
A(papier(.4, 1.6), sz(17) + .06, .9, .3, .2)
A(brummen(L(17), 1.0), sz(17), .7)
[A(klack(.9), sz(17) + .3 + k * TB, .6, .3, .3) for k in range(3)]
A(murmeln(.4, 1.8), sz(17) + .7, .8, -.3, .2)
# Bild 18: sie glauben es
[A(murmeln(.3, 3.0), sz(18) + .04 + k * .34, 1.0, (-1) ** k * .4, .2) for k in range(3)]
[A(dumpf(.8), sz(18) + k * TB, .7, 0, .1) for k in range(3)]
# Bild 19: Telegramm
[A(piep(980, d_, 2.4), sz(19) + a, .8, .4, .2) for a, d_ in ((.04, .05), (.13, .05), (.22, .15), (.42, .05), (.51, .15), (.71, .05), (.8, .05), (.89, .15))]
A(papier(.25, 1.2), sz(19) + .02, .7, .4, .2)
# Bild 20: der Fisch beißt an
A(blubb(L(20), 1.4), sz(20), .9, 0, .3)
A(happs(2.0), sz(20) + .48, 1.2, 0, .2)
A(np.sin(2*np.pi*np.cumsum(500 + 1500*zt(.3))/SR) * rand(.3, .02, .1) * .3, sz(20) + .56, .8, -.2, .2)
# Bild 21: Pfeil nach Griechenland
A(wisch(.7, 1.4), sz(21) + .04, 1.0, .2, .2)
A(dumpf(2.0), sz(21) + .78, 1.1, .3, .3)
# Bild 22: Panzer
A(tuckern(L(22), 2.2, 22), sz(22), 1.1, 0, .2)
A(brummen(L(22), 1.6, 38), sz(22), .9)
A(kette(L(22), 1.2, 9), sz(22), .7, 0, .1)
# Bild 23: Sizilien
A(wasser(L(23), 2.0), sz(23), .9, 0, .2)
A(np.concatenate([hupe(1.0), hupe(.8)]) * .8, sz(23) + .1, .5, -.3, .5)
A(boom(1.2), sz(23) + .78, .9, 0, .3)
# Bild 24: der Soldat und die Ziege
A(wasser(L(24), 1.0), sz(24), .7, 0, .3)
[A(plopp(500, 1.1), sz(24) + .25 + i * .2, .8, .2, .1) for i in range(3)]
A(ziege(2.0), sz(24) + .52, 1.1, .4, .2)
# Bild 25 und 26: das Grab
A(wind(L(25), 2.0), sz(25), .8, 0, .5)
A(glocke(220, 2.6, 1.2), sz(25) + .03, .9, 0, .6)
A(wind(L(26), 2.4), sz(26), .8, 0, .5)
A(vogel(1.6), sz(26) + .3, .6, .4, .5)
# Bild 27: der echte Name wird eingemeißelt
[A(meissel(1.3), sz(27) + .07 + k * np.pi / 22, .9, -.3 + (k % 4) * .2, .3) for k in range(7)]
A(glimmer(.5, 1.4, 6), sz(27) + 1.0, .8, 0, .5)
# Bild 28: sein Gesicht, dann wieder das Meer
A(wind(L(28), 1.8), sz(28), .8, 0, .5)
A(glimmer(1.6, 1.0, 9), sz(28) + .2, .7, 0, .5)
A(wasser(1.0, .7), ez(28) - 1.0, .6, 0, .3)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(5) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk(kurz=1)
