"""Musik, Geräusche und Mischung für "Nix springen auf der Hochzeit". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: Disco-Polo-Hardbass, 155 Schläge/min, fis-Moll (Fism D A E, notiert in g), Pumpbass abwechselnd auf Grundton und Quinte zwischen den Schlägen, Doppelklatscher, Schellenreif; Akkordeon und Leitstimme spielen die eigene Melodie.
Einleitung: Hochzeitsmarsch (Wagner, 1850, gemeinfrei) auf einer kleinen Orgel im halben Tempo, die eiert (du bist drauf); bei Mama bricht er ab und schleicht als Zupfer weiter; Oma dreht genau auf der Eins des Liedes auf.
Dann ohne Pause: 2 Takte Satz + 12 Takte Bass, auf der nächsten Eins ein Schlussschlag mit Hall: Papa zieht den Stecker. Im Lied spricht niemand, danach wird ohne Musik weitergeschimpft, nur mit Geräuschen; zum Schluss eiert der Marsch noch einmal.
Zwei Fassungen: mischung.wav = alles mit eigener Musik; ohne-musik.wav = vom Satz bis zum Schlussschlag still, dort kann ein anderes Lied hinein. Der Film lässt die ersten P['vor'] Bilder weg.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/nur-musik.wav, ton/huelle.json (Schläge und Mundbewegung je Satz)"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H+'../stil'); import toene; from toene import *
TR = -1; m2f = toene.m2f = lambda m: 440*2**((m+TR-69)/12)          # alles einen Halbton tiefer als notiert: klingt in fis-Moll (g-Moll hat schon Film 2)
P = json.load(open(H+'ablauf.json')); M = P['marken']; ST = P['stimme']; SAT = json.load(open(H+'ton/satz.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR); r7 = np.random.default_rng(7)
E, D0, A = (int(M[k]) for k in ('satz', 'drop', 'schluss'))
wt = lambda i, k=0: ST[i]+SAT[i]['w'][min(k, len(SAT[i]['w'])-1)][1]/BT
bis = lambda i: ST[i]+SAT[i]['d']/BT
def laden(i):
    a, s = sf.read(H+f'ton/satz/{i}.wav'); a = librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
    return a
# ---------- Stimmen
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.15, 'n02': 1.15, 'n03': 1.15, 'n04': 1.15, 'm01': 1.12, 'm02': 1.15, 'm03': 1.15, 'm04': 1.15, 'b01': 1.18, 'b02': 1.15, 'b03': 1.12, 'p01': 1.16, 'o01': 1.10}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.6)/1.5; y = a+filt(a, 3500, 'high')*(.35 if i[0] == 'n' else .22)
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
def akk(m, d, von=0.):
    """Akkordeon: drei leicht verstimmte Zungen, Balgdruck, kleiner Anschlag"""
    n = int((d+.08)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.016)); x = puls(f, n, .36)+puls(f*1.0085, n, .30)*.9+puls(f*.9915, n, .42)*.8+puls(f*2.002, n, .4)*.35; return svf(np.tanh(x*.55), 1500+2600*np.minimum(1, t/.03)*np.exp(-t/.5), 1.0, 0)*(1+.10*np.sin(2*np.pi*7.2*t))*np.minimum(1, t/.007)*np.exp(-np.maximum(0, t-d*.82)/.028)*.62
def schelle(g=1., d=.09, s=5):
    """Schellenreif: trockener, dunkler und kürzer als ein Schellenkranz"""
    q = np.random.default_rng(s); t = T(d); y = sum(np.sin(2*np.pi*f*t+q.uniform(0, 6))*np.exp(-t/q.uniform(.010, .026)) for f in q.uniform(3400, 7600, 9))/5; return (y*.7+filt(q.standard_normal(len(t)), [3800, 11000], 'band')*np.exp(-t/.013)*.8)*np.minimum(1, t/.0015)*g*.60
def pump(m, d, auf=1.):
    """Pumpbass: ein langer runder Ton zwischen den Schlägen, fällt am Anfang kurz ab, Filter geht auf und wieder zu"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.55*np.exp(-t/.010)); x = saw(f, n)+.8*puls(f*1.005, n, .42)+1.4*np.sin(2*np.pi*np.cumsum(f)/SR); return np.tanh(svf(np.tanh(x*.8), 240+1700*auf*np.sin(np.pi*np.minimum(1, t/(d*.95)))**.7*np.exp(-t/.16), 1.6, 0)*1.6)*np.minimum(1, t/.003)*np.minimum(1, (d-t)/.018)*.82
def orgel(m, d, ei=0., s=0):
    """kleine Orgel: Pfeifen in Oktaven und Duodezime, Luftgeräusch beim Ansatz, eiert langsam in der Tonhöhe"""
    n = int((d+.10)*SR); t = np.arange(n)/SR; f = m2f(m)*(1+ei*np.sin(2*np.pi*1.35*t+s)+ei*.5*np.sin(2*np.pi*3.1*t+s*2)+.0025*np.sin(2*np.pi*5.8*t)); p = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(p)+.55*np.sin(2*p+.3)+.30*np.sin(3*p)+.22*np.sin(4*p+.9)+.10*np.sin(6*p)+filt(r7.standard_normal(n), [1500, 5000], 'band')*np.exp(-t/.03)*.25)*np.minimum(1, t/.022)*np.exp(-np.maximum(0, t-d)/.035)*.34
def galopp(m, d, auf=1.):
    """Galoppbass: hohler Rechteckton mit Sinus darunter, sehr kurz"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.8*np.exp(-t/.006)); x = puls(f, n, .5)+.5*saw(f*1.004, n, .3)+1.2*np.sin(2*np.pi*np.cumsum(f)/SR); return np.tanh(svf(np.tanh(x*.9), 300+1900*auf*np.exp(-t/.030), 1.7, 0)*1.7)*np.minimum(1, t/.0015)*np.exp(-t/.16)*np.minimum(1, (d-t)/.01)*.78
def spieluhr(m, d=1.5, ei=0.):
    """Spieluhr: Metallzunge, die leicht eiert"""
    t = T(d); f = m2f(m)*(1+ei*np.sin(2*np.pi*1.7*t+m)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)*np.exp(-t/(d*.30))+.32*np.sin(3.98*p)*np.exp(-t/.16)+.12*np.sin(9.1*p)*np.exp(-t/.04))*np.minimum(1, t/.002)*.62+filt(r7.standard_normal(len(t))*np.exp(-t/.0025), 2500, 'high')*.10
# ---------- Musik: Gm Es B F, eigene Melodie (Schritt = Sechzehntel, Wert = Halbtöne über g)
G = 31; WURZ = [0, 8, 3, -2]; AKK = [(58, 62, 67), (58, 63, 67), (58, 62, 65), (57, 60, 65)]
def takte(*z): return {i*16+s: v for i, q in enumerate(z) for s, v in q.items()}
LIED = takte({0: 12, 3: 15, 6: 14, 8: 12, 10: 10, 12: 7, 14: 10}, {0: 8, 3: 12, 6: 15, 8: 12, 10: 15, 12: 20, 14: 19}, {0: 17, 3: 15, 6: 10, 8: 15, 10: 14, 12: 15, 14: 17}, {0: 17, 3: 14, 6: 10, 8: 12, 10: 14, 12: 17, 14: 19})
ZWEI = takte({0: 19, 1: 19, 3: 15, 4: 19, 6: 24, 8: 22, 9: 22, 11: 19, 12: 15, 14: 19}, {0: 20, 1: 20, 3: 15, 4: 20, 6: 24, 8: 27, 9: 24, 11: 20, 12: 24, 14: 20}, {0: 22, 1: 22, 3: 17, 4: 22, 6: 27, 8: 26, 9: 26, 11: 22, 12: 17, 14: 22}, {0: 26, 1: 26, 3: 22, 4: 26, 6: 29, 8: 27, 9: 26, 11: 22, 12: 22, 14: 24})
spur = lambda: {k: Spur(N) for k in ('kck', 'bss', 'prc', 'syn', 'fx')}
SZ, EI, FR = spur(), spur(), spur()          # SZ = Einleitung (beide Fassungen), EI = das durchlaufende Stück (nur eigene Fassung), FR = Schlussschlag der freien Fassung
kicks = []; KI, CL, OH, CH, RD, CR = tritt_(), clap(), blech(.080), blech(.016, 8800), blech(.16, 5600), blech(.5, 4200)
SCH = [schelle(s=5+i) for i in range(4)]
def lauf(a):
    """12 Takte am Stück: 4 Takte Akkordeon, 4 Takte mit zweiter Stimme und Glocken, 4 Takte schnelle zweite Melodie; im 4., 8. und 12. Takt ein Wirbel"""
    for s in range(192):
        b = a+s/4; t = b*BT; s4, s16, tk = s % 4, s % 16, s//16; bar = tk % 4; w = WURZ[bar]; hell = tk >= 4; voll = tk >= 8; roll = tk in (3, 7, 11); L = ZWEI if voll else LIED; k = bar*16+s16; g0 = G+w
        if s4 == 0 and not (roll and s16 == 12): EI['kck'].add(KI, t); kicks.append(round(t, 4))
        if roll and s16 in (10, 14): EI['kck'].add(KI, t, .75)
        g1 = g0+(7 if (s16//4) in (1, 3) and w < 8 else -5 if (s16//4) in (1, 3) else 0)
        if s4 == 2: EI['bss'].add(pump(g1, BT*.46, 1.), t, 1.0); EI['bss'].add(np.sin(2*np.pi*m2f(g1+(12 if g1 < 33 else 0))*T(BT*.40))*np.exp(-T(BT*.40)/.14), t, .34)
        if hell and s4 == 1: EI['bss'].add(galopp(g0+12, BT*.22, .5), t, .42)
        if s4 == 2: EI['prc'].add(OH, t, .34, .1); EI['syn'].add(stich(AKK[bar], .12), t, .42, (-.3, .3)[(s//4) % 2]); EI['syn'].add(akk(AKK[bar][1]+12, .10), t, .15, (.4, -.4)[(s//4) % 2])
        if s4 == 0 and (s//4) % 2: EI['prc'].add(CL, t, .72); EI['prc'].add(schnarre(), t, .16)
        if s16 in (11, 14) and not roll: EI['prc'].add(CL, t, .34, .25)
        if s4 % 2 == 0: EI['prc'].add(SCH[(s//2) % 4], t, .34 if s4 else .50, .3)
        elif hell: EI['prc'].add(SCH[(s//2) % 4], t, .16, .3)
        EI['prc'].add(CH, t, (.04, .09, .11, .12)[s4], -.25)
        if k in L:
            m = G+24+L[k]; d = .24 if s16 in (0, 8) and not voll else .14; x = akk(m, d, -1.5 if s16 in (0, 8) else 0.); EI['syn'].add(x, t, .74 if not voll else .54); EI['syn'].add(leit(m, d*.8), t, .36 if not voll else .40, .12); EI['syn'].add(x, t+BT*.75, .10, .55); EI['syn'].add(x, t+BT*1.5, .05, -.55)
            if hell: EI['syn'].add(glocke(m+(24 if not voll else 12), .7), t, .20, -.25); EI['syn'].add(akk(m+(3 if (L[k]+3) % 12 in (0, 2, 3, 5, 7, 8, 10) else 4), d), t, .17, -.35)
            if voll: EI['syn'].add(leit(m-12, d), t, .22, -.3)
        if hell and s16 in (0, 3, 6, 10, 12, 14): EI['prc'].add(trommel((294, 392, 233, 349)[(s16//3) % 4], .045), t, .18, (-.5, .5)[s % 2])
        if roll and s16 % (2 if s16 < 8 else 1) == 0: EI['prc'].add(schnarre(), t, .15+.02*s16)
        if s16 == 0 and tk % 4 == 0: EI['fx'].add(hall(CR*(.5 if tk in (0, 8) else .4), 1.6, 9000), t, .9); EI['fx'].add(boom(1.0), t, .42 if tk in (0, 8) else .25)
    EI['fx'].add(anstieg(4*BT, 400, 11000), (a+28)*BT, .5); EI['fx'].add(anstieg(4*BT, 400, 12000), (a+44)*BT, .5)
def satz(a):
    """Zwei Takte vor dem Bass: der erste klingt wie aus dem alten Radio, im zweiten springst du los"""
    klein = Spur(N)
    for s in range(16):
        t = (a+s/4)*BT
        if s % 4 == 0: klein.add(KI, t, .9); kicks.append(round(t, 4))
        if s % 4 >= 2: klein.add(galopp(G+24, BT*.23), t, .7)
        if s % 2 == 0: klein.add(SCH[(s//2) % 4], t, .5)
        if s % 4 == 2: klein.add(OH, t, .3); klein.add(stich(AKK[0]), t, .4)
        if s in LIED: klein.add(akk(G+24+LIED[s], .20), t, .8); klein.add(glocke(G+48+LIED[s], .6), t, .3)
    x = np.stack([filt(klein.b[:, c], [420, 3400], 'band', 2) for c in (0, 1)], 1); EI['fx'].b[:len(x)] += np.tanh(x*2.2)*.42
    for s in range(16, 32):
        t = (a+s/4)*BT
        if s % 4 == 0 and s < 28: EI['kck'].add(KI, t, .92); kicks.append(round(t, 4)); EI['prc'].add(CL, t, .5)
        if s % 4: EI['bss'].add(galopp(G+7, BT*.23, .4+.04*(s-16)), t, .80)
        if s % 4 == 2: EI['syn'].add(stich((57, 62, 66), .14), t, .30+.015*(s-16))
        if s % 2 == 0: EI['prc'].add(SCH[(s//2) % 4], t, .3+.02*(s-16), .3)
        if s < 30 and s % (2 if s < 24 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.022*(s-16))
    for q, m in ((5, 62), (6, 66), (7, 69)): EI['syn'].add(akk(m+12, .16, -2.), (a+q)*BT, .5); EI['syn'].add(leit(m+12, .14, -3.), (a+q)*BT, .4)
    EI['fx'].add(anstieg(4*BT, 300, 11000), (a+4)*BT, .62)
MARSCH = [(0, 2, 65), (2, 1.5, 70), (3.5, .5, 70), (4, 3.6, 70), (8, 2, 65), (10, 1.5, 72), (11.5, .5, 69), (12, 3.6, 70)]
def marsch(a, z, ei=.004, k=1., ab_=0, S_=None, g=1.):
    """Hochzeitsmarsch auf der kleinen Orgel: k = Tempo (1 = halbes Tempo des Liedes), ab_ = ab welchem Schlag der Melodie, ei = wie sehr sie eiert"""
    for i, (q, d, m) in enumerate(MARSCH):
        b = a+(q-ab_)*k
        if q < ab_ or b >= z: continue
        d = min(d*k, z-b)*BT; c = (57, 60) if m in (72, 69) else (58, 62); S_ = S_ or SZ
        S_['syn'].add(orgel(m, d, ei, i), b*BT, .62*g, .10); S_['syn'].add(orgel(m+12, d, ei*1.3, i+1), b*BT, .20*g, -.2)
        for n_, x in enumerate(c): S_['syn'].add(orgel(x, d, ei, i+3+n_), b*BT, .30*g, (-.35, .35)[n_])
        S_['bss'].add(orgel((41 if m in (72, 69) else 46)-(0 if m != 65 else 5), d, ei, i), b*BT, .80*g)
def hoftakt(a, z):
    """unter dem Marsch: weicher Schlag und Schellenreif"""
    for i in range(int(z-a)):
        t = (a+i)*BT; SZ['prc'].add(SCH[i % 4], t, .20 if i % 2 else .32, .3)
        if i % 4 == 0: SZ['kck'].add(KI, t, .45); kicks.append(round(t, 4))
        if i % 2: SZ['bss'].add(zupf((46, 53)[(i//2) % 2], .5), t, .8)
def schleichen(a, z, q0=0):
    """Zehenspitzen: Zupfer abwechselnd tief und hoch, einzelne helle Tropfen"""
    TI = [43, 50, 46, 50, 42, 50, 45, 50]
    for i in range(int(z-a)):
        t = (a+i)*BT; j = i+q0; SZ['syn'].add(zupf(TI[j % 8]+(12 if j % 2 else 0), .4), t, 1.0, -.1)
        if j % 2: SZ['syn'].add(spieluhr((82, 86, 81, 78)[(j//2) % 4], .8), t, .20, .25)
        if j % 4 == 3: SZ['prc'].add(schnipp(), t, .22, .3)
def ansdeck(a, z):
    """Wer ist der DJ? Zupfbass wird voller, bis Oma auflegt"""
    for s in range(int((z-a)*4)):
        t = (a+s/4)*BT; q = s % 8; u = s/((z-a)*4)
        if q in (0, 3, 6): SZ['bss'].add(zupf((43, 46, 50)[(0, 3, 6).index(q)], .5), t, 1.25)
        if q == 4: SZ['prc'].add(schnipp(), t, .6, .2)
        if q == 0: SZ['kck'].add(KI, t, .40+.2*u); kicks.append(round(t, 4))
        if s % 2 == 0: SZ['prc'].add(SCH[(s//2) % 4], t, .16+.18*u, .3)
def schluss(S_, b, ms, d=2.6):
    """Schlussschlag auf der Eins: nur Grundton und Quinte, passt zu Dur und Moll"""
    x = np.zeros(int(.5*SR))
    for m in ms: y = leit(m, .24); x[:len(y)] += y[:len(x)]/2.6
    k = KI*1.1; x[:len(k)] += k; c = CR*.55; n = min(len(c), len(x)); x[:n] += c[:n]; h = hall(x, d, 7000, .01)*.55; h[:len(x)] += np.c_[x, x]; S_['fx'].add(h, b*BT, .95); S_['fx'].add(boom(1.4), b*BT, .6); kicks.append(round(b*BT, 4))
marsch(0, M['kaust']-.3); hoftakt(0, M['kaust']-.6); schleichen(M['kaust']+.3, M['freude']); marsch(M['freude']+.05, M['verbot']-.15, .022, .5, 8); schleichen(M['verbot']+.3, M['dj']-.4, 2); ansdeck(26, E-.4); satz(E); lauf(D0); schluss(EI, A, (43, 50, 55, 62, 67, 74, 79)); schluss(FR, A, [m-TR for m in (45, 57, 64, 69, 76, 81)])
KURVE = [(0, 12000), (M['drauf'], 14000), (M['kaust']-.5, 9000), (M['kaust']-.05, 700), (M['kaust']+.5, 12000), (M['freude'], 14000), (M['verbot']-.05, 900), (M['verbot']+.5, 12000), (M['dj'], 14000), (E-.2, 1500), (A-1, 18000), (P['ende'], 18000)]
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
schritt = lambda a, z: [a+.35+q for q in range(int(z-a))]
def mahlen(d=.34, s=1):
    """Zähne mahlen: kleine trockene Knirscher dicht hintereinander"""
    q = np.random.default_rng(s); y = np.zeros(int((d+.08)*SR))
    for k in range(int(d*42)): p = int((k/42+q.uniform(0, .008))*SR); t = T(q.uniform(.008, .020)); x = filt(q.standard_normal(len(t)+64), [900, 4200], 'band')[:len(t)]*np.exp(-t/.005)*q.uniform(.4, 1.); m = min(len(x), len(y)-p); y[p:p+m] += x[:m]
    return y*np.sin(np.pi*np.minimum(1, np.arange(len(y))/len(y)))**.5*1.3
def porzellan(g=1., s=1): q = np.random.default_rng(s); t = T(.22); return sum(np.sin(2*np.pi*f*t)*np.exp(-t/q.uniform(.02, .06)) for f in q.uniform(1900, 5200, 5))*np.minimum(1, t/.001)*g*.22
def funkel(ms, ab_=.055): y = np.zeros(int(1.5*SR)); [y[int(i*ab_*SR):int(i*ab_*SR)+len(q)].__iadd__(q[:len(y)-int(i*ab_*SR)]) for i, m in enumerate(ms) for q in (glocke(m, .9)*.4,)]; return y
def rauschsender(d=.5): t = T(d); q = np.random.default_rng(3); return (filt(q.standard_normal(len(t)), [700, 4200], 'band')*(.6+.4*np.sin(2*np.pi*9*t))+np.sin(2*np.pi*np.cumsum(900+1500*np.abs(np.sin(2*np.pi*1.6*t)))/SR)*.30)*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.02)*.6
def baumkrach():
    """Baum schlägt auf: dumpfer Schlag, Äste, klirrende Kugeln"""
    n = int(2.0*SR); y = np.zeros(n); t = np.arange(n)/SR; q = np.random.default_rng(12); y += np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t/.03))/SR)*np.exp(-t/.16)*1.3+filt(q.standard_normal(n), [300, 3800], 'band')*np.exp(-t/.14)*1.2+filt(q.standard_normal(n), [2500, 9000], 'band')*np.exp(-t/.45)*.30
    for i in range(16): p = int(q.uniform(.02, 1.1)*SR); x = porzellan(q.uniform(.4, 1.1), 40+i); m = min(len(x), n-p); y[p:p+m] += x[:m]
    return np.tanh(y)
def rueckkopplung(d=.55): t = T(d); f = 1850+260*(1-np.exp(-t/.12)); return np.sin(2*np.pi*np.cumsum(f)/SR+.6*np.sin(2*np.pi*np.cumsum(f*2)/SR))*np.minimum(1, t/.10)**1.5*np.minimum(1, (d-t)/.05)*.45
def wiki(d=.17, hoch=1.):
    """Platte wird gekratzt: Rauschen und Ton, die vor und zurück gezogen werden"""
    t = T(d); u = np.sin(2*np.pi*t/d); f = 180+900*hoch*np.abs(u); return (filt(rng.standard_normal(len(t)), [900, 6500], 'band')*np.abs(u)**.8*.9+filt(puls(f, len(t), .4), [300, 5000], 'band')*np.abs(u)*.55)*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.01)
def sahneplatsch():
    """Du landest in der Torte: dumpfer Schlag, fetter Matsch, es kleckert nach"""
    n = int(2.2*SR); y = np.zeros(n); t = np.arange(n)/SR; q = np.random.default_rng(12); y += np.sin(2*np.pi*np.cumsum(46+120*np.exp(-t/.03))/SR)*np.exp(-t/.17)*1.3+filt(q.standard_normal(n), [220, 1900], 'band')*np.exp(-t/.13)*1.5+filt(q.standard_normal(n), [1500, 7000], 'band')*np.exp(-t/.30)*.25
    for i in range(18): p = int(q.uniform(.08, 1.6)*SR); x = plansch(q.uniform(.10, .26), q.uniform(.25, .7), 40+i); m = min(len(x), n-p); y[p:p+m] += x[:m]
    return np.tanh(y)
# Einleitung: Kiefer mahlt, Besteck klopft auf leere Teller, Mama bricht ab, die Torte glitzert fünf Etagen hoch, Oma kratzt an der Platte
[g_(mahlen(.40, 3+q), b, .22, (-.35, .35)[q % 2]) for q, b in enumerate((.02, 1.6, 3.2, 4.9))]; [g_(porzellan(.9, q), b, .20, .2) for q, b in enumerate(np.arange(3.5, 6.6, 1.))]; [g_(klack(.8), b, .10) for b in np.arange(3.5, 6.6, 1.)]; g_(boom(.7), wt('n02', 1)-.05, .32)
g_(kratzer(), M['kaust']-.30, .44); g_(boom(.6), M['kaust']+.05, .24); g_(porzellan(1., 33), wt('m01', 3)-.35, .26, .3); g_(mahlen(.3, 9), bis('b01')-.25, .18)
g_(kratzer(.24), M['verbot']-.25, .36); g_(boom(.8), wt('m02', 2)-.05, .42); g_(stich((57, 60, 63), .3), wt('m02', 2)-.05, .20); g_(funkel((70, 74, 77, 82, 86), .085), M['torte']+.02, .40, .3); g_(knarzen(.40, 120), M['torte']+2.2, .16, .3)
g_(rutsch(58, 82, .22), wt('n03', 4)-.15, .30); g_(feder_(210, .34), wt('n03', 4)+.35, .24); [g_(wiki(.15, h), wt('n03', 5)+d, .30, .1) for d, h in ((.15, 1.), (.55, .7))]; g_(klack(1.5), E-.12, .60)
# Unter dem Lied (nur eigene Fassung): Tupfer zur stummen Geschichte
e_(wiki(.17), M['satz']+.02, .5); e_(funkel((79, 82, 86, 91, 94)), M['grins']+.1, .30); e_(rutsch(62, 90, 3.0*BT), M['los']+.7, .40); [e_(feder_(150+22*(q % 4), .34), D0+q, .26, (-.3, .3)[q % 2]) for q in range(8)]; [e_(porzellan(1., 60+q), D0+q+.05, .26, (-.4, .4)[q % 2]) for q in range(8)]
[e_(feder_(95+14*(q % 3), .40), M['rast']+q+.1, .34, (.25, -.25)[q % 2]) for q in range(6)]; [e_(tapp(q), M['rast']+3+q*.375, .45, (-.5, .5)[(q//4) % 2]) for q in range(8)]; [e_(knarzen(.4, 90+15*q), M['rast']+3.1+1.5*q, .45, (.4, -.4)[q]) for q in range(2)]
e_(rueckkopplung(), M['rede']+.05, .30, .1); e_(quietsch(420, .26), M['rede']+3.25, .28); e_(quietsch(520, .20), M['paar']+.75, .26, .2); e_(funkel((94, 98, 101)), M['paar']+1.0, .28, .2); e_(glocke(98, .8), M['paar']+2.85, .40); e_(boom(.8), M['paar']+2.85, .30)
[e_(feder_(180+24*(q % 4), .32), M['braut']+q, .26, (.3, -.3)[q % 2]) for q in range(6)]; e_(funkel((86, 91, 94, 98, 103)), M['braut']+.05, .30); [e_(wiki(.16, (1., .7)[q % 2]), M['oma']+q*.5+(.12 if q % 2 else 0), .52, (-.35, .35)[(q//2) % 2]) for q in range(8)]
e_(quietsch(300, .40), M['flug']+.3, .30); e_(mahlen(.4, 15), M['flug']+.6, .3); e_(rutsch(62, 92, 1.9*BT), M['zeitlupe']+.05, .46); e_(rutsch(92, 56, 1.9*BT), M['zeitlupe']+2.0, .46); e_(sahneplatsch(), M['platsch']+.02, 1.25); e_(boom(1.3), M['platsch']+.02, .6)
[e_(plansch(.24, .6, 80+q), M['platsch']+1.2+q*.55, .5, (-.5, .5)[q % 2]) for q in range(4)]; e_(rutsch(60, 86, .24), M['platsch']+2.4, .36); e_(funkel((91, 94, 98)), M['platsch']+3.2, .3); e_(klack(1.4), A-.02, .7)
# Danach (beide Fassungen): Stecker, Sahne tropft, Schimpfen, Schlüssel, Türklingel der Tankstelle, Oma hüpft, der Marsch eiert noch einmal
g_(klack(1.5), A+.02, .7); g_(rauschen(.18, 3000, 300, .8, .02, .1, 61), A+.05, .30); [g_(plansch(.20, .6, 90+q), A+.8+q*.45, .26/(1+.4*q), (-.4, .4)[q % 2]) for q in range(3)]; [g_(blase(380+70*(q % 3), .08), M['schimpf']+.4+q*2.35, .13, (-.5, .4, .1)[q % 3]) for q in range(7)]
g_(boom(.8), wt('m03', 3)-.05, .30); g_(plansch(.22, .5, 97), M['nix']+.08, .24, .2); g_(boom(.8), wt('m04', 3)-.05, .34); g_(plansch(.34, .6, 98), M['doch']+.05, .26, -.1); g_(blase(620, .09), bis('b03')-.08, .34); g_(glocke(98, .5), bis('b03')+.12, .12, .2)
[g_(porzellan(.8, 110+q), M['kuchen']+.25+q*.45, .15, .4) for q in range(3)]; g_(knarzen(.30, 130), M['tanke']+.05, .12); [g_(glocke(m, .9), bis('p01')-.1+q*.55, .20, .3) for q, m in enumerate((88, 84))]; g_(quietsch(300, .22), M['undoma']+.75, .10, -.2)
hops = [q/.8 for q in range(int(M['strauss']*.8)+1, int(M['ich']*.8)+1)]; [g_(feder_(170+24*(q % 3), .40), b, .24, .1) for q, b in enumerate(hops)]; g_(funkel((86, 91, 94, 98, 103)), M['strauss']+.1, .26); g_(funkel((91, 94, 98)), bis('o01')-1.3, .14, .3)
SL = spur(); marsch(M['blick']+.1, P['ende']-.2, .020, .5, 0, SL, 1.); [g_(SL[k].b[:N].mean(1), 0, g) for k, g in (('syn', .80), ('bss', .55))]; [g_(tapp(q), M['blick']+.6+q*.4, .28, -.4) for q in range(4)]; g_(quietsch(260, .26), M['blick']+3.25, .16, .3); g_(mahlen(.42, 21), M['blick']+3.9, .34, -.2)
# ---------- Chor (nur eigene Fassung)
TON = {'h01': [(0, 55), (.42, 62), (.62, 60), (.80, 55)]}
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
    def mund(i):
        """Lautstärke je 1/60 s, 0..1: so weit geht der Mund auf"""
        a = laden(i); n = SR//60; e = np.sqrt(np.array([(a[k:k+n]**2).mean() for k in range(0, len(a)-n, n)])+1e-12); e = np.convolve(np.pad(e, 2, mode='edge'), [.12, .24, .28, .24, .12], 'valid'); e = np.clip((e/np.percentile(e, 93)-.10)/.90, 0, 1)**.75; return [round(float(v), 2) for v in e]
    json.dump({'kicks': sorted(set(kicks)), 'dauer': {k: round(v[1], 3) for k, v in st.items()}, 'mund': {i: mund(i) for i in ST}}, open(H+'ton/huelle.json', 'w'))
    for i in ST:
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); r = lambda x: 20*np.log10(np.sqrt((filt(x[max(0, a-2000):b], [300, 3500], 'band')**2).mean())+1e-9); d = r(sprech.b*1.6)-r(alles-sprech.b*1.6)
        nx = [v for v in ST.values() if v > ST[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i:5s} {ST[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
    p = lambda x, a, b: round(20*np.log10(np.sqrt((x[int(a*BT*SR):int(b*BT*SR)]**2).mean())+1e-9), 1)
    print('Pegel eigene Fassung (dB):', {k: p(alles, a, b) for k, a, b in (('Marsch', 0, M['kaust']), ('Mama', M['kaust'], M['dj']), ('Wer ist DJ', M['dj'], E), ('Satz', E, D0), ('Bass 1', D0, D0+16), ('Bass 2', D0+16, D0+32), ('Bass 3', D0+32, A), ('Schlussschlag', A, A+1.5), ('Schimpfen', A+2.3, M['undoma']), ('Oma', M['undoma'], M['blick']), ('Ende', M['blick'], P['ende']))}); print('Fassung mit freiem Platz, dort muss Stille sein:', p(ohne, E, A))
