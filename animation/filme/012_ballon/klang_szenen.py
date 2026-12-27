# Flucht im Ballon, 35,3 s: Geräusche (G) und Musik (M). Schluss in der Musikpause (Schlag 76 bis 80).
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
# Bild 0: Ballon in der Ferne
A(brenner(L(0), .5), 0, .4)
A(wind(L(0), 1.0), 0, .4, .3, .3)
# Bild 1: auf der Platte
A(brenner(L(1), .8), sz(1), .4)
A(wind(L(1), 1.2), sz(1), .4, -.3, .3)
# Bild 2: das Feuer stottert und geht aus
q_ = brenner(L(2) - .1, 1.0); t_ = zt(L(2) - .1); q_ = q_ * np.where(t_ < .55, 1, np.maximum(0, np.sin(2*np.pi*4.2*t_))**.5 * np.maximum(0, 1.25 - t_*.75)); A(q_, sz(2), .42)
A(plopp(), ez(2) - .12, .5, 0, .3)
A(zisch(.4, 1.0), ez(2) - .1, .3, 0, .4)
# Bild 3: Augen im Dunkeln, nur Wind und Blinzeln
A(wind(L(3), 1.0), sz(3), .5, 0, .5)
[A(plopp(), sz(3) + .06 + k * .05, .22, (k - 3.5) * .2, .1) for k in range(8)]
# Bild 4: Titel
A(boom(1.5), sz(4), 1.0, 0, .3)
A(knall(1.6, .5), sz(4), .7, 0, .3)
[A(klack(1.4), sz(4) + i * TB * .5, .8, (i - 1.5) * .3, .15) for i in range(4)]
A(flattern(L(4), 1.6), sz(4), .6, 0, .3)
# Bild 5: Flüstern
[A(murmeln(.3, 2.2), sz(5) + .04 + k * .36, .9, (-1) ** k * .3, .2) for k in range(3)]
A(brummen(L(5), .6), sz(5), .5)
# Bild 6: Grenze
A(brummen(L(6), 1.6, 60), sz(6), .8, -.3, .2)
A(boom(.9), sz(6), .5, 0, .4)
[A(klack(.9), sz(6) + a, .6, -.4, .4) for a in (.1, .55, 1.0)]
# Bild 7: Nähen
A(naehen(L(7), 1.7, 13), sz(7), 1.0, .2, .15)
# Bild 8: Stoffberg wächst
A(wisch(), sz(8), 1.0, 0, .2)
A(flattern(L(8), 2.0, 6), sz(8), .9, 0, .2)
A(dumpf(1.0), sz(8) + .42, .8, 0, .2)
# Bild 9: Laden
[A(dumpf(1.0), sz(9) + .06 + k * .16, .8, -.3, .15) for k in range(3)]
A(glocke(1318, .9, .5), sz(9) + .02, .5, .4, .4)
A(murmeln(.4, 2.6), sz(9) + .66, .9, .4, .2)
# Bild 10: Kleinwagen
A(tuckern(L(10), 1.8, 31), sz(10), 1.0, -.1, .1)
A(hupe(1.0), sz(10) + .4, .7, -.1, .3)
[A(dumpf(.5), sz(10) + .1 + k * .39, .6, .1, .1) for k in range(3)]
# Bild 11: erster Flug
A(brenner(L(11) * .6, 1.0), sz(11), .7)
A(np.maximum(-1, rau(L(11)) * .12) * rand(L(11), .1, .1), sz(11), .9, .2, .2)
A(donner(L(11), 1.2), sz(11) + .1, .9, 0, .4)
A(fall(.6, .7), ez(11) - .6, .6, 0, .3)
# Bild 12: im Sperrgebiet
A(dumpf(2.0), sz(12), 1.1, 0, .3)
A(brummen(L(12), 1.4, 60), sz(12), .8, -.3, .2)
[A(plopp(), sz(12) + .12 + k * .15, .7, (k - 1) * .4, .1) for k in range(3)]
# Bild 13: Stasi
A(boom(1.0), sz(13), .8, 0, .3)
[A(klack(1.2), sz(13) + .04 + k * TB * .5, .7, (-1) ** k * .3, .2) for k in range(5)]
A(murmeln(.4, 2.2), sz(13) + .5, .7, .1, .3)
# Bild 14: nähen wie verrückt
A(naehen(L(14), 2.2, 26), sz(14), 1.0, .2, .1)
A(zisch(L(14), 1.0), sz(14), .5, .3, .2)
# Bild 15: über den Wolken
A(wind(L(15), 3.2), sz(15), .9, 0, .5)
A(brenner(L(15), .7), sz(15), .6)
A(glimmer(L(15), 1.2, 4), sz(15), .7, 0, .5)
# Bild 16: Platte, Leine
A(wind(L(16), 3.4), sz(16), .9, .3, .3)
A(flattern(L(16), 1.4), sz(16), .7, -.3, .2)
[A(holz(.8), sz(16) + .1 + k * .3, .7, (-1) ** k * .4, .2) for k in range(4)]
# Bild 17: Gas leer
A(zisch(L(17), 2.2), sz(17), .9, 0, .2)
A(klack(2.0), sz(17) + .5, 1.0, 0, .3)
A(glocke(110, 2.0, 1.0), sz(17) + .5, .8, 0, .5)
# Bild 18: Sturz
A(fall(L(18), 1.6), sz(18), 1.0, 0, .2)
A(flattern(L(18), 2.2, 14), sz(18), .9, 0, .1)
A(menge(L(18), 2.4) , sz(18), .9, 0, .2)
# Bild 19: Aufprall
A(fall(SCHL_, 1.2), sz(19), .8, 0, .2)
A(dumpf(2.6), sz(19) + SCHL_, 1.4, 0, .3)
A(knall(1.0, .5), sz(19) + SCHL_, .9, 0, .3)
[A(holz(1.0), sz(19) + SCHL_ + k * .07, .9, (-1) ** k * .5, .2) for k in range(5)]
# Bild 20: Köpfe tauchen auf
[A(plopp(), sz(20) + .05 + k * SCHL_ * .25, .8, (k - 3.5) * .22, .1) for k in range(8)]
A(wind(L(20), 1.6), sz(20), .6, 0, .4)
# Bild 21: Auto kommt näher
A(tuckern(L(21), 1.8, 38) * np.linspace(.25, 1.3, int(L(21)*SR)), sz(21), 1.0, 0, .2)
# Bild 22: Taschenlampen
[A(klack(1.8), sz(22) + a, 1.0, p, .2) for a, p in ((.05, -.5), (.28, .5))]
[A(herz(1.8), sz(22) + .04 + k * TB, 1.0, 0, .1) for k in range(3)]
# Bild 23: Frage
[A(murmeln(.3, 2.6), sz(23) + .04 + k * .34, 1.0, -.2, .2) for k in range(3)]
A(herz(1.6), sz(23) + TB * 2, 1.0, 0, .1)
# Bild 24: die Polizisten schauen sich an
A(plopp(), sz(24) + .2, .9, -.3, .1); A(plopp(), sz(24) + .28, .9, .3, .1); A(klack(1.0), sz(24) + .58, .7, 0, .2)
# Bild 25: Antwort
[A(murmeln(.32, 3.0), sz(25) + .04 + k * .36, 1.0, 0, .2) for k in range(3)]
# Bild 26: Jubel
A(menge(L(26), 3.6), sz(26), 1.1, 0, .3)
A(boom(1.2), sz(26), .8, 0, .3)
[A(dumpf(1.2), sz(26) + k * TB, .8, (-1) ** k * .3, .1) for k in range(3)]
A(glimmer(L(26), 1.6, 8), sz(26), .8, 0, .4)
# Bild 27: Karte
A(kritzeln(1.1) * 1.6, sz(27) + .04, .9, .2, .1)
A(brenner(L(27), .6), sz(27), .5)
# Bild 28: frei
A(menge(L(28), 2.0), sz(28), .8, 0, .3)
A(glimmer(L(28), 1.4, 9), sz(28), .8, 0, .5)
A(brenner(.45, .5), 34.8, .4)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(5) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk(kurz=1)
