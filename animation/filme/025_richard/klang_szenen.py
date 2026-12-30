# Richard III., 1485: Geräusche (G) und Musik (M). Zwei Fassungen: mit eigener Musik (gemeinsam/uhrwerk.py) und ohne Musik (Stimme und Geräusche, für den Sound in TikTok). Alles liegt auf dem Raster 136 Schläge je Minute ab 0 s.
sz, ez = (lambda k: SZ[k]["von"]), (lambda k: SZ[k]["bis"])       # Szenen hier ab 0 gezählt, wie in szenen.js und ton/szenen.json (in klang.py zählen sie ab 1)
L = lambda k: ez(k) - sz(k)
# ---------- Klänge dieses Films ----------
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def dumpf(v=1): t = zt(.5); return (np.sin(2*np.pi*(62 + 70*np.exp(-t*38))*t) * np.exp(-t*11) * .9 + tp(rau(.5), 700) * np.exp(-t*26) * .9) * v
def huf(v=1): t = zt(.16); return (np.sin(2*np.pi*(70*t + 1.6*(1-np.exp(-t*45)))) * np.exp(-t*30) + tp(rau(.16), 520) * np.exp(-t*48) * 1.3 + bp(rau(.16), 900, 2600) * np.exp(-t*90) * .3) * .6 * v
def galopp(a, d, v=1, p=0, versatz=0): [G.an(huf(v * (1, .8, .95)[k % 3]), a + versatz + (k // 3) * TB + (0, .15, .29)[k % 3], .8 * min(1, (k + 3) / 6), p + .12 * (-1) ** k, .12) for k in range(int(d / TB * 3) + 3) if versatz + (k // 3) * TB + (0, .15, .29)[k % 3] + .05 < d]
def klinge(f=1450, d=.7, v=1): t = zt(d); return aus(sum(np.sin(2*np.pi*f*k*t + k) * np.exp(-t*(4.5 + k*2.2)) * g for k, g in ((1, .8), (1.47, .9), (2.09, .7), (2.89, .5), (3.7, .3))) * .17 + bp(rau(d), 2500, 9000) * np.exp(-t*60) * .8, .03) * v       # Stahl auf Stahl
def platte(v=1): t = zt(.7); return aus(sum(np.sin(2*np.pi*f*t + f) * np.exp(-t*(9 + f/190)) * g for f, g in ((186, 1), (311, .8), (472, .7), (733, .5), (1190, .3))) * .3 + bp(rau(.7), 700, 5200) * np.exp(-t*45) * .8, .03) * v       # Helm und Rüstung
def bruch(v=1): t = zt(.5); x = bp(rau(.5), 700, 5200) * np.exp(-t*16) * .5; [x.__setitem__(slice(i, i + 700), x[i:i + 700] + hp(rau(700 / SR), 1200)[:700] * np.exp(-np.arange(700) / 120) * rnd.uniform(.3, .9)) for i in rnd.integers(0, int(.26 * SR), 11)]; return x * v       # Lanze splittert
def schwing(d=.3, v=1): t = zt(d); return bp(rau(d), 900, 4200) * np.sin(np.pi*np.minimum(1, t/d)) ** 2.4 * .34 * v
def rabe(v=1): t = zt(.34); f = 560 - 210*t/.34 + 26*np.sin(2*np.pi*43*t); return bp(hart(saege(1, np.cumsum(f)/SR, 14) + rau(.34)*.5, 2), 700, 3000) * np.sin(np.pi*t/.34) ** .7 * .2 * v
def schnauben(d=.6, v=1): t = zt(d); return bp(rau(d), 300, 1900) * (.5 + .5*np.sin(2*np.pi*27*t)) * np.sin(np.pi*t/d) ** .8 * np.exp(-t*2) * .6 * v
def tuch(d=.4, v=1): t = zt(d); return tp(rau(d), 1100) * (.5 + .5*np.sin(2*np.pi*9*t + 1)) ** 2 * np.sin(np.pi*np.minimum(1, t/d)) * .5 * v       # Fahne im Wind
def wellen(d, v=1): t = zt(d); return tp(rau(d), 900) * (.45 + .55*np.sin(2*np.pi*.7*t + .6)**2) * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.2) * .30 * v
def pinsel(d=.22, v=1): t = zt(d); return bp(rau(d), 1800, 5200) * np.sin(np.pi*np.minimum(1, t/d)) * .24 * v
def donner(d=1.8, v=1): t = zt(d); return tp(rau(d), 130) * np.minimum(1, t/.05) * np.exp(-t*1.7) * 1.5 * v
blubb = lambda v=1: plopp(rnd.uniform(130, 300), v)
# ---------- 0 bis 5,3 s: Angriff, Zusammenstoß, Waffen, Schädel, Krone fällt ----------
galopp(0, 2.42, 1.1); galopp(0, 2.3, .6, -.5, .09); galopp(.9, 1.4, .6, .5, .05); G.an(schnauben(.5, .9), .3, .5, .3, .1)
tr = sz(2) + L(2) * .52; G.an(bruch(1.6), tr, 1.0, 0, .2); G.an(dumpf(1.2), tr, 1.0, 0, .1); G.an(platte(1.1), tr + .03, .8, .3, .3)
[G.an(schwing(.24, 1.1), sz(3) + .02 + i * .06, .6, (-.4, -.1, .2, .5)[i], .2) for i in range(4)]; G.an(klinge(1700, .6, .5), sz(3) + .34, .5, .1, .4); G.an(regen(2.2, .7), sz(3), .4)
G.an(dumpf(1.3), sz(4), .9, 0, .15); G.an(boom(.8), sz(4), .6, 0, .3); G.an(platte(.5), sz(4) + .02, .5, .1, .3)
# ---------- 5,3 bis 13,7 s: Titelkarte, König, Krönung, Tudor ----------
G.an(boom(1.5), sz(6), 1.0, 0, .3); G.an(platte(1.2), sz(6), .9, 0, .35); G.an(donner(1.6, .8), sz(6), .7, 0, .3); [G.an(klinge(980 + 130 * i, .5, .8), sz(6) + i * TB * .5, .7, (i - 1.5) * .25, .3) for i in range(1, 4)]; G.an(holz(1.0), sz(6) + .42, .6, 0, .2)
G.an(klinge(1250, 1.2, .5), sz(7) + .1, .6, .3, .5); [G.an(tuch(.5, .6), sz(7) + .2 + k * .7, .4, .5 * (-1) ** k, .3) for k in range(2)]
G.an(murmeln(1.0, .8), sz(8), .4, -.4, .5); G.an(platte(.5), sz(8) + L(8) * .55, .8, 0, .5); G.an(glocke(294, 2.4, .8), sz(8) + L(8) * .55, .6, .1, .6)
G.an(wellen(L(9), 1.3), sz(9), .9, -.2, .2); G.an(knarren(.6, .8), sz(9) + .3, .4, -.5, .3); [G.an(tuch(.4, .8), sz(9) + .1 + k * .6, .5, -.4, .2) for k in range(2)]
G.an(schwing(.3, 1.2), sz(10), .6, 0, .3); G.an(klinge(860, .9, .6), sz(10) + .12, .6, 0, .5); G.an(pling(1480, 1.0), sz(10) + .3, .4, 0, .5)
# ---------- 13,7 bis 29,1 s: der Ritt ----------
G.an(wind(L(11) + L(12), 1.6), sz(11), .9, .3, .3); [G.an(tuch(.45, .9), sz(11) + .1 + k * .5, .5, .4 * (-1) ** k, .2) for k in range(6)]; G.an(schnauben(.6, 1.0), sz(12) + .3, .6, .2, .2)
kl = sz(13) + TB * 1.4; G.an(platte(1.7), kl + .1, 1.1, 0, .25); G.an(schwing(.55, 1.2), sz(13) + TB * 1.9, .8, .2, .2); G.an(schnauben(.5, 1.2), sz(13) + 1.0, .7, -.2, .1)
galopp(sz(14), L(14), 1.4); galopp(sz(14), L(14), .8, -.5, .08); galopp(sz(14), L(14), .8, .5, .05); G.an(wind(L(14), 1.8), sz(14), .8)
galopp(sz(15), L(15), 1.2, -.3); G.an(seufzer(.4, 1.6), sz(15) + .3, .8, .3, .2); G.an(schwing(.5, 1.2), ez(15) - .48, .8, 0, .1)
G.an(bruch(1.1), sz(16) + .02, .9, .1, .2); G.an(platte(1.0), sz(16) + .02, .8, .2, .2); G.an(holz(2.0), sz(16) + TB, 1.0, 0, .25); G.an(dumpf(1.1), sz(16) + TB, .9, 0, .1); G.an(tuch(.6, 1.3), sz(16) + .1, .8, 0, .1); galopp(sz(16) + .6, 1.1, .6, .6)
galopp(sz(17), L(17), 1.0, -.4); [G.an(dumpf(.8), sz(17) + k * TB * 2, .7, .4, .2) for k in range(2)]; G.an(schnauben(.7, 1.5), sz(17) + .35, .8, .4, .2); G.an(schwing(.4, 1.2), ez(17) - .36, .8, .3, .1)
G.an(bruch(1.6), sz(18) + .02, 1.0, 0, .2); G.an(platte(1.2), sz(18) + .02, .9, .2, .3); au = sz(18) + TB * 1.5; G.an(dumpf(1.8), au, 1.2, 0, .1); G.an(platte(1.7), au, 1.0, .1, .25); G.an(platte(.8), au + .16, .7, .3, .25); G.an(boom(.8), au, .7, 0, .2)
for q in (.45, 2.45): G.an(schwing(.24, 1.2), sz(19) + q * TB - .2, .7, -.1, .1); G.an(klinge(1180, .6, 1.2), sz(19) + q * TB, .9, .2, .25); G.an(platte(.9), sz(19) + q * TB, .8, .2, .2)
[G.an(herz(1.5), sz(20) + .08 + k * TB, .9, 0, .1) for k in range(3)]; G.an(seufzer(.6, 2.0), sz(20) + .2, .8, .1, .2); G.an(klinge(1500, .5, .5), sz(20) + .7, .5, -.6, .4); G.an(wind(L(20), 1.0), sz(20), .5)
# ---------- 29,1 bis 38,4 s: das dritte Heer, der Schlamm, das Pferd zur Flucht ----------
G.an(wind(L(21), 1.8), sz(21), .9, 0, .3); [G.an(tuch(.5, 1.0), sz(21) + .2 + k * .55, .5, .5 * (-1) ** k, .2) for k in range(3)]; [G.an(platte(.35), sz(21) + .3 + k * .47, .4, (-.6, .5, -.3, .7)[k], .4) for k in range(4)]; G.an(schnauben(.6, .9), sz(21) + 1.2, .5, .5, .3)
galopp(sz(22), L(22) + L(23), 1.4); galopp(sz(22), L(22) + L(23), 1.0, -.6, .07); galopp(sz(22), L(22) + L(23), 1.0, .6, .04); G.an(donner(1.6, 1.1), sz(22), .9, 0, .2); G.an(donner(1.4, .8), sz(23), .7, 0, .2); G.an(seufzer(.5, 1.8), sz(23) + .15, .8, 0, .2)
G.an(regen(L(24), 1.5), sz(24), .8); [G.an(blubb(1.5), sz(24) + .05 + k * .1, .9, rnd.uniform(-.4, .4), .15) for k in range(16)]; [G.an(futter(.3, 1.4), sz(24) + .1 + k * .42, .8, .2 * (-1) ** k, .1) for k in range(4)]; G.an(schnauben(.7, 1.6), sz(24) + .3, .8, .3, .2); G.an(schnauben(.6, 1.3), sz(24) + 1.1, .7, .3, .2)
G.an(wind(L(25), 1.2), sz(25), .6, 0, .3); G.an(schnauben(.6, 1.2), sz(25) + .4, .7, .4, .2); [G.an(huf(.8), sz(25) + .2 + k * .28, .6, .4, .15) for k in range(4)]; G.an(platte(.5), sz(25) + .9, .5, -.3, .3)
G.an(regen(L(26), 1.1), sz(26), .6); [G.an(herz(1.4), sz(26) + .05 + k * TB, .8, 0, .1) for k in range(3)]; G.an(platte(.7), sz(26) + .9, .6, 0, .3)
# ---------- 38,4 bis 49,4 s: zu Fuß, der Helm, neun Hiebe ----------
for q, p in ((.16, .4), (.54, -.4), (1.04, .4), (1.42, -.4)): G.an(schwing(.2, 1.1), sz(27) + q - .17, .6, p / 2, .1); G.an(klinge(1050 + 500 * (p > 0), .6, 1.4), sz(27) + q, .95, p, .25); G.an(platte(.9), sz(27) + q, .7, p, .2)
for k in range(4): k * TB < L(28) and [G.an(klinge((1320, 1020, 1480, 1160)[k], .8, 1.5), sz(28) + .02 + k * TB, 1.0, .15 * (-1) ** k, .35), G.an(dumpf(.8), sz(28) + .02 + k * TB, .6, 0, .1)]
G.an(platte(2.0), sz(29), 1.2, .1, .3); G.an(dumpf(1.3), sz(29), 1.0, 0, .1); [G.an(schwing(.16, .8), sz(29) + .1 + k * .2, .5, .2 + .15 * k, .2) for k in range(4)]; G.an(klinge(1900, .8, .5), sz(29) + .2, .5, -.4, .4)
G.an(platte(1.5), sz(30) + TB * .8, 1.0, -.1, .2); G.an(dumpf(1.2), sz(30) + TB * .8, .9, 0, .1); [G.an(platte(.5 - .1 * k), sz(30) + TB * .8 + .22 + k * .13, .6, .3, .3) for k in range(3)]; G.an(regen(L(30), 1.3), sz(30), .7); [G.an(huf(.8), sz(30) + .1 + k * .5, .6, .6 * (-1) ** k, .2) for k in range(3)]
for k in range(9): G.an(dumpf(1.5 + .05 * k), (100 + k) * TB, 1.05, .1 * (-1) ** k, .15); G.an(klinge((1240, 1020)[k % 2], .4, .8), (100 + k) * TB, .6, .2 * (-1) ** k, .3); G.an(schwing(.18, .9), (100 + k) * TB - .16, .5, .3 * (-1) ** k, .1)
G.an(boom(1.4), 108 * TB, .9, 0, .5); [G.an(herz(1.6), 109 * TB + k * TB, .9, 0, .2) for k in range(3)]
# ---------- 49,4 bis 67,1 s: Stille über dem Feld, 500 Jahre, der Parkplatz ----------
G.an(wind(L(33) + L(34), 2.2), sz(33), 1.0, 0, .4); [G.an(rabe(1.3), sz(33) + a, .7, p, .5) for a, p in ((.25, -.4), (.6, -.3), (1.3, .5), (2.2, .6), (2.5, .5))]; [G.an(knarren(.4, .6), sz(34) + .2 + k * .45, .4, .4 * (-1) ** k, .3) for k in range(3)]
G.an(glocke(147, 2.6, 1.2), sz(35), .8, 0, .6); G.an(futter(.3, 1.4), sz(35) + .5, .8, -.2, .2); G.an(holz(1.5), sz(35) + 2 * TB, .8, 0, .4); G.an(futter(.3, 1.2), sz(35) + 1.1, .7, .2, .2)
[G.an(klack(1.2), sz(36) + a, .7, .1 * (-1) ** i, .15) for i, a in enumerate(np.cumsum(np.r_[.02, .13 - .07 * np.sin(np.pi * np.linspace(0, 1, 14))]))]; G.an(platte(.8), sz(36) + L(36) * .88, .8, 0, .3)
G.an(motor(L(37), 46, .9), sz(37), .7, -.2, .1); G.an(metall(150, .7, 1.2), sz(37) + TB, .8, .3, .2); G.an(dumpf(1.6), sz(37) + TB, 1.0, .3, .1); [G.an(futter(.3, 1.8), sz(37) + TB + k * .35, .9, .3, .1) for k in range(3)]; G.an(knarren(.4, 1.0), sz(37) + 1.1, .6, -.3, .1)
[G.an(pinsel(.24, 1.4), sz(38) + .06 + k * TB / 2, .9, .3 - .08 * k, .2) for k in range(8)]; G.an(wind(L(38), .8), sz(38), .4, 0, .5)
G.an(wind(L(39), 1.0), sz(39), .5, 0, .3); G.an(boom(.9), sz(39) + .05, .7, 0, .4); G.an(tuch(.4, .6), sz(39) + .9, .4, .4, .2)
G.an(donner(L(40), 1.0), sz(40), .9, 0, .2); [G.an(futter(.25, 1.2), sz(40) + .1 + k * .3, .6, .3 * (-1) ** k, .1) for k in range(5)]; G.an(dumpf(1.4), sz(40) + L(40) * .75, .9, 0, .3)
G.an(klack(1.4), sz(41) + .1, .8, -.3, .4); G.an(klinge(2100, .5, .25), sz(41) + .5, .5, -.2, .5); G.an(klack(1.1), sz(41) + 1.0, .6, .2, .4); G.an(boom(1.0), sz(42), .8, 0, .4); [G.an(herz(1.6), sz(42) + .2 + k * TB, .9, 0, .2) for k in range(3)]; G.an(klinge(1250, 1.0, .5), sz(42) + .95, .6, .2, .6)
for a_ in 'lrh': y_ = getattr(G, a_); i_ = int(sz(7) * SR); y_[i_:] = np.tanh(y_[i_:] * 1.8 / 1.7) * 1.7       # nach der Titelkarte alle Geräusche 5 dB lauter, damit Hiebe und Hufe auch unter Musik zu hören sind
# ---------- Musik ----------
exec(open("../../gemeinsam/uhrwerk.py").read()); uhrwerk()
