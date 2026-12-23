"""Musik, Geräusche und Mischung für "60 Stunden unter Wasser". Raster und Schnittmarken aus ablauf.json.
Aufruf: python klang.py  ->  ton/mischung.wav, ton/ohne-musik.wav, ton/nur-musik.wav, ton/huelle.json (Bassdrum für die Bilder)
Fehlt eine Aufnahme, spricht ein Platzhalter (Brummen), damit man die Musik schon vorher hören kann."""
import json, os, sys
import numpy as np, soundfile as sf, scipy.signal as ss, librosa
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H+'../stil'); from toene import *; from toene import _ks
P = json.load(open(H+'ablauf.json')); M = P['marken']; ST = P['stimme']; SAT = json.load(open(H+'ton/satz.json')); BT = 60/P['bpm']; END = P['ende']*BT; N = int(END*SR); r7 = np.random.default_rng(7)
wt = lambda i, k=0: ST[i]+SAT[i]['w'][min(k, len(SAT[i]['w'])-1)][1]/BT
# ---------- Stimmen
def laden(i):
    f = H+f'ton/satz/{i}.wav'
    if os.path.exists(f): a, s = sf.read(f); return librosa.resample(a, orig_sr=s, target_sr=SR) if s != SR else a
    if i not in SAT: SAT[i] = {'d': .4, 'w': [['x', 0]]}
    d = SAT[i]['d']; t = T(d); f = 125*(1+.12*np.sin(2*np.pi*2.1*t)); x = saw(f, len(t)); return (filt(x, [350, 900], 'band')+.5*filt(x, [1300, 2600], 'band'))*(.25+.75*np.sin(np.pi*t*4.6)**2)*np.minimum(1, (d-t)/.03)*.5
def funk(a):
    """Stimme des Tauchers über das Helmtelefon"""
    a = np.tanh(filt(filt(a/rms(a)*.3, [420, 3300], 'band', 3)*2.6, [380, 3600], 'band')*1.4)*.2; n = len(a)+int(.22*SR); x = np.zeros(n); v = int(.10*SR); x[v:v+len(a)] = a
    x += filt(r7.standard_normal(n), [900, 4200], 'band')*.018; k = T(.05); x[:len(k)] += np.sin(2*np.pi*1250*k)*.10*np.sin(np.pi*k/.05); k = T(.09); x[-len(k):] += filt(r7.standard_normal(len(k)), [700, 5000], 'band')*.10*np.exp(-k/.03); return x, .10
sprech, chor = Spur(N), Spur(N); st = {}
LAUT = {'n04': 1.12, 'n05': 1.22, 'n06': 1.15, 'n07': 1.3, 'n08a': 1.4, 'n08b': 1.32, 'n08c': 1.18, 'n12b': 1.12, 'n13': 1.15, 'n19b': 1.15, 'n24': 1.1, 'n28': 1.15, 'n25': 1.02, 'n26': 1.02, 'n14': 1.12, 'n15a': 1.08, 'n15b': 1.12, 'n19a': 1.05}
for i, b in ST.items():
    a = laden(i); st[i] = (b*BT, len(a)/SR)
    if i[0] == 't': x, v = funk(a); sprech.add(x, b*BT-v, 1.12); continue
    a = a/rms(a)*.15; a = filt(a, 80, 'high'); a = np.tanh(a*1.8)/1.65; y = a+filt(a, 3500, 'high')*.35
    if i == 'ruf':   # Ruf in den dunklen Schiffsbauch, das Echo kommt leiser zurück
        h = hall(y, 1.6, 2600, .02)*.5; h[:len(y)] += np.c_[y, y]*1.1; sprech.add(h, b*BT, 1.1); d = filt(y, [300, 1700], 'band')
        for k, (z, g) in enumerate(((1.7, .42), (2.3, .24), (2.8, .13))): chor.add(hall(d, 1.4, 1600), (b+z)*BT, g*1.3, [-.4, .5, -.1][k])
    else: sprech.add(y, b*BT, LAUT.get(i, 1.05))
if os.path.exists(H+'ton/satz/japs.wav'): a = laden('japs'); sprech.add(filt(a/rms(a)*.11, 120, 'high'), (M['luft']+.35)*BT, 1.)   # nach Luft schnappen (Finn)
if '--ohne-stimme' in sys.argv: sprech.b[:] = 0; chor.b[:] = 0   # Vorschau, bevor es die Aufnahme gibt
# ---------- Musik: g-Moll, der Bass steigt Takt für Takt eine Treppe hinab (g f es d)
G = 31
BASS = {2:0, 5:0, 6:12, 10:0, 13:12, 14:10, 18:0, 21:0, 22:12, 26:7, 27:0, 29:5, 30:3}
HOOK = {0:19, 3:19, 6:17, 8:15, 11:17, 14:14, 16:17, 19:17, 22:15, 24:14, 26:12, 28:10}
HOOK2 = {0:15, 3:15, 6:14, 8:12, 11:14, 14:10, 16:14, 19:12, 22:9, 24:6, 26:9, 28:2, 30:6}
WURZ = [0, -2, -4, -5]; AKK = [(55, 58, 62, 65), (53, 57, 60, 65), (51, 55, 58, 62), (50, 54, 57, 60)]
# von, bis, Lagen, Anfang der Zählung. k Bassdrum, b Bass, c Klatschen, o offene Hats, h Sechzehntel, a Akkorde, l Hook, x Hook doppelt, p Trommeln, m Blech der Schiffswand, d Herzschlag, r Wirbel
TEILE = [(0, 8, 'd', 0), (M['koch'], M['tanz']-1, 'kbhp', M['tanz']-8), (M['tanz'], M['klo'], 'kbcohalpx', M['tanz']), (M['klo'], np.floor(M['kipp']), 'kbohap', M['tanz']), (M['gang'], M['sink'], 'kbcohalp', M['gang']), (M['sink'], M['boom']-1, 'kbohp', M['gang']),
         (M['luft']+1, M['besitz']-1, 'd', M['luft']+1), (M['besitz'], M['ruf']-.4, 'kbohap', M['besitz']), (M['matte'], M['gift'], 'kbcohalp', M['matte']), (M['gift'], M['fisch']-.5, 'kbhp', M['matte']), (M['fisch'], M['schreck'], 'd', M['fisch']),
         (M['klong'], M['klong']+3, 'm', M['klong']), (M['klong']+3, M['klong']+5.5, 'd', M['klong']), (np.ceil(M['hammer']), M['vorbei'], 'kbhp', np.ceil(M['hammer'])), (M['zweiter'], M['monitor'], 'd', M['zweiter']), (M['lebt']-8, M['lebt']-.6, 'r', M['lebt']-8),
         (M['lebt'], M['nein'], 'kbcohalpx', M['lebt']), (np.ceil(M['cola']), np.floor(M['auf']), 'kbohp', np.ceil(M['cola'])), (np.ceil(M['kammer']), M['zwoelf'], 'kbcohap', np.ceil(M['kammer'])), (np.ceil(M['spaeter']), M['helm']-1, 'kh', M['helm']-4), (M['helm'], np.floor(M['ende']), 'kbcohalpx', M['helm']), (M['ende'], P['ende'], 'd', M['ende'])]
kck, bss, prc, syn, fx = (Spur(N) for _ in range(5)); kicks = []; SW = .12*BT/4
def s16(b): return b*BT+(SW if round(b*4) % 2 else 0)
KI, CL, OH, CH, KL, HZ = kick(), clap(), blech(.085), blech(.018, 8000), klong(1.5, .16), herz()
for (v, e, L, a0) in TEILE:
    for b in np.arange(np.ceil(v*4), np.ceil(e*4))/4:
        s = int(round((b-a0)*4)); s4 = s % 4; s32 = s % 32; s16_ = s % 16; bar = int((b-a0)//4) % 4; w = WURZ[bar]; t = s16(b)
        if 'k' in L and s4 == 0: kck.add(KI, t); kicks.append(round(t, 4))
        if 'k' in L and s32 == 31: kck.add(KI, t, .55)
        if 'b' in L and s32 in BASS: bss.add(bass(G+w+BASS[s32]-(12 if w+BASS[s32] > 9 else 0), BT/4*(1.85 if s32 % 4 == 2 else .95)), t)
        if 'c' in L and s16_ in (4, 12): prc.add(CL, t, .62)
        if 'c' in L and s32 in (23, 30): prc.add(CL, t, .16)
        if 'o' in L and s4 == 2: prc.add(OH, t, .42, .12)
        if 'h' in L: prc.add(CH, t, (.10, .26, .14, .3)[s4], -.25)
        if 'p' in L and s32 in (3, 7, 14, 19, 23, 27, 29): prc.add(trommel((330, 247, 330, 196)[s32 % 4], .07), t, .22, (-.5, .5)[s32 % 2])
        if 'p' in L and s16_ in (6, 11): prc.add(KL, t, .20, .4)
        if 'p' in L and s32 in (15, 30): prc.add(blase(420+140*(s32 == 30), .09), t, .34, -.3)
        if 'a' in L and s32 in (3, 6, 11, 14, 19, 22, 27, 30): syn.add(stab(AKK[bar], .1, .7), t, .3, (-.3, .3)[s32 % 2])
        if 'l' in L:
            hk = HOOK if int((b-a0)//8) % 2 == 0 else HOOK2
            if s32 in hk:
                x = pluck(G+24+hk[s32], .2); syn.add(x, t, .25); syn.add(x, t+BT*.75, .08, .5)
                if 'x' in L: syn.add(stab([G+36+hk[s32]], .16), t, .15, .3)
        if 'd' in L and s4 == 0 and s % 8 == 0: fx.add(HZ, t, .95)
        if 'r' in L:
            u = (b-a0)/(e-a0); sch = 4 if u < .5 else (2 if u < .75 else 1)
            if s % sch == 0: prc.add(CL, t, .18+.45*u); prc.add(trommel(180+160*u, .05), t, .3+.4*u)
            if s4 == 0 and u < .8: kck.add(KI, t, .8); kicks.append(round(t, 4))
            if s4 == 2: bss.add(bass(G+int(u*8), BT/2*.9, .3+u), t, .8)
def flaeche(b0, b1, m0, m1, g):
    """Ton, der mit der Spannung steigt"""
    n = int((b1-b0)*BT*SR); u = np.linspace(0, 1, n); f = m2f(m0+(m1-m0)*u); x = sum(saw(f*k, n, i*.2) for i, k in enumerate((1, 1.007, 1.5, .5)))/4
    fx.add(svf(x, 260+500*u, 1.4, 0)*np.minimum(1, np.minimum(u, 1-u)*12)*g, b0*BT)
flaeche(0, M['rueck'], 43, 44, .5); flaeche(M['luft'], M['besitz'], 43, 43, .32); flaeche(M['gift'], M['fisch'], 43, 45, .36); flaeche(M['fisch'], M['schreck']+.2, 42, 47, .5); flaeche(M['klong']+3, M['hammer'], 43, 44, .4); flaeche(M['vorbei']+2.6, M['zweiter']+4.6, 42, 44, .45); flaeche(M['monitor'], M['lebt']-.6, 43, 56, .44); flaeche(M['nein'], M['cola'], 42, 46, .42); flaeche(M['ende'], P['ende'], 43, 43, .45)
for b, d in ((M['tanz'], 3), (M['gang'], 1.6), (M['matte'], 1.6), (M['klong'], 3.6), (M['helm'], 2)): fx.add(anstieg(d*BT), (b-d)*BT, .45)
fx.add(anstieg(7.4*BT, 200, 11000), (M['lebt']-8)*BT, .55)
for b in (M['koch'], M['tanz'], M['gang'], M['matte'], M['lebt'], M['helm']): fx.add(hall(blech(.35, 4000)*.4, 1.5, 9000), b*BT, .8); fx.add(boom(.9), b*BT, .34)
# ruhiger Teil: Klavierglocken für die zwölf Lichter, jede gelöschte Kerze ein tieferer Ton
a = wt('n25', 4); b0 = M['zwoelf']
for q, m in enumerate((67, 62, 58, 65, 60, 57)): fx.add(hall(glocke(m, 2.2), 2., 5000)*.7, (b0+q*.66)*BT, .22, 0)
for k in range(11): fx.add(hall(glocke([74, 72, 70, 69, 67, 65, 63, 62, 60, 58, 57][k], 1.3), 1.6, 5000)*.7, (a+k*.24)*BT, .20)
fx.add(hall(glocke(55, 3)+glocke(62, 3)+glocke(67, 3), 2.4, 4000)*.5, wt('n25', 7)*BT, .36)
# Filterfahrt: unter Wasser klingt die Musik dumpf, bei jedem Einsatz taucht sie auf
KURVE = [(0, 520), (M['rueck'], 520), (M['koch'], 420), (M['tanz']-.2, 6500), (M['tanz'], 18000), (M['kipp'], 18000), (M['kipp']+2, 420), (M['gang']-.1, 600), (M['gang'], 18000), (M['sink'], 18000), (M['boom']-.5, 520), (M['luft'], 700), (M['besitz']-.1, 1100), (M['besitz'], 18000), (M['gift'], 18000), (M['fisch'], 520), (M['schreck'], 2200), (M['klong'], 6000), (M['klong']+3, 900), (M['hammer'], 900), (M['licht'], 2600), (M['vorbei']+2, 4200), (M['vorbei']+3, 500), (M['monitor'], 520), (M['lebt']-1, 9500), (M['lebt'], 18000), (M['nein'], 18000), (M['nein']+.4, 900), (M['cola']-.1, 1300), (M['cola'], 18000), (M['zwoelf'], 18000), (M['zwoelf']+.3, 5000), (M['spaeter'], 700), (M['helm']-.1, 9000), (M['helm'], 18000), (M['ende'], 18000), (M['ende']+1.5, 800), (P['ende'], 420)]
kx, ky = zip(*KURVE); fk = np.exp(np.interp(np.arange(N+SR*4)/SR/BT, kx, np.log(ky)))
# ---------- Geräusche
ger = Spur(N); g_ = lambda x, b, g=1., pan=0.: ger.add(x, b*BT, g, pan)
g_(hall(boom(), 1.8, 1500), 0, .4)
for b in (1.2, 3.6, 6.1): g_(atem(1.0, False), b, .16, .2); g_(blasen(.7, 16, int(b*10), 220, 700), b+.3, .16)                      # Taucher atmet aus
z = M['rueck']-.75; g_(blasen(.5, 30, 3), z, .4); g_(boom(.7), z, .5); g_(hall(stab((67, 68, 74, 80), .3), .8), z, .28)                      # Hand packt zu
d = (M['koch']-M['rueck'])*BT*.92; t = T(d); u = t/d; g_(svf(saw(170*2**(3.2*u)*(1+.2*np.sin(2*np.pi*23*t)), len(t)), 900+4000*u, 2, 1)*.6+rng.standard_normal(len(t))*.12*u, M['rueck'], .28)
g_(glocke(84, .8), wt('n03', 3), .22); g_(filt(boom(.3), 500), M['klo'], .5); g_(klong(1.2, .3), M['klo'], .22)                                # Tür zu
k = M['kipp']; g_(bremse(1.5*BT), k, .5); g_(hall(knarzen(3.4*BT, 95), 1.4, 2600)*.8, k, .34); g_(hall(knarzen(2.0*BT, 160), 1.2, 3500)*.7, k+1.5, .2)
for b, f in ((k+1.5, 1.4), (k+2.1, 2.2), (k+2.5, 1.8), (k+3.0, 1.1)): g_(klong(f, .25), b, .3, r7.uniform(-.5, .5))                               # alles fällt durcheinander
g_(hall(boom(1.4), 1.6, 1800), k+3.6, .75); g_(hall(klong(.7), 1.5, 3000), k+3.6, .4)
w = M['wasser']; t = T(.16); g_(filt(rng.standard_normal(len(t))*(rng.random(len(t)) > .7)*np.exp(-t/.06), 2500, 'high'), w, .4)            # Licht fällt aus
g_(rauschen((M['sink']-w-.7)*BT, 500, 3600, .7, .25, .9), w+.7, .95); g_(boom(1.1), w+.75, .5); g_(blasen((M['sink']-w-1)*BT, 90, 8), w+1, .22); g_(filt(rauschen(.9, 3000, 700, .7, .01, .6, 5), 300, 'high'), M['gang'], .55)
g_(rauschen((M['luft']-M['sink'])*BT, 900, 160, .8, .3, .4, 9), M['sink'], .5); g_(blasen((M['boom']-M['sink'])*BT, 80, 12, 160, 700), M['sink'], .34)
for b, f in ((M['sink']+1.6, 80), (M['sink']+4.4, 64)): g_(hall(knarzen(1.5, f), 2, 1800)*.8, b, .24)
g_(hall(boom(2.4), 2.6, 1400), M['boom'], .95); g_(hall(klong(.5, 1.6), 2.6, 2400), M['boom'], .55); g_(hall(knarzen(1.4, 58), 2, 1500), M['boom']+.8, .22)
g_(rauschen(.6, 700, 5000, .8, .02, .4, 13), M['luft']-.1, .5); g_(blasen(.8, 40, 14), M['luft']-.2, .35); g_(atem(.62, True), M['luft']+.45, .60)      # auftauchen, Luft holen
for b in np.arange(M['luft']+2, M['ruf'], 2.7): g_(hall(blase(900, .05), 1.2, 4000), b, .22, r7.uniform(-.7, .7))                             # Tropfen
for q, (i, f) in enumerate(((2, 67), (4, 70), (6, 74))): g_(pluck(f+12, .22), wt('n11', i), .30); g_(klong(2.2, .12), wt('n11', i), .16)      # drei Sachen
g_(klong(2.6, .10), wt('n11', 4)+.5, .14); g_(hall(sonar(), 2.4, 3500)*.7, M['ruf']+.4, .10); g_(hall(sonar(980), 2.4, 3000)*.7, ST['n12b']+2.2, .08)
g_(rauschen((M['gift']-M['matte'])*BT, 300, 900, .7, .4, .6, 21), M['matte'], .30); g_(filt(boom(.25), 700), wt('n13', 5), .5)
for b in np.arange(M['gift']+.3, M['fisch']-1, 2): g_(atem(.55, True), b, .20); g_(atem(.6, False), b+1, .20)
for b in (M['fisch']+.2, M['fisch']+3.4): g_(filt(rauschen(1.1, 300, 1300, .9, .5, .5, int(b)), 200, 'high'), b, .42)                        # Flosse
for q in range(4): g_(knirsch(q+1), ST['n15b']+.2+q*.62, .55+.08*q, (-.5, .5, -.3, .3)[q])
s = M['schreck']; g_(hall(stab((43, 49, 55, 61, 66), .5), 1.2, 6000), s, .75); g_(boom(1.2), s, .6); g_(rauschen(.8, 3200, 250, .8, .005, .6, 31), s, .7); g_(blasen(.8, 50, 32), s, .3)
q0, q1 = M['stunden']+.3, M['klong']-.5
for q in range(28): u = q/27; g_(strich(.06), q0+(q1-q0)*(u**.8), .34, (-.2, .2)[q % 2])                                                         # Striche an der Wand
for q, b in enumerate((M['klong'], M['klong']+1, M['klong']+2)): k3 = klong((1., .92, .84)[q], .55 if q < 2 else .9); h = hall(k3, 1.9, 4500)*.22; h[:len(k3)] += np.c_[k3, k3]*.9; g_(h, b, .80+.08*q)
for q in range(6): g_(klong(1.25, .16), np.ceil(M['hammer'])+q*.5, .42, .15)
g_(hall(glocke(79, 1.6)+glocke(86, 1.6), 2, 7000)*.6, wt('n18b', 1), .30); g_(rauschen((M['zweiter']-M['licht']-2)*BT, 350, 700, .8, .4, .5, 41), M['licht']+2, .34)
for b in (M['licht']+2.4, M['vorbei']+.8, M['zweiter']+.6, M['zweiter']+3): g_(atem(1.0, False), b, .16); g_(blasen(.7, 16, int(b), 220, 700), b+.3, .16)
g_(bremse(.75), ST['n19b']-.1, .5); a = wt('n20', 5); g_(blasen(.5, 34, 51), a, .42); g_(boom(.8), a, .6); g_(hall(stab((62, 67, 70, 74), .3), .8), a, .28)
n = int((M['lebt']-M['monitor'])*BT*SR); g_((filt(rng.standard_normal(n), [1500, 5000], 'band')*.05+filt(saw(60, n), [90, 500], 'band')*.05)*np.minimum(1, np.linspace(0, 30, n))*np.minimum(1, np.linspace(30, 0, n)), M['monitor'], .7)   # Bildschirm rauscht
for b in np.arange(np.ceil(M['monitor']), M['lebt']-7, 2): g_(sonar(1500)[:int(.18*SR)], b, .07)
g_(filt(boom(.3), 900), wt('n21', 1)+1.3, .5); g_(boom(.9), wt('n21', 6), .7); g_(stab((55, 61, 67, 73), .3), wt('n21', 6), .3); g_(blasen((M['nein']-M['lebt'])*BT, 70, 61), M['lebt'], .26)
g_(bremse(.6), M['nein']-.1, .45); g_(hall(stab((43, 49, 55), .4), 1, 4000), wt('n22', 1), .55); g_(rauschen((wt('n22', 6)-wt('n22', 2))*BT, 260, 2600, .8, .4, .15, 71), wt('n22', 2), .42); g_(hall(boom(1.3), 1.6, 1800), wt('n22', 6), .75)
c = M['cola']+1.6
for b in np.arange(c, M['auf']-.4, .5): x = filt(rauschen(.12, 900, 2600, 1.2, .02, .06, int(b*4)), 300, 'high'); g_(x, b, .42, .2)               # schütteln
t = T(2.1*BT); x = filt(rng.standard_normal((len(t), 2)), [1800, 12000], 'band')*np.minimum(1, t/.004)[:, None]*np.exp(-t/.55)[:, None]; g_(x, M['auf'], .55); g_(trommel(520, .05)*1.6, M['auf'], .6); g_(boom(.6), M['auf'], .5); g_(blasen(1.0, 80, 81, 600, 2200), M['auf']+.1, .22)
g_(klong(.8, .7), M['kammer'], .4); g_(filt(rauschen(1.6, 5000, 900, .8, .05, .9, 91), 800, 'high'), M['kammer']+.4, .16)
g_(rauschen((M['spaeter']-M['zwoelf'])*BT, 330, 420, .7, 1.0, .5, 95), M['zwoelf'], .34)                                                             # ruhiges Meer
g_(filt(boom(.4), 1200), wt('n26', 2), .6); g_(klong(2., .1), wt('n26', 2), .2)
for q in (0, 1): x = T(.09); g_(filt(rng.standard_normal(len(x)), [1500, 7000], 'band')*np.sin(np.pi*x/.09)**2, wt('n27', 3)-.9+q, .4)
g_(filt(rauschen(.5, 400, 3500, .8, .1, .2, 97), 200, 'high'), M['helm'], .4); g_(klong(1.7, .3), M['helm']+1.1, .34); g_(blasen((M['diplom']-M['helm'])*BT, 34, 98), M['helm'], .2)
for q in range(5): g_(pluck(67+[0, 3, 7, 10, 12][q]+12, .12), wt('n28', 1)+q*.12, .16, (q-2)*.25)
g_(rauschen((P['ende']-M['ende'])*BT, 380, 300, .7, .8, .8, 99), M['ende'], .36); g_(hall(sonar(1150), 2.4, 3500)*.7, wt('n29', 4)+1.2, .10); g_(hall(klong(.92), 1.4, 2200)*.6, P['ende']-1.0, .22)   # unten klopft es wieder
# Chor: Tiefer! Tiefer! Immer tiefer!
TON = [[(0, 62), (.5, 58)], [(0, 60), (.5, 57)], [(0, 58), (.28, 57), (.52, 55), (.76, 50)], [(0, 57), (.5, 53)], [(0, 55), (.4, 43)]]
for b, i, k in P['chor']:
    a = laden(i); a = a/rms(a)*.2; d = BT*(1.95 if i == 'h02' else (.92 if k < 4 else 1.05)); a = librosa.effects.time_stretch(a, rate=len(a)/SR/(d*.96))
    z = vocoder(a, TON[k], d)*.85; m = min(len(a), len(z)); z[:m] += np.tanh(a[:m]*3)*.17; h = hall(z, .45, 6000)*.3; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, 1. if b < M['klo'] else .8)
# "ER LEBT!" als Instrument im Freudentanz
a, i = laden('t02'), SAT['t02']['w']; j = int(i[min(2, len(i)-1)][1]*SR); a = a[max(0, j-400):]; a = a/rms(a)*.2; d = BT*.95; a = librosa.effects.time_stretch(a, rate=len(a)/SR/(d*.96))
for q, b in enumerate(np.arange(np.ceil(ST['t02']+SAT['t02']['d']/BT+.1), M['nein']-.5)): z = vocoder(a, [[(0, 62), (.45, 67)], [(0, 60), (.45, 65)]][q % 2], d)*.8; m = min(len(a), len(z)); z[:m] += np.tanh(a[:m]*3)*.15; h = hall(z, .45, 6000)*.3; h[:len(z)] += np.c_[z, z]; chor.add(h, b*BT, .95)
# ---------- Mischung
duck = np.ones(N+SR*4)
for t in kicks: i = int(t*SR); n = int(.24*SR); u = np.linspace(0, 1, n); duck[i:i+n] = np.minimum(duck[i:i+n], .22+.78*u**1.4)
D = duck[:, None]; mus = np.zeros((N+SR*4, 2))
def plus(x, g): m = min(len(x), len(mus)); mus[:m] += x[:m]*g
plus(bss.b*D, .33); plus(filt(syn.b, 180, 'high')*D, .85); plus(hall(syn.b[:N], 1.1, 6000)*.16, .6); plus(prc.b, .66); plus(hall(prc.b[:N], .6, 7000)*.09, .7)
for c in (0, 1): mus[:, c] = np.where(fk > 17500, mus[:, c], svf(mus[:, c], fk, .9, 0))
plus(fx.b*(.35+.65*D), .42); sp = np.clip(pegel(sprech.b)/.18, 0, 1)
mitte = filt(mus, [350, 3800], 'band', 1); mus = mus-mitte*(.82*sp)[:, None]; mus *= (1-.40*sp)[:, None]
kf = np.clip(np.log(fk/300)/np.log(18000/300), .45, 1); kd = kck.b*(.62*(1-.12*sp)*kf)[:, None]; gm = filt(ger.b, [350, 3800], 'band', 1); fxs = (ger.b-gm*(.74*sp)[:, None])*(1-.30*sp)[:, None]
sang = chor.b*.72*(1-.3*sp)[:, None]; alles = kd+mus+fxs*.75+sprech.b*1.6+sang; ohne = fxs*.8+sprech.b*1.6
if __name__ == '__main__' and '--ohne-stimme' in sys.argv: fertig(alles[:N], H+'ton/vorschau.wav', -12.)
elif __name__ == '__main__':
    os.makedirs(H+'ton', exist_ok=True)
    for x, n, l in ((alles, 'mischung.wav', -12.), (ohne, 'ohne-musik.wav', -15.), (kd+mus+chor.b*.72, 'nur-musik.wav', -12.)): fertig(x[:N], H+'ton/'+n, l)
    json.dump({'kicks': kicks, 'dauer': {k: round(v[1], 3) for k, v in st.items()}}, open(H+'ton/huelle.json', 'w'))
    for i in ST:   # Sätze dürfen sich nie überlappen; Abstand der Stimme zu Musik und Geräusch
        a, b = int(st[i][0]*SR), int((st[i][0]+st[i][1])*SR); r = lambda x: 20*np.log10(np.sqrt((filt(x[max(0, a-2000):b], [300, 3500], 'band')**2).mean())+1e-9); d = r(sprech.b*1.6)-r(alles-sprech.b*1.6)
        nx = [v for v in ST.values() if v > ST[i]]; e = (st[i][0]+st[i][1])/BT; print(f"{i:5s} {ST[i]:6.1f}-{e:6.1f} Abstand {d:5.1f} dB", 'UEBERLAPPT' if nx and e > min(nx)+.05 else '', 'LEISE' if d < 7 else '')
