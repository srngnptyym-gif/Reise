"""Musik, Geräusche und Mischung für "Du stehst auf der Liste". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: Jumpstyle, 155 Schläge/min, Grundton A, eigene Melodie. Unter Spruch und Bäckerin baut sich die Melodie auf, dann läuft die Musik
ohne Pause bis zum Schluss: 2 Takte Satz + 14 Takte Bass, auf der nächsten Eins ein Schlussschlag mit Hall. Ab dort spricht niemand mehr.
Zwei Fassungen: mischung.wav = alles mit eigener Musik; ohne-musik.wav = ab dem Satz still (nur der Schlussschlag), dort kann ein anderes Lied hinein.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/nur-musik.wav, ton/huelle.json"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H+'../stil'); from toene import *
P = json.load(open(H+'ablauf.json')); M = P['marken']; ST = P['stimme']; SAT = json.load(open(H+'ton/satz.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR); r7 = np.random.default_rng(7)
E, D0, A = (int(M[k]) for k in ('satz', 'drop', 'schluss'))
wt = lambda i, k=0: ST[i]+SAT[i]['w'][min(k, len(SAT[i]['w'])-1)][1]/BT
bis = lambda i: ST[i]+SAT[i]['d']/BT
def laden(i): a, s = sf.read(H+f'ton/satz/{i}.wav'); return librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
# ---------- Stimmen
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.25, 'b01': 1.25}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.8)/1.65; y = a+filt(a, 3500, 'high')*.35
    sprech.add(y, b*BT, LAUT.get(i, 1.05))
# ---------- eigene Instrumente
def tritt_(tief=0):
    """Bassdrum: harter Anschlag, verzerrter Bauch auf A"""
    t = T(.34); f = 55*2**(tief/12)+300*np.exp(-t/.006)+110*np.exp(-t/.028); y = np.sin(2*np.pi*np.cumsum(f)/SR); y = np.tanh(y*np.exp(-t/.24)*4.2)*np.minimum(1, (.34-t)/.06)*np.exp(-t/.30); return y*.78+filt(np.tanh(y*6), [180, 1500], 'band')*.26+filt(r7.standard_normal(len(t))*np.exp(-t/.0014), 3500, 'high')*.30
def gegen(m, d):
    """Bass zwischen den Schlägen: federt nach oben weg"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.10*np.exp(-t/.012)); x = saw(f, n)+.7*saw(f*1.008, n, .4)+.9*np.sin(2*np.pi*np.cumsum(f)/SR); y = svf(np.tanh(x*1.1), 260+2600*np.exp(-t/.055), 2.4, 0); return np.tanh(y*1.6)*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.025)*.75
def fanfare(m, d, hell=1.):
    """Melodie: fünf verstimmte Sägen, Ton rutscht kurz an"""
    n = int((d+.10)*SR); t = np.arange(n)/SR; f = m2f(m)*(1-.06*np.exp(-t/.012))*(1+.004*np.sin(2*np.pi*6*t)); x = sum(saw(f*k, n, p)*g for k, p, g in ((1, 0, 1), (1.007, .3, .9), (.993, .6, .9), (2.003, .1, .45), (.5, .5, .5)))/2.6; y = svf(np.tanh(x*1.5), 900+4600*hell*np.exp(-t/.20), 1.6, 0); return y*np.minimum(1, t/.004)*np.exp(-np.maximum(0, t-d*.75)/.035)*.8
def zupfen(m, d=.16):
    """Gleiche Melodie, gezupft: für den Aufbau"""
    n = int((d+.25)*SR); t = np.arange(n)/SR; f = m2f(m); x = saw(f, n)+.6*puls(f*1.004, n, .28); return svf(x, 400+3400*np.exp(-t/.05), 2.2, 0)*np.minimum(1, t/.003)*np.exp(-t/.11)*.6
def spieldose(m): return glocke(m, 1.1)*.6+glocke(m+12, 1.1)*np.exp(-T(1.1)/.12)*.2
def schnarre(g=1.): t = T(.15); return (filt(rng.standard_normal(len(t)), [1400, 9500], 'band')*np.exp(-t/.040)+np.sin(2*np.pi*np.cumsum(205+140*np.exp(-t/.009))/SR)*np.exp(-t/.045)*.8)*g
def akkord(ms, d=.12): return sum(fanfare(m, d, .8) for m in ms)/len(ms)
# ---------- Musik: Am F C G, Melodie im Dreier-Dreier-Zweier-Hüpfer (Schritt = Sechzehntel, Wert = Halbtöne über a)
G = 33; WURZ = [0, -4, 3, -2]; AKK = [(57, 60, 64), (57, 60, 65), (55, 60, 64), (55, 59, 62)]
LIED = {0: 0, 3: 0, 6: 3, 8: 7, 11: 5, 14: 3, 16: 8, 19: 8, 22: 7, 24: 5, 27: 3, 30: 5, 32: 7, 35: 7, 38: 10, 40: 12, 43: 10, 46: 7, 48: 5, 50: 3, 52: 2, 54: 3, 56: 5, 58: 7, 60: 2, 62: -2}
ZWEI = {**{k: v for k, v in LIED.items() if k < 48}, 48: 14, 51: 12, 54: 10, 56: 14, 58: 12, 60: 10, 62: 11}
RANG = {0: 0, 8: 0, 16: 0, 24: 0, 32: 0, 40: 0, 48: 0, 56: 0, 3: 1, 6: 1, 19: 1, 22: 1, 35: 1, 38: 1, 50: 1, 54: 1}      # im Aufbau kommen die Töne nach und nach dazu
spur = lambda: {k: Spur(N) for k in ('kck', 'bss', 'prc', 'syn', 'fx')}
SZ, EI = spur(), spur()          # SZ = Aufbau am Anfang und Schlussschlag (in beiden Fassungen), EI = das durchlaufende Stück (nur eigene Fassung)
kicks = []; KI, CL, OH, CH, RD, CR = tritt_(), clap(), blech(.080), blech(.016, 8800), blech(.16, 5600), blech(.5, 4200)
def lauf(a):
    """14 Takte am Stück: 4 Takte Melodie, 4 Takte dichter, 4 Takte zweite Melodie mit Oktave, 2 Takte F und G hinüber zum Schlussschlag auf Am"""
    for s in range(224):
        b = a+s/4; t = b*BT; s4, s16, tk = s % 4, s % 16, s//16; bar = tk % 4 if tk < 12 else (1, 3)[tk-12]; w = WURZ[bar]; hell = tk >= 4; voll = tk >= 8; roll = tk in (7, 13); L = LIED if tk < 8 or tk == 12 else ZWEI; k = bar*16+s16
        if s4 == 0 and not (roll and s16 == 12): EI['kck'].add(KI, t); kicks.append(round(t, 4))
        if roll and s16 in (10, 14): EI['kck'].add(KI, t, .75)
        if s4 == 2: EI['bss'].add(gegen(G+w+12, BT*.42), t, .95); EI['prc'].add(OH, t, .34, .1); EI['syn'].add(akkord([m+12 for m in AKK[bar]]), t, .30, (-.35, .35)[(s//4) % 2])
        if s4 == 3: EI['bss'].add(gegen(G+w+(24 if s16 == 15 else 12), BT*.20), t, .55)
        if s4 == 0 and (s//4) % 2: EI['prc'].add(CL, t, .62); EI['prc'].add(schnarre(), t, .24)
        EI['prc'].add(CH, t, (.06, .15, .09, .18)[s4], -.25)
        if hell and s4 % 2 == 0: EI['prc'].add(RD, t, .06, .35)
        if k in L:
            m = G+36+L[k]; x = fanfare(m, .16 if s4 else .20); EI['syn'].add(x, t, .52); EI['syn'].add(x, t+BT*.75, .10, .5); EI['syn'].add(x, t+BT*1.5, .05, -.5)
            if hell: EI['syn'].add(fanfare(m+12, .13, .7), t, .17, .3)
            if voll: EI['syn'].add(fanfare(m-5 if L[k] in (7, 12) else m-4, .14, .7), t, .16, -.3)
        if hell and s % 32 in (6, 14, 15, 22, 30, 31): EI['prc'].add(trommel((330, 247, 294, 196)[s4], .05), t, .26, (-.5, .5)[s % 2])
        if roll and s16 % (2 if s16 < 8 else 1) == 0: EI['prc'].add(schnarre(), t, .16+.02*s16)
        if s16 == 0 and tk % 4 == 0: EI['fx'].add(hall(CR*(.5 if tk in (0, 8) else .4), 1.6, 9000), t, .9); EI['fx'].add(boom(1.0), t, .42 if tk in (0, 8) else .25)
    EI['fx'].add(anstieg(4*BT, 400, 11000), (a+28)*BT, .5); EI['fx'].add(anstieg(4*BT, 400, 12000), (a+52)*BT, .5)
def satz(a):
    """Zwei Takte vor dem Bass: Klatschen auf jeden Schlag, letzter Takt zieht an"""
    for s in range(32):
        b = a+s/4; t = b*BT
        if s % 4 == 0 and s < 28: EI['kck'].add(KI, t, .85); kicks.append(round(t, 4)); EI['prc'].add(CL, t, .5)
        if s % 4 == 2: EI['bss'].add(gegen(G+12+(0 if s < 16 else -5), BT*.40), t, .6)
        if 16 <= s < 30 and s % (2 if s < 24 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.022*(s-16))
    for q in (5, 6, 7): EI['fx'].add(fanfare(69 if q < 7 else 81, .10), (a+q)*BT, .34)
    EI['fx'].add(anstieg(4*BT, 300, 11000), (a+4)*BT, .62)
def aufbau(a, takte=3):
    """Kurzer Aufbau (F, C, G) unter Spruch und Bäckerin: gezupfte Melodie, Bassdrum, Klatschen, im letzten Takt ein Wirbel; endet genau auf der Eins"""
    for s in range(-8, takte*16-2):
        b = a+s/4; t = b*BT; s4 = s % 4; tk = s//16; bar = (0, 1, 2, 3)[tk+1]; w = WURZ[bar]; k = bar*16+s % 16; u = max(0, s)/(takte*16)
        if k in LIED: m = G+36+LIED[k]; SZ['syn'].add(zupfen(m), t, .55, (-.2, .2)[s % 2]); SZ['syn'].add(zupfen(m), t+BT*.75, .16, .5)
        if k in LIED and tk == 2: SZ['syn'].add(fanfare(G+36+LIED[k], .13, .5+.5*(s-32)/16), t, .10+.30*(s-32)/16)
        if s4 == 0 and tk >= 0 and s < 44: SZ['kck'].add(KI, t, .60+.30*u); kicks.append(round(t, 4))
        if s4 == 2: SZ['bss'].add(gegen(G+w+12, BT*.40), t, .50+.40*u)
        if s4 == 0 and (s//4) % 2 and tk >= 1: SZ['prc'].add(CL, t, .42)
        if s4 == 2 and tk >= 1: SZ['prc'].add(OH, t, .12+.18*u, .1)
        SZ['prc'].add(CH, t, (.04, .10, .06, .12)[s4]*(.6+u), -.25)
        if tk == 2: SZ['prc'].add(schnarre(), t, .10+.022*(s-32))
    SZ['fx'].add(anstieg(6*BT, 300, 12000), (a+takte*4-6)*BT, .5)
def schluss(b, g=1., d=2.6):
    """Schlussschlag auf der Eins: Grundton und Quinte, passt zu Dur und Moll; der Hall trägt den Übergang"""
    x = np.zeros(int(.5*SR))
    for m in (45, 57, 64, 69, 76, 81): y = fanfare(m, .22, 1.2); x[:len(y)] += y[:len(x)]/3.2
    k = KI*1.1; x[:len(k)] += k; c = CR*.55; n = min(len(c), len(x)); x[:n] += c[:n]; h = hall(x, d, 7000, .01)*.55; h[:len(x)] += np.c_[x, x]; SZ['fx'].add(h, b*BT, .95*g); SZ['fx'].add(boom(1.4), b*BT, .6*g); kicks.append(round(b*BT, 4))
aufbau(2); satz(E); lauf(D0); schluss(A)
# Filterfahrt nur für den Aufbau: dumpf im Kopf, vor dem "Club" offen, "Bäckerei" reißt die Clubmusik weg, dann öffnet es sich bis zum Lied
bk = M['baeck']
KURVE = [(0, 900), (3.5, 1500), (M['schlange']-.1, 2000), (M['schlange']+.1, 6500), (bk-.05, 7000), (bk+.08, 420), (M['regel'], 500), (M['regel']+.4, 1800), (11.5, 3800), (13.4, 17000), (E, 18000), (P['ende'], 18000)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche: g_ in beiden Fassungen (nur vor dem Lied), e_ nur in der eigenen Fassung
ger, gei = Spur(N), Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan); e_ = lambda x, b, g=1., pan=0.: gei.add(x, b*BT, g, pan)
def korken(f=330): t = T(.16); return np.sin(2*np.pi*np.cumsum(f+1500*(t/.05)*np.exp(-t/.03))/SR)*np.exp(-t/.028)*1.2+filt(rng.standard_normal(len(t))*np.exp(-t/.005), 1200, 'high')*.6
def pieps(f, d=.20, auf_=.5): t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1+auf_*np.sin(np.pi*t/d)+.05*np.sin(2*np.pi*22*t)))/SR)*np.sin(np.pi*t/d)**.5*.5
def feder_(): t = T(1.2); f = 210*(1+.5*np.exp(-t/.25)*np.sin(2*np.pi*13*t)); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*2.7)/SR))*np.exp(-t/.34)*np.minimum(1, t/.003)*.6
def quietsch(f=900, d=.22): t = T(d); return filt(puls(f*(1+.35*np.sin(np.pi*t/d)), len(t), .3), [700, 4500], 'band')*np.sin(np.pi*t/d)**.6*.6
def hupe(d=.42): n = int(d*SR); t = np.arange(n)/SR; f = 196*(1+.10*np.exp(-t/.03)-.06*t/d); x = saw(f, n)+.8*saw(f*1.012, n, .4); return svf(np.tanh(x*2.2), np.full(n, 1100.), 2.6, 0)*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.05)*.7
def ladenglocke(): return np.pad(glocke(93, .9), (0, int(.14*SR)))*.5+np.pad(glocke(89, .9), (int(.14*SR), 0))*.5
def kasse_(): k = klack(1.2); y = np.zeros(int(1.3*SR)); y[:len(k)] += k*.8; a = glocke(96, 1.1); y[int(.05*SR):int(.05*SR)+len(a)] += a*.8; b = klack(1.); y[int(.16*SR):int(.16*SR)+len(b)] += b*.5; return y
def watsche(g=1.): t = T(.20); return (filt(rng.standard_normal(len(t)), [700, 6500], 'band')*np.exp(-t/.018)*1.4+np.sin(2*np.pi*np.cumsum(150+200*np.exp(-t/.01))/SR)*np.exp(-t/.05))*g
def tapp(q): t = T(.06); return np.sin(2*np.pi*np.cumsum((520, 640)[q % 2]*(1+.8*np.exp(-t/.006)))/SR)*np.exp(-t/.013)*.7+filt(rng.standard_normal(len(t))*np.exp(-t/.004), 2500, 'high')*.25
# Gehirnzellen hüpfen aus dem Kopf (gleiche Zeiten wie im Bild)
for i in range(8):
    b = .1+i*.5
    while b < M['schlange']-.3: g_(korken(300+45*(i % 5)), b, .34, (-.4, .4)[i % 2]); g_(pieps(900+130*(i % 4)), b+.45, .11, (-.6, .6)[i % 2]); b += 4
g_(boom(.8), 0, .5); g_(hall(CR*.4, 1.2), 0, .5)
g_(boom(1.0), M['schlange'], .5); g_(bremse(.4), bk-.05, .62); g_(ladenglocke(), bk+.35, .40, .3); [g_(tapp(q), bk+.1+q*.12, .24, -.5+q*.14) for q in range(8)]
g_(boom(.7), M['regel']-.05, .55); g_(feder_()*.6, wt('b01', 4)-.2, .16)
# Unter dem Lied (nur eigene Fassung): kleine Tupfer zur stummen Geschichte
e_(pieps(700, .16, .8), E+1, .20); e_(klack(1.4), E+2.8, .5); [e_(korken(280+40*(q % 4)), E+4.5+q, .16, (-.5, .5)[q % 2]) for q in range(4)]; [e_(korken(280+40*(q % 4)), D0+q*2+.5, .14, (-.5, .5)[q % 2]) for q in range(28)]
e_(watsche(.8), M['schuh']+.8, .6); [e_(strich(.10), M['butter']+q*.5, .34, -.2) for q in range(6)]; [e_(rauschen(.35, 600, 3500, 1., .1, .2, 70+q), M['rolli']+q, .26, (-.3, .3)[q % 2]) for q in range(4)]; e_(klack(1.4), M['ohnein']+2.6, .6)
e_(knarzen(1.0*BT, 95), M['regal']+.35, .5); e_(hall(boom(.8), .8, 2500), M['regal']+1.35, .5); e_(ladenglocke(), M['zelle']+.1, .5); e_(watsche(.7), M['rein'], .5); e_(np.tanh(watsche(1.6)), M['stempel']+.25, .9)
# ---------- Chor (nur eigene Fassung)
TON = {'h01': [(0, 57), (.25, 60), (.5, 64), (.62, 62), (.80, 57)], 'h02': [(0, 69), (.35, 64)], 'h03': [(0, 72), (.45, 76)]}
for i, b in [(c[1], c[0]) for c in P['chor']]:
    a = laden(i); a = a/rms(a)*.2; d = len(a)/SR; z = vocoder(a, TON[i], d)*.70; k = min(len(a), len(z)); z[:k] += np.tanh(a[:k]*2.6)*(.62 if i == 'h01' else .55); h = hall(z, .5, 6000)*.25; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, 1.15 if i == 'h01' else .95)
# ---------- Mischung
duck = np.ones(N+SR*4)
for t in kicks: i = int(t*SR); n = int(.19*SR); u = np.linspace(0, 1, n); duck[i:i+n] = np.minimum(duck[i:i+n], .15+.85*u**1.3)
D = duck[:, None]; sp = np.clip(pegel(sprech.b)/.18, 0, 1)
def band(q, filter_):
    mus = np.zeros((N+SR*4, 2))
    def plus(x, g): m = min(len(x), len(mus)); mus[:m] += x[:m]*g
    plus(q['bss'].b*D, .42); plus(filt(q['syn'].b, 180, 'high')*(.30+.70*D), .80); plus(hall(q['syn'].b[:N], 1.0, 6000)*.15, .6); plus(q['prc'].b, .62); plus(hall(q['prc'].b[:N], .5, 7000)*.09, .7); k = q['kck'].b.copy()
    if filter_:
        for c in (0, 1): mus[:, c] = np.where(fk > 17500, mus[:, c], svf(mus[:, c], fk, .9, 0))
        kf = np.clip(np.log(fk/300)/np.log(18000/300), .35, 1)[:, None]; k = k*kf+filt(k, 220)*(1-kf)
        mitte = filt(mus, [350, 3800], 'band', 1); mus = mus-mitte*(.80*sp)[:, None]; mus *= (1-.40*sp)[:, None]; k *= (1-.18*sp)[:, None]
    f = q['fx'].b
    if filter_: fm = filt(f, [350, 3800], 'band', 1); f = f-fm*(.6*sp)[:, None]
    return mus+k*.60+f*.50
SZM, EIM = band(SZ, True), band(EI, False)
# Auf der Eins des Liedes wird der Aufbau weich geschlossen (kein Rest unter dem fremden Lied)
z = np.arange(N+SR*4)/SR/BT; frei = np.ones(N+SR*4); frei[(z >= E) & (z < A)] = 0; frei = np.where((z >= E-.06) & (z < E), np.minimum(frei, (E-z)/.06), frei)
gm = filt(ger.b, [350, 3800], 'band', 1); fxs = (ger.b-gm*(.70*sp)[:, None])*(1-.30*sp)[:, None]
alles = SZM*.95+EIM+fxs*.75+gei.b*.7+sprech.b*1.6+chor.b*.80; ohne = (SZM*1.02+fxs*.78+sprech.b*1.6)*frei[:, None]
aus_ = np.minimum(1, np.maximum(0, END-np.arange(N)/SR)/.12)[:, None]
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda q: fertig(q[0][:N]*aus_, H+'ton/'+q[1], q[2]), ((alles, 'mischung.wav', -12.), (ohne, 'ohne-musik.wav', -14.), (SZM*.95+EIM+chor.b*.8, 'nur-musik.wav', -12.))))
    json.dump({'kicks': sorted(set(kicks)), 'dauer': {k: round(v[1], 3) for k, v in st.items()}}, open(H+'ton/huelle.json', 'w'))
    for i in ST:
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); r = lambda x: 20*np.log10(np.sqrt((filt(x[max(0, a-2000):b], [300, 3500], 'band')**2).mean())+1e-9); d = r(sprech.b*1.6)-r(alles-sprech.b*1.6)
        nx = [v for v in ST.values() if v > ST[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i:5s} {ST[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
    p = lambda x, a, b: round(20*np.log10(np.sqrt((x[int(a*BT*SR):int(b*BT*SR)]**2).mean())+1e-9), 1)
    print('Pegel eigene Fassung (dB):', {k: p(alles, a, b) for k, a, b in (('Aufbau', 2, 8), ('Aufbau Ende', 11, 14), ('Satz', E, D0), ('Bass 1', D0, D0+16), ('Bass 2', D0+16, D0+32), ('Bass 3', D0+32, A), ('Schlussschlag', A, A+1.5))}); print('Fassung mit freiem Platz, dort muss Stille sein:', p(ohne, E, A))
