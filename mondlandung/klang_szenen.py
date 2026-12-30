# Eigener harter Techno auf 145 BPM wie beim Eiffelturm-Film: die Bassdrum ist der Herzschlag. Dazu die Geräusche der Szenen.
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
ENDE = int(round(D / B)); a, b, c, d = ST("perfekt.2"), ST("stange.1"), ST("laser.1"), ST("laser.2"); f, g, h = ST("frage.1"), ST("frage.2"), ST("schluss.1")
treiben(0, ST("film.1"), .9); treiben(ST("film.1"), a); puls_(a, b); anlauf(b - 3, b); treiben(b, c); puls_(c, d); anlauf(d - 4, d); treiben(d, f); puls_(f, g); anlauf(g - 3, g); treiben(g, h, .95)
M.an(stab((40, 47, 52, 53), 1.3), h * B, 1, 0, .6); M.an(boom(1, 2.2), h * B, .9, 0, .4); [M.an(HK, x * B, .6 * (1 - (x - h) / (ENDE - h))) for x in range(h, ENDE)]
for x in (0, ST("film.1"), b, d, g): M.an(boom(.9), x * B, .8, 0, .3)
for s_ in (M.l, M.r, M.h): s_ *= .68      # Musik etwas unter der Stimme halten
# ---------- Geräusche ----------
for i, z in enumerate(SZ):
    if i: G.an(stoer(.12, 1), z["von"], .5, (-1) ** i * .3)
T_ = lambda i, n=0: (ST(i) + n) * B
G.an(boom(.8), 0, .7); G.an(futter(1.0), T_("hook.1", 5), .6); G.an(zapp(1, .2), T_("hook.1", 7), .8); G.an(reissen(.5), T_("hook.1", 7), .45)                      # Tonband läuft, wird gelöscht
G.an(klack(1.2), T_("film.1", 1), 1.1); G.an(holz(1), T_("film.1", 1), .8); G.an(tp(rau(2 * B), 420) * np.linspace(.2, 1, int(2 * B * SR)) * 1.2, T_("film.1", 5), .7, 0, .2)      # Filmklappe, Triebwerke
for i in range(6): G.an(piep(1000 + 60 * i, .04), T_("zuschauer.1") + i * .12, .4)
G.an(murmeln(4 * B), T_("zuschauer.1"), .3); G.an(knistern(3 * B, 1), T_("zuschauer.1", 4), .4); G.an(piep(2475, .08), T_("zuschauer.1", 4), .3); G.an(seufzer(.6), T_("zweifel.1", 3), .5)
for i in range(4): G.an(besen(1.4), T_("flagge.1") + i * B * .75, .8, (-1) ** i * .3)      # Tuch flattert
for i in range(4): G.an(besen(1.1), T_("flagge.2") + i * B * .75, .7, (-1) ** i * .3)
G.an(glocke(294, 2.6), T_("sterne.1"), .4, 0, .4); G.an(piep(880, .1), T_("sterne.2", 0) + .05, .5); G.an(seufzer(.7), T_("sterne.2", 2), .5)
G.an(murmeln(2 * B), T_("studio.1"), .4); G.an(klack(1.1), T_("studio.2"), 1); G.an(metall(180, 1), T_("studio.2") + .1, .5)      # Scheinwerfer gehen an
[G.an(klack(.35), T_("studio.2") + .2 + i * .055, .35, .2) for i in range(18)]      # Kamera rattert
G.an(knarren(.6), T_("studio.2", 3), .4); G.an(pling(1560, .9), T_("perfekt.1"), .35); G.an(boom(.9), T_("perfekt.1", 2), .6); G.an(wisch(.7), T_("perfekt.2") + .05, .8); [G.an(herz(1.1), T_("perfekt.2", 4) + i * 2 * B, .6) for i in range(2)]
G.an(boom(1.1), T_("stange.1"), 1, 0, .4); G.an(metall(520, 1.1), T_("stange.1", 1), .7, .1, .2); G.an(piep(1320, .07), T_("stange.1", 1) + .1, .5); G.an(futter(.6), T_("stange.2"), .7); G.an(holz(.8), T_("stange.3"), .5)
G.an(klack(1.1), T_("kamera.1"), .9); G.an(klack(.9), T_("kamera.1") + .07, .8); G.an(funkeln(.7, 1.2), T_("kamera.1", 3), .5, 0, .3)
G.an(futter(.8), T_("baender.1"), .5); G.an(klack(), T_("baender.2"), .8); G.an(futter(.7), T_("baender.2") + .05, .6); [G.an(piep(900 + 40 * i, .03), T_("baender.3") + i * .05, .45) for i in range(14)]
G.an(motor(3 * B, 58, .9), T_("kopien.1"), .5); G.an(knistern(3 * B, .9), T_("kopien.1"), .5); G.an(tritt(1), T_("spiegel.1"), .7, -.2); G.an(tritt(1), T_("spiegel.1", 1.5), .7, .2)
[G.an(pling(1500 + 230 * i, .8), T_("spiegel.1", 3) + i * B * .5, .22, -.3 + .1 * i, .3) for i in range(6)]
G.an(metall(130, 1.6), T_("laser.1"), .5, 0, .3); G.an(zapp(1.3, .3), T_("laser.1", 2) + .2, 1); G.an(summen(3 * B, .9), T_("laser.1", 2) + .2, .6)      # Laser hin ...
[G.an(piep(700 + 50 * i, .03), T_("laser.1", 6) + i * .05, .45) for i in range(16)]; G.an(summen(2.4 * B, 1.2), T_("laser.2") + .1, .6); G.an(pling(1980, 1.4), T_("laser.2", 4), .4, 0, .4)      # ... und zurück
G.an(glocke(196, 3), T_("moskau.1"), .6, 0, .4); G.an(wisch(.6), T_("moskau.2", 1.8), .7)
for i in range(6): G.an(klack(.8), T_("moskau.3") + i * B / 3, .4, -.2 + .08 * i)      # Fernschreiber
G.an(glocke(294, 2.4), T_("frage.1"), .4, 0, .4); G.an(tritt(1.2, 300), T_("frage.1", 3), .9, 0, .2); G.an(boom(.8), T_("frage.2"), .7); G.an(seufzer(.7), T_("frage.3", 2), .4)
G.an(boom(1.2, 2.4), T_("schluss.1"), 1, 0, .4); G.an(metall(98, 2), T_("schluss.1"), .6, 0, .4)
