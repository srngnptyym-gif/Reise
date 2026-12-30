# Haus der Schmetterlinge, Kurzfassung 35,3 s: Geräusche (G) und Musik (M). Klänge wie in ../011_schmetterlinge, Schluss in der Musikpause (Schlag 76 bis 80).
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
def falter(d, v=1, f=11): t = zt(d); return bp(rau(d), 700, 5200) * np.maximum(0, np.sin(2*np.pi*f*t + 1.3*np.sin(2*np.pi*.9*t)))**2 * rand(d, .08, .3) * .34 * v       # Flügelschlag
def glimmer(d, v=1, seed=1):       # feines Glitzern: hohe Glastöne, d-Moll
    r = np.random.default_rng(seed); y = np.zeros(int(d*SR)); t = zt(.7)
    for a in np.arange(.02, d - .1, .13):
        i = int((a + r.random()*.05)*SR); f = r.choice([1174.7, 1396.9, 1760, 2093, 2349.3]); k = np.sin(2*np.pi*f*t) * np.exp(-t*7) * np.minimum(1, t/.004) * (.4 + .6*r.random()); y[i:i+len(k)] += k[:len(y[i:i+len(k)])]
    return y * .16 * v
def schwirren(d, v=1): t = zt(d); f = 36 + 9*np.sin(2*np.pi*.7*t); return (bp(rau(d), 260, 2600) * np.maximum(0, np.sin(2*np.pi*np.cumsum(f)/SR)) + np.sin(2*np.pi*np.cumsum(f*2)/SR) * .16) * rand(d, .15, .2) * .8 * v       # viele dunkle Falter
def besen(v=1): t = zt(.55); return bp(rau(.55), 1500, 6500) * np.sin(np.pi*t/.55)**2 * .4 * v
def tropf(v=1, f=760): t = zt(.22); return np.sin(2*np.pi*(f*t + 900*t*t)) * np.exp(-t*22) * np.minimum(1, t/.004) * .6 * v
def blitz(v=1): t = zt(.7); return (hp(rau(.7), 1200) * np.exp(-t*24) * 1.0 + tp(rau(.7), 500) * np.exp(-t*12) * 1.2) * np.minimum(1, t/.003) * v
def husten(v=1): t = zt(.34); return bp(rau(.34) + .5*saege(1, np.cumsum(150 - 60*t/.34)/SR, 12), 260, 1700) * np.minimum(1, t/.012) * np.exp(-t*11) * 1.3 * v
def malen(d, v=1): t = zt(d); return bp(rau(d), 900, 3600) * np.abs(np.sin(2*np.pi*1.3*t))**1.5 * rand(d, .05, .1) * .4 * v
def atem_(d, v=1): t = zt(d); return bp(rau(d), 700, 3000) * np.sin(np.pi*t/d)**1.3 * .42 * v
A = lambda y, t, v=1, p=0, h=.1: G.an(y, t, v, p, h)
# Bild 0
A(falter(L(0) + L(1), 1.0), 0, .28, -.4, .2)
A(glimmer(L(0) + L(1), .7), 0, .3, .4, .5)
A(brummen(L(0) + L(1), .5), 0, .25)
# Bild 1
A(falter(.5, 1.6, 9), sz(1) + .02, .3, .4, .1)
# Bild 2
A(wind(L(2), 1.4), sz(2), .3, 0, .4)
A(tropf(.7), sz(2) + .3, .2, -.3, .5)
# Bild 3
[A(klack(1.2), sz(3) + .12 + k * .34, .32, p, .3) for k, p in enumerate((-.4, .4, 0))]
A(brummen(.85, .5, 60), sz(3), .25, 0, .2)
# Bild 4
A(falter(.5, 1.1, 13), sz(4), .6, .3, .3)
A(plopp(), sz(4) + .44, .25, 0, .4)
# Bild 5
A(boom(1.5), sz(5), 1.0, 0, .3)
A(knall(1.6, .5), sz(5), .7, 0, .3)
[A(klack(1.4), sz(5) + i * TB * .5, .8, (i - 1.5) * .3, .15) for i in range(4)]
A(falter(L(5), 1.8, 14), sz(5), .7, 0, .3)
# Bild 6
A(kritzeln(1.3) * 1.8, sz(6) + .04, 1.0, .2, .2)
A(brummen(L(6), .6), sz(6), .6)
# Bild 7
A(falter(L(7), 2.2), sz(7), .9, 0, .3)
A(glimmer(L(7), 1.6, 2), sz(7), .8, .2, .5)
A(wisch(), sz(7) + .05, .5, 0, .2)
# Bild 8
A(falter(L(8), 2.0, 9), sz(8), .9, .3, .2)
A(glimmer(L(8), 1.6, 3), sz(8), .8, -.2, .5)
# Bild 9
A(schwirren(L(9), 1.6), sz(9), 1.0, 0, .2)
A(schwirren(L(9), 1.2), sz(9), .7, .6, .3)
A(donner(L(9), 1.0), sz(9), .8, 0, .3)
[A(herz(1.7), sz(9) + .05 + k * TB, 1.0, 0, .1) for k in range(4)]
# Bild 10
[A(besen(1.8), sz(10) + .05 + k * .62, 1.0, (-1) ** k * .3, .2) for k in range(3)]
A(brummen(L(10), .7), sz(10), .6)
A(tropf(1.4), sz(10) + .9, .6, .5, .5)
# Bild 11
[A(wasser(.34, 2.2), sz(11) + a, 1.0, .1, .2) for a in (.02, .58, 1.16)]
[A(dumpf(.8), sz(11) + a, .7, .1, .1) for a in (.0, .56, 1.14)]
A(schlag(), sz(11) + .52, .5, .3, .2)
A(zisch(L(11), 1.0), sz(11), .5, .3, .2)
# Bild 12
A(np.sin(2*np.pi*np.cumsum(90 + 260*(zt(L(12))/L(12))**2)/SR) * rand(L(12), .1, .06) * .3, sz(12), .8, 0, .3)
[A(tropf(1.0, 500 + 90 * k), sz(12) + .08 + k * .2, .7, (-1) ** k * .2, .2) for k in range(6)]
[A(herz(1.7), sz(12) + .04 + k * TB, .9, 0, .1) for k in range(6)]
# Bild 13
A(falter(L(13), 1.8, 16), sz(13), .8, 0, .2)
A(glimmer(L(13), 1.4, 5), sz(13), .7, 0, .4)
# Bild 14
A(futter(.4, 1.8), sz(14) + .04, 1.0, -.2, .2)
A(glocke(147, 2.4, 1.0), sz(14) + .3, .8, 0, .6)
# Bild 15
A(wind(L(15), 3.0), sz(15), .8, 0, .5)
A(glocke(131, 2.4, .8), sz(15) + .02, .7, 0, .6)
A(falter(L(15), .9, 5), sz(15), .7, .1, .4)
A(holz(.8), sz(15) + .1, .6, .5, .3)
# Bild 16
[A(tropf(1.8, 620), sz(16) + .02 + k * .62, 1.0, 0, .4) for k in range(3)]
A(brummen(L(16), 1.2), sz(16), .8)
A(dampf(L(16), 1.2), sz(16), .6, .3, .3)
# Bild 17
A(boom(1.2), sz(17), .8, 0, .3)
A(wasser(L(17), .9), sz(17), .6, 0, .4)
A(donner(L(17), .9), sz(17) + .2, .7, 0, .4)
# Bild 18
A(tuckern(L(18), 1.3), sz(18), .9, -.2, .1)
A(hupe(1.1), sz(18) + .55, .7, -.2, .3)
[A(plopp(), sz(18) + .2 + k * .17, .6, .4, .1) for k in range(6)]
# Bild 19
[A(klack(1.7), sz(19) + .06 + i * TB * .75, .8, (i - 2) * .35, .3) for i in range(5)]
[A(dumpf(1.1), sz(19) + .06 + i * TB * .75, .7, (i - 2) * .35, .3) for i in range(5)]
A(glocke(110, 2.6, 1.0), sz(19) + .02, .7, 0, .6)
# Bild 20
[A(murmeln(.4, 2.8), sz(20) + .06 + k * .46, 1.0, 0, .3) for k in range(3)]
# Bild 21
A(wasser(L(21), 3.0), sz(21), 1.1, 0, .2)
[A(tropf(1.4, 640 + 60 * (k % 3)), sz(21) + .1 + k * .19, .8, .2 * (-1) ** k, .2) for k in range(6)]
# Bild 22
[A(tropf(1.5, 560 + 80 * (k % 3)), sz(22) + .05 + k * .16, .8, .5 * (-1) ** k, .2) for k in range(8)]
A(murmeln(.5, 2.2), sz(22) + .5, .7, 0, .3)
# Bild 23
A(boom(1.2), sz(23), .8, 0, .3)
A(tuckern(L(23), 1.7, 26), sz(23), 1.0, 0, .2)
[A(hupe(1.1), sz(23) + a, .7, p, .3) for a, p in ((.3, -.5), (.85, .5))]
# Bild 24
A(tuckern(L(24), 1.8, 33), sz(24), 1.0, -.2, .2)
A(tuckern(L(24), 1.3, 41), sz(24), .8, .4, .2)
[A(hupe(1.2), sz(24) + a, .8, p, .3) for a, p in ((.15, .5), (.5, -.4), (1.1, .1))]
# Bild 25
A(brummen(L(25), 1.4), sz(25), .8, .2)
[A(klack(1.0), sz(25) + .1 + k * .17, .7, .3, .1) for k in range(7)]
# Bild 26
A(dumpf(2.2), sz(26) + SCHL_, 1.3, 0, .3)
A(knall(.9, .5), sz(26) + SCHL_, .8, 0, .3)
A(brummen(L(26), .8), sz(26), .6)
# Bild 27
A(falter(L(27), 1.6, 8), sz(27), .9, .3, .3)
A(glimmer(L(27), 1.2, 9), sz(27), .7, .2, .5)
A(brummen(.5, .5), 34.8, .4)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(6) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk(kurz=1)
