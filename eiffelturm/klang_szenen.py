# Eigener harter Techno auf 145 BPM: die Bassdrum ist der Herzschlag. Dazu die Geräusche der Szenen.
B = 60 / 145; ST = lambda i: S[i]["schlag"]; hart = lambda x, k: np.tanh(x * k) / np.tanh(k)
def haemmern(v=1): t = zt(.36); return aus(hart(np.sin(2*np.pi*(47*t + 7.2*(1 - np.exp(-t*42)) / 1.6)) * np.exp(-t*7.5) + bp(rau(.36), 900, 5000) * np.exp(-t*190) * .7, 3.2), .05) * .8 * v
def grollen(): t = zt(B * .8); return aus(tp(hart(np.sin(2*np.pi*41.2*t) + .6*tp(rau(len(t)/SR), 160)[:len(t)] * 2, 2.0), 170) * np.sin(np.pi*np.minimum(1, t/(B*.78))) ** .8, .02) * .62
def saeure(m, filt, d=.12):         # kratzige Bassfigur mit laufendem Filter
    t = zt(d); f = midi(m); x = saege(f, t, 22); c = bp(x, filt * .7, filt * 1.35, 1) * 1.9 + tp(x, filt * .5) * .7; return aus(hart(c * np.exp(-t*14), 2.2), .02) * .3
def klatsch(v=1): t = zt(.2); return bp(rau(.2), 900, 4800) * (np.exp(-t*26) + .7*np.exp(-np.abs(t-.011)*300) + .6*np.exp(-np.abs(t-.022)*300)) * .34 * v
def stab(ms, v=1): t = zt(.42); x = sum(saege(midi(m) * q, t, 16) for m in ms for q in (.994, 1.006)) / len(ms); return aus(hart(tp(x, 3000) * np.exp(-t*9), 1.8), .05) * .34 * v
def stoer(d=.11, v=1): x = rau(d); n = int(SR / 5200); x = np.repeat(x[::n], n)[:len(x)]; t = np.arange(len(x)) / SR; return aus(x * (np.sin(2*np.pi*37*t) > -.2) * np.exp(-t*13), .01) * .17 * v
HK, GR, KL = haemmern(), grollen(), klatsch(); HC, HO = hat(1.2, .03), hat(1.5, .1); FIG = [40, 40, 52, 40, 41, 40, 40, 47, 40, 40, 52, 43, 41, 40, 38, 40]
AKK = {0: (52, 59, 64), 1: (53, 60, 65), 2: (52, 59, 64), 3: (50, 57, 62)}
def treiben(b0, b1, voll=1.0, saeure_an=True, stabs=True):
    for b in range(b0, b1):
        t = b * B; M.an(HK, t, 1.0 * voll); M.an(GR, t + B * .22, .75 * voll); M.an(HO, t + B / 2, 1.2 * voll, .25)
        if b % 2: M.an(KL, t, .95 * voll, 0, .2)
        for q in range(4):
            M.an(HC, t + q * B / 4, .32 * voll, -.35)
            if saeure_an and q: M.an(saeure(FIG[(b * 4 + q) % 16], 420 + 900 * (.5 + .5*np.sin(b * .19)) + 160 * q), t + q * B / 4, 1.0 * voll, .15, .08)
        if stabs and b % 8 == 0: M.an(stab(AKK[b // 8 % 4]), t, 1.25 * voll, 0, .5)
        if stabs and b % 8 == 3: M.an(stab(AKK[b // 8 % 4]), t + B / 2, .8 * voll, .3, .5)
def puls_(b0, b1, v=1.0):       # nur Herzschlag und Teppich
    M.an(flaeche([28, 35, 40, 41], (b1 - b0) * B, 1.3 * v, 620), b0 * B, 1, 0, .4)
    for b in range(b0, b1): M.an(HK, b * B, (.55 if b % 2 == 0 else .3) * v); M.an(schlag(.7), (b + .5) * B, .35 * v)
def anlauf(b0, b1): d = (b1 - b0) * B; M.an(ansteig(d, 1.5), b0 * B, 1, 0, .2); [M.an(KL, b0 * B + i * B / 4, .18 + .5 * (i / (4 * (b1 - b0))) ** 2) for i in range(4 * (b1 - b0))]
ENDE = int(round(D / B)); a, b, c, d = ST("geheim.1"), ST("geheim.3"), ST("warten.1"), ST("nochmal.1"); e, f, g, h = ST("beweis.1"), ST("frage.1"), ST("frage.2"), ST("schluss.1")
import os; AB_MINUTE = os.environ.get("MUSIK") == "ab-minute"      # Musik erst ab "Kein Beweis" (Schlag 144, 59,6 s): übernimmt, wenn der TikTok-Sound nach 60 s endet
if AB_MINUTE: treiben(e, f)
else: treiben(0, ST("paris.1"), .9); treiben(ST("paris.1"), a); puls_(a, b); anlauf(b - 3, b); treiben(b, c); puls_(c, d); anlauf(d - 4, d); treiben(d, e - 2); puls_(e - 2, f)
anlauf(f, g); [M.an(HK, x * B, .8) for x in range(f, g)]; treiben(g, h, .95)
M.an(stab((40, 47, 52, 53), 1.3), h * B, 1, 0, .6); M.an(boom(1, 2.2), h * B, .9, 0, .4); [M.an(HK, x * B, .6 * (1 - (x - h) / (ENDE - h))) for x in range(h, ENDE)]
for x in ((e, g) if AB_MINUTE else (0, ST("paris.1"), b, d, e, g)): M.an(boom(.9), x * B, .8, 0, .3)
# ---------- Geräusche ----------
for i, z in enumerate(SZ):
    if i: G.an(stoer(.12, 1), z["von"], .5, (-1) ** i * .3)
T_ = lambda i, n=0: (ST(i) + n) * B
G.an(boom(.8), 0, .7); G.an(knarren(.7), T_("paris.2", 1), .5); G.an(futter(.35), T_("lustig.1"), .55); G.an(reissen(.25), T_("lustig.1", 2) - .12, .4)
for i in range(4): G.an(klack(), T_("brief.1") + i * B / 2, .7, -.2 + .1 * i)
G.an(pling(2100, .8), T_("brief.1", 2) - B / 4, .3); G.an(holz(1), T_("brief.1", 3), .9)                      # Schreibmaschine, Stempel
G.an(murmeln(3 * B), T_("hotel.1"), .5); G.an(glocke(523, 1.6), T_("hotel.1", 3), .4); G.an(seufzer(.5), T_("geheim.2"), .5)
for i in (2, 3): G.an(metall(150 + 30 * i, 1.2), T_("geheim.3", i), .5)
for i in range(4): G.an(metall(210 + 47 * i, .9), T_("eisen.1", i), .45, (-1) ** i * .4)
[G.an(piep(900 + 40 * i, .03), T_("eisen.1") + i * .06, .5) for i in range(15)]; G.an(wisch(.7), T_("wien.2", 2) + .1, .8, -.3); G.an(wisch(.7), T_("nochmal.3", 2) + .1, .8, .3)
G.an(futter(.5), T_("schmier.1"), .6); G.an(futter(1.1), T_("wien.1"), .8); G.an(pling(1560, .9), T_("wien.1", 1), .35)
for i in range(8): G.an(besen(1.3), T_("wien.2") + i * B / 2, .8); 
G.an(pfeifen(76, .5, .7), T_("wien.2", 1), .5, .3, .5); G.an(glocke(294, 3), T_("warten.1"), .55, 0, .3)
for i in range(6): G.an(klack(.5), T_("warten.1", 2) + i * B, .4)
G.an(boom(.9), T_("warten.2"), .8); G.an(seufzer(.8), T_("scham.1", 1), .5); G.an(sirene(1.4, .8), T_("nochmal.2"), .5, 0, .2)
for i in range(6): G.an(tritt(1), T_("nochmal.3") + i * B / 2, .8, -.4 + .16 * i)
G.an(futter(.8), T_("newyork.3"), .7); G.an(metall(640, .7), T_("newyork.4"), .7); G.an(klack(), T_("newyork.4") + .09, .8); G.an(metall(420, .9), T_("flucht.1"), .5); G.an(knarren(.6), T_("flucht.2"), .5); G.an(futter(.5), T_("flucht.3"), .5)
G.an(metall(640, .7), T_("alcatraz.1", 3), .7); G.an(regen(5 * B, 1.6), T_("alcatraz.2"), .4); G.an(metall(110, 2.2), T_("alcatraz.2", 2), .9, 0, .4)
G.an(boom(1.1), T_("beweis.1"), 1, 0, .4); G.an(futter(.3), T_("beweis.2"), .6); G.an(holz(.7), T_("beweis.2", 1), .5); G.an(futter(.3), T_("beweis.3"), .5); G.an(holz(1.1), T_("buch.1"), .8); G.an(boom(.8), T_("frage.2"), .7); G.an(boom(1.2, 2.4), T_("schluss.1"), 1, 0, .4); G.an(metall(98, 2), T_("schluss.1"), .6, 0, .4)
