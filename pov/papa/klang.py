"""Musik, Geräusche und Mischung für "Papa ist noch wach". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: "Humpa-Tekk", 150 Schläge/min, a-Moll: Tuba auf den Schlag, Quetschkommode dazwischen, harte Bassdrum darunter.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/nur-musik.wav, ton/huelle.json (Bassdrum für die Bilder)"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H+'../stil'); from toene import *
P = json.load(open(H+'ablauf.json')); M = P['marken']; ST = P['stimme']; SAT = json.load(open(H+'ton/satz.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR); r7 = np.random.default_rng(7)
wt = lambda i, k=0: ST[i]+SAT[i]['w'][min(k, len(SAT[i]['w'])-1)][1]/BT
bis = lambda i: ST[i]+SAT[i]['d']/BT
def laden(i): a, s = sf.read(H+f'ton/satz/{i}.wav'); return librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
# ---------- Stimmen
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.2, 'n02': 1.15, 'n03': 1.2, 'f01': 1.2, 'f02': 1.15, 'n04': 1.3, 'n06': 1.35, 'n15': 1.35, 'n16': 1.4, 'n17': 1.35, 'n18': 1.2, 'd02': 1.35, 'd04': 1.3, 'm01': 1.2, 'n10': 1.35, 'n11': 1.2, 'n12': 1.12}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.8)/1.65; y = a+filt(a, 3500, 'high')*.35
    if i in ('n17', 'm01'): h = hall(y, 1.1, 5000, .02)*.20; h[:len(y)] += np.c_[y, y]; sprech.add(h, b*BT, LAUT.get(i, 1.05)); continue   # Mama hallt durch die Straße
    sprech.add(y, b*BT, LAUT.get(i, 1.05))
# ---------- eigene Instrumente
def stampf():
    """Bassdrum: kurzer Holzschlag oben, langer verzerrter Bauch"""
    t = T(.36); f = 50+330*np.exp(-t/.007)+95*np.exp(-t/.036); y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.20)*np.minimum(1, (.36-t)/.05); y = np.tanh(y*3.4)*.68; tok = np.sin(2*np.pi*np.cumsum(420+500*np.exp(-t/.004))/SR)*np.exp(-t/.018)*.34
    return y+tok+np.tanh(filt(np.tanh(y*9), [160, 1100], 'band')*1.3)*.20+filt(r7.standard_normal(len(t))*np.exp(-t/.0016), 3500, 'high')*.28
def tuba(m, d=.20):
    """Dickes Blech: Ton rutscht von unten an, Lippen schnarren am Anfang"""
    n = int((d+.12)*SR); t = np.arange(n)/SR; f = m2f(m)*(1-.10*np.exp(-t/.016)); x = saw(f, n)+.55*puls(f*1.002, n, .36)+.8*np.sin(2*np.pi*np.cumsum(f)/SR); y = svf(np.tanh(x*.9), 160+950*np.exp(-t/.09)+260, 1.5, 0); y += filt(x, [380, 620], 'band')*.35
    return np.tanh(y*1.5)*np.minimum(1, t/.007)*np.exp(-np.maximum(0, t-d*.55)/(d*.42))*.72
def quetsche(ms, d=.13):
    """Quetschkommode: Zungen leicht verstimmt, zittert"""
    n = int((d+.07)*SR); t = np.arange(n)/SR; x = sum(puls(m2f(m)*k*(1+.003*np.sin(2*np.pi*6.2*t+i)), n, w)*g for i, m in enumerate(ms) for k, w, g in ((.996, .30, 1), (1.005, .24, 1), (2.004, .18, .55)))/len(ms)/1.9
    return filt(np.tanh(x*1.3), [240, 3600], 'band')*np.minimum(1, t/.006)*np.minimum(1, np.maximum(0, d+.07-t)/.05)*np.exp(-t/(d*1.8))*.9
def blech_(m, d=.18, hoch=1.):
    """Blaskapelle auf Techno: Trompete mit Biss, drei Spieler"""
    n = int((d+.14)*SR); t = np.arange(n)/SR; f = m2f(m)*(1-.035*np.exp(-t/.014))*(1+.007*np.sin(2*np.pi*5.8*t)*np.minimum(1, t/.12)); x = (saw(f, n)+saw(f*1.006, n, .3)+saw(f*.993, n, .6))/2.2+puls(f*.5, n, .4)*.22
    y = svf(np.tanh(x*1.5), 600+(3000*hoch)*np.minimum(1, t/.018)*np.exp(-t/.22)+500, 1.7, 0); return y*np.minimum(1, t/.006)*np.exp(-np.maximum(0, t-d*.6)/(d*.40))*.85
def floete(m, d=.16): n = int((d+.15)*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.012*np.sin(2*np.pi*7*t)); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.18*np.sin(4*np.pi*np.cumsum(f)/SR)+filt(r7.standard_normal(n), [2500, 7000], 'band')*.05)*np.minimum(1, t/.012)*np.exp(-np.maximum(0, t-d*.5)/(d*.5))
def kuhglocke(g=1.): t = T(.22); return filt(np.sign(np.sin(2*np.pi*562*t))+np.sign(np.sin(2*np.pi*845*t)), [520, 3600], 'band')*np.exp(-t/.055)*.35*g
def schnarre(g=1.): t = T(.15); return (filt(rng.standard_normal(len(t)), [1400, 9500], 'band')*np.exp(-t/.040)+np.sin(2*np.pi*np.cumsum(205+140*np.exp(-t/.009))/SR)*np.exp(-t/.045)*.8)*g
# ---------- Musik: a-Moll, Am Dm E Am
G = 33   # a
WURZ = [0, 5, -5, 0]; AKK = [(57, 60, 64, 69), (57, 62, 65, 69), (56, 59, 62, 64), (57, 60, 64, 69)]; TUB = (0, -5, 0, 7)
HOOK = {0:7, 2:7, 3:7, 6:8, 8:7, 10:5, 12:3, 14:2, 16:5, 18:5, 19:5, 22:7, 24:5, 26:3, 28:2, 30:0, 32:2, 34:2, 35:2, 38:3, 40:2, 42:-1, 44:2, 46:5, 48:3, 51:0, 54:3, 56:7, 60:12, 62:7}
FLO = {0:12, 3:15, 6:12, 8:19, 12:15, 14:12, 16:17, 19:20, 22:17, 24:24, 28:20, 30:17, 32:14, 35:17, 38:20, 40:23, 44:20, 46:17, 48:24, 51:19, 54:15, 56:12, 60:24}
GLO = (3, 6, 11, 14, 19, 22, 26, 29)
# k Bassdrum, u Tuba, s Unterbass dazwischen, a Quetschkommode, c Klatschen, o offene Hats, h Sechzehntel, l Blaskapelle, x Flöte, g Kuhglocke, w Wirbel, p Trommeln
auf = wt('p07', 5)-.3; a4 = np.ceil(auf*4)/4; plop = wt('n01', 7)+.15; schl = M['luege']+1.1; tau = wt('n04', 5)-.1; kn = wt('n13', 3)-.1
TEILE = [(0, plop-.1, 'kuahoc', 0), (np.ceil(plop), M['laterne']-.1, 'kuahcg', 4), (np.ceil(M['laterne']), M['luege']-.4, 'kuah', 8), (24.2, 25.8, 'w', 24.2), (M['tanz'], M['stille'], 'kuasohclxgp', M['tanz']),
  (np.ceil(M['normal']), 55, 'ua', 48), (62, wt('d02')-.3, 'kua', 62), (np.ceil(M['uhr']), ST['d03']-.3, 'kuah', 67), (np.ceil(M['ruecken']), ST['d04']-.3, 'kuahg', 74), (np.ceil(M['unser']), ST['d05']-.2, 'kuah', 83), (np.ceil(M['wer']), M['busmann']-.2, 'kuahg', 92), (np.ceil(M['wobus']), M['vorg'], 'kuahp', 102),
  (M['renn']-3.8, M['renn']-.2, 'w', M['renn']-3.8), (M['renn'], M['wohn'], 'kuasohclp', M['renn']), (np.ceil(M['wohn']), M['refrain']-.4, 'kuah', 128), (M['refrain'], M['knie'], 'kuasohclxgp', M['refrain']), (M['knie'], M['holt'], 'kuahg', M['knie']), (np.ceil(M['holt']), M['ueber'], 'kuasohg', 155), (np.ceil(M['ueber']), M['leise']-.1, 'kuasohcl', 164),
  (a4, M['dreh']-.5, 'kuasohclxg', a4), (M['flucht'], M['sack']-.1, 'kuasohclxgp', M['flucht']), (M['wurf']+3, P['ende']-1, 'kuasohclxgp', M['wurf']+3)]
kck, bss, prc, syn, fx = (Spur(N) for _ in range(5)); kicks = []; KI, CL, OH, CH, RD = stampf(), clap(), blech(.070), blech(.015, 8800), blech(.15, 5600)
for v, e, L, a0 in TEILE:
    for b in np.arange(np.ceil(v*4), np.ceil(e*4))/4:
        s = int(round((b-a0)*4)); s4, s16_, s32, s64 = s % 4, s % 16, s % 32, s % 64; bar = int((b-a0)//4) % 4; w = WURZ[bar]; t = b*BT
        if 'k' in L and s4 == 0: kck.add(KI, t); kicks.append(round(t, 4))
        if 'u' in L and s4 == 0: bss.add(tuba(G+w+TUB[(s//4) % 4]+(12 if w < 0 else 0), .21), t+.012, .95)
        if 'u' in L and s16_ in (11, 15): bss.add(tuba(G+w+(12 if s16_ == 11 else 7)+(12 if w < 0 else 0), .08), t, .55)
        if 's' in L and s4 in (2, 3): bss.add(bass(G+w+(12 if w < 0 else 0), BT/4*.9, .15), t, .40)
        if 'a' in L and s4 == 2: syn.add(quetsche(AKK[bar], .12), t, .46, (-.28, .28)[(s//4) % 2])
        if 'a' in L and s16_ == 13: syn.add(quetsche(AKK[bar], .06), t, .26, .1)
        if 'c' in L and s4 == 0 and (s//4) % 2 == 1: prc.add(CL, t, .60); prc.add(schnarre(), t, .22)
        if 'o' in L and s4 == 2: prc.add(OH, t, .28, .1)
        if 'h' in L: prc.add(CH, t, (.05, .14, .08, .17)[s4], -.25)
        if 'x' in L and s4 % 2 == 0: prc.add(RD, t, .055, .35)
        if 'g' in L and s32 in GLO: prc.add(kuhglocke(), t, .20, (.45, -.45)[s32 % 2])
        if 'p' in L and s32 in (7, 15, 23, 27, 30, 31): prc.add(trommel((294, 220, 262, 175)[s32 % 4], .06), t, .28, (-.5, .5)[s32 % 2])
        if 'l' in L and s64 in HOOK: x = blech_(G+36+HOOK[s64], .20 if s64 % 8 == 0 else .13); syn.add(x, t, .44); syn.add(x, t+BT*.75, .08, .5); syn.add(blech_(G+24+HOOK[s64], .13, .6), t, .16, -.35)
        if 'x' in L and s64 in FLO: syn.add(floete(G+48+FLO[s64]-12), t, .12, .3)
        if 'w' in L:
            u = (b-a0)/(e-a0); sch = 4 if u < .3 else (2 if u < .65 else 1)
            if s % sch == 0: prc.add(schnarre(), t, .22+.55*u)
            if s4 == 0 and u < .8: kck.add(KI, t, .8); kicks.append(round(t, 4))
def flaeche(b0, b1, m0, m1, g):
    n = int((b1-b0)*BT*SR); u = np.linspace(0, 1, n); f = m2f(m0+(m1-m0)*u); x = sum(saw(f*k, n, i*.2) for i, k in enumerate((1, 1.006, 1.5, .5)))/4; fx.add(svf(x, 240+650*u, 1.4, 0)*np.minimum(1, np.minimum(u, 1-u)*12)*g, b0*BT)
flaeche(M['luege'], schl, 45, 47, .34); flaeche(M['papa'], M['normal'], 33, 33, .40); flaeche(M['schild'], M['unser'], 40, 40, .36); flaeche(M['latsche'], M['mist'], 33, 40, .55); flaeche(M['dreh'], ST['n17'], 45, 44, .40); flaeche(ST['n17'], M['flucht'], 33, 34, .55); flaeche(M['sack']+1.2, M['wurf']+1.4, 40, 45, .42)
for b, d in ((M['tanz'], 4.5), (M['renn'], 4), (M['refrain'], 3.5), (M['flucht'], 3)): fx.add(anstieg(d*BT, 250, 10500), (b-d)*BT, .5)
for b in (M['tanz'], M['renn'], M['refrain'], M['flucht'], a4, M['wurf']+3): fx.add(hall(blech(.35, 4000)*.4, 1.5, 9000), b*BT, .8); fx.add(boom(.9), b*BT, .34)
# Filterfahrt: unter dem Gespräch nur dumpf aus dem Nebenzimmer, bei jedem Einsatz ganz auf
KURVE = [(0, 15000), (plop, 15000), (M['laterne'], 5200), (M['laterne']+.6, 1500), (M['luege']-.5, 2400), (M['luege'], 9000), (M['tuer'], 700), (24, 1800), (M['tanz']-.1, 7000), (M['tanz'], 18000), (M['stille'], 18000), (M['stille']+.4, 480), (M['normal'], 620), (M['wo'], 620), (M['uhr'], 850), (M['ruecken'], 1100), (M['schild'], 1300), (M['unser'], 1000), (M['wer'], 1400), (M['wobus'], 1700), (M['vorg'], 2000), (M['bus'], 9000), (M['latsche'], 600), (M['mist'], 1500), (M['renn']-.1, 9000), (M['renn'], 18000), (M['wohn']-.05, 18000), (M['wohn']+.1, 900), (M['gruss'], 900), (M['refrain']-.3, 3500), (M['refrain'], 18000), (M['knie'], 18000), (M['knie']+.4, 3000), (M['holt'], 3800), (M['schnell'], 6000), (M['ueber']+1.2, 18000), (M['leise'], 18000), (M['leise']+.4, 600), (auf-.05, 600), (auf, 18000), (M['dreh'], 18000), (M['dreh']+.2, 520), (M['flucht']-.1, 3500), (M['flucht'], 18000), (P['ende'], 18000)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche
ger = Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan)
def peng(): t = T(.5); return np.tanh((rng.standard_normal(len(t))*np.exp(-t/.035)+np.sin(2*np.pi*np.cumsum(60+300*np.exp(-t/.02))/SR)*np.exp(-t/.12))*2.2)*.7
def grille(d, f0=4350): t = T(d); y = np.sin(2*np.pi*f0*t)*(np.sin(2*np.pi*34*t) > .1)*(((t % .62) < .26))*np.minimum(1, np.minimum(t/.2, (d-t)/.1)); return filt(y, [f0*.87, f0*1.2], 'band')
def quietsch(f=900, d=.22): t = T(d); return filt(puls(f*(1+.35*np.sin(np.pi*t/d)), len(t), .3), [700, 4500], 'band')*np.sin(np.pi*t/d)**.6*.6
def feder_(): t = T(1.2); f = 210*(1+.5*np.exp(-t/.25)*np.sin(2*np.pi*13*t)); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*2.7)/SR))*np.exp(-t/.34)*np.minimum(1, t/.003)*.6          # Boing
def korken(): t = T(.16); return np.sin(2*np.pi*np.cumsum(330+1500*(t/.05)*np.exp(-t/.03))/SR)*np.exp(-t/.028)*1.2+filt(rng.standard_normal(len(t))*np.exp(-t/.005), 1200, 'high')*.6
def haeme(m=50, d=.20):
    """Laterne lacht: blecherne Stimme, H-Ä"""
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m)*(1.12-.25*t/d); x = np.tanh(saw(f, n)*1.6)+filt(rng.standard_normal(n), 2500, 'high')*np.exp(-t/.02)*.6; y = svf(x, np.full(n, 720.), 6, 1)+.8*svf(x, np.full(n, 1750.), 7, 1)+.3*svf(x, np.full(n, 2700.), 7, 1); return np.r_[y*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.05), np.zeros(200)]*.6
def lachen(b, n, g=.5, m=52): [g_(hall(haeme(m+(1.5 if q % 2 else 0)-q*.25), .5, 5000)*.9, b+q*.5, g*(1-.03*q), (-.15, .15)[q % 2]) for q in range(n)]
def watsche(g=1.): t = T(.20); return (filt(rng.standard_normal(len(t)), [700, 6500], 'band')*np.exp(-t/.018)*1.4+np.sin(2*np.pi*np.cumsum(150+200*np.exp(-t/.01))/SR)*np.exp(-t/.05))*g
def hupe(d, ms=(58, 62, 65)): n = int(d*SR); t = np.arange(n)/SR; x = sum(saw(m2f(m)*k, n, i*.21) for i, m in enumerate(ms) for k in (1, 1.004))/4; return filt(np.tanh(x*2.4), [240, 3400], 'band')*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.05)*.8
def bong(m=57): x = klong(1.1, 1.3)*.5; g = glocke(m, 2.4); n = max(len(x), len(g)); y = np.zeros(n); y[:len(x)] += x; y[:len(g)] += g*.9; k = watsche(.8); y[:len(k)] += k; return y
def tritt(hart=1., seed=0): r = np.random.default_rng(seed); t = T(.11); return (np.sin(2*np.pi*np.cumsum(70+160*np.exp(-t/.008))/SR)*np.exp(-t/.035)+filt(r.standard_normal(len(t)), [500, 3500], 'band')*np.exp(-t/.014)*.5)*hart
def flapp(): t = T(.09); return filt(rng.standard_normal(len(t)), [900, 5000], 'band')*np.exp(-t/.010)*.9+np.sin(2*np.pi*240*t)*np.exp(-t/.02)*.4      # Latsche auf Asphalt
def knack(s=1): r = np.random.default_rng(s); y = np.zeros(int(.16*SR)); [y.__setitem__(slice(i, i+400), y[i:i+400]+r.uniform(.5, 1)*np.exp(-np.arange(400)/50)*np.sign(r.standard_normal(400))) for i in (r.uniform(0, .07, 7)*SR).astype(int)]; return filt(y, [600, 6500], 'band')*1.6
def tusch(ms, d=.5): n = int((d+.2)*SR); y = sum(np.pad(blech_(m, d, 1.1), (0, max(0, n-int((d+.14)*SR))))[:n] for m in ms)/len(ms)*1.7; return hall(y, 1.0, 7000)
def wahwah(b, g=.4): [g_(tuba_wah(m, d), b+q, g) for m, q, d in ((57, 0, .22), (56, .75, .22), (55, 1.5, .22), (54, 2.25, .8))]
def tuba_wah(m, d): n = int(d*SR); t = np.arange(n)/SR; x = saw(m2f(m)*(1+.02*np.sin(2*np.pi*6*t)), n); return svf(np.tanh(x*1.4), 420+900*np.abs(np.sin(np.pi*t/max(.22, d/2.5)))**1.2, 3.5, 0)*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.05)*.6
def patzer(b, g=.42): g_(tuba(40, .16), b, g); g_(tuba(34, .34), b+.5, g)          # Tuba patzt nach jeder falschen Antwort
def laeuft(a, e, takt, x, g, seed=0): [g_(x(q), b, g*(.85+.3*(q % 2)), (-.3, .3)[q % 2]) for q, b in enumerate(np.arange(a, e, takt))]
# Straße: Birne fliegt weg
g_(tusch((57, 60, 64, 69), .3), 0, .50); g_(boom(1.0), 0, .5); g_(tusch((60, 64, 69), .16), wt('n01', 4), .34); g_(knarzen(.75, 300)*.6, plop-2.0, .30)
g_(korken(), plop, 1.0); g_(boom(.7), plop, .6); g_(feder_(), plop+.1, .55); g_(rauschen(.7, 400, 3200, 1., .05, .5, 4), plop+.05, .34); g_(floete(88, .5), plop+.2, .10)
g_(grille((M['luege']-M['laterne'])*BT), M['laterne'], .05, .5); g_(knarzen(.55, 210)*.5, M['laterne']+.3, .26); g_(glocke(88, .4), wt('n02', 10)-.3, .18); g_(quietsch(620, .22), wt('n02', 10)-.3, .20, .3)
# Sackgasse, Laterne lacht, Schlüssel, Tür
laeuft(M['luege'], schl-.1, .33, lambda q: tritt(1., q), .6); g_(watsche(1.2), schl, .9); g_(boom(.7), schl, .6); lachen(schl+.6, 6, .55); lachen(M['tuer']+.1, 1, .2, 48)
g_(grille((M['tanz']-M['tuer'])*BT), M['tuer'], .07, -.4)
for q, z in enumerate((.9, 2.0, 3.1)): g_(klack(1.), M['tuer']+z, .62, (.3, -.2, 0)[q]); g_(strich(.09), M['tuer']+z+.08, .40, (.3, -.2, 0)[q]); g_(glocke(98, .25), M['tuer']+z, .14)
g_(klack(1.2), M['tuer']+3.55, .5); g_(hall(knarzen(1.9*BT, 95), .8, 5000)*.9, tau, .72); g_(hall(knarzen(1.6*BT, 230), .6, 6000)*.4, tau+.2, .5)
# Klick: Licht an, Stille
g_(bremse(.62), M['stille']-.05, .62); g_(klack(1.4), M['stille'], .8); g_(boom(.5), M['stille'], .35); g_(grille((M['wo']-M['stille']-1.6)*BT), M['stille']+1.4, .075, .3)
for b in np.arange(M['stille']+2, M['renn']-5, 2.0): g_(klack(.45) if int(b) % 4 else trommel(1400, .012), b, .13, -.4)          # Wanduhr
g_(hall(tuba(28, .6), 1.4, 1500)*.8, M['papa']+.1, .55); g_(boom(1.1), M['papa']+.1, .45)
# Falsche Antworten
wahwah(wt('d01', 3)+1.4, .30)
patzer(bis('d02')+.1); patzer(bis('d03')+.05); g_(quietsch(500, .2), ST['d04']-.5, .16, -.2)
o = wt('n08', 3); g_(klong(1.6, .5), o-.7, .32); g_(tusch((52, 56, 59, 64), .5), o, .55); g_(boom(1.0), o, .5); g_(klong(1.3, .3), ST['d05']+.2, .20); patzer(bis('d05')+.05, .36)
g_(tuba(45, .16), wt('b01', 1)+.95, .4); g_(tuba(40, .22), wt('b01', 1)+1.4, .4); patzer(bis('b01')-.1, .34)
g_(hall(hupe(1.30*BT), .7, 5000), M['bus'], .80); g_(hall(hupe(.8*BT), .7, 5000), M['bus']+1.5, .70); g_(boom(1.2), M['bus'], .7); g_(filt(rauschen((M['latsche']-M['bus'])*BT, 90, 130, 1.2, .1, .1, 9), 400), M['bus'], .9)
la, w9 = M['latsche'], wt('n09', 4)-.1; g_(hall(boom(1.4), 1.2, 1500), la, .7); g_(knarzen(.9, 120)*.5, la+1.4, .30); g_(korken()*.8, w9-.6, .5); g_(rauschen(.35, 600, 4200, 1., .02, .25, 71), w9, .55); g_(tusch((45, 51, 57, 60), .5), w9, .42); [g_(herz(), b, .55) for b in np.arange(la+.5, M['mist'], 1.5)]
g_(tusch((57, 63, 69), .25), ST['f01']-.05, .40); g_(tusch((57, 60, 64, 69, 76), .4), wt('f01', 1)-.1, .5); g_(boom(1.1), wt('f01', 1)-.1, .7)
# Verfolgung
laeuft(M['renn'], M['zaun'], .33, lambda q: tritt(1., q), .45); laeuft(M['renn']+.15, M['zaun'], .45, lambda q: flapp(), .30)
g_(rauschen(.4, 500, 3000, 1., .05, .2, 72), M['zaun']+.3, .5, -.3); g_(rauschen(.4, 500, 3000, 1., .05, .2, 73), M['zaun']+1.1, .5, .3); g_(klack(1.2), M['zaun']+.9, .4); g_(boom(.4), M['zaun']+1.6, .7); g_(boom(.4), M['wohn']-.1, .7)
g_(hall(peng(), .5, 4000)*.6, M['wohn'], .5); laeuft(M['wohn']+.2, ST['d06']-.5, .33, lambda q: tritt(.9, q), .5); laeuft(bis('d06'), M['gruss'], .33, lambda q: tritt(.9, q), .5); laeuft(M['gruss'], M['refrain'], .45, lambda q: flapp(), .5); g_(knirsch(3), ST['d06']+1.5, .3, -.4); g_(knirsch(5), ST['o01']-.4, .3, -.4); g_(glocke(84, .5), ST['o01']-.05, .14, -.5)
laeuft(M['refrain'], M['knie'], .5, lambda q: flapp(), .22); g_(tusch((57, 64, 69), .2), wt('n13', 2), .30)
for q, b in enumerate(np.arange(kn, M['holt'], .5)): g_(knack(q+1), b, .55+.35*(q % 2), (-.4, .4)[q % 2])
for w, g in ((wt('n13', 5), 1.1), (wt('n13', 6)-.2, 1.2)): g_(hall(knack(40), .4, 7000), w, g); g_(trommel(300, .04), w, .5)
laeuft(M['holt'], M['ueber'], .25, lambda q: flapp(), .30); g_(rauschen(1.6*BT, 300, 6500, 1.3, .5, .3, 81), M['ueber']+.7, 1.0, .3); g_(rauschen(1.2*BT, 4500, 400, 1.2, .05, .6, 82), M['ueber']+1.9, .8, -.4); g_(tusch((57, 64, 69, 76), .2), M['ueber']+1.5, .28)
# Leise: nur noch Schritte
g_(bremse(.6), M['leise']-.05, .55); laeuft(M['leise']+.2, auf-.2, 1.0, lambda q: tritt(.8, q), .50); laeuft(M['leise']+.7, auf-.2, 1.0, lambda q: flapp(), .42); g_(grille((auf-M['leise']-1.5)*BT), M['leise']+1.2, .07, .4)
g_(quietsch(400, .2), M['auch']+.1, .14); g_(tusch((57, 60, 64, 69, 72, 76), .7), auf, .62)
t = T(.8); trö = lambda m, d: filt(np.tanh(saw(m2f(m)*(1+.35*np.minimum(1, T(d)/.12)), len(T(d)))*2), [500, 4200], 'band')*np.minimum(1, T(d)/.02)*np.minimum(1, (d-T(d))/.05)
g_(trö(63, .55), auf+.25, .24, -.4); g_(trö(68, .45), auf+.75, .16, .5); g_(peng(), auf, .30)
# Mama
g_(bremse(.8), M['dreh']-.5, .55); g_(knarzen(.7, 100)*.4, M['dreh']+.4, .25); [g_(hall(tritt(1.1, 7)+0, 1.0, 2500)*.9, b, .8) for b in np.arange(ST['n17']+.6, M['flucht']-.6, 1.5)]; [g_(hall(flapp(), .9, 5000), b+.12, .32) for b in np.arange(ST['n17']+.6, M['flucht']-.6, 1.5)]
m0 = ST['n17']; g_(hall(boom(1.6), 1.6, 1500), m0-.1, 1.0); g_(tusch((33, 39, 45, 51), .9), m0-.1, .50); g_(tusch((36, 42, 48), .5), wt('n18', 1), .30)
for q in (0, 1): g_(hall(watsche(.7), .6, 5000), wt('n18', 2)-.1+q*.5, .55, (-.4, .4)[q])
[g_(herz(), b, .5) for b in np.arange(M['morgen']-1.5, M['flucht']-1, 1.5)]
# Flucht, Sackgasse, zwei Latschen
laeuft(M['flucht'], M['flucht']+3, .33, lambda q: tritt(1., q), .35); laeuft(M['flucht'], M['flucht']+3, .4, lambda q: flapp(), .28); g_(glocke(88, .4), M['flucht']+3, .22)
s0 = M['sack']; g_(watsche(1.3), s0+1, .9); g_(hall(boom(1.0), .8, 2000), s0+1, .8); g_(bremse(.5), s0-.05, .4); lachen(s0+1.4, 3, .55, 54); [g_(hall(flapp(), .9, 5000), b, .45) for b in (s0+2.3, s0+3.0, s0+3.7)]
w = M['wurf']; g_(rauschen(.45, 500, 3500, 1.2, .1, .3, 91), w+.45, .7); g_(rauschen(.35, 3000, 700, 1.2, .15, .05, 92), w+1.0, .6, -.4); g_(rauschen(.35, 3000, 700, 1.2, .15, .05, 93), w+2.0, .6, .4)
for q, (z, m) in enumerate(((1.5, 57), (2.5, 64))): g_(hall(bong(m), 1.4, 6000), w+z, .95, (-.3, .3)[q]); g_(boom(.7), w+z, .6)
lachen(w+4.5, 4, .50, 54); g_(tusch((45, 57, 60, 64, 69), .5), P['ende']-1, .62); g_(boom(1.1), P['ende']-1, .8); g_(hall(kuhglocke(), .6), P['ende']-.5, .4)
# ---------- Chor: Psst! Psst! Ganz leise! / Lauf! Lauf! Herr Papa!
TON = [[(0, 64), (.4, 69)], [(0, 64), (.4, 67)], [(0, 69), (.35, 67), (.6, 64)], [(0, 69), (.5, 64)], [(0, 72), (.5, 67)], [(0, 76), (.35, 72), (.6, 69)]]
def singe(i, k, b, g=1.):
    a = laden(i); a = a/rms(a)*.2; d = BT*(1.95 if i in ('h02', 'h04') else .94); a = librosa.effects.time_stretch(a, rate=len(a)/SR/(d*.96)); z = vocoder(a, TON[k], d)*.80; m = min(len(a), len(z)); z[:m] += np.tanh(a[:m]*3)*(.42 if i == 'h01' else .24); h = hall(z, .45, 6000)*.3; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, g*(1.25 if i == 'h01' else 1.))
for b, i, k in P['chor']: singe(i, k, b)
for q, b in enumerate((M['flucht']+4, M['flucht']+5)): singe('h03', 3+q, b, .8)
# ---------- Mischung
duck = np.ones(N+SR*4)
for t in kicks: i = int(t*SR); n = int(.20*SR); u = np.linspace(0, 1, n); duck[i:i+n] = np.minimum(duck[i:i+n], .15+.85*u**1.3)
D = duck[:, None]; mus = np.zeros((N+SR*4, 2))
def plus(x, g): m = min(len(x), len(mus)); mus[:m] += x[:m]*g
plus(bss.b*D, .36); plus(filt(syn.b, 180, 'high')*(.25+.75*D), .80); plus(hall(syn.b[:N], 1.0, 6000)*.16, .6); plus(prc.b, .62); plus(hall(prc.b[:N], .5, 7000)*.09, .7)
for c in (0, 1): mus[:, c] = np.where(fk > 17500, mus[:, c], svf(mus[:, c], fk, .9, 0))
plus(fx.b*(.35+.65*D), .42); sp = np.clip(pegel(sprech.b)/.18, 0, 1)
mitte = filt(mus, [350, 3800], 'band', 1); mus = mus-mitte*(.84*sp)[:, None]; mus *= (1-.42*sp)[:, None]
kf = np.clip(np.log(fk/300)/np.log(18000/300), .45, 1); kl_ = kck.b.copy(); dumpf = filt(kl_, 220); kd = (kl_*kf[:, None]+dumpf*(1-kf)[:, None])*(.56*(1-.18*sp))[:, None]; gm = filt(ger.b, [350, 3800], 'band', 1); fxs = (ger.b-gm*(.74*sp)[:, None])*(1-.30*sp)[:, None]
sang = chor.b*.74*(1-.3*sp)[:, None]; alles = kd+mus+fxs*.75+sprech.b*1.6+sang; ohne = fxs*.8+sprech.b*1.6
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda q: fertig(q[0][:N], H+'ton/'+q[1], q[2]), ((alles, 'mischung.wav', -12.), (ohne, 'ohne-musik.wav', -15.), (kd+mus+chor.b*.72, 'nur-musik.wav', -12.))))
    json.dump({'kicks': sorted(set(kicks)), 'dauer': {k: round(v[1], 3) for k, v in st.items()}}, open(H+'ton/huelle.json', 'w'))
    for i in ST:
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); r = lambda x: 20*np.log10(np.sqrt((filt(x[max(0, a-2000):b], [300, 3500], 'band')**2).mean())+1e-9); d = r(sprech.b*1.6)-r(alles-sprech.b*1.6)
        nx = [v for v in ST.values() if v > ST[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i:5s} {ST[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
