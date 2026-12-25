"""Musik, Geräusche und Mischung für "Bitte nicht springen". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: schnelle Polka mit Donk-Bass, 155 Schläge/min, d-Moll harmonisch, eigene Melodie. Spruch: Polka zieht an; im Aufzug läuft brave Fahrstuhlmusik in A;
dann ohne Pause bis zum Schluss: 2 Takte Satz + 12 Takte Bass, auf der nächsten Eins ein Schlussschlag mit Hall. Ab dem Satz spricht niemand mehr.
Zwei Fassungen: mischung.wav = alles mit eigener Musik; ohne-musik.wav = ab dem Satz still (nur der Schlussschlag), dort kann ein anderes Lied hinein.
Der Film lässt die ersten P['vor'] Bilder weg, damit der Bass genau auf 12,00 s fällt: Darum fehlt den fertigen Tondateien vorn dieselbe Zeit.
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
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.25, 'n02': 1.15, 'a01': 1.15}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.8)/1.65; y = a+filt(a, 3500, 'high')*.35
    if i == 'a01': y = np.tanh(filt(a, [380, 4600], 'band', 2)*2.4)*.62; h = hall(y, .5, 5000, .02)*.22; h[:len(y)] += np.c_[y, y]; y = h     # aus dem Lautsprecher
    sprech.add(y, b*BT, LAUT[i])
# ---------- eigene Instrumente
def tritt_():
    """Bassdrum: runder Bauch, spitzer Klick"""
    t = T(.32); f = 55+240*np.exp(-t/.007)+90*np.exp(-t/.030); y = np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.21)*3.6)*np.minimum(1, (.32-t)/.06)*np.exp(-t/.26); return y*.80+filt(np.tanh(y*5), [200, 1700], 'band')*.24+filt(r7.standard_normal(len(t))*np.exp(-t/.0018), 3000, 'high')*.36
def donk(m, d):
    """Donk: hohler Metallrohr-Bass zwischen den Schlägen"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.35*np.exp(-t/.007)); p = 2*np.pi*np.cumsum(f)/SR; y = np.sin(p+(5.2*np.exp(-t/.030)+.7)*np.sin(p)+2.2*np.exp(-t/.016)*np.sin(p*2.5)); u = np.sin(p*.5)*.55
    return np.tanh((y+u)*1.5)*np.minimum(1, t/.002)*np.exp(-t/.16)*np.minimum(1, (d-t)/.02)*.80
def klarinette(m, d, hell=1., vor=0):
    """Melodie: hohle Rohrblattstimme, zweite leicht verstimmt daneben; vor = kurzer Vorschlag einen Halbton tiefer"""
    n = int((d+.08)*SR); t = np.arange(n)/SR; f = m2f(m)*(1-(.056 if vor else .025)*(t < (.030 if vor else .010)))*(1+.007*np.sin(2*np.pi*6.5*t)*np.minimum(1, t/.10)); x = puls(f, n, .5)+.75*puls(f*1.006, n, .46)+.45*saw(f*.996, n, .3)+.30*puls(f*2.002, n, .3)
    return svf(np.tanh(x*1.1), 1100+3600*hell*np.exp(-t/.22), 1.5, 0)*np.minimum(1, t/.004)*np.exp(-np.maximum(0, t-d*.8)/.030)*.62
def quetsche(ms, d=.13):
    """Akkordeon-Akkord auf den Zwischenschlag"""
    n = int((d+.06)*SR); t = np.arange(n)/SR; x = sum(saw(m2f(m)*k, n, .13*i) for i, m in enumerate(ms) for k in (1, 1.009, .5)); return svf(x/len(ms), 1500+2600*np.exp(-t/.06), 1.2, 0)*np.minimum(1, t/.006)*np.exp(-np.maximum(0, t-d*.7)/.025)*.7
def vibra(m, d=1.1): t = T(d); f = m2f(m); return (np.sin(2*np.pi*f*t)*(1+.35*np.sin(2*np.pi*5.5*t))+.22*np.sin(2*np.pi*f*4*t)*np.exp(-t/.10))*np.exp(-t/(d*.36))*np.minimum(1, t/.003)*.6
def schnarre(g=1.): t = T(.14); return (filt(rng.standard_normal(len(t)), [1600, 9500], 'band')*np.exp(-t/.036)+np.sin(2*np.pi*np.cumsum(215+130*np.exp(-t/.009))/SR)*np.exp(-t/.040)*.8)*g
# ---------- Musik: Dm Gm B A, Melodie im Galopp (Schritt = Sechzehntel, Wert = Halbtöne über d)
G = 38; WURZ = [0, 5, -4, -5]; AKK = [(62, 65, 69), (62, 67, 70), (62, 65, 70), (61, 64, 69)]
def takte(*z): return {i*16+s: v for i, q in enumerate(z) for s, v in q.items()}
GAL = (0, 2, 3, 4, 6, 7, 8, 10, 12, 14)
LIED = takte({0: 0, 2: 0, 3: 3, 4: 7, 6: 7, 7: 8, 8: 7, 10: 5, 12: 3, 14: 5}, {0: 5, 2: 5, 3: 8, 4: 12, 6: 12, 7: 10, 8: 8, 10: 7, 12: 5, 14: 7}, {0: 8, 2: 8, 3: 12, 4: 15, 6: 15, 7: 12, 8: 10, 10: 8, 12: 10, 14: 12}, {0: 14, 2: 14, 3: 11, 4: 7, 6: 7, 7: 8, 8: 11, 10: 8, 12: 7, 14: 5})
ZWEI = takte({0: 12, 2: 12, 3: 15, 4: 19, 6: 15, 7: 12, 8: 14, 10: 15, 12: 14, 14: 12}, {0: 17, 2: 17, 3: 15, 4: 12, 6: 12, 7: 14, 8: 15, 10: 17, 12: 15, 14: 12}, {0: 20, 2: 19, 3: 17, 4: 15, 6: 15, 7: 17, 8: 12, 10: 15, 12: 17, 14: 15}, {0: 19, 2: 17, 3: 14, 4: 11, 6: 11, 7: 14, 8: 17, 10: 14, 12: 11, 14: 7})
VORSCHLAG = (4, 8)
spur = lambda: {k: Spur(N) for k in ('kck', 'bss', 'prc', 'syn', 'fx')}
SZ, EI = spur(), spur()          # SZ = Polka unter dem Spruch und Schlussschlag (in beiden Fassungen), EI = das durchlaufende Stück (nur eigene Fassung)
kicks = []; KI, CL, OH, CH, RD, CR = tritt_(), clap(), blech(.080), blech(.016, 8800), blech(.16, 5600), blech(.5, 4200)
def lauf(a):
    """12 Takte am Stück: 4 Takte Melodie, 4 Takte mit Oktave, 4 Takte zweite Melodie; im 4. und 8. Takt ein Wirbel"""
    for s in range(192):
        b = a+s/4; t = b*BT; s4, s16, tk = s % 4, s % 16, s//16; bar = tk % 4; w = WURZ[bar]; hell = tk >= 4; voll = tk >= 8; roll = tk in (3, 7, 11); L = ZWEI if voll else LIED; k = bar*16+s16
        if s4 == 0 and not (roll and s16 == 12): EI['kck'].add(KI, t); kicks.append(round(t, 4))
        if roll and s16 in (10, 14): EI['kck'].add(KI, t, .75)
        if s4 == 2: EI['bss'].add(donk(G+w+(12 if w < 0 else 0), BT*.46), t, 1.0); EI['prc'].add(OH, t, .32, .1); EI['syn'].add(quetsche(AKK[bar]), t, .46, (-.35, .35)[(s//4) % 2])
        if s4 == 3 and s16 in (7, 15): EI['bss'].add(donk(G+w+(12 if w < 0 else 0)+(7 if s16 == 15 else 0), BT*.22), t, .62)
        if s4 == 0 and (s//4) % 2: EI['prc'].add(CL, t, .62); EI['prc'].add(schnarre(), t, .24)
        EI['prc'].add(CH, t, (.05, .10, .12, .16)[s4], -.25)
        if hell and s4 in (2, 3): EI['prc'].add(RD, t, .05, .35)
        if k in L:
            m = G+24+L[k]; v = s16 in VORSCHLAG; d = .15 if s16 % 2 == 0 and s16 not in (2, 6) else .075; x = klarinette(m, d, 1., v); EI['syn'].add(x, t, .60); EI['syn'].add(x, t+BT*.75, .10, .5); EI['syn'].add(x, t+BT*1.5, .05, -.5)
            if hell and not voll: EI['syn'].add(klarinette(m+12, d*.9, .8, v), t, .26, .3)
            if voll: EI['syn'].add(klarinette(m-12, d*.9, .9), t, .30, -.3); EI['syn'].add(saw_(m, d), t, .22, .3)
        if hell and s16 in (3, 6, 7, 11, 14): EI['prc'].add(trommel((294, 220, 330, 262)[s4], .045), t, .24, (-.5, .5)[s % 2])
        if roll and s16 % (2 if s16 < 8 else 1) == 0: EI['prc'].add(schnarre(), t, .15+.02*s16)
        if s16 == 0 and tk % 4 == 0: EI['fx'].add(hall(CR*(.5 if tk in (0, 8) else .4), 1.6, 9000), t, .9); EI['fx'].add(boom(1.0), t, .42 if tk in (0, 8) else .25)
    EI['fx'].add(anstieg(4*BT, 400, 11000), (a+28)*BT, .5); EI['fx'].add(anstieg(4*BT, 400, 12000), (a+44)*BT, .5)
def saw_(m, d): n = int((d+.08)*SR); t = np.arange(n)/SR; f = m2f(m); x = sum(saw(f*k, n, p) for k, p in ((1, 0), (1.008, .3), (.992, .6))); return svf(x/2, 1200+4200*np.exp(-t/.15), 1.4, 0)*np.minimum(1, t/.004)*np.exp(-np.maximum(0, t-d*.75)/.03)*.7
def satz(a):
    """Zwei Takte vor dem Bass: Klatschen auf jeden Schlag über A, letzter Takt zieht an"""
    for s in range(32):
        b = a+s/4; t = b*BT
        if s % 4 == 0 and s < 28: EI['kck'].add(KI, t, .85); kicks.append(round(t, 4)); EI['prc'].add(CL, t, .5)
        if s % 4 == 2: EI['bss'].add(donk(G+(0 if s < 16 else 7), BT*.42), t, .7)
        if 16 <= s < 30 and s % (2 if s < 24 else 1) == 0: EI['prc'].add(schnarre(), t, .14+.022*(s-16))
    for q, m in ((5, 73), (6, 76), (7, 81)): EI['fx'].add(klarinette(m, .12, 1.2, 1), (a+q)*BT, .50)
    EI['fx'].add(anstieg(4*BT, 300, 11000), (a+4)*BT, .62)
def polka(bis_):
    """Unter dem Spruch: Auftakt, dann ein Takt Dm und ein Takt A, wird immer voller; an der Aufzugtür reißt sie ab"""
    for s in range(1, int(bis_*4)):
        b = s/4; t = b*BT; s4 = s % 4; q = s-8; tk = q//16; s16 = q % 16; bar = (3, 0, 3)[tk+1]; k = bar*16+s16; w = WURZ[bar]; u = min(1, s/32)
        if k in LIED: SZ['syn'].add(klarinette(G+24+LIED[k], .13 if s16 % 2 == 0 and s16 not in (2, 6) else .07, .6+.5*u, s16 in VORSCHLAG), t, .42+.16*u, (-.15, .15)[s % 2])
        if s4 == 0: SZ['kck'].add(KI, t, .62+.30*u); kicks.append(round(t, 4))
        if s4 == 2: SZ['bss'].add(donk(G+w+(12 if w < 0 else 0), BT*.44), t, .55+.35*u); SZ['syn'].add(quetsche(AKK[bar]), t, .30+.16*u, (-.35, .35)[(s//4) % 2]); SZ['prc'].add(OH, t, .14+.14*u, .1)
        if s4 == 0 and (s//4) % 2 and tk >= 0: SZ['prc'].add(CL, t, .42)
        SZ['prc'].add(CH, t, (.04, .08, .08, .11)[s4]*(.6+.5*u), -.25)
def fahrstuhl(a, z):
    """Brave Fahrstuhlmusik: Vibraphon-Bossa, A – E7, aus einem kleinen Lautsprecher"""
    s_ = Spur(N); MEL = {0: 76, 3: 78, 6: 76, 8: 73, 12: 69, 14: 71, 16: 73, 19: 74, 22: 73, 24: 71, 28: 68, 30: 71}; AK = [(61, 64, 68), (62, 64, 68)]; BA = [(45, 52), (47, 40)]
    for s in range(-3, int((z-a)*4)):
        t = (a+s/4)*BT; h = max(0, s)//16 % 2; q = s % 16
        if s in MEL: s_.add(vibra(MEL[s]), t, .55, .1)
        if q in (0, 6, 8, 14): s_.add(zupf(BA[h][q in (8, 14)], .5), t, .75)
        if q in (0, 3, 6, 10, 13): [s_.add(vibra(m, .5), t, .13, -.2) for m in AK[h]]
        if q % 4 == 2: s_.add(filt(rng.standard_normal(int(.05*SR))*np.exp(-T(.05)/.014), 5000, 'high'), t, .16, .3)
        if q in (4, 12): s_.add(trommel(820, .012), t, .20, .3)
    x = np.stack([filt(s_.b[:, c], [170, 6500], 'band', 2) for c in (0, 1)], 1); h = hall(x[:N], .7, 5000)*.18; m = min(len(h), len(x)); x[:m] += h[:m]; return x
def schluss(b, g=1., d=2.6):
    """Schlussschlag auf der Eins: Grundton und Quinte, passt zu Dur und Moll und zu beiden Fassungen (a und d)"""
    x = np.zeros(int(.5*SR))
    for m in (45, 57, 64, 69, 76, 81): y = saw_(m, .24); x[:len(y)] += y[:len(x)]/3.0
    k = KI*1.1; x[:len(k)] += k; c = CR*.55; n = min(len(c), len(x)); x[:n] += c[:n]; h = hall(x, d, 7000, .01)*.55; h[:len(x)] += np.c_[x, x]; SZ['fx'].add(h, b*BT, .95*g); SZ['fx'].add(boom(1.4), b*BT, .6*g); kicks.append(round(b*BT, 4))
polka(M['lift']-.1); satz(E); lauf(D0); schluss(A); FAHR = fahrstuhl(11, E)
KURVE = [(0, 1300), (2.2, 3800), (M['montage'], 9000), (M['lift']-.6, 16000), (M['lift']-.05, 500), (M['lift']+.4, 400), (A-1, 18000), (P['ende'], 18000)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche: g_ in beiden Fassungen (nur vor dem Lied), e_ nur in der eigenen Fassung
ger, gei = Spur(N), Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan); e_ = lambda x, b, g=1., pan=0.: gei.add(x, b*BT, g, pan)
def korken(f=330): t = T(.16); return np.sin(2*np.pi*np.cumsum(f+1500*(t/.05)*np.exp(-t/.03))/SR)*np.exp(-t/.028)*1.2+filt(rng.standard_normal(len(t))*np.exp(-t/.005), 1200, 'high')*.6
def pieps(f, d=.20, auf_=.5): t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1+auf_*np.sin(np.pi*t/d)+.05*np.sin(2*np.pi*22*t)))/SR)*np.sin(np.pi*t/d)**.5*.5
def quietsch(f=900, d=.22): t = T(d); return filt(puls(f*(1+.35*np.sin(np.pi*t/d)), len(t), .3), [700, 4500], 'band')*np.sin(np.pi*t/d)**.6*.6
def hupe(f=330, d=.16): n = int(d*SR); t = np.arange(n)/SR; x = saw(m2f(65)*np.ones(n), n)+saw(m2f(69)*np.ones(n), n, .4); return svf(np.tanh(x*1.6), np.full(n, 1900.), 1.6, 0)*np.minimum(1, t/.01)*np.minimum(1, (d-t)/.02)*.5
def motor(d): n = int(d*SR); t = np.arange(n)/SR; f = 38+34*(t/d); x = saw(f, n)+.7*puls(f*2.02, n, .3); return svf(np.tanh(x*1.4), 300+500*t/d, 1.2, 0)*np.minimum(1, t/.10)*np.minimum(1, (d-t)/.15)*.6
def tueren(d, seed=9): x = rauschen(d, 240, 900, 1., .15, .3, seed); n = len(x); return x+(np.sin(2*np.pi*np.cumsum(70+26*np.arange(n)/n)/SR)*np.sin(np.pi*np.arange(n)/n)*.5)[:, None]
def gong(): a, b = glocke(88, 1.5), glocke(84, 1.5); k = int(.72*BT*SR); y = np.zeros(len(b)+k); y[:len(a)] += a; y[k:] += b; return y*.6
def watsche(g=1.): t = T(.20); return (filt(rng.standard_normal(len(t)), [700, 6500], 'band')*np.exp(-t/.018)*1.4+np.sin(2*np.pi*np.cumsum(150+200*np.exp(-t/.01))/SR)*np.exp(-t/.05))*g
def tapp(q): t = T(.06); return np.sin(2*np.pi*np.cumsum((520, 640)[q % 2]*(1+.8*np.exp(-t/.006)))/SR)*np.exp(-t/.013)*.7+filt(rng.standard_normal(len(t))*np.exp(-t/.004), 2500, 'high')*.25
def gurr(d=.55): t = T(d); return np.sin(2*np.pi*np.cumsum(420+70*np.sin(np.pi*t/d))/SR)*(.55+.45*np.sin(2*np.pi*24*t))*np.sin(np.pi*t/d)**.7*.6
def klirr(seed): t = T(.5); r_ = np.random.default_rng(seed); return sum(np.sin(2*np.pi*f*t+f)*np.exp(-t/dd) for f, dd in zip(r_.uniform(2300, 7800, 9), r_.uniform(.03, .16, 9)))*.16+filt(r_.standard_normal(len(t))*np.exp(-t/.02), 3000, 'high')*.4
def glas(i):
    """Krug landet auf der Theke: heller Klang, jeder etwas höher"""
    t = T(.30); f = 1500*2**((i % 10)/12+(i//10)*.16); return (np.sin(2*np.pi*f*t)*np.exp(-t/.060)+.6*np.sin(2*np.pi*f*2.71*t)*np.exp(-t/.030)+.35*np.sin(2*np.pi*f*4.1*t)*np.exp(-t/.016))*.5+filt(rng.standard_normal(len(t))*np.exp(-t/.004), 1500, 'high')*.35+np.sin(2*np.pi*170*t)*np.exp(-t/.020)*.5
def hicks(k=1.):
    """Schluckauf: kurzer, hochschnellender Kehllaut, der abreißt"""
    t = T(.17); f = (210+430*np.minimum(1, t/.085)**1.6)*k; q = puls(f, len(t), .32); h = (filt(q, [620*k, 1300*k], 'band', 2)*1.3+filt(q, [2100, 3300], 'band', 2)*.8)*np.minimum(1, t/.012)*np.where(t < .105, 1, np.exp(-(t-.105)/.006))
    return np.tanh(h*2.2)*.8+filt(rng.standard_normal(len(t))*np.exp(-np.abs(t-.108)/.004), 900, 'high')*.35
# 30 Krüge, Schluckauf, Klappe auf, Leber raus auf die Hand, Transporter, Aufzugtür, zweimal Schluckauf vor dem Chef, Gong
[g_(glas(i), .10+i/30*2.0, .20+.10*(i % 5 == 4)+.18*(i == 29), (-.5, .5)[i % 2]) for i in range(30)]; g_(hicks(), 2.72, .62); g_(boom(.7), 2.12, .35)
g_(klack(1.3), M['raus']+.06, .50, -.2); g_(knarzen(.30, 210), M['raus']+.10, .22, -.2); g_(korken(300), M['raus']+.30, .45); g_(pieps(520, .26, .9), M['raus']+.95, .30, .2); g_(watsche(.6), M['raus']+1.85, .34, .3)
g_(motor(2.6*BT), M['montage'], .42); g_(hupe(), M['montage']+.25, .22, .2); g_(hupe(), M['montage']+.65, .20, .2); g_(rauschen(.55, 500, 4200, .8, .3, .25, 31), M['montage']+1.45, .42, .4)
g_(bremse(.30), M['lift']-.12, .42); g_(glocke(93, 1.0), M['lift']+.02, .34); g_(tueren(1.0*BT), M['lift']+.18, .46); g_(hicks(1.05), M['hicks']+.5, .62, -.2); g_(hicks(.92), M['hicks']+2.5, .66, -.2); g_(boom(.8), wt('n02', 8)-.05, .50); g_(gong(), M['ding']+.05, .40)
# Unter dem Lied (nur eigene Fassung): kleine Tupfer zur stummen Geschichte
e_(klack(1.4), E+.5, .6, -.3); e_(knarzen(.35, 160), E+.6, .4, -.3); e_(watsche(.8), E+2.9, .5, -.3); [e_(korken(280+40*(q % 4)), M['los']+q+.05, .16, (-.5, .5)[q % 2]) for q in range(4)]
[e_(quietsch(620+90*(q % 3), .16), M['nase']+1.45+q, .55) for q in range(6)]; e_(glocke(93, 1.2), M['dingdong'], .55); e_(tueren(.8*BT, 11), M['meeting']-.1, .5); e_(watsche(.7), M['meeting']+2, .5)
[e_(pieps(300+130*q, .30, .7), M['haus']+q, .32) for q in range(3)]; [e_(klirr(60+q), M['drop']+x, .32, .5) for q, x in enumerate((1, 3))]; [e_(gurr(), M['dach']+x, .50, y) for x, y in ((.7, 0), (1.7, .3), (2.6, -.3))]
e_(np.tanh(watsche(1.4)), M['taube']+1.5, .6); e_(boom(.9), M['guenther'], .5); e_(watsche(.8), M['noe']+.05, .6); e_(tueren(.7*BT, 12), M['leber']-.2, .5); e_(pieps(620, .22, .8), M['leber']+.2, .40); e_(quietsch(420, .34), M['leber']+2.6, .5)
[e_(tapp(q), M['leber']+3.8+q*.25, .34) for q in range(8)]; e_(tueren(1.0*BT, 13), M['zu'], .5)
# ---------- Chor (nur eigene Fassung)
TON = {'h01': [(0, 57), (.25, 61), (.5, 64), (.62, 62), (.80, 57)]}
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
SZM, EIM = band(SZ, True), band(EI, False)
# Auf der Eins des Liedes wird alles davor weich geschlossen (kein Rest unter dem fremden Lied)
z = np.arange(N+SR*4)/SR/BT; frei = np.ones(N+SR*4); frei[(z >= E) & (z < A)] = 0; frei = np.where((z >= E-.06) & (z < E), np.minimum(frei, (E-z)/.06), frei)
gm = filt(ger.b, [350, 3800], 'band', 1); zu_ = np.where(z < E, np.minimum(1, np.maximum(0, E-z)/.06), 0)[:, None]; mf = FAHR*zu_*(1-.62*sp)[:, None]*.50; fxs = (ger.b-gm*(.70*sp)[:, None])*(1-.30*sp)[:, None]
alles = SZM*.95+mf+EIM+fxs*.75*np.where(z < E, 1, np.maximum(0, 1-(z-E)*2))[:, None]+gei.b*.7+sprech.b*1.6+chor.b*.80; ohne = (SZM*1.02+mf*1.05+fxs*.78+sprech.b*1.6)*frei[:, None]
VS = round(P['vor']/30*SR)      # so viel fehlt dem Film vorn
aus_ = np.minimum(1, np.maximum(0, END-np.arange(N)/SR)/.12)[:, None]
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda q: fertig((q[0][:N]*aus_)[VS:], H+'ton/'+q[1], q[2]), ((alles, 'mischung.wav', -12.), (ohne, 'ohne-musik.wav', -14.), (SZM*.95+mf+EIM+chor.b*.8, 'nur-musik.wav', -12.))))
    json.dump({'kicks': sorted(set(kicks)), 'dauer': {k: round(v[1], 3) for k, v in st.items()}}, open(H+'ton/huelle.json', 'w'))
    for i in ST:
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); r = lambda x: 20*np.log10(np.sqrt((filt(x[max(0, a-2000):b], [300, 3500], 'band')**2).mean())+1e-9); d = r(sprech.b*1.6)-r(alles-sprech.b*1.6)
        nx = [v for v in ST.values() if v > ST[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i:5s} {ST[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
    p = lambda x, a, b: round(20*np.log10(np.sqrt((x[int(a*BT*SR):int(b*BT*SR)]**2).mean())+1e-9), 1)
    print('Pegel eigene Fassung (dB):', {k: p(alles, a, b) for k, a, b in (('Polka', 2, 10), ('Aufzug', 11, 23), ('Satz', E, D0), ('Bass 1', D0, D0+16), ('Bass 2', D0+16, D0+32), ('Bass 3', D0+32, A), ('Schlussschlag', A, A+1.5))}); print('Fassung mit freiem Platz, dort muss Stille sein:', p(ohne, E, A))
