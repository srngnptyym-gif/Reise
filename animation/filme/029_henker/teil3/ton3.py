# Ton zu Teil 3: Erzähler, selbst erzeugte Geräusche, leise eigene Melodie. ton3.py <Ziel.wav>   (MUSIK=0 = ohne Melodie). Klangwerkzeuge und Mischung kommen aus ../echt/ton29.py
import os, sys
T2 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T2); Q = open(T2 + '/../echt/ton29.py').read(); a, b, c = Q.index("a = S['hof'] - 1.4"), Q.index('def hall_('), Q.index('da = lambda *L')
KOPF = Q[:c].replace("TO = HE + '/../ton/'", "TO = HE + '/ton/'").replace(", pegel(lesen('markgraf', .1, 4.2))", ', 1.').replace('NT, RT = pegel(', 'NT, RT = pegel(').replace("'stimme', .1, 44.5", "'stimme', .1, 45.7").replace('ri *= pegel(st) / pegel(ri) * 1.02; ', ''); ENDE = Q[b:].replace("from melodie29 import", "from melodie3 import").replace(", 'Erzähler/Markgraf dB', round(20 * np.log10(pegel(st) / pegel(ri)), 1)", '')
__file__ = T2 + '/ton3.py'; exec(compile(KOPF, 'ton_kopf', 'exec'))
def W(sz, x): return [w[1] for q in P['worte'] for w in q['worte'] if S[sz] - 1e-6 <= w[1] < E[sz] and w[0].strip('.,:?') == x][0]
S['_wort'] = W; rausch = lambda n: r.normal(0, 1, n)
def muenze_(a, g, f, pan): n, k = K(.32); rein(a, sum(h * np.sin(2 * np.pi * f * q * k) * np.exp(-k * z) for q, h, z in ((1, 1, 15), (1.52, .7, 20), (2.41, .5, 28), (3.3, .3, 40))) * np.minimum(1, k * 3000), g, .5, 'z', pan)
def kreide(a, d, g): n, k = K(d); rein(a, f_(rausch(n), 1800, 7000) * np.sin(np.pi * (k / d) ** .7) * (1 + .5 * np.sin(2 * np.pi * 140 * k)), g, 1.); rein(a, f_(rausch(K(.05)[0]), 500, 3000) * np.exp(-K(.05)[1] * 90), g * 1.6, 1.)
def tropfen(a, g, f=1150): n, k = K(.12); rein(a, np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * k / .12)) / SR) * np.exp(-k * 38), g, 1.6)
def plump(a, g, f=78, raum='z'): n, k = K(.4); rein(a, (np.sin(2 * np.pi * f * k * (1 + .5 * np.exp(-k * 50))) * np.exp(-k * 14) + .45 * f_(rausch(n), 250, 2200) * np.exp(-k * 48)) * np.minimum(1, k * 2500), g, .8, raum)
def glas(a, g, f, pan=0.): n, k = K(.30); rein(a, sum(h * np.sin(2 * np.pi * f * q * k) * np.exp(-k * z) for q, h, z in ((1, 1, 22), (2.32, .6, 34), (3.9, .3, 50))) * np.minimum(1, k * 3000), g, .5, 'z', pan); plump(a, g * 2.2, 130)
def papier(a, d, g, pan=0.): rein(a, f_(rausch(K(d)[0]), 1600, 7500) * np.sin(np.pi * (K(d)[1] / d) ** .6) ** 1.3, g, .5, 'z', pan)
da = lambda *L: sum(ein_aus(S[x] - .06, E[x] + .06) for x in L).clip(0, 1); drin = da('arzt', 'hand', 'weg', 'kunden', 'brief', 'seiten', 'zeilen', 'adresse', 'wartet', 'antwort', 'nie'); wasser = da('haus'); drauss = da('henker', 'grab'); saal = da('kaiser', 'rein'); platz = da('schlange', 'schande', 'kinder')
wind = f_(rausch(N), 70, 320) * .050 * (1 + .3 * np.sin(2 * np.pi * .3 * T)) + f_(rausch(N), 400, 900) * .006; brumm = sum(g * np.sin(2 * np.pi * f * T) for f, g in ((36.7, .030), (55.0, .016))); plaets = f_(rausch(N), 300, 1500) * .040 * (.6 + .4 * np.sin(2 * np.pi * .9 * T) * np.sin(2 * np.pi * .37 * T + 1)) + f_(rausch(N), 1500, 5000) * .008
tr += (wind * (drauss + .35 * saal) + brumm * (.5 * drin + .5 * saal + .6 * drauss) + plaets * wasser + f_(rausch(N), 200, 1500) * .012 * platz + f_(rausch(N), 60, 240) * .014 * drin)[:, None]
a = S['arzt']; bumm(a + .02, .24, 46, .9, 'z'); glas(a + .06, .030, 1500, -.4); q = W('arzt', 'früher'); wusch(q - .05, .8, .08, raum='z'); klinge(W('arzt', 'Köpfe'), .040, .95, 1.4, 'z', .4); bumm(W('arzt', 'abgeschlagen'), .42, 43, 1.1, 'z')
a = S['hand']; [tropfen(a + t + .42, .050, f) for t, f in ((.10, 900), (.52, 980), (.94, 860), (1.30, 1040))]
a = S['henker']; wusch(a, .5, .07); bumm(W('henker', 'Henker'), .34, 44, 1.0); klinge(W('henker', 'Henker'), .030, .95, 1.2); glocke(a + .05, 110, .045, .5)
a = S['weg']; q = W('weg', 'weg') - .06; wusch(q - .7, .7, .06, raum='z'); plump(q, .42, 74); klinge(q, .050, 1.0, 1.1, 'z'); [klinge(q + .09 * i, .018 / i, 1.1, .5, 'z') for i in (1, 2)]
a = S['kunden']; [glas(a + .12 + i * .20 + .15, .034, f, p) for i, (f, p) in enumerate(((1310, .5), (1650, -.5), (1175, .1), (1480, -.2), (1760, .4), (2093, -.1), (1970, .2)))]
a = S['schlange']; raunen(a - .05, 2.2, .070); [schritt(a + t, .08, p) for t, p in ((.3, -.4), (.8, .1), (1.35, .3), (1.8, .5))]
a = S['schande']; q = W('schande', 'Schande'); sog(a, .7, .24, 38, 56); bumm(q + .1, .40, 45, 1.); wusch(a + 1.35, .7, .05); q = W('schande', 'Kindern'); sog(q - .5, .6, .20, 40, 58); bumm(q + .05, .34, 47, .9)
a = S['brief']; kratzen(a + .03, .95, .060); kratzen(a + 1.08, .80, .060)
a = S['seiten']; D = E['seiten'] - a; [papier(a - .12 + i * (D - .12) / 13 + .03, .11, .11 + .02 * r.random(), r.uniform(-.4, .4)) for i in range(13)]; plump(E['seiten'] - .08, .20, 100)
a = S['zeilen']; x, y, z = [W('zeilen', w) for w in ('Vater', 'Kinder', 'Schande')]; kratzen(a + .02, x + .40 - a, .075); kratzen(x + .50, y - x, .075); kratzen(y + .62, E['zeilen'] - y - .70, .080)
a = S['adresse']; q = W('adresse', 'Kaiser'); papier(a, .22, .08); plump(q, .34, 70); bumm(q + .12, .40, 46, .9, 'z'); stoff(q + .10, .25, .09, 'z')
a = S['wartet']; [stab(a + .10 + .33 * i, .035 if i % 2 else .050, 'z') for i in range(6)]; sog(a + .9, 1.1, .12, 36, 48, raum='z')
a = S['haus']; glocke(a + .05, 146.8, .060, .5); [pieps(a + t, .010, 2100, .22, p) for t, p in ((.6, .4), (.85, .5))]; [schritt(a + t, .10, p) for t, p in ((.75, -.4), (1.1, -.2), (1.45, 0))]
a = S['antwort']; q = a + .30; wusch(q - .24, .26, .12, raum='z'); plump(q, .55, 66); bumm(q, .34, 47, .9, 'z'); papier(q, .25, .08)
a = S['kaiser']; plump(a, .30, 58, 'g'); knarz(a + .02, .85, .075, 58); knarz(a + .08, .8, .045, 83, pan=.4); rein(a + .1, sum(h * np.sin(2 * np.pi * f * K(2.6)[1] + p) for f, h, p in ((293.7, 1, 0), (370, .7, 1), (440, .7, 2), (587.3, .5, 0))) * np.sin(np.pi * (K(2.6)[1] / 2.6) ** .6) ** 2, .026, 1.2)
a = S['rein']; [rein(q, sum(h * np.sin(2 * np.pi * f * K(1.6)[1]) * np.exp(-K(1.6)[1] * 3.2) for f, h in ((f0, 1), (f0 * 1.5, .6), (f0 * 2, .35))) * np.minimum(1, K(1.6)[1] * 200), .034, 1.2, 'g', p) for q, f0, p in ((W('rein', 'Ihm'), 880, .3), (W('rein', 'Kindern'), 1174.7, -.3))]; bumm(W('rein', 'Ihm'), .18, 52, .8)
a = S['grab']; glocke(a + .05, 98, .090, .45); glocke(a + 1.15, 98, .060, .45); raunen(a, 1.6, .025)
a = S['kinder']; [plump(a + t + .02, .16, f) for t, f in ((.10, 150),)]; [(wusch(W('kinder', w) + d - .10, .22, .09, (500, 3000)), plump(W('kinder', w) + d, .20, f)) for w, d, f in (('werden', 0, 135), ('was', .05, 160), ('wollten', .08, 180))]; [pieps(a + t, .012, 2300, .2, p) for t, p in ((.5, -.4), (1.4, .5))]
a = S['nie']; q = W('nie', 'nie') + .06; wusch(a + .15, .9, .04, raum='z'); stoff(q, .22, .13, 'z', 500, 3500); bumm(q, .46, 42, 1.2, 'z'); klinge(q + .10, .045, .95, 1.5, 'z')
# ---- Schilder, Zettel, Stempel (Zeiten wie in auflagen.js)
def plopp(a, g, f=520): n, k = K(.10); rein(a, np.sin(2 * np.pi * np.cumsum(f * (1 + 1.1 * k / .10)) / SR) * np.exp(-k * 42) * np.minimum(1, k * 1500), g, .5, 'z')
def stempel_(a, g): plump(a + .07, g, 82); rein(a + .07, f_(rausch(K(.07)[0]), 700, 4200) * np.exp(-K(.07)[1] * 70), g * .5, .6, 'z')
[plopp(x, .050, f) for x, f in ((S['arzt'] + .12, 520), (W('arzt', 'abgeschlagen'), 380), (3.22, 560), (W('henker', 'Henker'), 480), (S['weg'] + .45, 560), (W('kunden', 'Kunden'), 620), (W('brief', 'siebzig'), 520), (W('wartet', 'wartet'), 420), (S['haus'] + .30, 560), (W('antwort', 'Antwort') + .12, 640), (W('grab', 'prächtig'), 480), (S['kinder'] + .10, 560), (W('kinder', 'werden'), 620), (W('kinder', 'was') + .05, 680), (W('kinder', 'wollten') + .08, 760))]
kreide(W('arzt', 'früher'), .13, .13); stempel_(W('schande', 'ihm'), .42); stempel_(W('schande', 'Kindern'), .42); papier(S['kaiser'], .2, .08, -.4); kreide(W('kaiser', 'Ehre') + .10, .08, .12); kreide(W('kaiser', 'Ehre') + .20, .10, .13)
[rein(S['schlange'] + .10 + 1.35 * (i / 26) ** 1.4, np.sin(2 * np.pi * (900 + 26 * i) * K(.03)[1]) * np.exp(-K(.03)[1] * 170), .030, .3, 'z') for i in range(1, 27)]; [wusch(W('rein', x) + d, .5, .12) for x, d in (('Ihm', .10), ('Kindern', 0))]
exec(compile(ENDE, 'ton_ende', 'exec'))
