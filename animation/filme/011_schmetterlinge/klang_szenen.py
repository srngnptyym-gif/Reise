# Haus der Schmetterlinge, New Jersey 1924: Geräusche (G) und Musik (M). Zwei Fassungen: mit eigener Musik (gemeinsam/uhrwerk.py) und ohne Musik (Stimme und Geräusche, für den Sound in TikTok). Alles liegt auf dem Raster 136 Schläge je Minute ab 0 s.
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
# ---------- 0 bis 5,3 s: Schmetterlinge, die es nicht gibt, die Mützen, Stille ----------
A(falter(L(0) + L(1), 1.0), 0, .28, -.4, .2); A(glimmer(L(0) + L(1), .7), 0, .3, .4, .5); A(brummen(L(0) + L(1), .5), 0, .25); A(falter(.5, 1.6, 9), sz(1) + .02, .3, .4, .1)
A(wind(L(2), 1.4), sz(2), .3, 0, .4); A(tropf(.7), sz(2) + .3, .2, -.3, .5); [A(klack(1.2), sz(3) + .12 + k * .34, .32, p, .3) for k, p in enumerate((-.4, .4, 0))]; A(brummen(.85, .5, 60), sz(3), .25, 0, .2)
A(falter(.5, 1.1, 13), sz(4), .6, .3, .3); A(plopp(), sz(4) + .44, .25, 0, .4)
# ---------- 5,3 bis 13,3 s: Titelkarte, Kreide, Haus der Schmetterlinge ----------
A(boom(1.5), sz(5), 1.0, 0, .3); A(knall(1.6, .5), sz(5), .7, 0, .3); [A(klack(1.4), sz(5) + i * TB * .5, .8, (i - 1.5) * .3, .15) for i in range(4)]; A(falter(L(5), 1.8, 14), sz(5), .7, 0, .3)
A(kritzeln(1.3) * 1.8, sz(6) + .04, 1.0, .2, .2); A(brummen(L(6), .6), sz(6), .6); A(falter(L(7), 2.2), sz(7), .9, 0, .3); A(glimmer(L(7), 1.6, 2), sz(7), .8, .2, .5); A(wisch(), sz(7) + .05, .5, 0, .2)
A(dampf(L(8), 1.6), sz(8), .7, 0, .4); A(falter(L(8), 1.8), sz(8), .8, -.2, .4); A(glocke(294, 2.0, .7), sz(8) + .04, .5, .3, .6); [A(wisch(), sz(9) + .1 + k * .48, .55, (-1) ** k * .3, .1) for k in range(3)]; A(falter(L(9), 1.8, 15), sz(9), .8, 0, .2); A(murmeln(.4, 1.8), sz(9) + .5, .7, .4, .2)
# ---------- 13,3 bis 22 s: Wahnsinn, Sim Jones, die Stiefel, das Gift steigt ----------
A(falter(L(10), 2.0, 9), sz(10), .9, .3, .2); A(glimmer(L(10), 1.6, 3), sz(10), .8, -.2, .5); A(schwirren(L(11), 1.6), sz(11), 1.0, 0, .2); A(schwirren(L(11), 1.2), sz(11), .7, .6, .3); A(donner(L(11), 1.0), sz(11), .8, 0, .3); [A(herz(1.7), sz(11) + .05 + k * TB, 1.0, 0, .1) for k in range(4)]
[A(besen(1.8), sz(12) + .05 + k * .62, 1.0, (-1) ** k * .3, .2) for k in range(3)]; A(brummen(L(12), .7), sz(12), .6); A(tropf(1.4), sz(12) + .9, .6, .5, .5)
[A(wasser(.34, 2.2), sz(13) + a, 1.0, .1, .2) for a in (.02, .58, 1.16)]; [A(dumpf(.8), sz(13) + a, .7, .1, .1) for a in (.0, .56, 1.14)]; A(schlag(), sz(13) + .52, .5, .3, .2); A(zisch(L(13), 1.0), sz(13), .5, .3, .2)
A(np.sin(2*np.pi*np.cumsum(90 + 260*(zt(L(14))/L(14))**2)/SR) * rand(L(14), .1, .06) * .3, sz(14), .8, 0, .3); [A(tropf(1.0, 500 + 90 * k), sz(14) + .08 + k * .2, .7, (-1) ** k * .2, .2) for k in range(6)]; [A(herz(1.7), sz(14) + .04 + k * TB, .9, 0, .1) for k in range(6)]; A(falter(L(15), 1.8, 16), sz(15), .8, 0, .2); A(glimmer(L(15), 1.4, 5), sz(15), .7, 0, .4)
# ---------- 22 bis 33,5 s: der 20. Oktober, das Benzin, Blei, kein Wort ----------
A(futter(.4, 1.8), sz(16) + .04, 1.0, -.2, .2); A(glocke(147, 2.4, 1.0), sz(16) + .3, .8, 0, .6); A(wind(L(17), 3.0), sz(17), .8, 0, .5); A(glocke(131, 2.4, .8), sz(17) + .02, .7, 0, .6); A(falter(L(17), .9, 5), sz(17), .7, .1, .4); A(holz(.8), sz(17) + .1, .6, .5, .3)
[A(tropf(1.8, 620), sz(18) + .02 + k * .62, 1.0, 0, .4) for k in range(3)]; A(brummen(L(18), 1.2), sz(18), .8); A(dampf(L(18), 1.2), sz(18), .6, .3, .3); A(tuckern(L(19), 1.3), sz(19), .9, -.2, .1); A(hupe(1.1), sz(19) + .55, .7, -.2, .3); [A(plopp(), sz(19) + .2 + k * .17, .6, .4, .1) for k in range(6)]
A(tuckern(L(20) * .47, 1.7, 21), sz(20), 1.0, 0, .1); [A(metall(300 + 40 * (k % 3), .14, 1.3), sz(20) + .04 + k * .1, .8, (-1) ** k * .3, .1) for k in range(6)]; A(tropf(2.0, 540), sz(20) + L(20) * .45, 1.0, 0, .2); A(tuckern(L(20) * .55, .7, 30), sz(20) + L(20) * .46, .8, 0, .1)
A(boom(1.2), sz(21), .8, 0, .3); A(wasser(L(21), .9), sz(21), .6, 0, .4); A(donner(L(21), .9), sz(21) + .2, .7, 0, .4)
A(menge(L(22), .5), sz(22), .5, 0, .3); A(schlag(), sz(22) + .06, .8, 0, .2); A(metall(1250, .5, 1.0), sz(22) + .7, .7, .3, .3); A(malen(L(23), 2.0), sz(23) + .1, 1.0, .1, .1)
# ---------- 33,5 bis 41,5 s: zweite Fabrik, fünf Tote, die Firma ----------
A(wind(L(24), 5.0), sz(24), .9, 0, .4); A(brummen(L(24), 1.4, 46), sz(24), .8); [A(metall(130 - 14 * k, 1.0, 1.0), sz(24) + .1 + k * .8, .6, .4 * (-1) ** k, .5) for k in range(2)]; A(falter(L(24), 1.4, 8), sz(24), .7, 0, .3)
[A(klack(1.7), sz(25) + .06 + i * TB * .75, .8, (i - 2) * .35, .3) for i in range(5)]; [A(dumpf(1.1), sz(25) + .06 + i * TB * .75, .7, (i - 2) * .35, .3) for i in range(5)]; A(glocke(110, 2.6, 1.0), sz(25) + .02, .7, 0, .6)
A(wisch(), sz(26) + .02, .9, 0, .1); A(schlag(), sz(26) + .32, .9, 0, .2); A(futter(.3, 1.4), sz(26) + .36, .7, .2, .2); [A(murmeln(.4, 2.8), sz(27) + .06 + k * .46, 1.0, 0, .3) for k in range(3)]; [A(kritzeln(.4) * 1.5, sz(28) + .05 + k * .36, .8, (-1) ** k * .4, .1) for k in range(4)]; A(menge(L(28), 1.0), sz(28), .7, 0, .3)
# ---------- 41,5 bis 52,9 s: Presse, Hände waschen, 60 Sekunden, krank ----------
A(menge(L(29), .8), sz(29), .6, .4, .3); [A(murmeln(.4, 2.4), sz(29) + .08 + k * .5, .9, 0, .3) for k in range(2)]; A(blitz(1.5), sz(30) + .01, 1.0, -.3, .4); A(blitz(1.5), sz(30) + SCHL_ * 1.5, 1.0, .3, .4); A(menge(L(30), 1.4), sz(30), .7, 0, .4)
A(wasser(L(31), 3.0), sz(31), 1.1, 0, .2); [A(tropf(1.4, 640 + 60 * (k % 3)), sz(31) + .1 + k * .19, .8, .2 * (-1) ** k, .2) for k in range(6)]; [A(tropf(1.5, 560 + 80 * (k % 3)), sz(32) + .05 + k * .16, .8, .5 * (-1) ** k, .2) for k in range(8)]; A(murmeln(.5, 2.2), sz(32) + .5, .7, 0, .3)
A(atem_(1.1, 3.2), sz(33) + .1, 1.2, 0, .2); A(zisch(L(33), 1.2), sz(33), .5, .1, .2); [A(klack(1.7), sz(34) + k * TB * .25, .9, .2 * (-1) ** k, .1) for k in range(12)]; A(glocke(880, 1.2, 1.0), sz(34) + L(34) * .8, .8, 0, .3)
[A(husten(1.6), sz(35) + a, 1.0, -.1, .3) for a in (.06, .32, .96)]; A(wind(L(35) + L(36), 3.0), sz(35), .6, 0, .4); A(knarren(.5, 1.0), sz(35) + 1.2, .6, -.3, .3); A(falter(L(36), 1.6, 6), sz(36), .9, .4, .4); A(glimmer(L(36), 1.2, 7), sz(36), .7, .3, .5); [A(herz(1.5), sz(36) + .04 + k * TB, .8, 0, .1) for k in range(4)]
# ---------- 52,9 bis 63,5 s: die ganze Welt, 100 Jahre, 1996, 2021 ----------
A(boom(1.2), sz(37), .8, 0, .3); A(tuckern(L(37), 1.7, 26), sz(37), 1.0, 0, .2); [A(hupe(1.1), sz(37) + a, .7, p, .3) for a, p in ((.3, -.5), (.85, .5))]; A(tuckern(L(38), 1.8, 33), sz(38), 1.0, -.2, .2); A(tuckern(L(38), 1.3, 41), sz(38), .8, .4, .2); [A(hupe(1.2), sz(38) + a, .8, p, .3) for a, p in ((.15, .5), (.5, -.4), (1.1, .1))]
A(tuckern(L(39), 2.4, 17), sz(39), 1.1, 0, .1); A(dampf(L(39), 2.2), sz(39), .8, -.4, .2); [A(klack(1.4), sz(40) + k * .055, .8, .3 * (-1) ** k, .1) for k in range(19)]; A(schlag(), sz(40) + L(40) * .8, 1.0, 0, .3)
A(brummen(L(41), 1.4), sz(41), .8, .2); [A(klack(1.0), sz(41) + .1 + k * .17, .7, .3, .1) for k in range(7)]; A(dumpf(2.2), sz(42) + SCHL_, 1.3, 0, .3); A(knall(.9, .5), sz(42) + SCHL_, .8, 0, .3); A(brummen(L(42), .8), sz(42), .6)
A(wind(L(43), 4.5), sz(43), .9, 0, .4); A(dumpf(1.8), sz(43) + L(43) * .42, 1.2, .1, .2); A(klack(1.8), sz(43) + L(43) * .42, .9, .1, .2)
# ---------- 63,5 bis 67,1 s: eure Eltern, der Falter, zurück zum Anfang ----------
A(tuckern(L(44), 1.5, 30), sz(44), .9, .5, .2); A(dampf(L(44), 1.3), sz(44), .7, .5, .3); A(atem_(.9, 2.6), sz(44) + .7, .9, -.1, .2); A(falter(L(45), 1.6, 8), sz(45), .9, .3, .3); A(glimmer(L(45), 1.2, 9), sz(45), .7, .2, .5); A(brummen(.55, .5), 66.5, .5)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(6) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit sie auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk()
