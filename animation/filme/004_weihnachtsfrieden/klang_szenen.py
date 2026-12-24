# Weihnachtsfrieden 1914: Geräusche (G) und Einteilung der Erkennungsmusik (M). sz(k)/ez(k) = Anfang/Ende der k-ten Szene, WT(id, n) = Wortzeiten
# ---------- Klänge dieses Films ----------
def wind(d, v=1): t = zt(d); return bp(rau(d), 260, 900) * (.55 + .45*np.sin(2*np.pi*.42*t + 1)) * np.minimum(1, t/.3) * np.minimum(1, (d-t)/.3) * .16 * v
def knirsch(v=1): t = zt(.16); return bp(rau(.16), 900, 4200) * (rnd.random(len(t)) > .55) * np.sin(np.pi * t / .16) * .42 * v       # Schritt im Schnee
def prost(v=1): t = zt(.9); return aus(sum(np.sin(2*np.pi*f*t) * np.exp(-t*q) * g for f, q, g in ((2140, 9, 1), (3310, 12, .7), (4870, 17, .5), (1260, 14, .5))) * .2 + bp(rau(.9), 2500, 8000) * np.exp(-t*60) * .4) * v
def schuss(v=1, fern=0): t = zt(1.3); x = (bp(rau(1.3), 300, 7000) * np.exp(-t*26) * 1.5 + tp(rau(1.3), 420) * np.exp(-t*9) * 1.4 + np.sin(2*np.pi*(62*t + 2*(1-np.exp(-t*50)))) * np.exp(-t*13)) * .5; return aus(tp(x, 900) * 1.4 if fern else x, .1) * v
def schnipp2(v=1): t = zt(.14); return (hp(rau(.14), 3500) * (np.exp(-t*90) + .8*np.exp(-np.abs(t-.06)*160)) + np.sin(2*np.pi*4100*t) * np.exp(-t*60) * .3) * .4 * v
def rollen(d, v=1): t = zt(d); return (tp(rau(d), 320) * (.6 + .4*np.sin(2*np.pi*4.2*t)) * 1.7 + holzig(d)) * np.minimum(1, t/.08) * np.minimum(1, (d-t)/.15) * .34 * v
def holzig(d): t = zt(d); return bp(rau(d), 300, 900) * np.maximum(0, np.sin(2*np.pi*8.4*t)) ** 4 * 1.2
def chor(d, v=1): t = zt(d); return sum(bp(saege(midi(m), t + p, 12) * (1 + .012*np.sin(2*np.pi*5.1*t + p)), 420, 1150) for m, p in ((50, 0), (57, .3), (62, .7), (65, 1.1))) * np.minimum(1, t/.25) * np.minimum(1, (d-t)/.3) * .07 * v       # summende Männer, Akkord der Erkennungsmusik
def docht(v=1): t = zt(.35); return hp(rau(.35), 3000) * np.exp(-t*14) * np.minimum(1, t/.02) * .2 * v
def brummel(d, f=120, v=1): t = zt(d); return bp(saege(1, np.cumsum(f * (1 + .22*np.sign(np.sin(2*np.pi*7*t)) * np.sin(2*np.pi*2.3*t))) / SR, 14), 300, 1500) * (.4 + .6*np.abs(np.sin(2*np.pi*6.5*t))) * np.minimum(1, t/.03) * np.minimum(1, (d-t)/.1) * .3 * v       # schimpfen ohne Worte
# ---------- Geräusche ----------
G.an(boom(1.1), .02, .8, 0, .3); G.an(wind(2.1), 0, .9); G.an(metall(720, .5, .8), .25, .5, -.1, .2); [G.an(knirsch(), q, .6, p) for q, p in ((.1, -.4), (.5, .4), (1.2, -.3))]
w = WT("bier", 4) - .05; [G.an(klack(.6), sz(2) + .1 + k * .3, .3, .3 * (-1) ** k, .1) for k in range(3)]; G.an(prost(1.2), w, .9, 0, .3); G.an(funkeln(.6, .7, 10), w + .05, .4, 0, .3)
G.an(ansteig(.7), sz(3) - .7, .45, 0, .2); G.an(boom(1.2), sz(3), .9, 0, .3); [G.an(holz(.9 + k * .1), sz(3) + .1 + k * TB / 4, .72, 0, .25) for k in range(3)]
G.an(wind(ez(4) - sz(4) + .2, 1.2), sz(4), 1.0); G.an(schuss(.5, 1), sz(4) + .3, .4, .5, .6); G.an(futter(.3), sz(5) + .02, .7); G.an(schlag(.9), sz(5) + .02, .6)
G.an(plopp(300, 1.0), sz(6) + .05, .7); G.an(boom(.7, .9), sz(6) + .42, .6, 0, .2); G.an(wisch(.28), sz(6) + .38, .8, .4); [G.an(klack(.5), sz(6) + .3 + k * .07, .28, .1) for k in range(14)]       # klappernde Zähne
G.an(futter(.6, 1.2), sz(7) + .1, .8); G.an(knarren(.4, .8), sz(7) + .15, .5, 0, .2); G.an(schlag(1.0), sz(7) + .55, .7)
for k in range(5): G.an(pling((1175, 1319, 1397, 1760, 2349)[k], 1.0), sz(8) + .06 + k * .17, .34, (0, -.3, .3, -.6, .6)[k], .5)
G.an(chor(ez(9) - sz(9)), sz(9), .55, 0, .4); G.an(pling(1760, 1.2), WT("singen", 2), .5, 0, .5); G.an(funkeln(.6, 1.2, 14), WT("singen", 2), .4, 0, .5)
for k in range(3): G.an(plopp(260 + k * 60, .9), sz(10) + .12 + k * .14, .7, (k - 1) * .5, .1)
G.an(plopp(760, .9), sz(10) + .35, .6, 0, .3); G.an(metall(420, .5, 1.0), sz(11) + .05, .6, .3, .2); G.an(boom(.9), sz(11), .7, 0, .3); G.an(knarren(.5, .9), sz(11) + .35, .5, .3, .2)
G.an(chor(ez(12) - sz(12), .5), sz(12), .8, .5, .6); G.an(plopp(620, .8), sz(12) + .35, .5, 0, .2)
G.an(chor(ez(13) - sz(13), 1.4), sz(13), .45, 0, .3); [G.an(schlag(.7), sz(13) + .1 + k * TB, .5, .3 * (-1) ** k, .1) for k in range(3)]; G.an(funkeln(.6, 1.2, 12), sz(13), .35, 0, .5)
G.an(wind(ez(14) - sz(14)), sz(14), .9); [G.an(futter(.35, 1.1), sz(14) + q, .7, p, .1) for q, p in ((.12, 0), (.52, -.5), (.87, .5))]; [G.an(knirsch(1.1), sz(14) + .3 + k * .28, .8, .3 * (-1) ** k, .1) for k in range(6)]; [G.an(vogel(.8), sz(14) + q, .4, .6, .5) for q in (.9, 1.1, 1.6)]
[G.an(holz(.7), sz(15) + .04 + k * .14, .6, -.6 + k * .4, .2) for k in range(4)]; G.an(metall(880, .4, .5), sz(15) + .1, .35, 0, .3); G.an(pling(2093, .8), sz(15) + .7, .4, -.1, .4)
w = WT("keiner", 2) - .2; G.an(herz(1.2), sz(16) + .05, .8); G.an(herz(1.2), sz(16) + .5, .8); G.an(klack(1.2), sz(16) + .06, .6, 0, .1); G.an(wisch(.4, .8), w, .7); G.an(seufzer(.6, 1.2), w + .25, .7, 0, .2); [G.an(knirsch(), sz(16) + .15 + k * .42, .7, 0, .1) for k in range(4)]
G.an(schlag(1.2), sz(17) + .08, .9, 0, .15); G.an(murmeln(1.5, .9), sz(17), .7, 0, .3); [G.an(knirsch(), sz(17) + .1 + k * .3, .5, .5 * (-1) ** k) for k in range(4)]
[G.an(plopp(f, 1.1), sz(k) + .02, .8, 0, .2) for k, f in ((18, 420), (19, 520), (20, 640))]; G.an(prost(.5), sz(18) + .1, .5, 0, .2); G.an(schlag(.9), sz(19) + .05, .6); G.an(seufzer(.5, .8), sz(19) + .2, .4, .2); G.an(schlag(1.0), sz(20) + .05, .5); G.an(funkeln(.6, .7, 8), sz(20) + .1, .4)
G.an(rollen(ez(21) - sz(21) + .1, 1.3), sz(21), 1.0, -.2, .1); [G.an(knirsch(1.1), sz(21) + .06 + k * .2, .7, .3, .1) for k in range(5)]; G.an(seufzer(.35, 1.0), sz(21) + .3, .5, .4)
G.an(prost(1.2), sz(22) + .1, .65, .2, .3); G.an(prost(1.0), sz(22) + .52, .7, -.3, .3); G.an(murmeln(1.0, 1.4), sz(22), .6, 0, .3)
[G.an(schnipp2(1.1), sz(23) + .1 + k * .224, .75, -.1, .1) for k in range(8)]; G.an(plopp(520), sz(23) + .3, .4, -.3); [G.an(schnipp2(1.4), sz(24) + .06 + k * .224, .55, .1, .1) for k in range(5)]; G.an(plopp(260, 1.0), sz(24) + .25, .4, -.4, .1)
G.an(wind(ez(26) - sz(25), 1.1), sz(25), 1.1, 0, .3); G.an(glocke(196, 3.4, .8), sz(25) + .05, .7, 0, .6); G.an(futter(.4, .6), sz(26) + .2, .4, 0, .3)
[G.an(plopp(300 + k * 14, .5), sz(27) + .02 + k * .045, .5, (k % 9 - 4) * .15, .15) for k in range(18)]; G.an(schlag(1.1), sz(27) + .05, .8); G.an(murmeln(1.6, 1.2), sz(27) + .2, .6, 0, .3)
for k in range(5): q = sz(28) + .1 + k * .46; p = (-.5, .5, 0, -.7, .7)[k]; G.an(boom(1.1, 1.2), q, .55, p, .6) if q < ez(28) - .3 else None
for k in range(7): G.an(schuss(.5, 1), sz(28) + .25 + k * .27 + .05 * (k % 2), .45, (-1) ** k * .6, .6)
G.an(wind(ez(28) - sz(28), 1.2), sz(28), .8); [G.an(wisch(.22, .6), sz(28) + .3 + k * .5, .5, (-1) ** k * .5, .2) for k in range(4)]
G.an(knarren(.4, .6), sz(29) + .1, .4, -.3, .2); [G.an(klack(.7), sz(29) + .15 + k * TB, .4, .4, .2) for k in range(3)]; G.an(brummel(.5, 95, .5), sz(29) + .35, .5, -.4, .2)
G.an(boom(1.2), sz(30), .9, 0, .3); G.an(brummel(ez(30) - sz(30), 135, 1.3), sz(30), .55, -.4, .15); G.an(brummel(ez(30) - sz(30), 108, 1.3), sz(30), .55, .4, .15); [G.an(schlag(1.2), sz(30) + k * TB, .7, .4 * (-1) ** k, .1) for k in range(2)]; [G.an(seufzer(.3, 1.2), sz(30) + .05 + k * .2, .6, .5 * (-1) ** k) for k in range(3)]
G.an(futter(.3, 1.2), sz(31) + .05, .8); G.an(holz(1.0), sz(31) + .1, .7, 0, .2); w = WT("general", 12); G.an(holz(2.2), w, .8, .1, .35); G.an(boom(.9), w, .7, 0, .3); [G.an(holz(1.0 - k * .25), w + .17 + k * .16, .5, .1, .3) for k in range(3)]
[G.an(klack(1.0), sz(33) + .04 + k * .25, .55, (-1) ** k * .1, .2) for k in range(5)]; G.an(wind(ez(33) - sz(33), .7), sz(33), .8)
for k in range(3): G.an(schuss(1.1), WT("morgen", 5) + .02 + k * TB / 2, .8, .2, .55)
G.an(wind(ez(34) - sz(34), .8), sz(34), .8); G.an(klack(1.3), sz(34) + .25, .6, .2, .1); G.an(funkeln(.2, .8, 6), WT("morgen", 6), .2, .2, .5)
for k in (35, 36): q = sz(k) + .1 if k == 35 else WT("danke", 3); G.an(futter(.6, 1.4), q, .9, 0, .15); G.an(wisch(.4, 1.0), q, .7, 0, .1); G.an(holz(.9), q + .45, .6, 0, .2); [G.an(futter(.25, .9), q + .6 + j * .3, .5, .3 * (-1) ** j, .1) for j in range(4)]
G.an(wind(ez(36) - sz(35), .7), sz(35), .8); G.an(pling(1568, 1.0), sz(35) + .5, .35, 0, .5); G.an(pling(1760, 1.0), WT("danke", 4), .4, 0, .5)
[G.an(schlag(1.0), sz(37) + q, .7, p, .15) for q, p in ((.18, -.3), (.24, .3))]; G.an(futter(.2), sz(37) + .15, .6); G.an(wind(ez(37) - sz(37)), sz(37), .9)
for k in range(2): G.an(schuss(1.2), WT("krieg", 2) + .02 + k * TB / 2, .9, -.2, .6)
G.an(wind(ez(40) - sz(38), 1.2), sz(38), 1.0, 0, .2); [G.an(docht(1.2), sz(39) + .06 + k * .05, .6, (-1) ** k * .3, .2) for k in range(10)]; [G.an(boom(.8, 1.2), sz(39) + q, .5, p, .6) for q, p in ((.5, .6), (1.0, -.6))]
[G.an(boom(.9, 1.2), WT("jahre", k), .42, 0, .5) for k in range(4)]
G.an(klack(1.2), sz(41) + .05, .6, 0, .1); [G.an(herz(1.1), sz(41) + .1 + k * TB, .5) for k in range(5)]; G.an(plopp(700, .9), sz(42) + .32, .6, .4, .3); G.an(wind(ez(42) - sz(41), .8), sz(41), .8)
n = len(SZ); G.an(wisch(.4), sz(n) + .15, .6); w = WT("akte", 1) + .13; G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .6, 0, .4)
e = WT("akte", 1) + .75; G.an(knarren(.35, .7), e + .1, .5, 0, .2); G.an(knistern(1.5, .6), e + .2, .4, .2); G.an(schlag(1.2), e + 1.83, .9); G.an(holz(1.0), e + 1.83, .7, 0, .3)
# ---------- Musik: die Erkennungsmusik von Schattenfakten, hier nur die Einteilung ----------
erkennung(sz(3), w, [(sz(3), sz(10), "voll"), (sz(10), sz(12), "druck"), (sz(12), sz(13), "ruhig"), (sz(13), sz(14), "voll"), (sz(14), sz(17), "ruhig"), (sz(17), sz(25), "voll"), (sz(25), sz(27), "trauer"),
    (sz(27), sz(28), "voll"), (sz(28), sz(29), "trauer"), (sz(29), sz(33), "druck"), (sz(33), sz(35), "ruhig"), (sz(35), sz(38), "voll"), (sz(38), sz(41), "trauer"), (sz(41), sz(n), "druck")])
