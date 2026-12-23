"""Musik, Geräusche und Mischung. Alles selbst berechnet, Raster aus ablauf.json.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/huelle.json (Lippen, Bassdrum)"""
import json, os
import numpy as np, soundfile as sf, scipy.signal as ss, librosa
from numba import njit
H = os.path.dirname(os.path.abspath(__file__)) + '/'; SR = 44100; rng = np.random.default_rng(7)
P = json.load(open(H+'ablauf.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR)
def T(d): return np.arange(int(d*SR))/SR
def m2f(m): return 440*2**((m-69)/12)
def filt(x, f, art='low', o=2):
    return ss.sosfilt(ss.butter(o, f, art, fs=SR, output='sos'), x, axis=0)
@njit
def svf(x, fc, q, art):
    y = np.zeros_like(x); a = 0.; b = 0.
    for i in range(len(x)):
        g = np.tan(np.pi*min(fc[i], 18000.)/44100.); k = 1/q; h = 1/(1+g*(g+k)); v3 = x[i]-b; v1 = h*(a+g*v3); v2 = b+g*v1; a = 2*v1-a; b = 2*v2-b
        y[i] = v2 if art == 0 else (v1 if art == 1 else x[i]-k*v1-v2)
    return y
def saw(f, n, ph=0.):
    p = (np.cumsum(np.broadcast_to(f, n))/SR+ph) % 1; dt = np.broadcast_to(f, n)/SR; y = 2*p-1
    a = p < dt; t = p[a]/dt[a]; y[a] -= 2*t-t*t-1; a = p > 1-dt; t = (p[a]-1)/dt[a]; y[a] -= t*t+2*t+1; return y
def puls(f, n, w=.5): 
    a = saw(f, n); return (a-np.roll(a, max(1, int(w*SR/np.mean(f)))))*.7
def hall(x, d=1.2, hell=5000, pre=.012, seed=1):
    r = np.random.default_rng(seed); t = T(d); ir = r.standard_normal((len(t), 2))*np.exp(-t*6.9/d)[:, None]; ir = filt(filt(ir, hell), 250, 'high'); ir /= np.sqrt((ir**2).sum(0))
    if x.ndim == 1: x = np.c_[x, x]
    return np.c_[[np.r_[np.zeros(int(pre*SR)), ss.fftconvolve(x[:, c], ir[:, c])] for c in (0, 1)]].T
class Spur:
    def __init__(s): s.b = np.zeros((N+SR*4, 2))
    def add(s, x, t, g=1., pan=0.):
        i = int(round(t*SR)); 
        if i < 0: x = x[-i:]; i = 0
        if x.ndim == 1: x = np.c_[x*np.cos((pan+1)*np.pi/4)*1.414, x*np.sin((pan+1)*np.pi/4)*1.414]
        e = min(len(s.b), i+len(x)); 
        if e > i: s.b[i:e] += x[:e-i]*g
# ---------- Klänge
def kick():
    t = T(.36); f = 46+200*np.exp(-t/.015)+62*np.exp(-t/.075); y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.19)*np.minimum(1, (.36-t)/.05)
    k = rng.standard_normal(len(t))*np.exp(-t/.0025)*.35; return np.tanh((y+filt(k, 2500, 'high'))*2.2)*.95
def clap():
    t = T(.28); x = rng.standard_normal(len(t)); e = sum(np.where(t >= d, np.exp(-(t-d)/.006), 0) for d in (0, .011, .021))*.7+np.where(t >= .03, np.exp(-(t-.03)/.07), 0)
    return filt(filt(x*e, [900, 5200], 'band'), 700, 'high')*1.5
def blech(d, tiefe=6500):
    t = T(d*5); x = sum(np.sign(np.sin(2*np.pi*f*t+i)) for i, f in enumerate((2053, 3071, 4139, 5419, 6173, 8011)))/6+rng.standard_normal(len(t))*.6
    return filt(x, tiefe, 'high', 4)*np.exp(-t/d)*.55
def trommel(f, d=.12): t = T(d*4); return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t/.012)))/SR)*np.exp(-t/d)+filt(rng.standard_normal(len(t))*np.exp(-t/.004), 1500, 'high')*.25
def klack(g=1.):
    """Kippschalter: Feder, Anschlag, dumpfer Kasten"""
    t = T(.16); y = np.zeros(len(t))
    for d, a in ((0, .45), (.017, 1.)):
        i = int(d*SR); u = t[:len(t)-i]; r = np.random.default_rng(3)
        y[i:] += a*(np.sin(2*np.pi*1750*u)*np.exp(-u/.006)+.7*np.sin(2*np.pi*3120*u)*np.exp(-u/.004)+.8*r.standard_normal(len(u))*np.exp(-u/.0022)+.9*np.sin(2*np.pi*190*u)*np.exp(-u/.028))
    return np.tanh(y*1.4)*g
def summ(volt, d=.2):
    t = T(d); f = 55+volt*.16; x = saw(f, len(t))*.6+saw(f*2.01, len(t))*.4; kn = rng.standard_normal(len(t))*(rng.random(len(t)) > .985)*3
    x = np.tanh((filt(x, [300, 3800], 'band')*2+filt(kn, 1500, 'high'))*(1+volt/200)); return x*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.03)*(1-.4*np.sin(2*np.pi*50*t))
def bass(m, d, off=1.):
    n = int(d*SR); t = np.arange(n)/SR; f = m2f(m); x = saw(f, n)*.55+saw(f*1.006, n, .3)*.35+puls(f, n)*.4
    x = svf(np.tanh(x*1.5), 110+off*1500*np.exp(-t/.07), 1.6, 0); x += np.sin(2*np.pi*f*t)*.75
    return np.tanh(x*1.3)*np.minimum(1, t/.003)*np.minimum(1, (d-t)/.02)
def stab(ms, d=.22, off=1.):
    n = int((d+.15)*SR); t = np.arange(n)/SR; x = sum(saw(m2f(m)*k, n, i*.17) for i, m in enumerate(ms) for k in (.996, 1.004))/len(ms)
    return svf(x, 300+4200*off*np.exp(-t/.09), 1.3, 0)*np.exp(-t/d)*np.minimum(1, t/.002)*.7
def pluck(m, d=.3):
    n = int((d+.25)*SR); t = np.arange(n)/SR; f = m2f(m)*(1+.03*np.exp(-t/.012)); x = puls(f, n, .27)*.6+np.sin(2*np.pi*np.cumsum(f)/SR)*.8+np.sin(2*np.pi*np.cumsum(f*2)/SR)*.25*np.exp(-t/.05)
    return svf(x, 700+5200*np.exp(-t/.11), 1.2, 0)*np.exp(-t/d)*np.minimum(1, t/.002)
@njit
def _ks(n, p, d, r):
    y = np.zeros(n); b = r.copy(); k = len(b); j = 0
    for i in range(n): y[i] = b[j]; b[j] = d*(.5*b[j]+.5*b[(j+1) % k]); j = (j+1) % k
    return y
def zupf(m, d=.5):
    f = m2f(m)*2; k = max(8, int(SR*2/f)); r = np.random.default_rng(int(m)).uniform(-1, 1, k); r = r-np.roll(r, k//5); y = _ks(int(d*SR), 0, .996, r); t = np.arange(len(y))/SR
    return (y+.6*np.sin(2*np.pi*m2f(m)*t)*np.exp(-t/.12))*np.exp(-t/(d*.45))*.6
def vocoder(a, noten, d):
    """Sprache als Hüllkurve auf Akkordtönen: gesungener Roboterchor. noten = Liste (Anteil der Länge, Midi)"""
    n = int(d*SR); a = np.r_[a, np.zeros(max(0, n-len(a)))][:n]; tr = np.zeros(n); i = 0
    for q, (u, m) in enumerate(noten):
        e = n if q == len(noten)-1 else int(n*noten[q+1][0]); k = e-i; tr[i:e] = sum(saw(m2f(m+x), k, .1*x % 1)*g for x, g in ((0, 1), (.08, .8), (-12, .7), (7, .35), (12, .4))); i = e
    tr += rng.standard_normal(n)*.12; y = np.zeros(n); fs = np.geomspace(140, 9000, 25)
    for lo, hi in zip(fs[:-1], fs[1:]):
        s = ss.butter(3, [lo, hi], 'band', fs=SR, output='sos'); e = ss.sosfilt(ss.butter(2, 38, fs=SR, output='sos'), np.abs(ss.sosfilt(s, a))); y += ss.sosfilt(s, tr)*np.maximum(e, 0)*(1+(lo/2500))
    y = y/(rms(y)+1e-9)*.2; u = np.arange(n)/SR; return y*np.minimum(1, u/.004)*np.minimum(1, (d-u)/.02)
def anstieg(d, von=300, bis=9000):
    t = T(d); u = t/d; x = svf(rng.standard_normal(len(t)), von*(bis/von)**u, 2.5, 1)*u**1.5*.6; f = 110*2**(u*2.2); return x+svf(saw(f, len(t)), 300+3500*u*u, 1.5, 0)*u**2*.25
def boom(d=1.6): t = T(d); return np.tanh(np.sin(2*np.pi*np.cumsum(34+75*np.exp(-t/.07))/SR)*np.exp(-t/.5)*1.8)+filt(rng.standard_normal(len(t))*np.exp(-t/.12), 1800)*.5
# ---------- Stimmen
def laden(i): 
    a, s = sf.read(H+f'ton/satz/{i}.wav'); return librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
def rms(a): e = a[np.abs(a) > .02]; return np.sqrt((e**2).mean()) if len(e) else 1
def voc(a, hoch=0., lang=1.): 
    if lang != 1: a = librosa.effects.time_stretch(a, rate=1/lang)
    return librosa.effects.pitch_shift(a, sr=SR, n_steps=hoch, bins_per_octave=12) if hoch else a
def schrei(i, hoch, lang, wand=.6):
    a = voc(laden(i), hoch, lang); a = a/rms(a)*.2; a = np.tanh(a*2.2)*.4; w = filt(filt(a, 220, 'high'), 5200-2200*wand); return w/rms(w)*.17   # echter Ruf, nur durch die Wand gedämpft
st = {}; sat = json.load(open(H+'ton/satz.json')); lippe = {}
sprech, chor = Spur(), Spur()
AU = schrei('w01', 0, 1, .1)[:int(.42*SR)]; AU = AU*np.minimum(1, np.linspace(9, 0, len(AU)))
for i, b in P['stimme'].items():
    if i[0] == 'w':
        a = {'w01': lambda: schrei(i, 0, 1), 'w02': lambda: schrei(i, 0, 1), 'w03': lambda: schrei(i, 0, 1), 'w04': lambda: schrei(i, 0, 1), 'w05': lambda: laden(i)/rms(laden(i))*.15}[i]()
        if i != 'w05': h = hall(a, .5, 2200, .004)*.55; h[:len(a)] += np.c_[a, a]; sprech.add(h, b*BT, 1.15)
        else: sprech.add(a, b*BT)
    else:
        a = laden(i); a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.8)/1.65
        if i[0] == 'e': h = hall(a, .8, 3000, .01)*.28; h[:len(a)] += np.c_[a, a]; sprech.add(h, b*BT, 1.02)
        else: sprech.add(a+filt(a, 3500, 'high')*.35, b*BT, {'n05': 1.22, 'n06': 1.12, 'n07': 1.12, 'n10': 1.14, 'n11': 1.3, 'n12': 1.15, 'n14': 1.5, 'n19': 1.35, 'n21': 1.12, 'n23': 1.22, 'n25': 1.12}.get(i, 1.05))
    st[i] = (b*BT, len(a)/SR); 
    k = int(SR/30); e = np.sqrt([(a[j:j+k]**2).mean() for j in range(0, len(a), k)]); lippe[i] = [round(float(min(1, v/.2)), 2) for v in e]
# ---------- Musik
G = 29  # F1
BASS = {2:0, 6:0, 7:12, 10:0, 13:3, 14:5, 18:0, 22:0, 23:12, 26:7, 29:5, 30:3}
HOOK = {0:19, 3:19, 6:22, 8:19, 10:17, 12:15, 14:12, 16:15, 19:17, 22:19, 24:17, 26:15, 28:12}
HOOK2 = {0:24, 3:24, 6:22, 8:19, 10:22, 12:19, 14:17, 16:19, 19:17, 22:15, 24:12, 26:10, 28:12, 30:15}
AKK = [(53, 56, 60, 63), (53, 56, 60, 63), (53, 58, 61, 65), (51, 55, 58, 63)]
WURZ = [0, 0, 0, -2]
# von, bis, Lagen: k Bassdrum, b Bass, c Klatschen, o offene Hats, h Sechzehntel, a Akkorde, l Hook, p Trommeln, d Dunkel (gefiltert)
TEILE = [(0,8,'bd'), (8,16,'kbcohalp'), (16,30,'kbohp'), (30,42,'kbcohp'), (42,49,'kbohp'), (56,64,'kbcohp'), (64,67,'kbcoh'), (68,74,'kbcohap'), (75,80,'d'), (84,88,'kbcohp'), (88,96,'kbcohalp'),
         (99,102,'d'), (106.5,108,''), (108,115.5,'kbcohalp'), (132,140,'r'), (148,156,'kbcohalpx'), (156,175,'kbcohap'), (175,182,'kbohp'), (182,187,'kbcohalpx'), (187,194,'d')]
kck, bss, prc, syn, fx = (Spur() for _ in range(5)); kicks = []; SW = .12*BT/4
def s16(b): return b*BT + (SW if round(b*4) % 2 else 0)
KI, CL = kick(), clap(); OH, CH = blech(.085), blech(.018, 8000); KL = klack()
for (v, b_, L) in TEILE:
    ab = np.arange(np.ceil(v*4), b_*4)/4
    for b in ab:
        s = int(round(b*4)); s4 = s % 4; s32 = s % 32; s16_ = s % 16; bar = int(b//4) % 4; w = WURZ[bar]; t = s16(b)
        if 'k' in L and s4 == 0: kck.add(KI, t); kicks.append(round(t, 4))
        if 'k' in L and s32 == 31: kck.add(KI, t, .55)
        if 'b' in L and s32 in BASS: bss.add(bass(G+w+BASS[s32], BT/4*(1.85 if s32 % 4 == 2 else .95), .35 if 'd' in L else 1), t, .5 if 'd' in L else 1)
        if 'c' in L and s16_ in (4, 12): prc.add(CL, t, .62)
        if 'c' in L and s32 in (23, 30): prc.add(CL, t, .16)
        if 'o' in L and s4 == 2: prc.add(OH, t, .42, .12)
        if 'h' in L: prc.add(CH, t, (.10, .26, .14, .3)[s4], -.25)
        if 'p' in L and s32 in (3, 7, 14, 19, 23, 27, 29): prc.add(trommel((330, 247, 330, 196)[s32 % 4], .07), t, .22, (-.5, .5)[s32 % 2])
        if 'p' in L and s16_ in (6, 11): prc.add(KL, t, .16, .4)
        if 'a' in L and s32 in (3, 6, 11, 14, 19, 22, 27, 30): syn.add(stab(AKK[bar], .1, .7), t, .3, (-.3, .3)[s32 % 2])
        if 'l' in L: 
            hk = HOOK if (int(b//8)) % 2 == 0 else HOOK2
            if s32 in hk: x = pluck(G+24+hk[s32], .2); syn.add(x, t, .24); syn.add(x, t+BT*.75, .08, .5)
        if 'x' in L and s32 in HOOK: syn.add(stab([G+36+HOOK[s32]], .16), t, .16, .3)
        if 'd' in L and s4 == 0: fx.add(trommel(58, .09), t, .55); fx.add(trommel(52, .09), t+BT*.27, .35)
        if 'r' in L:
            u = (b-132)/8; schritt = 4 if u < .5 else (2 if u < .75 else 1)
            if s % schritt == 0: prc.add(CL, t, .18+.45*u); prc.add(trommel(180+160*u, .05), t, .3+.4*u)
            if s4 == 0 and u < .75: kck.add(KI, t, .8); kicks.append(round(t, 4))
            if s4 == 2: bss.add(bass(G+int(u*8), BT/2*.9, .3+u), t, .8)
# Fläche der Anspannung: ein Ton, der mit der Spannung steigt
def flaeche(b0, b1, m0, m1, g):
    n = int((b1-b0)*BT*SR); u = np.linspace(0, 1, n); f = m2f(m0+(m1-m0)*u); x = sum(saw(f*k, n, i*.2) for i, k in enumerate((1, 1.007, 1.5, .5)))/4
    x = svf(x, 260+500*u, 1.4, 0)*np.minimum(1, np.minimum(u, 1-u)*12); return x*g
fx.add(flaeche(0, 7.5, 41, 41, .5), 0); fx.add(flaeche(75, 82, 43, 44, .5), 75*BT); fx.add(flaeche(96, 107, 44, 46, .5), 96*BT); fx.add(flaeche(122.5, 140, 43, 55, .42), 122.5*BT); fx.add(flaeche(187, 194, 41, 41, .5), 187*BT)
for b, d in ((8, 1), (56, 1), (84, 1.2), (108, 1.6), (148, 1.2)): fx.add(anstieg(d*BT), (b-d)*BT, .45)
fx.add(anstieg(8*BT, 200, 11000), 132*BT, .55)
for b in (8, 56, 84, 108, 148): h = hall(blech(.35, 4000)*.4, 1.5, 9000); fx.add(h, b*BT, .8); fx.add(boom(.9), b*BT, .32)
# ---------- Geräusche
ger = Spur()
for b, v in P['klicks']:
    ger.add(KL, b*BT, .62); ger.add(summ(v, .16+v/2200), (b+.25)*BT, .06+v/4500)
ger.add(hall(boom(), 1.8, 1500), 0, .4); ger.add(hall(boom(2.2), 2.4, 1500), 140*BT, .75)
z = summ(450, 1.4*BT); ger.add(z, 50*BT, .34); ger.add(boom(.8), 50*BT, .5)
t = T(1.1*BT); u = t/t[-1]; rw = svf(saw(180*2**(3*u)*(1+.2*np.sin(2*np.pi*23*t)), len(t)), 900+4000*u, 2, 1)*.6+rng.standard_normal(len(t))*.12*u; ger.add(rw, 6.9*BT, .28)      # Zurückspulen
for b in np.arange(120.75, 131, 1): ger.add(filt(KL, 1800, 'high')*.5, b*BT, .3 if int(b) % 2 else .22, .2)                                                                             # Wanduhr
n = int(11*BT*SR); br = filt(saw(50, n)+saw(100.3, n)*.6, [90, 600], 'band')*.05; ger.add(br*np.minimum(1, np.linspace(0, 40, n))*np.minimum(1, np.linspace(40, 0, n)), 121*BT)           # Netzbrummen
for b0, b1, f0 in ((28.7, 29.6, 210), (145, 146.8, 170)):                                                                                                                                # Türen
    d = (b1-b0)*BT; t = T(d); f = f0*(1+.5*np.sin(np.pi*t/d)+.05*np.sin(2*np.pi*31*t)); q = svf(saw(f, len(t)), 900+900*t/d, 6, 1)*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.06)*(.6+.4*np.sin(2*np.pi*17*t)); ger.add(hall(q, .7, 3500)*.7, b0*BT, .13)
ger.add(filt(boom(.3), 500), 33.9*BT, .6)
for b in (24.5, 25.2, 166.4, 168): t = T(.18); ger.add(filt(rng.standard_normal(len(t)), [2500, 9000], 'band')*np.sin(np.pi*t/.18)**2*(1+np.sin(2*np.pi*38*t)), b*BT, .1, .2)      # Papier
for i, b in enumerate(np.linspace(182.5, 185.75, 26)): ger.add(pluck(60+[0, 3, 5, 7, 10][i % 5]+12*(i//9), .06), b*BT, .1, (i % 5-2)*.2)                                               # 26 Figuren kippen um
for b in (102.5, 104.5, 42.2): t = T(.05); ger.add(filt(rng.standard_normal(len(t))*np.exp(-t/.01), 300), b*BT, .9)
# Chor: "Weiter, weiter, weitermachen", dazu die Tonbandschreie als Instrument
for b, i in P['chor']:
    a = laden(i); a = a/rms(a)*.2; d = BT*(.98 if i == 'h01' else 1.95); r = len(a)/SR/(d*.96); a = librosa.effects.time_stretch(a, rate=r)
    nt = [(0, 60), (.5, 63)] if i == 'h01' and int(b) % 2 == 0 else ([(0, 60), (.5, 58)] if i == 'h01' else [(0, 58), (.25, 56), (.5, 58), (.72, 53)])
    z = vocoder(a, nt, d)*.8; z[:min(len(a), len(z))] += np.tanh(a[:len(z)]*3)*.16; h = hall(z, .45, 6000)*.3; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT)
for k, (b, _) in enumerate(P['band']): x = voc(AU, [0, 3, 5, 0, 3, 5][k]); chor.add(x, b*BT, .95, [-.3, .3, 0, -.4, .4, 0][k])
# ---------- Mischung
duck = np.ones(N+SR*4)
for t in kicks: i = int(t*SR); n = int(.24*SR); u = np.linspace(0, 1, n); duck[i:i+n] = np.minimum(duck[i:i+n], .22+.78*u**1.4)
def pegel(x, ab=.02, zu=.25):
    e = np.abs(x).max(1); e = np.maximum.accumulate(e.reshape(-1)) if False else e; k = 441; m = np.array([e[i:i+k].max() for i in range(0, len(e), k)]); o = np.zeros(len(m)); a1, a2 = 1-np.exp(-.01/ab), 1-np.exp(-.01/zu); v = 0
    for i, y in enumerate(m): v += (y-v)*(a1 if y > v else a2); o[i] = v
    return np.repeat(o, k)[:len(e)]
hs = hall(syn.b[:N], 1.1, 6000)*.16; hp = hall(prc.b[:N], .6, 7000)*.09
mus_r = np.zeros((N+SR*4, 2)); D = duck[:, None]
def plus(x, g): mus_r[:min(len(x), len(mus_r))] += x[:len(mus_r)]*g
sy = filt(syn.b, 180, 'high'); plus(bss.b*D, .33); plus(sy*D, .85); plus(hs*D[:1] if False else hs, .6); plus(prc.b, .66); plus(hp, .7); plus(fx.b*(.35+.65*D), .42)
sp = np.clip(pegel(sprech.b)/.18, 0, 1); 
mitte = filt(mus_r, [350, 3800], 'band', 1); mus_r = mus_r-mitte*(.82*sp)[:, None]; mus_r *= (1-.40*sp)[:, None]
kd = kck.b*(.62*(1-.12*sp))[:, None]
fxs = ger.b*(1-.25*sp)[:, None]
alles = kd+mus_r+fxs*.75+sprech.b*1.6+chor.b*.72*(1-.3*sp)[:, None]; ohne = fxs*.8+sprech.b*1.6+chor.b*0
def fertig(x, name, lufs):
    x = x[:N]; import subprocess, re
    x = filt(x, 28, 'high')
    def limit(y):
        p = np.abs(y).max(1); k = int(.004*SR); m = ss.oaconvolve(np.array(librosa.util.frame(np.pad(p, (k, k)), frame_length=2*k+1, hop_length=1).max(0)) if len(p) < 0 else __import__('scipy.ndimage', fromlist=['x']).maximum_filter1d(p, 2*k+1), np.hanning(2*k+1)/np.hanning(2*k+1).sum(), 'same')
        return y*np.minimum(1, .89/np.maximum(m, 1e-6))[:, None]
    g = 1.
    for _ in range(4):
        y = limit(np.tanh(x*g*1.1)/1.1); sf.write(H+'ton/'+name, y, SR, 'PCM_16')
        i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', H+'ton/'+name, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1]); g *= 10**((lufs-i)/20)
    print(name, 'LUFS', i, 'Spitze', round(np.abs(y).max(), 3), 'Laenge', round(len(y)/SR, 2))
if __name__ == '__main__':
    fertig(alles, 'mischung.wav', -12.); fertig(ohne, 'ohne-musik.wav', -15.); fertig(kd+mus_r+chor.b*.72, 'nur-musik.wav', -12.)
    json.dump({'lippe': lippe, 'kicks': kicks, 'dauer': {k: round(v[1], 3) for k, v in st.items()}}, open(H+'ton/huelle.json', 'w'))
    s0 = P['stimme']; 
    for i in s0:   # Sprechen darf sich nie überlappen; Abstand Stimme zu Musik
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); R = lambda x: 20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9); bp = lambda x: filt(x[max(0, a-2000):b], [300, 3500], 'band')
        r = lambda x: 20*np.log10(np.sqrt((bp(x)**2).mean())+1e-9); d = r(sprech.b*1.6)-r(kd+mus_r+fxs*.75+chor.b*.5)
        nx = [v for v in s0.values() if v > s0[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i} {s0[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
