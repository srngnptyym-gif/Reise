"""Musik, Geräusche und Mischung für "Nix springen im Freibad". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: Hands-Up mit Steeldrum, 155 Schläge/min, e-Moll (Em G D C), rollender Sägezahnbass auf den drei Sechzehnteln zwischen den Schlägen, gezackte Akkorde, eigene Melodie. Einleitung:
Liegestuhl-Calypso (Zupfbass, Steeldrum, Schnipser), bei Mama bricht es ab und schleicht auf Zehenspitzen; der Finger drückt genau auf der Eins des Liedes auf die Musikbox. Dann ohne Pause:
2 Takte Satz + 12 Takte Bass, auf der nächsten Eins ein Schlussschlag mit Hall: Mama drückt aus. Im Lied spricht niemand, danach wird ohne Musik weitergeschimpft, nur mit Geräuschen. Zwei
Fassungen: mischung.wav = alles mit eigener Musik; ohne-musik.wav = vom Satz bis zum Schlussschlag still, dort kann ein anderes Lied hinein.
Der Film lässt die ersten P['vor'] Bilder weg: Darum fehlt den fertigen Tondateien vorn dieselbe Zeit.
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
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.15, 'n02': 1.12, 'n03': 1.15, 'm01': 1.05, 'm02': 1.15, 'm03': 1.14, 'm04': 1.14, 'p01': 1.18, 'p02': 1.18, 'p03': 1.18, 'p04': 1.12, 'k01': 1.32, 'k02': 1.22}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.6)/1.5; y = a+filt(a, 3500, 'high')*(.35 if i[0] == 'n' else .22)
    if i == 'm01': h = hall(y, .5, 6000, .03)*.10; h[:len(y)] += np.c_[y, y]; y = h     # ruft über die Liegewiese
    sprech.add(y, b*BT, LAUT[i])
# ---------- eigene Instrumente
def tritt_():
    """Bassdrum: runder Bauch, spitzer Klick"""
    t = T(.32); f = 55+240*np.exp(-t/.007)+90*np.exp(-t/.030); y = np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.21)*3.6)*np.minimum(1, (.32-t)/.06)*np.exp(-t/.26); return y*.80+filt(np.tanh(y*5), [200, 1700], 'band')*.24+filt(r7.standard_normal(len(t))*np.exp(-t/.0018), 3000, 'high')*.36
def roller(m, d, auf=1.):
    """Rollbass: zwei Sägezähne und ein Sinus darunter, Filter schnappt bei jedem Anschlag kurz auf"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*np.ones(n); x = saw(f, n)+.7*saw(f*1.006, n, .4)+1.1*np.sin(2*np.pi*np.cumsum(f)/SR); return np.tanh(svf(np.tanh(x*.8), 260+2300*auf*np.exp(-t/.040), 1.5, 0)*1.5)*np.minimum(1, t/.002)*np.exp(-t/.24)*np.minimum(1, (d-t)/.012)*.80
def steel(m, d=.9):
    """Steeldrum: Grundton, der kurz nachschwingt, Oktave und Duodezime etwas verstimmt, weicher Schlägel"""
    t = T(d); f = m2f(m)*(1+.010*np.exp(-t/.025)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)*np.exp(-t/(d*.34))+.62*np.sin(2.003*p)*np.exp(-t/(d*.22))*(1+.25*np.sin(2*np.pi*7*t))+.34*np.sin(3.01*p)*np.exp(-t/.09)+.16*np.sin(4.98*p)*np.exp(-t/.035))*np.minimum(1, t/.0025)*.60+filt(r7.standard_normal(len(t))*np.exp(-t/.004), [900, 4200], 'band')*.16
def pfiff(m, d, von=0.):
    """gepfiffene Stimme, rutscht von unten in den Ton"""
    n = int((d+.06)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.022))*(1+.010*np.sin(2*np.pi*6*t)*np.minimum(1, t/.12)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.10*np.sin(2*p)+filt(r7.standard_normal(n), [1800, 5200], 'band')*.07)*np.minimum(1, t/.012)*np.exp(-np.maximum(0, t-d*.8)/.035)*.62
def leit(m, d, von=0.):
    """Hauptstimme: fünf Sägezähne nebeneinander, kurzer Rutscher in den Ton"""
    n = int((d+.09)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.014)); x = sum(saw(f*k, n, q) for k, q in ((1, 0), (1.007, .3), (.993, .6), (1.013, .15), (.987, .8))); return svf(np.tanh(x/3), 1500+4800*np.exp(-t/.17), 1.3, 0)*np.minimum(1, t/.003)*np.exp(-np.maximum(0, t-d*.78)/.032)*.72
def stich(ms, d=.12): n = int((d+.05)*SR); t = np.arange(n)/SR; x = sum(saw(m2f(m)*k, n, .17*i) for i, m in enumerate(ms) for k in (1, 1.010)); return svf(x/len(ms), 900+4200*np.exp(-t/.045), 1.4, 0)*np.minimum(1, t/.003)*np.exp(-np.maximum(0, t-d*.7)/.02)*.7
def schnipp(): t = T(.09); return filt(rng.standard_normal(len(t)), [1500, 5200], 'band')*np.exp(-t/.010)*1.3+np.sin(2*np.pi*1900*t)*np.exp(-t/.007)*.5
def schnarre(g=1.): t = T(.14); return (filt(rng.standard_normal(len(t)), [1600, 9500], 'band')*np.exp(-t/.036)+np.sin(2*np.pi*np.cumsum(215+130*np.exp(-t/.009))/SR)*np.exp(-t/.040)*.8)*g
# ---------- Musik: Em G D C, eigene Melodie (Schritt = Sechzehntel, Wert = Halbtöne über e)
G = 40; WURZ = [0, 3, -2, -4]; AKK = [(59, 64, 67), (59, 62, 67), (57, 62, 66), (60, 64, 67)]
def takte(*z): return {i*16+s: v for i, q in enumerate(z) for s, v in q.items()}
LIED = takte({0: 12, 2: 7, 4: 10, 6: 12, 9: 7, 12: 3, 14: 7}, {0: 10, 2: 7, 4: 10, 6: 15, 9: 14, 12: 10, 14: 7}, {0: 14, 2: 10, 4: 12, 6: 14, 9: 10, 12: 5, 14: 10}, {0: 12, 2: 8, 4: 12, 6: 15, 9: 14, 12: 12, 14: 10})
ZWEI = takte({0: 19, 2: 19, 3: 15, 5: 12, 6: 15, 8: 19, 10: 22, 12: 19, 14: 15}, {0: 22, 2: 22, 3: 19, 5: 15, 6: 19, 8: 22, 10: 19, 12: 15, 14: 14}, {0: 17, 2: 17, 3: 14, 5: 10, 6: 14, 8: 17, 10: 22, 12: 21, 14: 17}, {0: 15, 2: 15, 3: 12, 5: 8, 6: 12, 8: 15, 10: 19, 12: 17, 13: 15, 14: 14, 15: 12})
spur = lambda: {k: Spur(N) for k in ('kck', 'bss', 'prc', 'syn', 'fx')}
SZ, EI, FR = spur(), spur(), spur()          # SZ = Einleitung (beide Fassungen), EI = das durchlaufende Stück (nur eigene Fassung), FR = Schlussschlag der freien Fassung
kicks = []; KI, CL, OH, CH, RD, CR = tritt_(), clap(), blech(.080), blech(.016, 8800), blech(.16, 5600), blech(.5, 4200)
def lauf(a):
    """12 Takte am Stück: 4 Takte Melodie mit Steeldrum, 4 Takte eine Oktave höher mit Pfiff, 4 Takte zweite Melodie; im 4., 8. und 12. Takt ein Wirbel"""
    for s in range(192):
        b = a+s/4; t = b*BT; s4, s16, tk = s % 4, s % 16, s//16; bar = tk % 4; w = WURZ[bar]; hell = tk >= 4; voll = tk >= 8; roll = tk in (3, 7, 11); L = ZWEI if voll else LIED; k = bar*16+s16; g0 = G+w
        if s4 == 0 and not (roll and s16 == 12): EI['kck'].add(KI, t); kicks.append(round(t, 4))
        if roll and s16 in (10, 14): EI['kck'].add(KI, t, .75)
        if s4: EI['bss'].add(roller(g0+(12 if s4 == 2 else 0), BT*.235, (.6, 1., .75)[s4-1]), t, (.78, .98, .84)[s4-1]); EI['bss'].add(np.sin(2*np.pi*m2f(g0)*T(BT*.22))*np.exp(-T(BT*.22)/.09), t, .30)
        if s4 == 2: EI['prc'].add(OH, t, .38, .1)
        if s16 in (2, 5, 8, 10, 13) if voll else s4 == 2: EI['syn'].add(stich(AKK[bar], .13), t, .40, (-.35, .35)[(s//2) % 2]); EI['syn'].add(stich([m+12 for m in AKK[bar]], .10), t, .17 if hell else .08, (.35, -.35)[(s//2) % 2])
        if s4 == 0 and (s//4) % 2: EI['prc'].add(CL, t, .68); EI['prc'].add(schnarre(), t, .20)
        EI['prc'].add(CH, t, (.05, .10, .12, .14)[s4], -.25)
        if hell and s4 in (2, 3): EI['prc'].add(RD, t, .05, .35)
        if k in L:
            m = G+24+L[k]; d = .20 if s16 in (6, 9) and not voll else .13; x = leit(m, d, -2. if s16 in (0, 6) else 0.); EI['syn'].add(x, t, .44 if not voll else .52); EI['syn'].add(x, t+BT*.75, .11, .55); EI['syn'].add(x, t+BT*1.5, .055, -.55); EI['syn'].add(steel(m+(0 if voll else 12), .7), t, .50 if not voll else .34, .18)
            if hell and not voll: EI['syn'].add(pfiff(m+12, d, -3.), t, .26, -.2); EI['syn'].add(steel(m+12+(3 if (L[k]+3) % 12 in (0, 2, 3, 5, 7, 8, 10) else 4), .5), t, .20, -.3)
            if voll: EI['syn'].add(leit(m-12, d), t, .26, -.3); EI['syn'].add(steel(m+12, .4), t, .16, .35)
        if hell and s16 in (0, 3, 6, 10, 12, 14): EI['prc'].add(trommel((330, 247, 392, 294)[(s16//3) % 4], .045), t, .20, (-.5, .5)[s % 2])
        if roll and s16 % (2 if s16 < 8 else 1) == 0: EI['prc'].add(schnarre(), t, .15+.02*s16)
        if s16 == 0 and tk % 4 == 0: EI['fx'].add(hall(CR*(.5 if tk in (0, 8) else .4), 1.6, 9000), t, .9); EI['fx'].add(boom(1.0), t, .42 if tk in (0, 8) else .25)
    EI['fx'].add(anstieg(4*BT, 400, 11000), (a+28)*BT, .5); EI['fx'].add(anstieg(4*BT, 400, 12000), (a+44)*BT, .5)
def satz(a):
    """Zwei Takte vor dem Bass: der erste klingt wie aus der kleinen Musikbox, im zweiten hüpft Kuba los"""
    klein = Spur(N)
    for s in range(16):
        t = (a+s/4)*BT
        if s % 4 == 0: klein.add(KI, t, .9); kicks.append(round(t, 4))
        if s % 4: klein.add(roller(G+12, BT*.23), t, .7)
        if s % 4 == 2: klein.add(OH, t, .3); klein.add(stich(AKK[0]), t, .4)
        if s in LIED: klein.add(steel(G+24+LIED[s], .6), t, .75); klein.add(leit(G+24+LIED[s], .14), t, .35)
    x = np.stack([filt(klein.b[:, c], [420, 3600], 'band', 2) for c in (0, 1)], 1); EI['fx'].b[:len(x)] += np.tanh(x*2.2)*.42
    for s in range(16, 32):
        t = (a+s/4)*BT
        if s % 4 == 0 and s < 28: EI['kck'].add(KI, t, .92); kicks.append(round(t, 4)); EI['prc'].add(CL, t, .5)
        if s % 4: EI['bss'].add(roller(G+7, BT*.23, .4+.04*(s-16)), t, .72)
        if s % 4 == 2: EI['syn'].add(stich((59, 63, 66), .14), t, .30+.015*(s-16))
        if s < 30 and s % (2 if s < 24 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.022*(s-16))
    for q, m in ((5, 75), (6, 78), (7, 83)): EI['syn'].add(leit(m, .14, -3.), (a+q)*BT, .50); EI['syn'].add(steel(m, .6), (a+q)*BT, .5)
    EI['fx'].add(anstieg(4*BT, 300, 11000), (a+4)*BT, .62)
def liegestuhl(z):
    """Einleitung: halbes Tempo, Zupfbass, Schnipser auf 2 und 4, Steeldrum in Terzen; reißt ab, wenn Mama ruft"""
    BA = {0: 40, 3: 47, 6: 52, 8: 43, 11: 50, 14: 47}; ME = {2: (76, 79), 4: (79, 83), 7: (76, 79), 10: (74, 78), 12: (71, 74), 18: (76, 79), 20: (79, 83), 22: (83, 86), 25: (81, 84), 28: (79, 83), 34: (76, 79), 36: (79, 83), 39: (76, 79), 41: (74, 78)}
    for s in range(0, int(z*4)):
        t = s/4*BT; q = s % 16
        if q in BA: SZ['bss'].add(zupf(BA[q], .6), t, 1.4)
        if q in (4, 12): SZ['prc'].add(schnipp(), t, .75, .2); SZ['prc'].add(CL, t, .16)
        if q in (0, 6, 8): SZ['kck'].add(KI, t, .55); kicks.append(round(t, 4))
        SZ['prc'].add(CH, t, (.07, .04, .10, .05)[s % 4], -.25)
        if s in ME: [SZ['syn'].add(steel(m, .9), t, g, p) for m, g, p in zip(ME[s], (.50, .34), (-.2, .25))]
def schleichen(a, z):
    """Zehenspitzen unter Mamas Ansage: Zupfer abwechselnd tief und hoch, einzelne Steeldrum-Tropfen"""
    TI = [52, 59, 55, 59, 51, 59, 54, 59]
    for i in range(int((z-a))):
        t = (a+i)*BT; SZ['syn'].add(zupf(TI[i % 8]-(0 if i % 2 else 12)+12, .4), t, .95, -.1)
        if i % 2: SZ['syn'].add(steel((76, 79, 78, 75)[(i//2) % 4], .6), t, .26, .25)
        if i % 4 == 3: SZ['prc'].add(schnipp(), t, .22, .3)
def zurbox(a, z):
    """Zur Musikbox: wieder Zupfbass, wird voller, bis zum Knopf"""
    for s in range(int((z-a)*4)):
        t = (a+s/4)*BT; q = s % 8; u = s/((z-a)*4)
        if q in (0, 3, 6): SZ['bss'].add(zupf((40, 43, 47)[(0, 3, 6).index(q)], .5), t, 1.3)
        if q == 4: SZ['prc'].add(schnipp(), t, .6, .2)
        if q == 0: SZ['kck'].add(KI, t, .45+.2*u); kicks.append(round(t, 4))
        SZ['prc'].add(CH, t, (.05, .03, .08, .04)[s % 4]*(.7+u), -.25)
def schluss(S_, b, ms, d=2.6):
    """Schlussschlag auf der Eins: nur Grundton und Quinte, passt zu Dur und Moll"""
    x = np.zeros(int(.5*SR))
    for m in ms: y = leit(m, .24); x[:len(y)] += y[:len(x)]/2.6
    k = KI*1.1; x[:len(k)] += k; c = CR*.55; n = min(len(c), len(x)); x[:n] += c[:n]; h = hall(x, d, 7000, .01)*.55; h[:len(x)] += np.c_[x, x]; S_['fx'].add(h, b*BT, .95); S_['fx'].add(boom(1.4), b*BT, .6); kicks.append(round(b*BT, 4))
liegestuhl(M['ruf']-.1); schleichen(13, 22); zurbox(M['schleich'], M['box']+1.9); satz(E); lauf(D0); schluss(EI, A, (52, 59, 64, 71, 76, 83, 88)); schluss(FR, A, (45, 57, 64, 69, 76, 81))
KURVE = [(0, 9000), (M['ruf']-.7, 14000), (M['ruf']-.05, 500), (M['ruf']+.5, 12000), (M['schleich'], 9000), (M['box'], 15000), (E-.2, 1200), (A-1, 18000), (P['ende'], 18000)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche: g_ in beiden Fassungen (nur vor dem Lied), e_ nur in der eigenen Fassung
ger, gei = Spur(N), Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan); e_ = lambda x, b, g=1., pan=0.: gei.add(x, b*BT, g, pan)
def pieps(f, d=.20, auf_=.5): t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1+auf_*np.sin(np.pi*t/d)+.05*np.sin(2*np.pi*22*t)))/SR)*np.sin(np.pi*t/d)**.5*.5
def quietsch(f=900, d=.22): t = T(d); return filt(puls(f*(1+.35*np.sin(np.pi*t/d)), len(t), .3), [700, 4500], 'band')*np.sin(np.pi*t/d)**.6*.6
def hupe(f=330, d=.16): n = int(d*SR); t = np.arange(n)/SR; x = saw(m2f(65)*np.ones(n), n)+saw(m2f(69)*np.ones(n), n, .4); return svf(np.tanh(x*1.6), np.full(n, 1900.), 1.6, 0)*np.minimum(1, t/.01)*np.minimum(1, (d-t)/.02)*.5
def watsche(g=1.): t = T(.20); return (filt(rng.standard_normal(len(t)), [700, 6500], 'band')*np.exp(-t/.018)*1.4+np.sin(2*np.pi*np.cumsum(150+200*np.exp(-t/.01))/SR)*np.exp(-t/.05))*g
def tapp(q): t = T(.06); return np.sin(2*np.pi*np.cumsum((520, 640)[q % 2]*(1+.8*np.exp(-t/.006)))/SR)*np.exp(-t/.013)*.7+filt(rng.standard_normal(len(t))*np.exp(-t/.004), 2500, 'high')*.25
def feder_(f=190, d=.42, g=1.): t = T(d); w = f*(1+.55*np.exp(-t/.05))*(1+.16*np.sin(2*np.pi*17*t)*np.exp(-t/.18)); return (np.sin(2*np.pi*np.cumsum(w)/SR)+.5*np.sin(2*np.pi*np.cumsum(w*2.02)/SR))*np.exp(-t/.13)*np.minimum(1, t/.004)*.6*g
def himmel(): y = np.zeros(int(1.6*SR)); [y.__iadd__(0) for _ in ()]; ms = (72, 76, 79, 84, 88, 91, 96); [y[int(i*.045*SR):int(i*.045*SR)+len(q)].__iadd__(q[:len(y)-int(i*.045*SR)]) for i, m in enumerate(ms) for q in (glocke(m, 1.0)*.42,)]; return y
def kratzer(d=.30): t = T(d); return filt(rng.standard_normal(len(t)), [700, 5200], 'band')*np.abs(np.sin(2*np.pi*7*t*(1+.6*t/d)))*np.exp(-t/.16)*1.1+puls(260*np.exp(-t/.10)+80, len(t), .4)*np.exp(-t/.07)*.35
def plansch(d=.45, g=1., s=1):
    """Wasserklatscher: dunkler Aufschlag, helle Gischt, die langsam zufällt, und ein paar Blasen"""
    q = np.random.default_rng(s); t = T(d); x = q.standard_normal(len(t)); y = filt(x, [260, 1500], 'band')*np.exp(-t/(d*.16))*1.3+filt(x, [1500, 8500], 'band')*np.exp(-t/(d*.34))*np.minimum(1, t/.012)*.62+np.sin(2*np.pi*np.cumsum(70+130*np.exp(-t/.03))/SR)*np.exp(-t/(d*.18))*.8
    for i in range(int(4+d*8)): p = int(q.uniform(.12, .8)*len(t)); z = blase(q.uniform(420, 1100), .06)*q.uniform(.15, .35); m = min(len(z), len(y)-p); y[p:p+m] += z[:m]
    return np.tanh(y*1.1)*g*.8
def trillern(d=.6): t = T(d); f = 2750+90*np.sign(np.sin(2*np.pi*31*t))+40*np.minimum(1, t/.03); return (np.sin(2*np.pi*np.cumsum(f)/SR)*(.62+.38*np.sin(2*np.pi*31*t))+filt(rng.standard_normal(len(t)), [2200, 6500], 'band')*.22)*np.minimum(1, t/.012)*np.minimum(1, (d-t)/.03)*.5
def rutsch(a, b, d): """Lotosflöte: rutscht von Ton a nach Ton b"""; t = T(d); u = (t/d)**1.15; f = m2f(a+(b-a)*u)*(1+.012*np.sin(2*np.pi*6.5*t)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.12*np.sin(2*p)+filt(rng.standard_normal(len(t)), [1500, 5000], 'band')*.05)*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.04)*.5
def luftraus(d=1.2):
    """Luft entweicht aus dem Schwimmring: Zischen und ein Quietschen, das immer tiefer wird"""
    t = T(d); u = t/d; f = 1150*np.exp(-1.25*u)*(1+.07*np.sin(2*np.pi*(26-12*u)*t)); return (filt(rng.standard_normal(len(t)), 3200, 'high')*.34+filt(puls(f, len(t), .3), [500, 5000], 'band')*.42)*np.minimum(1, t/.03)*(1-u)**.6
def abfluss(d=2.2):
    """Becken läuft leer: Gurgeln, das nach oben schlürft"""
    y = rauschen(d, 260, 1500, .7, .1, .3, 77)*1.1; z = blasen(d, int(d*17), 9, 180, 620); m = min(len(y), len(z)); y = y[:m]+z[:m]*.8; return y
def beifall(d=1.3): y = np.zeros(int((d+.1)*SR)); q = np.random.default_rng(31); [y[p:p+len(k)].__iadd__(k*q.uniform(.15, .5)) for p in (q.uniform(0, d, 46)*SR).astype(int) for k in (CL[:min(len(CL), len(y)-p)],)]; return y*np.sin(np.pi*np.minimum(1, np.arange(len(y))/len(y)*1.05))**.5
schritt = lambda a, z: [a+.4+.8*q for q in range(int((z-a)/.8))]
# Einleitung: Brille klackt auf, Wasser plätschert, die Liegen klappern auf, Abbruch, Zeigefinger, "Pommes weg", Heiligenschein, Zehenspitzen, Knopf
bw = wt('n01', 2)-.25; lw = wt('n02', 5)-.35; g_(pieps(1500, .16, -.6), bw-.45, .22); g_(klack(1.1), bw, .42); g_(glocke(100, .9), bw+.05, .30, .3); g_(plansch(.5, .5, 3), 1.1, .16, -.5); g_(plansch(.4, .5, 4), 7.6, .12, .5)
g_(knarzen(.34, 150), M['liegen']+.15, .30, -.2); g_(rauschen(.9, 700, 3800, .7, .4, .4, 41), lw-.05, .26); [g_(klack(.9), lw+.12*q, .10+.012*q, -.5+q/7) for q in range(14)]; g_(boom(.6), wt('n02', 5), .24)
g_(kratzer(), M['ruf']-.35, .50); g_(boom(.6), M['ruf']+.05, .25); [g_(rauschen(.12, 900, 2600, .9, .3, .4, 40+q), wt('m02', 2)+q*.5, .20, .2) for q in range(4)]; g_(boom(.7), wt('m02', 2)-.05, .32); g_(boom(.9), wt('p01', 1)-.05, .42); g_(stich((52, 55, 58), .3), wt('p01', 1)-.05, .22)
g_(himmel(), bis('k01')-.35, .24); [g_(tapp(q), b, .30, .2) for q, b in enumerate(schritt(M['schleich'], M['box']))]; g_(quietsch(620, .12), M['schleich']+1.25, .12, -.2); g_(rauschen(.30, 500, 1800, .8, .4, .2, 52), M['box']+.9, .24); g_(klack(1.5), E-.12, .60)
# Unter dem Lied (nur eigene Fassung): kleine Tupfer zur stummen Geschichte
[e_(feder_(150+22*(q % 4), .34), M['los']+q, .22, (-.3, .3)[q % 2]) for q in range(4)]; [e_(plansch(.40, 1., 10+q), D0+1+q, .50 if q == 0 else .26, (-.3, .3)[q % 2]) for q in range(7)]; [e_(tapp(q), M['jagd']+q*.5, .55, (-.5, .5)[q % 2]) for q in range(8)]
e_(trillern(.50), M['pfiff']+.05, .62, .2); e_(boom(.7), M['pfiff']+1.5, .3); e_(blase(900, .10), M['okay']+.1, .5); e_(rutsch(64, 88, 1.35*BT), M['turm']+.05, .40); [e_(klack(1.), M['oben']+.1+q*.5, .28, (-.4, .4)[q % 2]) for q in range(7)]; e_(rutsch(95, 62, 3.7*BT), M['flug']+.05, .46)
e_(plansch(1.5, 1., 21), M['platsch']+.55, 1.0); e_(boom(1.2), M['platsch']+.55, .55); e_(rauschen(1.0, 500, 2400, .7, .5, .3, 57), M['platsch']+2.0, .40); e_(abfluss(1.3), M['leer'], .45); [e_(quietsch(420+60*q, .16), M['leer']+1.05+q*.5, .20, (-.5, .5)[q % 2]) for q in range(5)]
[e_(glocke(m, .9), M['omas']+.35+q*.45, .34, -.4+.4*q) for q, m in enumerate((88, 91, 95))]; e_(beifall(), M['omas']+1.6, .45); e_(boom(.8), M['platz']+.3, .42); [e_(knirsch(q+3), M['platz']+.5+q*.5, .34, .3) for q in range(6)]; e_(himmel(), M['regen']+.1, .34); [e_(blase(700+160*(q % 3), .08), M['regen']+.6+q*.45, .34, (-.4, 0, .4)[q % 3]) for q in range(7)]; e_(knarzen(.6, 120), M['hand']+.4, .30); e_(klack(1.4), A-.02, .7)
# Danach (beide Fassungen): Knopf, Fernglas, Pommes weg, Ente weg (Luft geht raus), leere Liege, Papa auf dem Zehner, Sprung, Welle, wieder leer
g_(klack(1.5), A+.02, .7); g_(klack(.9), M['gesehen']+.6, .30); g_(rauschen(.25, 1200, 500, .8, .3, .3, 53), M['gesehen']+.6, .20); g_(boom(.9), wt('m03', 1)-.03, .38)
for i, k, g in (('p02', 1, .46), ('p03', 1, .50)): g_(boom(.9), wt(i, k)-.03, g); g_(trommel(92, .20), wt(i, k)-.03, g*.9)
g_(rauschen(.28, 600, 2600, .8, .4, .2, 55), M['pommesweg']+.05, .32, .3); g_(knirsch(4), M['pommesweg']+.25, .24, .3); g_(quietsch(760, .16), M['enteweg']+.05, .34, .2); g_(luftraus(1.05), M['enteweg']+1.75, .36, .25); [g_(rauschen(1.6, 500, 900, .5, .4, .5, 58+q), M['wo']+.2+2.4*q, .12) for q in range(2)]; g_(glocke(88, 1.4), M['wo']+4.6, .16, .3)
[g_(pfiff(m, d, -2.), M['gucken']+b, .20, .2) for b, m, d in ((.15, 88, .12), (.65, 91, .12), (2.15, 90, .26))]; g_(glocke(100, 1.0), wt('p04', 2)+1.55, .22, .3); g_(kratzer(.24), M['janusz']-.20, .40); g_(boom(1.0), wt('m04', 1)-.05, .50); g_(rutsch(90, 55, 2.9*BT), M['sprung']+.05, .52)
g_(plansch(1.9, 1., 23), M['platsch2']+.35, 1.0); g_(boom(1.5), M['platsch2']+.35, .62); g_(rauschen(.9, 500, 2400, .7, .5, .3, 57), M['platsch2']+.9, .40); g_(abfluss(1.25), M['leer2'], .50); [g_(quietsch(430+70*q, .16), M['leer2']+.9+q*1.0, .16, (-.5, .5)[q % 2]) for q in range(3)]; [g_(steel(m, 1.1), M['leer2']+2.2+q*.33, .42, .1) for q, m in enumerate((76, 79, 83, 88))]
# ---------- Chor (nur eigene Fassung)
TON = {'h01': [(0, 64), (.25, 67), (.5, 71), (.62, 69), (.80, 64)]}
for i, b in [(c[1], c[0]) for c in P['chor']]:
    a = laden(i); a = a/rms(a)*.2; d = len(a)/SR; z = vocoder(a, TON[i], d)*.70; k = min(len(a), len(z)); z[:k] += np.tanh(a[:k]*2.6)*.62; h = hall(z, .5, 6000)*.25; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, 1.15)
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
SZM, EIM, FRM = band(SZ, True), band(EI, False), band(FR, False)
# Auf der Eins des Liedes wird alles davor weich geschlossen (kein Rest unter dem fremden Lied)
z = np.arange(N+SR*4)/SR/BT; frei = np.ones(N+SR*4); frei[(z >= E) & (z < A)] = 0; frei = np.where((z >= E-.06) & (z < E), np.minimum(frei, (E-z)/.06), frei)
gm = filt(ger.b, [350, 3800], 'band', 1); zu_ = np.where(z < E, np.minimum(1, np.maximum(0, E-z)/.06), 0)[:, None]; fxs = (ger.b-gm*(.70*sp)[:, None])*(1-.30*sp)[:, None]
alles = SZM*zu_*.95+EIM+fxs*.75*np.where((z < E) | (z >= A-.01), 1, np.maximum(0, 1-(z-E)*2))[:, None]+gei.b*.7+sprech.b*1.6+chor.b*.80; ohne = (SZM*zu_*1.02+FRM*1.02+fxs*.78+sprech.b*1.6)*frei[:, None]
VS = round(P['vor']/30*SR)      # so viel fehlt dem Film vorn
aus_ = np.minimum(1, np.maximum(0, END-np.arange(N)/SR)/.12)[:, None]
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda q: fertig((q[0][:N]*aus_)[VS:], H+'ton/'+q[1], q[2]), ((alles, 'mischung.wav', -12.), (ohne, 'ohne-musik.wav', -14.), (SZM*zu_*.95+EIM+chor.b*.8, 'nur-musik.wav', -12.))))
    json.dump({'kicks': sorted(set(kicks)), 'dauer': {k: round(v[1], 3) for k, v in st.items()}}, open(H+'ton/huelle.json', 'w'))
    for i in ST:
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); r = lambda x: 20*np.log10(np.sqrt((filt(x[max(0, a-2000):b], [300, 3500], 'band')**2).mean())+1e-9); d = r(sprech.b*1.6)-r(alles-sprech.b*1.6)
        nx = [v for v in ST.values() if v > ST[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i:5s} {ST[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
    p = lambda x, a, b: round(20*np.log10(np.sqrt((x[int(a*BT*SR):int(b*BT*SR)]**2).mean())+1e-9), 1)
    print('Pegel eigene Fassung (dB):', {k: p(alles, a, b) for k, a, b in (('Liegestuhl', 0, 10), ('Mama', 13, 22), ('Zur Box', 25, E), ('Satz', E, D0), ('Bass 1', D0, D0+16), ('Bass 2', D0+16, D0+32), ('Bass 3', D0+32, A), ('Schlussschlag', A, A+1.5), ('Schimpfen', A+2.3, P['ende']-3), ('Ende', P['ende']-3, P['ende']))}); print('Fassung mit freiem Platz, dort muss Stille sein:', p(ohne, E, A))
