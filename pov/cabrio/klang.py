"""Musik, Geräusche und Mischung für "Heute mal nicht springen". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: Pump-House mit Orgelbass zwischen den Schlägen, 155 Schläge/min, c-Moll, eigene Melodie im 3-3-2-Schritt. Einleitung: lässiges Cruisen (Zupfbass, Schnipser),
bei Mama bricht es ab und schleicht auf Zehenspitzen; der Finger drückt genau auf der Eins des Liedes aufs Radio. Dann ohne Pause: 2 Takte Satz + 12 Takte Bass, auf der nächsten Eins ein
Schlussschlag mit Hall: Papa schaltet das Radio aus. Im Lied spricht niemand, danach schimpfen die Eltern ohne Musik weiter, nur mit Geräuschen. Zwei Fassungen: mischung.wav = alles mit
eigener Musik; ohne-musik.wav = vom Satz bis zum Schlussschlag still, dort kann ein anderes Lied hinein.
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
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.15, 'n02': 1.12, 'n03': 1.15, 'n04': 1.15, 'm01': 1.05, 'm02': 1.15, 'm04': 1.12, 'p01': 1.18, 'p02': 1.12, 'p03': 1.12, 'p04': 1.18, 'k01': 1.32, 'k02': 1.10}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.6)/1.5; y = a+filt(a, 3500, 'high')*(.35 if i[0] == 'n' else .22)
    if i == 'm01': h = hall(y, .5, 6000, .03)*.10; h[:len(y)] += np.c_[y, y]; y = h     # ruft über den Hof
    sprech.add(y, b*BT, LAUT[i])
# ---------- eigene Instrumente
def tritt_():
    """Bassdrum: runder Bauch, spitzer Klick"""
    t = T(.32); f = 55+240*np.exp(-t/.007)+90*np.exp(-t/.030); y = np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.21)*3.6)*np.minimum(1, (.32-t)/.06)*np.exp(-t/.26); return y*.80+filt(np.tanh(y*5), [200, 1700], 'band')*.24+filt(r7.standard_normal(len(t))*np.exp(-t/.0018), 3000, 'high')*.36
def orgel(m, d, hell=1.):
    """Pumpbass: Orgelrohr mit hartem Anschlag und Unterton, sitzt zwischen den Schlägen"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.25*np.exp(-t/.006)); p = 2*np.pi*np.cumsum(f)/SR; y = np.sin(p)+.62*np.sin(2*p)*np.exp(-t/.12)+.40*np.sin(3*p)*np.exp(-t/.07)+.34*np.sin(4*p)*np.exp(-t/.05)*hell+.22*np.sin(6*p)*np.exp(-t/.03)*hell; k = filt(r7.standard_normal(n)*np.exp(-t/.0022), 1800, 'high')*.25
    return np.tanh((y*1.25+k)*1.5)*np.minimum(1, t/.002)*np.exp(-t/.21)*np.minimum(1, (d-t)/.018)*.82
def spielzeug(m, d=.5): t = T(d); f = m2f(m); return (np.sin(2*np.pi*f*t)+.50*np.sin(2*np.pi*f*3.01*t)*np.exp(-t/.05)+.28*np.sin(2*np.pi*f*6.2*t)*np.exp(-t/.018))*np.exp(-t/(d*.30))*np.minimum(1, t/.002)*.62+filt(r7.standard_normal(len(t))*np.exp(-t/.003), 2500, 'high')*.10
def pfiff(m, d, von=0.):
    """gepfiffene Stimme, rutscht von unten in den Ton"""
    n = int((d+.06)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.022))*(1+.010*np.sin(2*np.pi*6*t)*np.minimum(1, t/.12)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.10*np.sin(2*p)+filt(r7.standard_normal(n), [1800, 5200], 'band')*.07)*np.minimum(1, t/.012)*np.exp(-np.maximum(0, t-d*.8)/.035)*.62
def leit(m, d, von=0.):
    """Hauptstimme: fünf Sägezähne nebeneinander, kurzer Rutscher in den Ton"""
    n = int((d+.09)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.014)); x = sum(saw(f*k, n, q) for k, q in ((1, 0), (1.007, .3), (.993, .6), (1.013, .15), (.987, .8))); return svf(np.tanh(x/3), 1500+4800*np.exp(-t/.17), 1.3, 0)*np.minimum(1, t/.003)*np.exp(-np.maximum(0, t-d*.78)/.032)*.72
def stich(ms, d=.12): n = int((d+.05)*SR); t = np.arange(n)/SR; x = sum(saw(m2f(m)*k, n, .17*i) for i, m in enumerate(ms) for k in (1, 1.010)); return svf(x/len(ms), 900+4200*np.exp(-t/.045), 1.4, 0)*np.minimum(1, t/.003)*np.exp(-np.maximum(0, t-d*.7)/.02)*.7
def schnipp(): t = T(.09); return filt(rng.standard_normal(len(t)), [1500, 5200], 'band')*np.exp(-t/.010)*1.3+np.sin(2*np.pi*1900*t)*np.exp(-t/.007)*.5
def schnarre(g=1.): t = T(.14); return (filt(rng.standard_normal(len(t)), [1600, 9500], 'band')*np.exp(-t/.036)+np.sin(2*np.pi*np.cumsum(215+130*np.exp(-t/.009))/SR)*np.exp(-t/.040)*.8)*g
# ---------- Musik: Cm As Es G, Melodie im 3-3-2-Schritt (Schritt = Sechzehntel, Wert = Halbtöne über c)
G = 36; WURZ = [0, -4, 3, -5]; AKK = [(60, 63, 67), (60, 63, 68), (58, 63, 67), (59, 62, 67)]
def takte(*z): return {i*16+s: v for i, q in enumerate(z) for s, v in q.items()}
LIED = takte({0: 12, 3: 7, 6: 8, 8: 7, 11: 3, 14: 5}, {0: 12, 3: 8, 6: 10, 8: 8, 11: 3, 14: 7}, {0: 15, 3: 10, 6: 12, 8: 10, 11: 7, 14: 8}, {0: 14, 3: 11, 6: 7, 8: 11, 10: 14, 12: 17, 14: 14})
ZWEI = takte({0: 19, 2: 15, 3: 12, 6: 15, 8: 19, 10: 20, 11: 19, 14: 15}, {0: 20, 2: 15, 3: 12, 6: 15, 8: 20, 10: 22, 11: 20, 14: 15}, {0: 22, 2: 19, 3: 15, 6: 19, 8: 22, 10: 24, 11: 22, 14: 19}, {0: 23, 2: 19, 3: 14, 6: 19, 8: 23, 10: 19, 11: 17, 12: 14, 14: 11})
spur = lambda: {k: Spur(N) for k in ('kck', 'bss', 'prc', 'syn', 'fx')}
SZ, EI, FR = spur(), spur(), spur()          # SZ = Einleitung (beide Fassungen), EI = das durchlaufende Stück (nur eigene Fassung), FR = Schlussschlag der freien Fassung
kicks = []; KI, CL, OH, CH, RD, CR = tritt_(), clap(), blech(.080), blech(.016, 8800), blech(.16, 5600), blech(.5, 4200)
def lauf(a):
    """12 Takte am Stück: 4 Takte Melodie, 4 Takte mit Pfiff eine Oktave höher, 4 Takte zweite Melodie; im 4. und 8. Takt ein Wirbel"""
    for s in range(192):
        b = a+s/4; t = b*BT; s4, s16, tk = s % 4, s % 16, s//16; bar = tk % 4; w = WURZ[bar]; hell = tk >= 4; voll = tk >= 8; roll = tk in (3, 7, 11); L = ZWEI if voll else LIED; k = bar*16+s16; g0 = G+w+(12 if w < -3 else 0)
        if s4 == 0 and not (roll and s16 == 12): EI['kck'].add(KI, t); kicks.append(round(t, 4))
        if roll and s16 in (10, 14): EI['kck'].add(KI, t, .75)
        if s4 == 2: EI['bss'].add(orgel(g0, BT*.46), t, 1.05); EI['bss'].add(orgel(g0+12, BT*.30), t, .34); EI['prc'].add(OH, t, .36, .1)
        if s4 == 3 and s16 in (3, 7, 11, 15): EI['bss'].add(orgel(g0+(12 if s16 in (7, 15) else 0), BT*.21), t, .58)
        if s16 in (2, 6, 10, 14): EI['syn'].add(stich(AKK[bar]), t, .36, (-.35, .35)[(s//4) % 2])
        if s4 == 0 and (s//4) % 2: EI['prc'].add(CL, t, .66); EI['prc'].add(schnarre(), t, .20)
        EI['prc'].add(CH, t, (.05, .10, .12, .16)[s4], -.25)
        if hell and s4 in (2, 3): EI['prc'].add(RD, t, .05, .35)
        if k in L:
            m = G+24+L[k]; d = (.24 if s16 in (0, 3, 8, 11) else .15) if not voll else .13; x = leit(m, d, -2. if s16 in (0, 8) else 0.); EI['syn'].add(x, t, .52); EI['syn'].add(x, t+BT*.75, .11, .55); EI['syn'].add(x, t+BT*1.5, .055, -.55); EI['syn'].add(spielzeug(m+12, .4), t, .20, .2)
            if hell and not voll: EI['syn'].add(pfiff(m+12, d, -3.), t, .30, -.2)
            if voll: EI['syn'].add(leit(m-12, d), t, .26, -.3); EI['syn'].add(pfiff(m, d), t, .22, .3)
        if hell and s16 in (3, 6, 7, 11, 14): EI['prc'].add(trommel((294, 220, 330, 262)[s4], .045), t, .22, (-.5, .5)[s % 2])
        if roll and s16 % (2 if s16 < 8 else 1) == 0: EI['prc'].add(schnarre(), t, .15+.02*s16)
        if s16 == 0 and tk % 4 == 0: EI['fx'].add(hall(CR*(.5 if tk in (0, 8) else .4), 1.6, 9000), t, .9); EI['fx'].add(boom(1.0), t, .42 if tk in (0, 8) else .25)
    EI['fx'].add(anstieg(4*BT, 400, 11000), (a+28)*BT, .5); EI['fx'].add(anstieg(4*BT, 400, 12000), (a+44)*BT, .5)
def satz(a):
    """Zwei Takte vor dem Bass: der erste klingt wie aus dem kleinen Radio, im zweiten hüpft das Auto los"""
    klein = Spur(N)
    for s in range(16):
        t = (a+s/4)*BT; k = s
        if s % 4 == 0: klein.add(KI, t, .9); kicks.append(round(t, 4))
        if s % 4 == 2: klein.add(orgel(G+12, BT*.4), t, .8); klein.add(OH, t, .3)
        if k in LIED: klein.add(leit(G+24+LIED[k], .16), t, .7)
    x = np.stack([filt(klein.b[:, c], [420, 3600], 'band', 2) for c in (0, 1)], 1); EI['fx'].b[:len(x)] += np.tanh(x*2.2)*.42
    for s in range(16, 32):
        t = (a+s/4)*BT
        if s % 4 == 0 and s < 28: EI['kck'].add(KI, t, .92); kicks.append(round(t, 4)); EI['prc'].add(CL, t, .5)
        if s % 4 == 2: EI['bss'].add(orgel(G+7-12+12, BT*.42), t, .8)
        if s < 30 and s % (2 if s < 24 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.022*(s-16))
    for q, m in ((5, 71), (6, 74), (7, 79)): EI['syn'].add(leit(m, .14, -3.), (a+q)*BT, .55)
    EI['fx'].add(anstieg(4*BT, 300, 11000), (a+4)*BT, .62)
def cruisen(z):
    """Einleitung: halbes Tempo, Zupfbass, Schnipser auf 2 und 4, gepfiffenes Motiv; reißt ab, wenn Mama ruft"""
    BA = {0: 48, 3: 51, 4: 55, 6: 53, 8: 51, 11: 50, 12: 48, 14: 43}; ME = {4: 79, 6: 75, 7: 72, 10: 74, 12: 75, 20: 79, 22: 80, 23: 79, 26: 75, 34: 79, 36: 75, 38: 72, 40: 74}
    for s in range(0, int(z*4)):
        t = s/4*BT; q = s % 16
        if q % 2 == 0 and q//2*2 in BA and s % 2 == 0: SZ['bss'].add(zupf(BA[q]-12, .6), t, 1.5)
        if q in (4, 12): SZ['prc'].add(schnipp(), t, .75, .2); SZ['prc'].add(CL, t, .16)
        if q in (0, 6, 8): SZ['kck'].add(KI, t, .55); kicks.append(round(t, 4))
        SZ['prc'].add(CH, t, (.07, .04, .10, .05)[s % 4], -.25)
        if q == 0: [SZ['syn'].add(stich([m], .5), t, .16, p) for m, p in ((60, -.3), (63, 0), (67, .3))]
        if s in ME: SZ['syn'].add(pfiff(ME[s], .20, -2.), t, .34, .15)
def schleichen(a, z):
    """Zehenspitzen unter Mamas Ansage: Zupfer abwechselnd tief und hoch, Spielzeugklavier"""
    TI = [48, 55, 51, 55, 47, 55, 50, 55]
    for i in range(int((z-a))):
        t = (a+i)*BT; SZ['syn'].add(zupf(TI[i % 8]-(0 if i % 2 else 12)+12, .4), t, .95, -.1)
        if i % 2: SZ['syn'].add(spielzeug((72, 75, 74, 71)[(i//2) % 4], .4), t, .24, .25)
        if i % 4 == 3: SZ['prc'].add(schnipp(), t, .22, .3)
def anlassen(a, z):
    """Einsteigen: wieder Zupfbass, wird voller, bis zum Radioknopf"""
    for s in range(int((z-a)*4)):
        t = (a+s/4)*BT; q = s % 8; u = s/((z-a)*4)
        if q in (0, 3, 6): SZ['bss'].add(zupf((48, 51, 55)[(0, 3, 6).index(q)]-12, .5), t, 1.3)
        if q == 4: SZ['prc'].add(schnipp(), t, .6, .2)
        if q == 0: SZ['kck'].add(KI, t, .45+.2*u); kicks.append(round(t, 4))
        SZ['prc'].add(CH, t, (.05, .03, .08, .04)[s % 4]*(.7+u), -.25)
def schluss(S_, b, ms, d=2.6):
    """Schlussschlag auf der Eins: nur Grundton und Quinte, passt zu Dur und Moll"""
    x = np.zeros(int(.5*SR))
    for m in ms: y = leit(m, .24); x[:len(y)] += y[:len(x)]/2.6
    k = KI*1.1; x[:len(k)] += k; c = CR*.55; n = min(len(c), len(x)); x[:n] += c[:n]; h = hall(x, d, 7000, .01)*.55; h[:len(x)] += np.c_[x, x]; S_['fx'].add(h, b*BT, .95); S_['fx'].add(boom(1.4), b*BT, .6); kicks.append(round(b*BT, 4))
cruisen(M['ruf']-.1); schleichen(13, 22); anlassen(M['rein'], M['radio']+.9); satz(E); lauf(D0); schluss(EI, A, (48, 55, 60, 67, 72, 79, 84)); schluss(FR, A, (45, 57, 64, 69, 76, 81))
KURVE = [(0, 9000), (M['ruf']-.7, 14000), (M['ruf']-.05, 500), (M['ruf']+.5, 12000), (M['rein'], 9000), (M['radio'], 15000), (E-.2, 1200), (A-1, 18000), (P['ende'], 18000)]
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
# Einleitung: Brille klackt auf, Hupe, das Auto sackt ab, Liege knarzt, Abbruch, Tür, Zeigefinger, "Radio weg", Heiligenschein, Sprung ins Auto, Radioknopf
bw = wt('n01', 2)-.25; tw = wt('n02', 3); g_(pieps(1500, .16, -.6), bw-.45, .22); g_(klack(1.1), bw, .42); g_(glocke(100, .9), bw+.05, .30, .3); g_(hupe(), M['cabrio']+.05, .30, -.2); g_(rauschen(.55, 5200, 900, .7, .02, .5, 41), tw-.05, .34); g_(feder_(120, .5), tw+.10, .50); g_(himmel(), tw+.25, .14)
g_(knarzen(.34, 150), M['liege']+.15, .30, -.2); [g_(rauschen(.7, 6500, 7800, .5, .1, .5, 42+q), M['liege']+q*1.6, .10, .3) for q in range(2)]; g_(boom(.6), wt('n03', 3), .22)
g_(kratzer(), M['ruf']-.35, .50); g_(knarzen(.30, 230), M['ruf']-.05, .20, .2); [g_(rauschen(.12, 900, 2600, .9, .3, .4, 40+q), wt('m02', 2)+q*.5, .20, .2) for q in range(4)]; g_(boom(.7), wt('m02', 2)-.05, .32); g_(boom(.9), wt('p01', 1)-.05, .42); g_(stich((48, 51, 54), .3), wt('p01', 1)-.05, .22)
g_(himmel(), bis('k01')-.35, .24); g_(rauschen(.35, 400, 2600, .8, .3, .3, 51), M['rein']+.15, .42); g_(feder_(170, .5), M['rein']+1.15, .60); g_(quietsch(520, .20), M['rein']+1.45, .22); g_(watsche(.6), M['rein']+1.13, .25); g_(rauschen(.30, 500, 1800, .8, .4, .2, 52), M['radio']+.6, .24); g_(klack(1.5), E-.12, .60)
# Unter dem Lied (nur eigene Fassung): kleine Tupfer zur stummen Geschichte
[e_(feder_(150+22*(q % 4), .34), D0+q, .30, (-.3, .3)[q % 2]) for q in range(4)]; [e_(quietsch(480+90*q, .18), M['los']+q+.05, .40) for q in range(4)]; [e_(tapp(q), M['jagd']+q*.5, .55, (-.5, .5)[q % 2]) for q in range(8)]; e_(hupe(), M['jagd']+.5, .30); e_(hupe(), M['jagd']+.9, .30)
e_(pfiff(91, .34, -1.), M['polizei']+.05, .55, .2); e_(himmel(), M['seepferd']+.7, .34); e_(watsche(.8), M['gilt']+.05, .45); [e_(tapp(q), M['gilt']+1+q*.5, .30, (-.4, .4)[q % 2]) for q in range(6)]; e_(glocke(93, 1.0), M['hunger']+.1, .45); [e_(tapp(q), M['pierogi']+.75+q*.17, .50, (-.4, .4)[q % 2]) for q in range(20)]
[e_(knirsch(q+3), M['isst']+.3+q*.5, .45, -.2) for q in range(7)]; [e_(pieps(620+70*(q % 3), .20, .7), M['kita']+.3+q*.5, .30, (-.4, 0, .4)[q % 3]) for q in range(6)]; e_(knarzen(.30, 200), M['heim']-.1, .4); e_(boom(.8), M['heim'], .5); [e_(atem(.34, q % 2 == 0), M['heim']+.6+q*.8, .40, .3) for q in range(4)]; e_(himmel(), M['nie']+.05, .36); [e_(quietsch(420+60*q, .16), M['nie']+q+.05, .24) for q in range(4)]; e_(knarzen(.8, 120), M['hand']+.4, .45); e_(klack(1.4), A-.02, .7)
# Danach (beide Fassungen): Knopf, Radio herausgerissen, Auto weggeschoben, Paukenschlag bei jedem "weg", Heulen, Schmatzen
g_(klack(1.5), A+.02, .7); g_(boom(.8), M['gesagt']-.1, .25); g_(kratzer(.34), M['radioweg']+.15, .42, .2); [g_(pieps(1900-500*q, .07, -.7), M['radioweg']+.7+q*.18, .12, .3) for q in range(3)]
for i, k, g in (('p02', 1, .42), ('p03', 1, .42), ('p04', 1, .62)): g_(boom(.9), wt(i, k)-.03, g); g_(trommel(92, .20), wt(i, k)-.03, g*.9)
g_(rauschen(.9, 300, 900, .8, .5, .3, 54), M['autoweg']+.2, .34, -.2); [g_(quietsch(640+110*q, .15), M['autoweg']+.5+q*.55, .20, -.3+.3*q) for q in range(4)]; [g_(zupf(m, .4), M['essenweg']+.1+q*.5, .55) for q, m in enumerate((48, 47, 46, 45))]; g_(rauschen(.30, 600, 2600, .8, .4, .2, 55), wt('p04', 1), .30, .3)
g_(blasen(2.2, 26, 5), M['nein']+.3, .30); g_(rauschen(2.0, 1500, 2600, .5, .3, .5, 56), M['nein']+.3, .10); [g_(leit(m, .30 if q < 2 else .8, .6), bis('k02')+.15+q*.75, .20) for q, m in enumerate((55, 54, 53))]; [g_(knirsch(q+11), M['mampf']+.6+q*.62, .42, -.1) for q in range(4)]; g_(glocke(96, 1.2), M['mampf']+1.75, .34, .2)
# ---------- Chor (nur eigene Fassung)
TON = {'h01': [(0, 60), (.25, 63), (.5, 67), (.62, 65), (.80, 60)]}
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
    print('Pegel eigene Fassung (dB):', {k: p(alles, a, b) for k, a, b in (('Cruisen', 0, 11), ('Mama', 13, 22), ('Einsteigen', 25, E), ('Satz', E, D0), ('Bass 1', D0, D0+16), ('Bass 2', D0+16, D0+32), ('Bass 3', D0+32, A), ('Schlussschlag', A, A+1.5), ('Schimpfen', A+2.3, P['ende']-3), ('Ende', P['ende']-3, P['ende']))}); print('Fassung mit freiem Platz, dort muss Stille sein:', p(ohne, E, A))
