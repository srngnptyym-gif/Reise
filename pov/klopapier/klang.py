"""Musik, Geräusche und Mischung für "Klopapier leer". Raster und Schnittmarken aus ablauf.json.
Eigenes Stück: hüpfender harter Techno, 150 Schläge/min, f-Moll, Tonnenbass zwischen den Schlägen.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/nur-musik.wav, ton/huelle.json (Bassdrum für die Bilder)"""
import json, os, sys
import numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H+'../stil'); from toene import *
P = json.load(open(H+'ablauf.json')); M = P['marken']; ST = P['stimme']; SAT = json.load(open(H+'ton/satz.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR); r7 = np.random.default_rng(7)
wt = lambda i, k=0: ST[i]+SAT[i]['w'][min(k, len(SAT[i]['w'])-1)][1]/BT
bis = lambda i: ST[i]+SAT[i]['d']/BT
def laden(i): a, s = sf.read(H+f'ton/satz/{i}.wav'); return librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
# ---------- Stimmen
sprech, chor = Spur(N), Spur(N); st = {}; LAUT = {'n01': 1.18, 'n02': 1.15, 'n05': 1.2, 'f01': 1.15, 'f02': 1.15, 'n22': 1.25, 't02': 1.25, 'n20': 1.15, 'n21': 1.2, 'n16': 1.12, 'n04': 1.3, 'n15': 1.25, 'd03': 1.45, 'n24': 1.12}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.8)/1.65; y = a+filt(a, 3500, 'high')*.35
    if i in ('n09', 'n09b', 'f02', 'd02', 'd03'): h = hall(y, .5, 4500, .008)*.22; h[:len(y)] += np.c_[y, y]; sprech.add(h, b*BT, LAUT.get(i, 1.05)); continue   # im Bad hallt es
    sprech.add(y, b*BT, LAUT.get(i, 1.05))
# ---------- eigene Instrumente
def hart():
    """Bassdrum mit Dreck und Nachbrummen"""
    t = T(.37); f = 48+260*np.exp(-t/.011)+70*np.exp(-t/.05); y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.24)*np.minimum(1, (.37-t)/.06); y = np.tanh(y*4.2)*.62+np.tanh(filt(np.tanh(y*7), [120, 900], 'band')*1.5)*.26
    return y+filt(r7.standard_normal(len(t))*np.exp(-t/.002), 3000, 'high')*.3
def donk(m, d=.17):
    """Der hüpfende Tonnenbass: kurzer hohler Ton mit Knick nach unten"""
    t = T(d+.1); f = m2f(m); p = 2*np.pi*np.cumsum(f*(1+1.3*np.exp(-t/.012)))/SR; x = np.sin(p+2.6*np.exp(-t/.05)*np.sin(2*p))+.45*np.sin(2*p+1.4*np.exp(-t/.03)*np.sin(3*p)); return np.tanh(x*1.5)*np.exp(-t/d)*np.minimum(1, t/.002)*.8
def rave(ms, d=.17):
    n = int((d+.12)*SR); t = np.arange(n)/SR; x = sum(saw(m2f(m)*k*(1+.012*np.exp(-t/.02)), n, .13*i+.31*j)*g for i, m in enumerate(ms) for j, (k, g) in enumerate(((.993, 1), (1, 1), (1.007, 1), (.5, .5))))/len(ms)/1.8
    return svf(np.tanh(x*1.6), 500+7000*np.exp(-t/.10), 1.1, 0)*np.exp(-t/d)*np.minimum(1, t/.002)*.8
def acid(m, d, hoch, akz): n = int(d*SR); t = np.arange(n)/SR; x = saw(m2f(m), n); return np.tanh(svf(x, 200+(900+2600*hoch)*(.5+.9*akz)*np.exp(-t/.06), 7, 0)*1.4)*np.minimum(1, t/.002)*np.minimum(1, (d-t)/.012)*.5
def lead(m, d=.20): n = int((d+.2)*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.02*np.exp(-t/.01)); x = (puls(f, n, .5)+saw(f*1.004, n, .2)+puls(f*2.003, n, .3)*.35)*.45; return svf(x, 900+6500*np.exp(-t/.14), 1.5, 0)*np.exp(-t/d)*np.minimum(1, t/.002)
def schnarre(g=1.): t = T(.16); return (filt(rng.standard_normal(len(t)), [1100, 9000], 'band')*np.exp(-t/.045)+np.sin(2*np.pi*np.cumsum(190+120*np.exp(-t/.01))/SR)*np.exp(-t/.05)*.8)*g
# ---------- Musik: f-Moll
G = 29   # f
WURZ = [0, 0, -4, -2]; AKK = [(53, 60, 63, 68), (53, 60, 63, 68), (49, 56, 60, 65), (51, 58, 62, 67)]
DONK = {2:0, 6:0, 10:0, 14:0, 11:12, 15:7, 18:0, 22:0, 26:0, 30:12, 27:7, 31:3}           # hüpft zwischen den Schlägen
HOOK = {0:0, 2:0, 3:0, 6:3, 8:7, 11:5, 14:3, 16:5, 18:5, 19:3, 22:0, 24:-2, 27:0, 30:3}; HOOK2 = {0:0, 2:0, 3:0, 6:3, 8:8, 11:7, 14:5, 16:7, 18:7, 19:10, 22:7, 24:5, 26:3, 28:2, 30:-2}
RAVE = (3, 6, 11, 14, 19, 22, 27, 30); ACID = [0, 0, 12, 0, 3, 0, 0, 15, 0, 10, 0, 12, 0, 7, 3, 0]
# k Bassdrum, b Donk, s tiefer Bass, c Klatschen, o offene Hats, h Sechzehntel, a Rave-Akkorde, l Hook, x Hook doppelt, q Acid, w Wirbel, p Trommeln
TEILE = [(0, 8, 'kbhocap', 0), (8, M['klingel']-2.0, 'kbho', 0), (np.ceil(M['klingel']), M['normal'], 'kbh', 14), (np.ceil(M['normal']), ST['d01']-.4, 'kbohp', 22), (32, 33.6, 'w', 32), (M['tanz'], M['stille'], 'kbscohalx', M['tanz']), (56, M['spiegel'], 'kbhp', 56), (np.ceil(M['spiegel']), ST['d02']-.3, 'kb', 60), (np.ceil(M['sitz']), ST['f02']-.2, 'kb', 68), (np.ceil(M['handy']), M['falsch']-.3, 'kbhop', 78),
  (np.ceil(M['tippen']), M['umschlag']-.1, 'kbhopa', 93), (np.ceil(M['spuelen']), M['handtuch'], 'kbhp', 108), (np.ceil(M['handtuch']), wt('n15', 9)+.3, 'kbhop', 114), (np.ceil(M['steigt']), M['fall']-.4, 'kbhoa', 124), (127, M['fall']-.2, 'w', 127), (136, wt('n17', 4)-.3, 'kb', 136), (np.ceil(wt('n19', 2)), M['rohr'], 'kbh', 160), (np.ceil(M['rohr']), 168, 'kbhp', 164), (168, M['regen']-.4, 'w', 168), (M['regen'], M['anruf'], 'kbscohalxqp', M['regen']), (M['anruf'], M['falschhaus'], 'kb', 196),
  (207, M['papier']-.6, 'kbh', 207), (M['papier'], P['ende']-1, 'kbscohalxq', M['papier'])]
kck, bss, prc, syn, fx = (Spur(N) for _ in range(5)); kicks = []; KI, CL, OH, CH, RD = hart(), clap(), blech(.075), blech(.016, 8500), blech(.16, 5500)
for v, e, L, a0 in TEILE:
    for b in np.arange(np.ceil(v*4), np.ceil(e*4))/4:
        s = int(round((b-a0)*4)); s4, s16_, s32 = s % 4, s % 16, s % 32; bar = int((b-a0)//4) % 4; w = WURZ[bar]; t = b*BT
        if 'k' in L and s4 == 0: kck.add(KI, t); kicks.append(round(t, 4))
        if 'b' in L and s32 in DONK: d = DONK[s32]; bss.add(donk(G+12+w+d, .15 if s4 == 2 else .09), t, .95 if s4 == 2 else .55)
        if 's' in L and s4 in (1, 2, 3): bss.add(bass(G+w, BT/4*.92, .15), t, .42)
        if 'c' in L and s16_ in (4, 12): prc.add(CL, t, .75); prc.add(schnarre(), t, .3)
        if 'o' in L and s4 == 2: prc.add(OH, t, .5, .1)
        if 'h' in L: prc.add(CH, t, (.10, .24, .12, .28)[s4], -.25)
        if 'q' in L and s4 % 2 == 0: prc.add(RD, t, .12, .35)
        if 'p' in L and s32 in (3, 7, 14, 19, 23, 27, 29): prc.add(trommel((262, 196, 262, 156)[s32 % 4], .06), t, .24, (-.5, .5)[s32 % 2])
        if 'a' in L and s32 in RAVE: syn.add(rave(AKK[bar]), t, .42, (-.25, .25)[s32 % 2])
        if 'l' in L:
            hk = HOOK if int((b-a0)//8) % 2 == 0 else HOOK2
            if s32 in hk:
                x = lead(G+36+hk[s32]); syn.add(x, t, .34); syn.add(x, t+BT*.75, .09, .5)
                if 'x' in L: syn.add(lead(G+48+hk[s32], .12), t, .13, -.3)
        if 'q' in L: syn.add(acid(G+12+w+ACID[s16_], BT/4*.95, .5+.5*np.sin(s/21), s % 3 == 0), t, .20, .15)
        if 'w' in L:
            u = (b-a0)/(e-a0); sch = 4 if u < .35 else (2 if u < .7 else 1)
            if s % sch == 0: prc.add(schnarre(), t, .25+.55*u)
            if s4 == 0 and u < .8 and 'k' not in L: kck.add(KI, t, .8); kicks.append(round(t, 4))
def flaeche(b0, b1, m0, m1, g):
    n = int((b1-b0)*BT*SR); u = np.linspace(0, 1, n); f = m2f(m0+(m1-m0)*u); x = sum(saw(f*k, n, i*.2) for i, k in enumerate((1, 1.007, 1.5, .5)))/4; fx.add(svf(x, 260+700*u, 1.4, 0)*np.minimum(1, np.minimum(u, 1-u)*12)*g, b0*BT)
flaeche(0, M['matte'], 41, 42, .30); flaeche(M['falsch'], M['tippen'], 41, 41, .42); flaeche(M['opa'], M['geld'], 41, 42, .34); flaeche(M['geld'], M['rohr'], 40, 41, .46); flaeche(M['rohr'], M['regen']-.4, 41, 60, .50)
for b, d in ((M['tanz'], 3.6), (M['regen'], 7.6), (M['papier'], 3.4), (M['fall'], 4)): fx.add(anstieg(d*BT, 250, 10500), (b-d)*BT, .5)
for b in (M['tanz'], M['regen'], M['papier'], M['refrain']): fx.add(hall(blech(.35, 4000)*.4, 1.5, 9000), b*BT, .8); fx.add(boom(.9), b*BT, .34)
# Filterfahrt: der Beat kommt erst nur dumpf aus dem Kopf, bei jedem Einsatz ganz auf
KURVE = [(0, 14000), (6.5, 9000), (M['matte']+.3, 1800), (M['klingel'], 500), (M['normal'], 750), (M['thomas'], 1300), (31, 2600), (M['tanz']-.1, 7000), (M['tanz'], 18000), (M['stille'], 18000), (M['stille']+.5, 500), (55, 1200), (M['gang'], 6000), (M['spiegel'], 3000), (M['spiegel']+.4, 420), (M['sitz'], 420), (M['handy']-.1, 500), (M['handy'], 1600), (M['falsch'], 3800), (M['tippen'], 1800), (M['umschlag'], 7000), (M['spuelen'], 1500), (M['handtuch'], 2600), (M['steigt'], 2200), (M['fall'], 9500), (M['garten'], 380), (M['opa'], 380), (M['geld'], 600), (M['rohr'], 1300), (M['regen']-.1, 11000), (M['regen'], 18000), (M['anruf'], 18000), (M['anruf']+.3, 520), (M['falschhaus'], 520), (206, 500), (M['papier']-.1, 4500), (M['papier'], 18000), (P['ende'], 18000)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche
ger = Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan)
def klirr(seed=1, d=.9):
    r = np.random.default_rng(seed); y = np.zeros((int((d+.5)*SR), 2))
    for _ in range(38): x = glocke(r.uniform(92, 116), r.uniform(.12, .5)); i = int(r.exponential(.13)*SR); p = r.uniform(.2, .8); n = min(len(x), len(y)-i); y[i:i+n] += np.c_[x*p, x*(1-p)][:n]*r.uniform(.1, .5)
    return y
def peng(): t = T(.5); return np.tanh((rng.standard_normal(len(t))*np.exp(-t/.035)+np.sin(2*np.pi*np.cumsum(60+300*np.exp(-t/.02))/SR)*np.exp(-t/.12))*2.2)*.7
def hupe(): t = T(.34); f = np.where(t < .15, 420, 300)*(1+.02*np.sin(2*np.pi*30*t)); return filt(np.tanh(saw(f, len(t))*2), [500, 2600], 'band')*np.minimum(1, t/.008)*np.minimum(1, (.34-t)/.03)*np.where(np.abs(t-.15) < .012, .2, 1)
def grille(d):
    t = T(d); y = np.sin(2*np.pi*4350*t)*(np.sin(2*np.pi*34*t) > .1)*(((t % .62) < .26))*np.minimum(1, np.minimum(t/.2, (d-t)/.1)); return filt(y, [3800, 5200], 'band')
def vogel(seed=1): r = np.random.default_rng(seed); t = T(.11); return np.concatenate([np.r_[np.sin(2*np.pi*np.cumsum(r.uniform(2600, 3600)*(1+.25*np.sin(2*np.pi*t/.11*r.uniform(.5, 1.4))))/SR)*np.sin(np.pi*t/.11), np.zeros(int(r.uniform(.02, .07)*SR))] for _ in range(4)])
def ruelps(): t = T(.72); f = 92*(1-.45*t)*(1+.10*np.sin(2*np.pi*17*t)+.05*np.sin(2*np.pi*41*t)); x = np.tanh(saw(f, len(t))*2+rng.standard_normal(len(t))*.25); u = t/.72; return (svf(x, 520+500*np.sin(np.pi*u), 4, 1)+.6*svf(x, 1150+350*np.sin(np.pi*u*1.3), 5, 1))*np.minimum(1, t/.03)*np.minimum(1, (.72-t)/.12)*.8
def kasse():
    x = np.zeros(int(1.4*SR)); k = klack(.7); x[:len(k)] += k
    for d, m in ((.07, 95), (.13, 100)): g = glocke(m, 1.2); i = int(d*SR); x[i:i+len(g)] += g*.6
    return x
def quietsch(f=900, d=.22): t = T(d); return filt(puls(f*(1+.35*np.sin(np.pi*t/d)), len(t), .3), [700, 4500], 'band')*np.sin(np.pi*t/d)**.6*.6
def pfiff(d): t = T(d); u = t/d; return np.sin(2*np.pi*np.cumsum(1900*(.22)**u*(1+.01*np.sin(2*np.pi*7*t)))/SR)*np.minimum(1, t/.05)*.5
def dingdong(b, g=.5): g_(hall(glocke(76, 1.6), 1.0, 6000)*.8, b, g); g_(hall(glocke(72, 2.0), 1.0, 6000)*.8, b+.95, g)
def abwaerts(b, n=5, m=77): [g_(pluck(m-3*k, .06), b+k*.16, .16) for k in range(n)]
def schritt(): return filt(boom(.18), 900)*.6+trommel(130, .045)*.5
# Haustür
s1, s2 = wt('n01', 7)+.1, wt('n01', 8)+.55
g_(hall(rave((41, 48, 53, 56), .35), 1.2, 6000), 0, .42); g_(boom(1.0), 0, .5); g_(hall(rave((53, 56, 60), .2), .9), wt('n01', 5), .28)
for s, p in ((s1, -.4), (s2, .4)): g_(hall(peng(), 1.1, 6000)*.6, s, .75, p); g_(klirr(int(s*10)), s+.05, .55)
nein = M['klingel']-2.0; g_(hall(rave((29, 36, 41), .5), 1.0, 3000), nein, .62); g_(boom(1.1), nein, .7); g_(quietsch(500, .3), wt('n02', 4)-.2, .16)
a = M['klingel']
for z in (1.1, 2.3, 3.5): g_(trommel(150, .05), a+z, .5); g_(filt(boom(.2), 700), a+z, .4)
dingdong(a+4.7, .42); g_(knarzen(.75, 140)*.5, M['thomas']-1.3, .20); g_(filt(boom(.3), 600), M['thomas']-1.4, .3)
nase = wt('d01', 1); g_(hupe(), nase, .62); abwaerts(nase+.9)
# Tanz und Stille
g_(bremse(.62), M['stille']-.05, .62); g_(boom(.5), M['stille'], .3); g_(grille((M['gang']-M['stille']-1.6)*BT), M['stille']+1.4, .085, .3); abwaerts(M['stille']+1.0); g_(klong(3.2, .06), M['stille']+2.2, .12)
for q in range(7): g_(schritt(), M['gang']+.2+q*.5, .6, (-.3, .3)[q % 2])
for z, p in ((1.5, .5), (2.9, -.5)): g_(boom(.4), M['gang']+z, .7, p); g_(trommel(110, .06), M['gang']+z, .6, p)
g_(filt(boom(.3), 700), M['spiegel']-.1, .6); g_(klack(.8), M['spiegel']+.1, .2)
for b in np.arange(M['spiegel']+.8, M['sitz'], 1.7): g_(hall(blase(1100, .045), .8, 5000), b, .22, .3)
abwaerts(wt('d02', 0)+.9, 4, 72); l = wt('n09', 4)
for q in range(7): g_(klack(.5), l-.1+q*.13+q*q*.012, .16, .3)
g_(boom(.7), l, .4); g_(hall(rave((41, 47, 53), .25), .8, 4000), ST['f02']-.05, .42); g_(quietsch(700, .25), l+.5, .10, .3)
# Handy: tippen im selben Takt wie im Bild
t1, t2, ab_ = wt('n10', 5)-1.0, wt('n10', 6)-.5, M['falsch']-.9
for i in range(16): z = t1+i*(t2-t1)/7 if i < 7 else t2+(i-7)*(ab_-.5-t2)/9; g_(klack(.55), z, .26, .2); g_(pluck(84+(i*5) % 7, .03), z, .10, .2)
g_(rauschen(.35, 600, 5200, 1., .02, .2, 13), ab_, .45); g_(pluck(89, .1), ab_+.3, .2)
f = wt('n11', 2); g_(hall(boom(1.6), 1.4, 1500), M['falsch']+.1, .9); g_(hall(rave((29, 35, 41, 47), .6), 1.4, 4500), M['falsch']+.1, .55); g_(hall(rave((41, 44, 47, 50), .4), 1.2, 5000), f, .5); g_(boom(1.0), f, .6)
for i in range(5):
    z = M['tippen']+.9+i*1.05
    for k, m in enumerate((84, 91)): g_(glocke(m, .5), z+k*.18, .26, (-.3, .3)[i % 2])
for b in np.arange(M['tippen'], M['umschlag']-.2, .125): g_(klack(.4), b, .07, r7.uniform(-.8, .8))
# Umschlag: himmlisch
u0 = wt('n13', 2)-.3; n = int(3.6*BT*SR); tt = np.arange(n)/SR; x = sum(np.sin(2*np.pi*m2f(m)*tt*(1+.002*np.sin(2*np.pi*5*tt+m)))*.2+svf(saw(m2f(m), n, m*.1), np.full(n, 1500.), 1.2, 1)*.10 for m in (65, 69, 72, 77, 81)); g_(hall(x*np.sin(np.pi*np.linspace(0, 1, n))**.6, 2.0, 7000)*.6, u0, .42)
for k in range(9): g_(glocke(89+[0, 4, 7, 12][k % 4], .7), u0+k*.18, .10, (k-4)*.2)
for k, i in enumerate((3, 4, 5)): g_(quietsch(420+60*k, .16), wt('n13', i), .22); g_(pluck(65+[0, 4, 7][k], .2), wt('n13', i), .26)
# Spülen, überlaufen
s, ue = wt('n14', 1), wt('n14', 4)-.2; g_(klack(1.), s, .5); g_(rauschen(2.4*BT, 700, 2600, .8, .06, .3, 21), s, .75); t = T(1.6*BT); g_(svf(saw(90+60*np.sin(2*np.pi*9*t), len(t)), 400+500*np.sin(2*np.pi*4*t)**2, 5, 1)*np.minimum(1, t/.05)*np.minimum(1, (1.6*BT-t)/.1), s+1.3, .30)
g_(boom(.9), ue, .6); g_(blasen((M['handtuch']-ue)*BT, 60, 22, 180, 700), ue, .55); g_(rauschen((M['steigt']-ue)*BT, 500, 800, .7, .2, .5, 23), ue, .30)
stp, iss, weg = wt('n15', 5), wt('n15', 7)-.1, wt('n15', 9)+.5
for q in range(4): g_(filt(rauschen(.18, 500, 1800, 1., .02, .08, 30+q), 200, 'high'), M['handtuch']+.5+q*.9, .5); g_(blasen(.2, 8, q), M['handtuch']+.6+q*.9, .3)
for q in range(int(weg-iss)+1): g_(knirsch(q+1), iss+q, .8, (-.3, .3)[q % 2]); g_(blase(260, .09), iss+q+.45, .5); g_(klack(.6), iss+q, .25)
g_(hall(ruelps(), .6, 3000)*.8, weg, .85); g_(pluck(79, .1), wt('d03', 0)+1.2, .14)
# Wasser steigt, Fenster, Fall
g_(rauschen((M['fall']-M['steigt'])*BT, 350, 2400, .8, .3, .1, 41), M['steigt'], .65); g_(blasen((M['fall']-M['steigt'])*BT, 60, 42, 200, 900), M['steigt'], .32); f = wt('n16', 3)-.2; g_(quietsch(1100, .18), M['steigt']+2.6, .30, .4); g_(quietsch(1250, .14), M['steigt']+3.2, .24, .4); g_(klack(1.), f+.3, .5); g_(knarzen(.4, 260)*.5, f+.3, .2)
g_(pfiff((M['garten']-M['fall'])*BT), M['fall'], .42); g_(rauschen((M['garten']-M['fall'])*BT, 500, 3000, .7, .3, .05, 43), M['fall'], .4)
p = M['garten']; g_(hall(boom(1.1), .8, 2000), p, .9); g_(rauschen(.45, 2600, 300, .9, .005, .35, 51), p, .9); g_(blasen(.5, 40, 52, 180, 800), p, .5); [g_(blase(300+90*k, .10), p+.9+k*.55, .4, (-.5, .4, 0, .3)[k]) for k in range(4)]
g_(quietsch(520, .2), wt('n17', 4)-.2, .22); g_(hall(rave((53, 57, 60), .2), .8), wt('n17', 6)-.2, .20); g_(grille((M['opa']-M['bad'])*BT), M['bad'], .06, .4)
for b in (p+3.6, p+7.5, M['opa']+1.2, M['opa']+5.6): g_(hall(vogel(int(b)), .8, 8000), b, .10, r7.uniform(-.7, .7))
abwaerts(wt('d04', 1), 6, 74); g_(boom(.5), M['opa'], .35)
# Opa, Geld
k = wt('n19', 2); g_(hall(kasse(), .6, 9000)*.8, k, .62); g_(boom(1.0), k, .55); [g_(knirsch(q+7), M['geld']+.6+q*1.0, .4) for q in range(5)]; abwaerts(k+.9, 9, 86)
pl, eu = wt('n20', 2)+.1, wt('n21', 2)
for q, b in enumerate(np.arange(M['rohr'], pl, .25)): g_(klong(1.4+.08*q, .08), b, .10+.03*q, (-.4, .4)[q % 2])
g_(hall(boom(2.2), 2.0, 2500), pl, 1.0); g_(hall(peng(), 1.2, 5000)*.6, pl, .7); g_(klirr(99, 1.2), pl+.1, .5); g_(rauschen((M['regen']-pl)*BT, 1100, 1900, .7, .02, .4, 61), pl, .75); g_(pfiff(1.6), pl+1.5, .10)
for b in (eu, eu+1.0, M['regen']+1.0, M['regen']+3, M['thomasruf']+3.6): g_(kasse(), b, .30, .3)
g_(rauschen((M['anruf']-M['regen'])*BT, 900, 1100, .7, .2, .4, 62), M['regen'], .20)
for b in np.arange(M['rohr']+3.2, M['anruf'], .45): g_(strich(.05), b+r7.uniform(0, .2), .16, r7.uniform(-.8, .8))      # Scheine flattern
# Anruf, falsches Haus, nebenan
an = wt('n23', 5)-.1; t = T(.42)
for b in np.arange(M['anruf']+.1, an-.6, 1.5): g_(filt(np.tanh(saw(148, len(t))*2)*(np.sin(2*np.pi*27*t) > -.2), [120, 900], 'band')*np.minimum(1, (.42-t)/.03), b, .42); [g_(pluck(m, .09), b+j*.22, .22) for j, m in enumerate((84, 80, 77, 84))]
g_(klack(.7), an, .3); g_(bremse(.9), M['falschhaus']-.05, .6); g_(boom(.6), M['falschhaus'], .4); g_(grille((M['nebenan']-M['falschhaus']-.6)*BT), M['falschhaus']+.5, .07, -.3)
z = wt('n24', 1); g_(hall(rave((29, 35, 41, 47), .5), 1.2, 4000), z, .5); g_(boom(1.2), z, .7); g_(quietsch(1500, .28), ST['n24']+.5, .10)
for q in range(4): g_(filt(blase(210, .12)*1.2+rauschen(.12, 500, 1500, 1, .01, .08, q)[:, 0], 150, 'high'), M['nebenan']+.2+q*.7, .5, (-.3, .3)[q % 2])   # nasse Füße
dingdong(M['papier']-1.6, .42); g_(peng(), M['papier'], .30); g_(klack(1.), M['papier'], .4)
t = T(.7); trö = lambda m, d: filt(np.tanh(saw(m2f(m)*(1+.35*np.minimum(1, T(d)/.12)), len(T(d)))*2), [500, 4200], 'band')*np.minimum(1, T(d)/.02)*np.minimum(1, (d-T(d))/.05)
g_(trö(63, .5), M['papier']+.15, .22, -.4); g_(trö(68, .4), M['papier']+.4, .16, .5); g_(hall(rave((41, 53, 56, 60, 65), .4), 1.4, 8000), P['ende']-1, .6); g_(boom(1.1), P['ende']-1, .8)
# ---------- Chor: Normal! Normal! Ganz normal! / Thomas! Thomas! Thomas!
TON = [[(0, 60), (.42, 65)], [(0, 60), (.42, 63)], [(0, 65), (.30, 63), (.55, 60)], [(0, 65), (.5, 60)], [(0, 68), (.5, 63)], [(0, 72), (.5, 65)]]
def singe(i, k, b, g=1.):
    a = laden(i); a = a/rms(a)*.2; d = BT*(1.95 if i == 'h02' else (.94 if k not in (5,) else 1.4)); a = librosa.effects.time_stretch(a, rate=len(a)/SR/(d*.96)); z = vocoder(a, TON[k], d)*.85; m = min(len(a), len(z)); z[:m] += np.tanh(a[:m]*3)*.20; h = hall(z, .45, 6000)*.3; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, g)
for b, i, k in P['chor']: singe(i, k, b)
for q, b in enumerate(np.arange(np.ceil(bis('t02')+.3), M['anruf']-.5)): singe('h03', 3+q % 3, b, .8)      # Thomas als Instrument
singe('h02', 2, P['ende']-3, .9)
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
