"""Instrumente und Mischwerkzeug für alle Filme dieses Kanals. Alles selbst berechnet, keine fremden Klänge.
Die ersten Klänge sind die aus milgram/klang.py; darunter kommen die für das Wasser dazu."""
import re, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss, scipy.ndimage as nd, librosa
from numba import njit
SR = 44100; rng = np.random.default_rng(7)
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
    """Tonspur in Stereo, n = Länge in Abtastwerten"""
    def __init__(s, n): s.b = np.zeros((n+SR*4, 2))
    def add(s, x, t, g=1., pan=0.):
        i = int(round(t*SR))
        if i < 0: x = x[-i:]; i = 0
        if x.ndim == 1: x = np.c_[x*np.cos((pan+1)*np.pi/4)*1.414, x*np.sin((pan+1)*np.pi/4)*1.414]
        e = min(len(s.b), i+len(x))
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
# ---------- Wasser und Schiff
def klong(f=1., d=1.1):
    """Schlag auf eine Schiffswand: unharmonische Metallplatte"""
    t = T(d*2); r = np.random.default_rng(5); y = sum(a*np.sin(2*np.pi*q*f*t+i)*np.exp(-t/(d*z)) for i, (q, a, z) in enumerate(((148, 1., .42), (231, .8, .5), (389, .9, .34), (561, .7, .28), (842, .6, .2), (1217, .45, .13), (1733, .3, .08), (2611, .2, .05))))
    y += filt(r.standard_normal(len(t))*np.exp(-t/.006), [600, 7000], 'band')*1.6+np.sin(2*np.pi*np.cumsum(70+90*np.exp(-t/.02))/SR)*np.exp(-t/.09)*1.3; return np.tanh(y*.55)
def blase(f=500, d=.07): t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1+1.6*(t/d)**2))/SR)*np.sin(np.pi*np.minimum(1, t/d))**.6*np.exp(-t/(d*.8))
def blasen(d, n, seed=1, tief=260, hoch=1100):
    r = np.random.default_rng(seed); y = np.zeros((int((d+.3)*SR), 2))
    for _ in range(n):
        x = blase(r.uniform(tief, hoch), r.uniform(.03, .11))*r.uniform(.25, 1); i = int(r.uniform(0, d)*SR); p = r.uniform(.15, .85); y[i:i+len(x)] += np.c_[x*p, x*(1-p)]
    return y
def rauschen(d, f0, f1, q=.8, an=.1, aus=.3, seed=2):
    """Wasserstrom: gefiltertes Rauschen mit Wirbeln"""
    r = np.random.default_rng(seed); n = int(d*SR); u = np.linspace(0, 1, n); w = 1+.35*np.interp(np.arange(n), np.arange(n//2400+2)*2400, r.standard_normal(n//2400+2)); x = [svf(r.standard_normal(n), np.clip((f0*(f1/f0)**u)*w, 60, 15000), q, 0) for _ in (0, 1)]
    t = u*d; return np.c_[x[0], x[1]]*(np.minimum(1, t/an)*np.minimum(1, (d-t)/aus))[:, None]*.5
def herz(g=1.): t = T(.5); return (np.sin(2*np.pi*np.cumsum(48+40*np.exp(-t/.03))/SR)*np.exp(-t/.10)+np.where(t > .2, np.sin(2*np.pi*np.cumsum(44+30*np.exp(-np.maximum(0, t-.2)/.03))/SR)*np.exp(-np.maximum(0, t-.2)/.09)*.7, 0))*g
def sonar(f=1150): t = T(1.3); return np.sin(2*np.pi*f*t)*np.exp(-t/.32)*np.minimum(1, t/.004)*(1+.2*np.sin(2*np.pi*6*t))
def atem(d=.7, ein=True):
    t = T(d); u = t/d; r = np.random.default_rng(11); x = r.standard_normal(len(t)); f = 700+1500*(u if ein else 1-u); return svf(x, f, 1.6, 1)*np.sin(np.pi*u)**(.7 if ein else 1.2)*(np.exp(-(1-u)*1.5) if ein else np.exp(-u*1.8))
def knarzen(d, f0=170):
    t = T(d); f = f0*(1+.5*np.sin(np.pi*t/d)+.05*np.sin(2*np.pi*31*t)); return svf(saw(f, len(t)), 900+900*t/d, 6, 1)*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.06)*(.6+.4*np.sin(2*np.pi*17*t))
def knirsch(seed=1):
    r = np.random.default_rng(seed); y = np.zeros(int(.34*SR))
    for _ in range(26): i = int(r.uniform(0, .26)*SR); n = int(r.uniform(.003, .012)*SR); y[i:i+n] += r.standard_normal(n)*np.exp(-np.arange(n)/(n*.4))*r.uniform(.4, 1)
    return filt(y, [500, 5200], 'band')*1.5
def strich(d=.07): t = T(d); return filt(rng.standard_normal(len(t)), [1800, 6500], 'band')*np.sin(np.pi*t/d)**.8
def glocke(m, d=1.6): t = T(d); f = m2f(m); return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.25)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.08))*np.exp(-t/(d*.35))*np.minimum(1, t/.002)
def bremse(d=.7):
    """Plattenspieler hält an"""
    t = T(d); f = 170*np.maximum(.02, 1-t/d)**1.4; return svf(saw(f, len(t))+.6*saw(f*1.5, len(t), .3), 2600*np.maximum(.05, 1-t/d), 1.4, 0)*np.minimum(1, (d-t)/.05)
# ---------- Mischen
def rms(a): e = a[np.abs(a) > .02]; return np.sqrt((e**2).mean()) if len(e) else 1
def pegel(x, ab=.02, zu=.25):
    e = np.abs(x).max(1); k = 441; m = np.array([e[i:i+k].max() for i in range(0, len(e), k)]); o = np.zeros(len(m)); a1, a2 = 1-np.exp(-.01/ab), 1-np.exp(-.01/zu); v = 0
    for i, y in enumerate(m): v += (y-v)*(a1 if y > v else a2); o[i] = v
    return np.repeat(o, k)[:len(e)]
def fertig(x, datei, lufs):
    """Auf Ziellautheit bringen, Spitzen begrenzen, schreiben"""
    x = filt(x, 28, 'high')
    def limit(y):
        p = np.abs(y).max(1); k = int(.004*SR); w = np.hanning(2*k+1); return y*np.minimum(1, .78/np.maximum(ss.oaconvolve(nd.maximum_filter1d(p, 2*k+1), w/w.sum(), 'same'), 1e-6))[:, None]
    g = 1.
    for _ in range(4):
        y = limit(np.tanh(x*g*1.1)/1.1); sf.write(datei, y, SR, 'PCM_16')
        i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', datei, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1]); g *= 10**((lufs-i)/20)
    print(datei.split('/')[-1], 'LUFS', i, 'Spitze', round(float(np.abs(y).max()), 3), 'Laenge', round(len(y)/SR, 2))
