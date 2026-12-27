# Al Capones Unterhosen, 30,0 s: Geräusche (G) und Musik (M). Musik nur zum Messen der Lautheit, ausgeliefert wird die Fassung ohne Musik.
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
def lachen(d, v=1, seed=4, n=7):       # Saal lacht: mehrere Stimmen, „ha ha ha“ mit fallender Tonhöhe
    y = np.zeros(int(d*SR)); r = np.random.default_rng(seed)
    for j in range(n):
        f0 = r.choice([125, 145, 170, 215, 250, 290]) * (.94 + .12*r.random()); a = .02 + r.random()*.22; q = .15 + .05*r.random(); i = 0
        while a < d - .16:
            t = zt(.13); f = f0 * (1.12 - .05*(i % 6)) * (1 + .1*t/.13); s_ = saege(1, np.cumsum(f*np.ones(len(t)))/SR, 16); h = (bp(s_, 600, 1250) * 1.3 + bp(s_, 1900, 2900) * .5 + hp(rau(.13), 2500) * np.exp(-t*60) * .25) * np.sin(np.pi*t/.13)**.6; o = int(a*SR); y[o:o+len(h)] += h[:len(y[o:o+len(h)])] * (.6 + .4*r.random()); a += q; i += 1
            if i % 7 == 6: a += .16
    return y * rand(d, .04, .2) * .34 * v
def zupf(f, d=.5, v=1):       # Banjosaite (Karplus-Strong), hell und trocken
    n = int(SR/f); r = np.random.default_rng(int(f)); b_ = r.uniform(-1, 1, n); y = np.zeros(int(d*SR))
    for i in range(0, len(y), n): y[i:i+n] = b_[:len(y[i:i+n])]; b_ = .5*(b_ + np.roll(b_, 1)) * .985
    return bp(y, 260, 6500) * np.exp(-zt(d)*4.5) * .7 * v
def blaettern(d=.18, v=1): t = zt(d); return hp(rau(d), 2600) * np.sin(np.pi*t/d)**2 * .7 * v
def quietsch(d=.4, v=1): t = zt(d); f = 620 + 260*t/d + 50*np.sin(2*np.pi*11*t); return bp(saege(1, np.cumsum(f)/SR, 10), 700, 3600) * rand(d, .05, .08) * .16 * v       # Schublade, Klappe
# Bild 0: Stadt bei Nacht (leise unter der Stimme)
A(brummen(L(0), .5, 48), 0, .4)
A(np.concatenate([hupe(.6), hupe(.5)]) * .5, .75, .25, .5, .7)
# Bild 1: Geldbündel
[A(blaettern(.16, .9), sz(1) + .12 + k * .09, .45, p, .2) for k, p in enumerate((-.5, .5, -.4, .4))]
# Bild 2: der Beamte zählt
[A(papier(.12, .8), sz(2) + k * TB * .5, .4, .3, .1) for k in range(6)]
# Bild 3: Wäscheleine
A(flattern(L(3), .6, 5), sz(3), .4, 0, .2)
[A(dumpf(.8), sz(3) + .12 + k * TB, .5, (-.5, .5)[k], .2) for k in range(2)]
# Bild 4: Titel
A(boom(1.5), sz(4), 1.0, 0, .3)
A(knall(1.6, .5), sz(4), .7, 0, .3)
[A(klack(1.4), sz(4) + i * TB * .35, .8, (i - 1.5) * .3, .15) for i in range(4)]
[A(papier(.3, 1.2), sz(4) + .1 + i * .3, .7, (-1) ** i * .5, .2) for i in range(4)]
# Bild 5: Bad im Geld
[A(blaettern(.2, 1.4), sz(5) + .04 + k * .13, .8, (-1) ** k * .5, .2) for k in range(7)]
A(pling(1318, .8, 1.2), sz(5) + .12, .8, .2, .4)
# Bild 6: Auto
A(tuckern(L(6), 1.8, 30), sz(6), .9, -.2, .2)
A(np.concatenate([hupe(1.2), hupe(1.0)]), sz(6) + .14, .7, .3, .4)
[A(blaettern(.2, 1.2), sz(6) + .3 + k * .15, .7, -.6, .2) for k in range(5)]
# Bild 7: Schnapslaster
A(tuckern(L(7), 2.2, 20), sz(7), 1.1, 0, .2)
[A(dumpf(1.1), sz(7) + .1 + k * TB, .8, -.4, .2) for k in range(3)]
# Bild 8: Tür mit Klappe
[A(dumpf(1.6), sz(8) + a, 1.0, 0, .3) for a in (.0, .1)]
A(quietsch(.2, 1.6), sz(8) + .17, .8, 0, .2)
A(klack(1.6), sz(8) + .34, 1.0, 0, .2)
[A(glocke(1500 + 260 * k, .5, .7), sz(8) + .42 + k * .16, .7, (.5, -.5)[k], .2) for k in range(2)]
# Bild 9: nichts sehen, nichts hören, nichts sagen
[A(dumpf(1.5), sz(9) + .06 + k * TB * .6, 1.0, (k - 1) * .5, .2) for k in range(3)]
A(brummen(L(9), 1.0, 55), sz(9), .7)
# Bild 10: Pinnwand
[A(papier(.16, 1.4), sz(10) + .1 + k * .13, .8, (-1) ** k * .4, .2) for k in range(4)]
[A(klack(1.2), sz(10) + .16 + k * .13, .8, (-1) ** k * .4, .1) for k in range(4)]
A(boom(1.0), sz(10) + .7, .7, 0, .3)
# Bild 11: leere Schublade mit Fliege
A(quietsch(.34, 2.0), sz(11) + .06, 1.0, 0, .2)
A(metall(180, .7, .7), sz(11) + .38, .8, 0, .4)
A(np.sin(2*np.pi*np.cumsum(205 + 22*np.sin(2*np.pi*3*zt(.65)))/SR) * (.6 + .4*np.sin(2*np.pi*31*zt(.65))) * rand(.65, .1, .1) * .5, sz(11) + .44, .8, .3, .1)
# Bild 12: der Beamte grinst
A(boom(.9), sz(12) + .02, .7, 0, .3)
A(pling(2093, .9, 1.5), sz(12) + .62, 1.0, .1, .5)
# Bild 13: Anzüge auf der Stange
A(kette(L(13), 1.0, 3), sz(13), .6, 0, .2)
[A(piep(1240, .05, 2.2), sz(13) + .06 + k * TB * .5, .7, (-1) ** k * .3, .1) for k in range(5)]
# Bild 14: Gürtelschnallen
[A(metall(620 + 90 * k, .5, .7), sz(14) + .14 + k * .1, .8, (-1) ** k * .5, .3) for k in range(4)]
A(glimmer(L(14), 1.7, 4), sz(14), .8, 0, .4)
A(pling(1568, .8, 1.5), sz(14) + .52, 1.0, .2, .4)
A(klack(1.6), sz(14) + .5, .9, .2, .1)
# Bild 15: Verkäufer mit der Unterhose
A(wisch(.3, 1.4), sz(15) + .1, 1.0, .3, .2)
A(flattern(.8, 1.6, 7), sz(15) + .36, .9, .3, .2)
[A(murmeln(.3, 2.2), sz(15) + .5 + k * .36, .8, -.4 + .4 * k, .3) for k in range(2)]
# Bild 16: Etikett
A(flattern(L(16), 1.4, 5), sz(16), .8, 0, .2)
A(glimmer(.7, 1.3, 6), sz(16) + .1, .7, 0, .4)
A(pling(1318, .8, 1.5), sz(16) + .42, 1.0, .2, .4)
A(klack(1.6), sz(16) + .4, .9, .2, .1)
# Bild 17: der Saal lacht
A(lachen(L(17) + .5, 2.2, 4, 9), sz(17), 1.1, 0, .4)
A(menge(L(17), 1.0), sz(17), .7, 0, .3)
# Bild 18: Capone wird rot
A(lachen(L(18), .9, 8, 5), sz(18), .6, 0, .7)
[A(herz(1.5), sz(18) + .04 + k * TB, 1.0, 0, .1) for k in range(2)]
A(dampf(.7, 2.0), sz(18) + .36, .9, 0, .2)
# Bild 19: Bestechung
A(blaettern(.24, 1.6), sz(19) + .14, .9, -.2, .2)
A(murmeln(.5, 2.0), sz(19) + .4, .9, .3, .2)
A(pling(988, .6, 1.0), sz(19) + .36, .8, -.1, .3)
# Bild 20: die Jury wird getauscht
A(wisch(.5, 1.6), sz(20) + .3, 1.0, 0, .2)
[A(dumpf(.9), sz(20) + .32 + k * .1, .8, -.5 + k * .2, .2) for k in range(6)]
# Bild 21: Hammer
A(meissel(.5), sz(21) + .29, .5, .2, .4)
A(dumpf(2.6), sz(21) + .29, 1.3, .2, .5)
A(knall(1.0, .35), sz(21) + .29, .8, .2, .5)
A(dumpf(2.0), sz(21) + .56, 1.1, 0, .2)
# Bild 22: Zelle
A(metall(120, 1.6, 1.5), sz(22) + .2, 1.2, 0, .6)
A(dumpf(2.2), sz(22) + .2, 1.1, 0, .4)
A(kette(.3, 1.2), sz(22) + .1, .8, .2, .3)
# Bild 23: Alcatraz
A(wasser(L(23), 2.0), sz(23), .9, 0, .3)
A(hupe(.9), sz(23) + .1, .6, -.4, .7)
[A(zupf(f, .5, 1.2), sz(23) + .5 + k * TB * .5, .6, .2, .6) for k, f in enumerate((293.7, 349.2, 440))]
# Bild 24: Banjo
[A(zupf(f, .5, 1.7), sz(24) + k * TB * .5, .9, .1 * (-1) ** k, .2) for k, f in enumerate((587.3, 440, 698.5, 587.3, 440, 587.3, 698.5, 880))]
[A(zupf(f / 2, .6, 1.4), sz(24) + k * TB, .8, -.2, .2) for k, f in enumerate((293.7, 349.2, 293.7, 440))]
[A(dumpf(.9), sz(24) + k * TB, .7, 0, .1) for k in range(4)]
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(5) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk(kurz=1)
