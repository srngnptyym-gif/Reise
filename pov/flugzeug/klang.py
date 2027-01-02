"""Musik, Geräusche und Mischung für "Nix springen im Flugzeug". Raster und Schnittmarken aus ablauf.json.
Verschickt wird nur ohne-musik.wav: Stimmen und Geräusche bis zum Lied, ab der Eins des Liedes bis zum Ende still, dort kommt das Lied des Nutzers hinein (Wunsch vom 28.12.2026).
mischung.wav mit eigener Musik gibt es nur zum Prüfen von Takt und Bild: das Stück aus bett/ in c-Moll. Der Film lässt die ersten P['vor'] Bilder weg.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/nur-musik.wav, ton/huelle.json (Schläge und Mundbewegung je Satz)"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H+'../stil'); import toene; from toene import *
TR = 5; m2f = toene.m2f = lambda m: 440*2**((m+TR-69)/12)          # klingt in c-Moll
P = json.load(open(H+'ablauf.json')); M = P['marken']; ST = P['stimme']; SAT = json.load(open(H+'ton/satz.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR); r7 = np.random.default_rng(7)
E, D0, A = (int(M[k]) for k in ('satz', 'drop', 'schluss'))
wt = lambda i, k=0: ST[i]+SAT[i]['w'][min(k, len(SAT[i]['w'])-1)][1]/BT
bis = lambda i: ST[i]+SAT[i]['d']/BT
def laden(i):
    a, s = sf.read(H+f'ton/satz/{i}.wav'); a = librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
    return a
# ---------- Stimmen
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'m01': 1.14, 'm02': 1.16, 'm03': 1.15, 'b01': 1.18, 'b03': 1.18}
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
def galopp(m, d, auf=1.):
    """Galoppbass: hohler Rechteckton mit Sinus darunter, sehr kurz"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.8*np.exp(-t/.006)); x = puls(f, n, .5)+.5*saw(f*1.004, n, .3)+1.2*np.sin(2*np.pi*np.cumsum(f)/SR); return np.tanh(svf(np.tanh(x*.9), 300+1900*auf*np.exp(-t/.030), 1.7, 0)*1.7)*np.minimum(1, t/.0015)*np.exp(-t/.16)*np.minimum(1, (d-t)/.01)*.78
def donk(m, d=.22, g=1.):
    """Donk: hohler Schlag wie auf ein dickes Rohr, der Ton rutscht am Anfang kurz herunter"""
    t = T(d+.06); f = m2f(m)*(1+.9*np.exp(-t/.007)); p = 2*np.pi*np.cumsum(f)/SR; x = np.sin(p+2.6*np.exp(-t/.035)*np.sin(2*p))+.45*np.sin(.5*p)*np.exp(-t/.05)+.22*np.sin(3*p)*np.exp(-t/.03); return np.tanh(x*1.5)*np.exp(-t/(d*.55))*np.minimum(1, t/.0015)*np.minimum(1, (d+.06-t)/.012)*.66*g
def topf(f=420, d=.20, s=1):
    """Kochlöffel auf Topf: ein paar schiefe Blechtöne, kurz"""
    q = np.random.default_rng(s); t = T(d); return (sum(np.sin(2*np.pi*f*k*t)*np.exp(-t/q.uniform(.02, .07))*a for k, a in ((1, 1.), (1.62, .7), (2.41, .5), (3.77, .35), (5.1, .2)))/1.8+filt(q.standard_normal(len(t))*np.exp(-t/.003), 1800, 'high')*.3)*np.minimum(1, t/.001)*.6
def loeffel(s=1): return topf(1450+90*(s % 3), .07, s)
def spieluhr(m, d=1.5, ei=0.):
    """Spieluhr: Metallzunge, die leicht eiert"""
    t = T(d); f = m2f(m)*(1+ei*np.sin(2*np.pi*1.7*t+m)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)*np.exp(-t/(d*.30))+.32*np.sin(3.98*p)*np.exp(-t/.16)+.12*np.sin(9.1*p)*np.exp(-t/.04))*np.minimum(1, t/.002)*.62+filt(r7.standard_normal(len(t))*np.exp(-t/.0025), 2500, 'high')*.10
def gummi(m, d, auf=1.):
    """Gummibass: der Ton startet eine Quinte tiefer, schnappt hoch und federt nach"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m-7*np.exp(-t/.020))*(1+.03*np.sin(2*np.pi*15*t)*np.exp(-t/.09)); p = 2*np.pi*np.cumsum(f)/SR; x = np.sin(p+(1.9*auf*np.exp(-t/.06)+.5)*np.sin(p))+.5*puls(f, n, .4); return np.tanh(svf(np.tanh(x*1.1), 280+1900*auf*np.exp(-t/.075), 1.8, 0)*1.6)*np.minimum(1, t/.002)*np.exp(-t/.26)*np.minimum(1, (d-t)/.014)*.80
def rave(m, d, von=0.):
    """Rave-Stimme: Rechtecke mit wandernder Breite, eine Oktave tiefer mitgezogen, rutscht in den Ton"""
    n = int((d+.09)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.018)); w = .5+.5*np.sin(2*np.pi*3.7*t); x = puls(f, n, .22)*w+puls(f, n, .46)*(1-w)+.8*saw(f*1.009, n, .3)+.8*saw(f*.991, n, .7)+.55*puls(f*.5, n, .5)+.35*saw(f*2.004, n, .1); return svf(np.tanh(x*.55), 1300+4300*np.exp(-t/.20), 1.5, 0)*np.minimum(1, t/.003)*np.exp(-np.maximum(0, t-d*.80)/.030)*.70
def schlitten(g=1., s=9, d=.17):
    """Schlittenglocken: ein Bund kleiner Schellen, hell, klingt kurz nach"""
    q = np.random.default_rng(s); t = T(d); y = np.zeros(len(t))
    for _ in range(4): p = int(q.uniform(0, .020)*SR); u = t[:len(t)-p]; y[p:] += sum(np.sin(2*np.pi*f*u+q.uniform(0, 6))*np.exp(-u/q.uniform(.025, .060)) for f in q.uniform(4300, 9800, 6))/9
    return (y+filt(q.standard_normal(len(t)), [6000, 12500], 'band')*np.exp(-t/.018)*.35)*np.minimum(1, t/.001)*g*.62
def federbass(m, d, auf=1.):
    """Bettfeder: tiefer Ton, der nach dem Anschlag sichtbar nachfedert, mit einem metallischen Zirpen obendrauf"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m+5*np.exp(-t/.012))*(1+.055*np.sin(2*np.pi*21*t)*np.exp(-t/.11)); p = 2*np.pi*np.cumsum(f)/SR; x = np.sin(p)+.55*saw(f, n)+.5*np.sin(2*p+1.6*auf*np.exp(-t/.05)*np.sin(3*p)); z = np.sin(p*7.13+2.2*np.sin(2*np.pi*21*t))*np.exp(-t/.045)*.16*auf
    return np.tanh(svf(np.tanh(x), 260+2100*auf*np.exp(-t/.060), 1.7, 0)*1.6+z)*np.minimum(1, t/.002)*np.exp(-t/.25)*np.minimum(1, (d-t)/.014)*.80
def piep(m, d, von=0.):
    """Weckerstimme: zwei hohle Rechtecke, hart an und aus wie ein Digitalwecker, darunter eine weiche Säge"""
    n = int((d+.05)*SR); t = np.arange(n)/SR; f = m2f(m+von*np.exp(-t/.012)); x = puls(f, n, .5)+.6*puls(f*1.007, n, .25)+.55*saw(f*.5*1.004, n, .2)+.55*saw(f*.996, n, .6); return svf(np.tanh(x*.7), 1700+4200*np.exp(-t/.14), 1.4, 0)*np.minimum(1, t/.002)*np.exp(-np.maximum(0, t-d*.88)/.012)*.62
def tick(q=0, g=1.):
    """Uhr: tick und tack, trocken"""
    t = T(.05); f = (3150, 2380)[q % 2]; return (np.sin(2*np.pi*f*t)*np.exp(-t/.005)*.8+np.sin(2*np.pi*f*2.7*t)*np.exp(-t/.002)*.4+filt(r7.standard_normal(len(t))*np.exp(-t/.003), 2500, 'high')*.5)*np.minimum(1, t/.0006)*g*.8
# ---------- Musik: Gm F Es F, eigene Melodie (Schritt = Sechzehntel, Wert = Halbtöne über g)
G = 31; WURZ = [0, -2, -4, -2]; AKK = [(58, 62, 67), (57, 60, 65), (58, 63, 67), (57, 60, 65)]
def takte(*z): return {i*16+s: v for i, q in enumerate(z) for s, v in q.items()}
LIED = takte({0: 19, 2: 19, 4: 19, 7: 22, 8: 19, 10: 17, 12: 15, 14: 14}, {0: 17, 2: 17, 4: 17, 7: 22, 8: 17, 10: 14, 12: 10, 14: 14}, {0: 15, 2: 15, 4: 15, 7: 20, 8: 19, 10: 15, 12: 14, 14: 12}, {0: 14, 2: 14, 4: 14, 7: 17, 8: 19, 10: 22, 12: 17, 13: 19, 14: 17})
ZWEI = takte({0: 24, 3: 22, 4: 19, 6: 22, 8: 24, 11: 22, 12: 19, 14: 15}, {0: 22, 3: 17, 4: 14, 6: 17, 8: 22, 11: 26, 12: 22, 14: 17}, {0: 20, 3: 24, 4: 27, 6: 24, 8: 20, 11: 24, 12: 19, 14: 15}, {0: 22, 3: 26, 4: 29, 6: 26, 8: 22, 10: 24, 12: 26, 14: 17})
spur = lambda: {k: Spur(N) for k in ('kck', 'bss', 'prc', 'syn', 'fx')}
SZ, EI = spur(), spur()          # SZ = Einleitung (beide Fassungen), EI = das durchlaufende Stück (nur Prüffassung)
kicks = []; KI, CL, OH, CH, RD, CR = tritt_(), clap(), blech(.080), blech(.016, 8800), blech(.16, 5600), blech(.5, 4200)
SCH = [tick(i, 1.1) for i in range(4)]
def lauf(a):
    """12 Takte am Stück: 4 Takte Weckerstimme und Federbass, 4 Takte mit Spieluhr und zweiter Stimme (Federn fallen), 4 Takte schnelle zweite Melodie; im 4., 8. und 12. Takt ein Wirbel"""
    for s in range(192):
        b = a+s/4; t = b*BT; s4, s16, tk = s % 4, s % 16, s//16; bar = tk % 4; w = WURZ[bar]; hell = tk >= 4; voll = tk >= 8; roll = tk in (3, 7, 11); L = ZWEI if voll else LIED; k = bar*16+s16; g0 = G+w
        if s4 == 0 and not (roll and s16 == 12): EI['kck'].add(KI, t); kicks.append(round(t, 4))
        if roll and s16 in (10, 14): EI['kck'].add(KI, t, .75)
        o = 12 if s16 in (6, 14) else 0
        if s4 == 2: EI['bss'].add(federbass(g0+12+o, BT*.46, 1.), t, 1.0); EI['bss'].add(np.sin(2*np.pi*m2f(g0+(12 if g0 < 30 else 0))*T(BT*.42))*np.exp(-T(BT*.42)/.15), t, .40)
        if s4 == 3 and s16 != 15: EI['bss'].add(federbass(g0+12, BT*.22, .5), t, .55)
        if hell and s4 == 1: EI['bss'].add(federbass(g0+12, BT*.22, .4), t, .36)
        if s4 == 2: EI['prc'].add(OH, t, .38, .1); EI['syn'].add(stich(AKK[bar], .12), t, .42, (-.3, .3)[(s//4) % 2])
        if s16 in (3, 11): EI['syn'].add(stich([m+12 for m in AKK[bar]], .08), t, .20, .35)
        if s4 == 0 and (s//4) % 2: EI['prc'].add(CL, t, .72); EI['prc'].add(schnarre(), t, .18)
        if s16 in (7, 15) and not roll: EI['prc'].add(CL, t, .28, .25)
        EI['prc'].add(SCH[s % 4], t, (.62, .20, .46, .24)[s4]*(1. if hell else .62), .3 if s % 2 else -.2); EI['prc'].add(CH, t, (.03, .09, .10, .12)[s4], -.25)
        if k in L:
            m = G+24+L[k]; d = .26 if s16 in (0, 4) and not voll else .13; x = piep(m, d, -2. if s16 in (0, 4) else 0.); EI['syn'].add(x, t, .74 if not voll else .66, -.06); EI['syn'].add(donk(m, .14), t, .40); EI['syn'].add(x, t+BT*.75, .12, .55); EI['syn'].add(x, t+BT*1.5, .06, -.55)
            if hell: EI['syn'].add(glocke(m+(24 if not voll else 12), .8), t, .30, -.25); EI['syn'].add(piep(m+(3 if (L[k]+3) % 12 in (0, 2, 3, 5, 7, 8, 10) else 4), d), t, .20, -.35)
            if voll: EI['syn'].add(piep(m-12, d), t, .24, .3)
        if hell and s16 in (0, 3, 6, 8, 11, 14): EI['syn'].add(spieluhr(AKK[bar][(s16//3) % 3]+24, .7), t, .16, (-.5, .5)[s % 2])
        if roll and s16 % (2 if s16 < 8 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.018*s16)
        if s16 == 0 and tk % 4 == 0: EI['fx'].add(hall(CR*(.5 if tk in (0, 8) else .4), 1.6, 9000), t, .9); EI['fx'].add(boom(1.0), t, .42 if tk in (0, 8) else .25)
    EI['fx'].add(anstieg(4*BT, 400, 11000), (a+28)*BT, .5); EI['fx'].add(anstieg(4*BT, 400, 12000), (a+44)*BT, .5)
def satz(a):
    """Zwei Takte vor dem Bass: der erste klingt wie aus dem Radiowecker, im zweiten springst du los"""
    klein = Spur(N)
    for s in range(16):
        t = (a+s/4)*BT
        if s % 4 == 0: klein.add(KI, t, .9); kicks.append(round(t, 4))
        if s % 4 >= 2: klein.add(federbass(G+24, BT*.23), t, .7)
        if s % 2 == 0: klein.add(SCH[(s//2) % 4], t, .5)
        if s % 4 == 2: klein.add(OH, t, .3); klein.add(stich(AKK[0]), t, .4)
        if s in LIED: klein.add(piep(G+24+LIED[s], .18), t, .9); klein.add(glocke(G+48+LIED[s], .6), t, .3)
    x = np.stack([filt(klein.b[:, c], [420, 3400], 'band', 2) for c in (0, 1)], 1); EI['fx'].b[:len(x)] += np.tanh(x*2.2)*.42
    for s in range(16, 32):
        t = (a+s/4)*BT
        if s % 4 == 0 and s < 28: EI['kck'].add(KI, t, .92); kicks.append(round(t, 4)); EI['prc'].add(CL, t, .5)
        if s % 4: EI['bss'].add(federbass(G+(12 if s < 24 else 7), BT*.23, .4+.04*(s-16)), t, .80)
        if s % 4 == 2: EI['syn'].add(stich((58, 62, 67) if s < 24 else (57, 62, 66), .14), t, .30+.015*(s-16))
        if s % 2 == 0: EI['prc'].add(SCH[(s//2) % 4], t, .3+.02*(s-16), .3)
        if s < 30 and s % (2 if s < 24 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.022*(s-16))
    for q, m in ((5, 62), (6, 66), (7, 69)): EI['syn'].add(piep(m+12, .16, -3.), (a+q)*BT, .8)
    EI['fx'].add(anstieg(4*BT, 300, 11000), (a+4)*BT, .62)
def schleichen(a, z, q0=0):
    """Zehenspitzen: Zupfer abwechselnd tief und hoch, einzelne helle Tropfen"""
    TI = [43, 50, 41, 48, 39, 46, 38, 45]
    for i in range(int(z-a)):
        t = (a+i)*BT; j = i+q0; SZ['syn'].add(zupf(TI[j % 8]+(12 if j % 2 else 0), .4), t, 1.0, -.1)
        if j % 2: SZ['syn'].add(spieluhr((82, 81, 79, 78)[(j//2) % 4], .8), t, .20, .25)
        if j % 4 == 3: SZ['prc'].add(schnipp(), t, .22, .3)
def ansdeck(a, z):
    """Das neue Bett steht da: Zupfbass wird voller, bis der Radiowecker angeht"""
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
schleichen(round(M['pulver']), 23, 0); ansdeck(24, E-.4); satz(E); lauf(D0); schluss(EI, A, (43, 50, 55, 62, 67, 74, 79))
KURVE = [(0, 14000), (M['nase'], 14000), (M['pulver'], 12000), (M['wach']+1, 14000), (E-.9, 9000), (E-.2, 1500), (A-1, 18000), (P['ende'], 18000)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche: g_ in beiden Fassungen (nur vor dem Lied), e_ nur in der eigenen Fassung
ger, gei = Spur(N), Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan); e_ = lambda x, b, g=1., pan=0.: gei.add(x, b*BT, g, pan)
def pieps(f, d=.20, auf_=.5): t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1+auf_*np.sin(np.pi*t/d)+.05*np.sin(2*np.pi*22*t)))/SR)*np.sin(np.pi*t/d)**.5*.5
def quietsch(f=900, d=.22): t = T(d); return filt(puls(f*(1+.35*np.sin(np.pi*t/d)), len(t), .3), [700, 4500], 'band')*np.sin(np.pi*t/d)**.6*.6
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
def rutsch(a, b, d): """Lotosflöte: rutscht von Ton a nach Ton b"""; t = T(d); u = (t/d)**1.15; f = m2f(a+(b-a)*u)*(1+.012*np.sin(2*np.pi*6.5*t)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.12*np.sin(2*p)+filt(rng.standard_normal(len(t)), [1500, 5000], 'band')*.05)*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.04)*.5
def mahlen(d=.34, s=1):
    """Zähne mahlen: kleine trockene Knirscher dicht hintereinander"""
    q = np.random.default_rng(s); y = np.zeros(int((d+.08)*SR))
    for k in range(int(d*42)): p = int((k/42+q.uniform(0, .008))*SR); t = T(q.uniform(.008, .020)); x = filt(q.standard_normal(len(t)+64), [900, 4200], 'band')[:len(t)]*np.exp(-t/.005)*q.uniform(.4, 1.); m = min(len(x), len(y)-p); y[p:p+m] += x[:m]
    return y*np.sin(np.pi*np.minimum(1, np.arange(len(y))/len(y)))**.5*1.3
def porzellan(g=1., s=1): q = np.random.default_rng(s); t = T(.22); return sum(np.sin(2*np.pi*f*t)*np.exp(-t/q.uniform(.02, .06)) for f in q.uniform(1900, 5200, 5))*np.minimum(1, t/.001)*g*.22
def funkel(ms, ab_=.055): y = np.zeros(int(1.5*SR)); [y[int(i*ab_*SR):int(i*ab_*SR)+len(q)].__iadd__(q[:len(y)-int(i*ab_*SR)]) for i, m in enumerate(ms) for q in (glocke(m, .9)*.4,)]; return y
def wiki(d=.17, hoch=1.):
    """Platte wird gekratzt: Rauschen und Ton, die vor und zurück gezogen werden"""
    t = T(d); u = np.sin(2*np.pi*t/d); f = 180+900*hoch*np.abs(u); return (filt(rng.standard_normal(len(t)), [900, 6500], 'band')*np.abs(u)**.8*.9+filt(puls(f, len(t), .4), [300, 5000], 'band')*np.abs(u)*.55)*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.01)
def sauger(d):
    """Staubsauger: Motor läuft an, saugt sich den Tisch entlang und geht wieder aus"""
    t = T(d); u = t/d; q = np.random.default_rng(4); an = np.minimum(1, t/.22)*np.minimum(1, (d-t)/.16); f = 118*(.55+.45*np.minimum(1, t/.35))*(1+.10*u+.05*np.sin(2*np.pi*3.1*t))*np.minimum(1, .45+(d-t)/.25); m = saw(f*2, len(t))+.6*puls(f*3.01, len(t), .4); n = q.standard_normal(len(t)); return (svf(np.tanh(m*.7), 900+900*u, 1.4, 0)*.40+filt(n, [500, 2600], 'band')*(.75+.25*np.sin(2*np.pi*3.1*t))*.62+filt(n, 3000, 'high')*.12)*an
def schnief(d=.34, s=1):
    """einmal kräftig die Nase hochziehen: Luft, die heller wird, mit etwas Geknatter"""
    q = np.random.default_rng(s); t = T(d); u = t/d; x = q.standard_normal(len(t)); return svf(x, 900+3600*u**1.4, 2.6, 1)*(.75+.25*np.sign(np.sin(2*np.pi*(38+30*u)*t)))*np.sin(np.pi*u**.8)**.7*np.minimum(1, (d-t)/.02)*.9
def puff(g=1., d=.6, s=1):
    """Mehl staubt: dumpf und weich, fällt langsam zu"""
    q = np.random.default_rng(s); t = T(d); x = q.standard_normal(len(t)); return (filt(x, [120, 900], 'band')*np.exp(-t/(d*.14))*1.4+filt(x, [700, 4200], 'band')*np.exp(-t/(d*.36))*np.minimum(1, t/.02)*.42+np.sin(2*np.pi*np.cumsum(60+80*np.exp(-t/.03))/SR)*np.exp(-t/.09)*.8)*g*.7
def mehlknall():
    """Du landest im Mehlsack: Schlag, Papier reißt, lange Staubwolke"""
    n = int(2.4*SR); y = np.zeros(n); t = np.arange(n)/SR; q = np.random.default_rng(12); y += np.sin(2*np.pi*np.cumsum(44+130*np.exp(-t/.03))/SR)*np.exp(-t/.20)*1.4+filt(q.standard_normal(n), [200, 2200], 'band')*np.exp(-t/.20)*1.5+filt(q.standard_normal(n), [1400, 7000], 'band')*np.minimum(1, t/.03)*np.exp(-t/.60)*.34; k = kratzer(.22); y[:len(k)] += k*.6; return np.tanh(y)
def hust(s=1): t = T(.24); q = np.random.default_rng(s); return (filt(q.standard_normal(len(t)), [350, 2600], 'band')*np.exp(-t/.05)*1.3+puls(170*np.exp(-t/.2), len(t), .35)*np.exp(-t/.05)*.35)*np.minimum(1, t/.004)
def grille(d=.42): t = T(d); return np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*31*t), 0, 1)**.7*np.sin(np.pi*t/d)**.5*.22
def klingel_(b, add, g=1.): [add(glocke(m, 1.5)*.9+np.pad(glocke(m-12, 1.4)*.4, (0, max(0, len(glocke(m, 1.5))-len(glocke(m-12, 1.4)))))[:len(glocke(m, 1.5))], b+q, g) for q, m in ((0, 85), (1, 81))]
def haa(d=.45, hoch=1.2, s=1): t = T(d); u = t/d; q = np.random.default_rng(s); f = 165*(1+.55*hoch*u); x = puls(f, len(t), .28)*.55+q.standard_normal(len(t))*.55; return (filt(x, [600, 1000], 'band')*1.1+filt(x, [1050, 1500], 'band')*.7+filt(x, [2300, 3100], 'band')*.35)*np.minimum(1, t/.08)*np.minimum(1, (d-t)/.03)*(.5+.5*u)
def tschi():
    """Nieser: harter Zischer, tiefer Schlag, Mehl fliegt"""
    n = int(1.9*SR); t = np.arange(n)/SR; q = np.random.default_rng(8); x = q.standard_normal(n); y = filt(x, [2200, 8500], 'band')*np.exp(-t/.10)*1.5+filt(x, [500, 1900], 'band')*np.exp(-t/.07)*1.2+np.sin(2*np.pi*np.cumsum(60+170*np.exp(-t/.025))/SR)*np.exp(-t/.14)*1.2+filt(x, [250, 2400], 'band')*np.minimum(1, t/.05)*np.exp(-t/.45)*.45; return np.tanh(y*1.1)
def vogel(s=1):
    """Gartenvogel: zwei, drei kurze Pfiffe, die nach oben und unten springen"""
    q = np.random.default_rng(s); y = np.zeros(int(.62*SR)); p = 0
    for _ in range(int(q.integers(2, 5))):
        d = q.uniform(.05, .11); t = T(d); f = q.uniform(2600, 4300)*(1+q.uniform(-.28, .32)*(t/d)+.05*np.sin(2*np.pi*34*t)); z = np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.7*.30; y[p:p+len(z)] += z[:len(y)-p]; p += int((d+q.uniform(.02, .06))*SR)
    return y
def pfeife(d=.62):
    """Trillerpfeife: zwei hohe Töne, die Kugel darin flattert"""
    t = T(d); fl = .5+.5*np.sign(np.sin(2*np.pi*31*t)); f = 2350*(1+.035*np.sin(2*np.pi*31*t)); p = 2*np.pi*np.cumsum(f)/SR; return ((np.sin(p)+.5*np.sin(1.31*p)+.18*np.sin(2*p))*(.55+.45*filt(fl, 300))+filt(rng.standard_normal(len(t)), [2000, 6500], 'band')*.22)*np.minimum(1, t/.012)*np.minimum(1, (d-t)/.03)*.5
def schwung(d=.42, s=1):
    """Ski im Schnee: ein Bogen, Zischen wird heller und wieder dunkler"""
    q = np.random.default_rng(s); t = T(d); u = t/d; return svf(q.standard_normal(len(t)), 700+3600*np.sin(np.pi*u)**1.3, 1.1, 1)*np.sin(np.pi*u)**.8*.75
def eis(s=1):
    """Einfrieren: es knistert und wird von oben nach unten hart"""
    q = np.random.default_rng(s); y = np.zeros(int(.75*SR))
    for k in range(26): p = int(((k/26)**.7*.5+q.uniform(0, .02))*SR); t = T(q.uniform(.03, .09)); x = np.sin(2*np.pi*q.uniform(2600, 7200)*t)*np.exp(-t/.014)*q.uniform(.2, .5); m = min(len(x), len(y)-p); y[p:p+m] += x[:m]
    return y
def wolkenknall():
    """Die Wolke platzt: tiefer Schlag, dann eine lange weiche Fahne"""
    n = int(2.2*SR); t = np.arange(n)/SR; q = np.random.default_rng(12); y = np.sin(2*np.pi*np.cumsum(48+150*np.exp(-t/.028))/SR)*np.exp(-t/.18)*1.4+filt(q.standard_normal(n), [180, 1800], 'band')*np.exp(-t/.14)*1.5+filt(q.standard_normal(n), [1800, 8000], 'band')*np.minimum(1, t/.05)*np.exp(-t/.55)*.32; return np.tanh(y)
def stempel():
    """Stempel: Schlag auf den Tisch und das Schmatzen, wenn er sich löst"""
    t = T(.30); y = np.sin(2*np.pi*np.cumsum(90+240*np.exp(-t/.008))/SR)*np.exp(-t/.050)*1.3+filt(rng.standard_normal(len(t)), [500, 5200], 'band')*np.exp(-t/.012)*1.1; z = quietsch(420, .09)*.5; p = int(.17*SR); y[p:p+len(z)] += z; return np.tanh(y)
def schnarch(d=1.0, s=1, aus=True):
    """Papa schnarcht: rasselndes Einatmen, dann ein pfeifendes Ausatmen"""
    q = np.random.default_rng(s); t = T(d); u = t/d; e = np.where(u < .55, np.sin(np.pi*np.clip(u/.55, 0, 1))**.7, 0); a = np.where(u > .60, np.sin(np.pi*np.clip((u-.60)/.40, 0, 1)), 0)*aus; n = q.standard_normal(len(t)); r_ = np.clip(np.sin(2*np.pi*np.cumsum(24+9*u)/SR), 0, 1)**2.2; tief = saw(78+16*u, len(t))
    return (filt(n*r_, [160, 1300], 'band')*1.5+filt(tief*r_, [120, 900], 'band')*.55)*e+(filt(n, [900, 2600], 'band')*.34+np.sin(2*np.pi*np.cumsum(1080-260*u)/SR)*.10)*a
def holzkrach(d=1.3, s=1, g=1.):
    """Decke oder Boden bricht: Schlag, splitterndes Holz, Brocken fallen hinterher"""
    q = np.random.default_rng(s); n = int(d*SR); t = np.arange(n)/SR; x = q.standard_normal(n); y = np.sin(2*np.pi*np.cumsum(46+150*np.exp(-t/.025))/SR)*np.exp(-t/.16)*1.4+filt(x, [250, 3200], 'band')*np.exp(-t/.10)*1.6
    for k in range(int(16*d)): p = int((q.uniform(0, 1)**1.8*.75*d)*SR); z = T(q.uniform(.02, .07)); w = (filt(q.standard_normal(len(z)+64), [500, 4800], 'band')[:len(z)]*np.exp(-z/.008)*1.3+np.sin(2*np.pi*q.uniform(180, 620)*z)*np.exp(-z/.015))*q.uniform(.25, .9)*np.exp(-p/SR/(d*.55)); m = min(len(w), n-p); y[p:p+m] += w[:m]
    return np.tanh(y*1.1)*np.minimum(1, (d-t)/.1)*g
def gack(n=3, s=1, schrei=True):
    """Huhn: kurzes Gackern, am Ende einmal hochgezogen"""
    q = np.random.default_rng(s); y = np.zeros(int((n*.13+.55)*SR)); p = 0
    for k in range(n+int(schrei)):
        l = k == n; d = .30 if l else q.uniform(.055, .08); t = T(d); u = t/d; f = (430+380*np.sin(np.pi*u**.7) if l else 400+150*np.sin(np.pi*u))*(1+.03*np.sin(2*np.pi*41*t)); x = puls(f, len(t), .3)+.5*saw(f*1.01, len(t))+q.standard_normal(len(t))*.22; z = (filt(x, [650, 1500], 'band')+filt(x, [2100, 3600], 'band')*.7)*np.sin(np.pi*u)**.5; m = min(len(z), len(y)-p); y[p:p+m] += z[:m]; p += int((d+q.uniform(.045, .075))*SR)
    return y*.9
def holz(g=1., s=1): q = np.random.default_rng(s); t = T(.16); return (np.sin(2*np.pi*np.cumsum(150+170*np.exp(-t/.008))/SR)*np.exp(-t/.040)*1.2+filt(q.standard_normal(len(t)), [350, 2400], 'band')*np.exp(-t/.010)*1.2)*g
def pfft_(d=.55):
    """Plastikflasche wird gedrückt: Luft, die durch ein kleines Loch pfeift"""
    t = T(d); u = t/d; x = np.random.default_rng(6).standard_normal(len(t)); return (svf(x, 5200-2600*u, 1.8, 1)*.8+filt(x, [2500, 9500], 'band')*.6)*np.minimum(1, t/.006)*(1-u)**1.4+np.sin(2*np.pi*np.cumsum(70+60*np.exp(-t/.03))/SR)*np.exp(-t/.07)*.4
def folie(d=.4, s=1, g=1.):
    """Plastikfolie knistert: viele kleine trockene Knackser, hell, unregelmäßig"""
    q = np.random.default_rng(s); y = np.zeros(int((d+.05)*SR))
    for k in range(int(d*95)): p = int(q.uniform(0, d)*SR); t = T(q.uniform(.004, .013)); x = filt(q.standard_normal(len(t)+64), [2200, 11000], 'band')[:len(t)]*np.exp(-t/.0028)*q.uniform(.2, 1.)**2; m = min(len(x), len(y)-p); y[p:p+m] += x[:m]
    return y*np.sin(np.pi*np.minimum(1, np.arange(len(y))/len(y)))**.4*1.9*g
def waschen(d):
    """Waschgang: tiefer Motor, Wasser schwappt hin und her, ab und zu klackt ein Knopf an der Trommel"""
    t = T(d); q = np.random.default_rng(4); n = q.standard_normal(len(t)); w = .5+.5*np.sin(2*np.pi*1.29*t-1.2); y = np.tanh(saw(52*(1+.03*np.sin(2*np.pi*1.29*t)), len(t))*.6+np.sin(2*np.pi*104*t)*.4)*.30+filt(n, [300, 1500], 'band')*w**2*.62+filt(n, [1500, 5200], 'band')*w**4*.20
    for k in range(int(d*1.29)): p_ = int((k/1.29+.18+.05*q.uniform())*SR); z = T(.05); x = (np.sin(2*np.pi*q.uniform(900, 1500)*z)*np.exp(-z/.008)+filt(q.standard_normal(len(z)), 1500, 'high')*np.exp(-z/.004)*.4)*.42; m = min(len(x), len(y)-p_); y[p_:p_+m] += x[:m]
    return y*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.05)
def schleudern(d, von=.35):
    """Schleudergang: Heulen steigt an, dazu poltert die ganze Maschine immer schneller"""
    t = T(d); u = t/d; f = 95*(von+(1-von)*np.minimum(1, u*1.25)**.8)*3.1; q = np.random.default_rng(6); n = q.standard_normal(len(t)); ph = np.cumsum(6+9*u)/SR; pol = np.clip(np.sin(2*np.pi*ph), 0, 1)**6
    return (svf(np.tanh(saw(f, len(t))*.6+puls(f*1.503, len(t), .4)*.35), 700+1500*u, 1.6, 0)*.42+filt(n, [600, 3000], 'band')*.20*(.4+.6*u)+(np.sin(2*np.pi*74*t)*1.2+filt(n, [200, 900], 'band')*.9)*pol*.75)*np.minimum(1, t/.06)*np.minimum(1, (d-t)/.05)
def blubb(n=5, s=1):
    """Schaum: ein paar Blasen steigen und platzen"""
    q = np.random.default_rng(s); y = np.zeros(int(.7*SR))
    for k in range(n): p_ = int(q.uniform(0, .5)*SR); z = blase(q.uniform(380, 1200), q.uniform(.05, .10))*q.uniform(.4, .9); m = min(len(z), len(y)-p_); y[p_:p_+m] += z[:m]
    return y
def poltern(g=1.): return np.tanh(np.r_[holz(1.2, 3), np.zeros(200)]*1.1)*g
def salz(d=.5, s=1):
    """Streusalz rieselt aus dem Sack auf den Tisch: viele kleine harte Körner"""
    q = np.random.default_rng(s); y = np.zeros(int((d+.06)*SR))
    for k in range(int(d*150)): p_ = int(q.uniform(0, d)*SR); t = T(q.uniform(.004, .012)); x = (filt(q.standard_normal(len(t)+64), [3200, 10500], 'band')[:len(t)]+.5*np.sin(2*np.pi*q.uniform(3500, 7500)*t))*np.exp(-t/.0024)*q.uniform(.15, .8)**2; m = min(len(x), len(y)-p_); y[p_:p_+m] += x[:m]
    return y*np.sin(np.pi*np.minimum(1, np.arange(len(y))/len(y)))**.6*1.6
def uhrschlag(m=62, d=1.5):
    """Wanduhr schlägt: tiefer Gong mit schiefen Obertönen"""
    t = T(d); f = m2f(m); return (np.sin(2*np.pi*f*t)*np.exp(-t/(d*.30))+.6*np.sin(2*np.pi*f*2.41*t)*np.exp(-t/.22)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/.11)+.5*np.sin(np.pi*f*t)*np.exp(-t/.35))*np.minimum(1, t/.002)*.45
def rakete(s=1):
    """Feuerwerk weit weg hinter der Scheibe: dumpfer Schlag, leises Prasseln"""
    q = np.random.default_rng(s+3); n = int(1.1*SR); t = np.arange(n)/SR; y = np.sin(2*np.pi*np.cumsum(60+90*np.exp(-t/.02))/SR)*np.exp(-t/.12)*1.1+filt(q.standard_normal(n), [140, 900], 'band')*np.exp(-t/.10)*.9
    for k in range(34): p_ = int(q.uniform(.12, .95)*SR); z = T(.012); x = filt(q.standard_normal(len(z)+64), [1500, 5200], 'band')[:len(z)]*np.exp(-z/.003)*q.uniform(.1, .45)*np.exp(-p_/SR/.5); m = min(len(x), n-p_); y[p_:p_+m] += x[:m]
    return np.tanh(y)
def papier(s=1): q = np.random.default_rng(s); t = T(.22); u = t/.22; return svf(q.standard_normal(len(t)), 1200+5200*u, 1.4, 1)*(.6+.4*np.sign(np.sin(2*np.pi*70*t)))*np.sin(np.pi*u)**.6*.8
def klingel(): t = T(.9); return (np.sin(2*np.pi*988*t)*np.exp(-t/.25)+np.where(t > .35, np.sin(2*np.pi*784*t)*np.exp(-(t-.35)/.25), 0))*.5
def brumm(d, von=.4, bis_=1.):
    """Laufband: weicher Motor, das Band surrt"""
    t = T(d); u = t/d; f = 58*(von+(bis_-von)*np.minimum(1, u*1.6)); q = np.random.default_rng(17); n = q.standard_normal(len(t)); ph = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*.7+.35*np.sin(2*ph+.4)+.16*np.sin(6*ph)+filt(n, [300, 1900], 'band')*.34*(.75+.25*np.sin(ph*.25)))*np.minimum(1, t/.08)*np.minimum(1, (d-t)/.10)*.6
def klatsch(s=1, g=1.): q = np.random.default_rng(s); t = T(.16); n = q.standard_normal(len(t)); return (filt(n, [900, 3600], 'band')*np.exp(-t/.018)*1.6+filt(n, [300, 1100], 'band')*np.exp(-t/.040)*.7)*np.minimum(1, t/.0008)*g
def eisen(f=900, s=1, g=1.):
    """Hantelscheiben klirren aneinander"""
    q = np.random.default_rng(s); t = T(.55); y = sum(np.sin(2*np.pi*f*r*t+q.uniform(0, 6))*np.exp(-t/z)*a for r, a, z in ((1, .6, .20), (1.53, .5, .13), (2.71, .4, .08), (4.2, .3, .04))); return (y+filt(q.standard_normal(len(t)), [1800, 7000], 'band')*np.exp(-t/.006)*.8)*np.minimum(1, t/.0006)*.5*g
def pling(m=84, d=.8):
    """Anschnall-Ton: weicher Gong aus der Decke"""
    t = T(d); f = m2f(m-TR); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/.08))*np.exp(-t/.24)*np.minimum(1, t/.004)*.6
# Einleitung: die Triebwerke brummen, der Kopf fährt über den Klapptisch. Das Schniefen ist hier deutlich zu hören (Wunsch vom 01.01.2027): ein langer Zug und zwei Schniefer unter dem Kopf, einer beim Hochkommen
g_(brumm((E-.3)*BT, .62, .70), 0, .045); g_(sauger((M['hoch']-.05)*BT), 0, .30)
g_(schnief(.44, 1), .42, 1.05, -.15); g_(schnief(.38, 3), 1.50, .95, .05); g_(schnief(.27, 1), M['hoch']+.42, 1.05, .05)
g_(rutsch(60, 88, .22), M['hoch']-.02, .24); g_(feder_(240, .36), M['hoch']+.15, .18); g_(boom(.7), M['hoch']+.02, .28)
# Kaffeeweißer: er hält die Dose hoch und schüttelt sie; Mama hebt den Teebecher
g_(rutsch(70, 84, .16), M['pulver']+.02, .16, .2); g_(funkel((82, 86, 91)), M['kaffee']-.75, .18, .3); [g_(salz(.14, 3+q), M['kaffee']+.35+q*.5, .34) for q in range(4)]; g_(boom(.8), M['tee']-.03, .34); g_(kratzer(.20), M['tee']-.22, .18); g_(porzellan(1., 2), wt('m02', 3)-.1, .7)
# Er hüpft schon auf dem Sitz; Mama verbietet es, das Schild geht an
g_(boom(.7), M['wach']-.02, .26); g_(rutsch(57, 81, 3.0*BT), M['wach']+.2, .08); [g_(feder_((190, 220)[q % 2], .30), np.ceil(M['wach'])+q, .15, (-.15, .15)[q % 2]) for q in range(6)]
g_(boom(.8), M['verbot']-.03, .32); g_(watsche(.7), M['verbot']+.02, .16); g_(pling(88), E-1.45, .42, .2); g_(pling(84), E-1.0, .42, .2); g_(klack(1.6), E-.10, .60)
# Unter dem Lied (nur in der Prüffassung): Tupfer zur stummen Geschichte
[e_(pling((88, 84)[q % 2]), E+q*.5, .4) for q in range(4)]; e_(funkel((79, 82, 86, 91, 94)), M['grins']+.1, .30); e_(mahlen(.34, 3), M['grins']+.9, .30); e_(rutsch(62, 90, 3.0*BT), M['los']+.7, .40); e_(boom(1.3), D0+.02, .55); [e_(puff(.8, .5, 3+q), M['wolken']+q, .5) for q in range(6)]
e_(rutsch(50, 74, 1.6*BT), M['schweb'], .4); e_(pling(88), M['mikro'], .5); e_(brumm(5*BT, .6, 2.2), M['wagen'], .35); [e_(feder_(210, .3), M['oma']+q, .3) for q in range(4)]; e_(rutsch(60, 96, 1.5*BT), M['mond'], .4); e_(plansch(.5), M['strand']+.9, .4); [e_(feder_(190, .3), M['liege']+q, .3) for q in range(5)]
e_(boom(1.2), A+.02, .5); e_(rutsch(72, 40, 1.4*BT), M['rueck']+.2, .4); e_(poltern(), M['rueck']+1.5, .6); e_(schnief(.4, 1), M['tisch']+.45, .6)
# ---------- Chor (nur eigene Fassung)
TON = {'h01': [(0, 55), (.42, 62), (.62, 60), (.80, 55)]}
for i, b in [(c[1], c[0]) for c in P['chor']]:
    a = laden(i); a = a/rms(a)*.2; d = len(a)/SR; z = vocoder(a, TON[i], d)*.70; k = min(len(a), len(z)); z[:k] += np.tanh(a[:k]*2.6)*.62; h = hall(z, .5, 6000)*.25; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, 1.15)
# ---------- Mischung
duck = np.ones(N+SR*4)
for t in kicks: i = int(t*SR); n = int(.19*SR); u = np.linspace(0, 1, n); duck[i:i+n] = np.minimum(duck[i:i+n], .15+.85*u**1.3)
D = duck[:, None]; sp = np.clip(pegel(sprech.b)/.18, 0, 1); vz = int(.10*SR); sp = np.maximum(sp, np.r_[sp[vz:], np.zeros(vz)])      # die Musik weicht 0,1 s vor jedem Satz, damit das P am Anfang frei steht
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
# Auf der Eins des Liedes wird alles davor weich geschlossen (kein Rest unter dem fremden Lied)
z = np.arange(N+SR*4)/SR/BT; frei = np.ones(N+SR*4); frei[z >= E] = 0; frei = np.where((z >= E-.06) & (z < E), np.minimum(frei, (E-z)/.06), frei)
gm = filt(ger.b, [350, 3800], 'band', 1); zu_ = np.where(z < E, np.minimum(1, np.maximum(0, E-z)/.06), 0)[:, None]; fxs = (ger.b-gm*(.70*sp)[:, None])*(1-.30*sp)[:, None]
alles = SZM*zu_*.95+EIM+fxs*.75*np.where(z < E, 1, np.maximum(0, 1-(z-E)*2))[:, None]+gei.b*.7+sprech.b*1.6+chor.b*.80; ohne = (SZM*zu_*1.02+fxs*.78+sprech.b*1.6)*frei[:, None]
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
    print('Pegel eigene Fassung (dB):', {k: p(alles, a, b) for k, a, b in (('Tisch', 0, M['hoch']), ('Mama', M['nase'], M['pulver']), ('Dose', M['pulver'], M['wach']), ('Sitz', M['wach'], M['verbot']), ('Verbot', M['verbot'], E), ('Satz', E, D0), ('Bass 1', D0, D0+16), ('Bass 2', D0+16, D0+32), ('Bass 3', D0+32, A), ('Ende', A, P['ende']))}); print('Fassung mit freiem Platz, dort muss Stille sein:', p(ohne, E, P['ende']))
