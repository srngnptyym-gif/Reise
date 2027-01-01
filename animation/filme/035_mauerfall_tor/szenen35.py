# Mauerfall mit Erzähler: alle Einstellungen. szenen35.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from bau35 import *; import bau35
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def w_(sz, w, n=0): return wort(sz, w, n)
WEG = (AB['schraube1'] + w_('schraube1', 'fliegt') + .12, AB['bricht'] + w_('bricht', 'bricht') + .15, AB['schraube2'] + w_('schraube2', 'Schraube') + .10, 99.); S_WEG.update({i: t for i, t in enumerate(WEG)})
STO = (1.95, 3.45, AB['warten'] + 5.4, AB['warten'] + 6.1, WEG[0], AB['druck'] + 1.15, AB['druck'] + 2.5, WEG[1], WEG[1] + .9, WEG[2], AB['wahl'] + 3.6, AB['wahl'] + 4.5)
def dr(T): return druckkurve(T, STO)
def bebt(T, g=.35): return sum((beben(T, s, g) for s in STO if 0 <= T - s < 1.2), np.zeros(3))
def vb(T): return VOR + sum(.60 * math.exp(-(T - s) * 6) for s in STO if 0 <= T - s < 1.)       # beim Stoß weiter vorn, sonst ragt der eigene Bauch ins Bild
def bau(b, p, bel=-.12, blende=11.): return bau_(b, p, bel, blende)
def welt(ost=True, west=False, **w):
    R = grenze(ost=ost, west=west, laternen=(20, 50), **w); R['schein'].data.energy = 30000; R['E']['schein'] = 30000; return R
def haende(t, T, tor, x=0., y=0., a=1.6, tempo=1.): b = dr(T); tor.b = b; P = ichhaltung(t, x, y + .5 - b, 0); am_baum(P, 'L', tor, -a); return am_baum(P, 'R', tor, a)
def vorne(sz, D, tor, **w): return menschen_tor(tor, D, AB[sz], stoesse=STO, **w)
def tor_zeigen(tor, T, **w): tor.setze(dr(T), T=T, weg=WEG, **w)
# ---- 1: das Tor bebt
@szene_
def tor(b, p):
    s, k = bau(b, p); D = DA['tor']; R = welt(); to = Tor(); L = vorne('tor', D, to); mn = Zulauf(Masse(haltungen=('winkt', 'winkt2'))); we = Wetter('tor')
    I = Ich(lambda t: haende(t, t, to), D, 'ich34')
    def g(t): tor_zeigen(to, t); [f.zeit(t) for f in L]; I.zeit(t); mn.setze(t, 1.2); we.setze(t); q = dr(t); sicht(k, 0, .5 - q, 3 * math.sin(t * 1.1) + 1, -13 - 4 * z_(t, 2.0, 2.6), t, roll=2.2 * math.sin(t * 2.1), dazu=bebt(t, .42) + [0, 0, .12 * math.sin(t * 5.3)], vor=vb(t))
    return g
# ---- 2: Blick zurück auf die paar Kollegen
@szene_
def blick(b, p):
    s, k = bau(b, p, -.05); D = DA['blick']; R = welt(ost=False, west=True); to = Tor(); L = vorne('blick', .4, to); mn = Zulauf(Masse(('j_gelb', 'j_blau', 'j_gruen', 'j_lila'), ('winkt',)), y1=45.); nass(); re = Regen(x=(-16, 15), y=(-42, -2)); re2 = Regen(200, y=(1.2, 20)); licht((6, 4, 26), (0, -18, 12), 4200, (1, .84, .62), 5); licht((-8, -44, 30), (0, -16, 12), 15000, (.55, .68, 1.), 8); TB = w_('blick', 'Du')
    G = [Mann('petrow', lambda t, x=x, y=y, d=d, i=i: steht(t, x, -y, d, .05, tuple(mische((6, (60 if i % 2 else -55) + 6 * math.sin(t * 2 + i), 0), (-2, -(d - 180) * .5, 0), z_(t, TB - .25 + .1 * i, TB + .15 + .1 * i))), 0, 0, 0, i), D) for i, (x, y, d) in enumerate(((5.2, -14, 172), (.4, -17, 181), (-4.6, -15.5, 190), (9.4, -25, 176)))]
    def g(t): tor_zeigen(to, AB['blick'] + t); [f.zeit(t) for f in G]; t < .4 and [f.zeit(t) for f in L]; mn.setze(t); re.setze(t); re2.setze(t); sicht(k, 0, -.3 + 1.0 * z_(t, .3, D) * -2.0, dreht(t, (0, 0), (.30, 178), (D, 183)), -14 + 11 * z_(t, .05, .32), t, roll=5 * math.sin(math.pi * z_(t, 0, .30)), dazu=schritt(t, 1.5, .10) * z_(t, .3, .6), vor=VOR)
    return g
# ---- 3: im Fernsehen ist die Grenze offen. Dein Telefon schweigt
TVY = -4.35
@szene_
def fern(b, p):
    s, k = bau(b, p, -.02); D = DA['fern']; R = welt(ost=False); nass(); tv, st_, kf = fernseher(-5.75, TVY, TH, 90, 1.0); e, m = telefon34(); ho = hoerer(m, 1.05); setz_mat(ho, REST, (0, 0, -1), (0, -1, 0)); sn = Schnur(m); bl = licht((-4.2, TVY, TH + 2.), (2, TVY + .6, 14), 420, (.45, .65, 1.), 2.2); bl.visible_camera = False; fu = licht((1.5, -3.5, 21), (-5.3, -2, 13), 560, (1, .84, .60), 3); fu.visible_camera = False; TN = w_('fern', 'Nur'); W, r_ = welt_(0, -2.2, -110), richt_(-110); re = Regen(260, x=(-3, 3), y=(-14, 6)); BLK = lambda t: dreht(t, (0, -176), (.28, -114.5), (TN - .15, -113), (TN + .40, -72), (D, -72))
    def h(t):
        if t < .30: return ichhaltung(t, 0, -2.2, BLK(t))
        P = ichhaltung(t, 0, -2.2, -100); u = z_(t, TN + .55, TN + 1.0); arm(P, 'R', st(np.array([TX + 2.05, TY + 1.3, TH + .48])) + np.array([0, 2.2 * (1 - z_(t, .2, .6)), 0]), r_(-.2, 1, -.05), r_(0, .1, -1), r_(1, -.3, .2), {'1': .1, '2': .12 + .25 * max(0, math.sin(t * 13)) * u, '3': .14 + .25 * max(0, math.sin(t * 13 - .8)) * u, '4': .16 + .2 * max(0, math.sin(t * 13 - 1.6)) * u, '5': .2}, None, 5.); return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t): I.zeit(t); re.setze(t); sn.setze(tuple(REST + [0, -1.38, -.1]), (TX + .3, TY - 1.38, TH + .5), .3); st_.default_value = 1.25 + .18 * math.sin(t * 23) + .12 * math.sin(t * 41); bl.data.energy = 420 * (1 + .12 * math.sin(t * 23)); kf.rotation_euler = (0, .10 * math.sin(t * 7), 0); u = z_(t, TN - .1, TN + .4); sicht(k, 0 - .8 * u, -2.2, BLK(t), -16 - 2 * u, t, roll=-4 * math.sin(math.pi * z_(t, 0, .28)), mm=21 + 1.5 * z_(t, .3, TN) * (1 - u), dazu=[-.5 * z_(t, .3, TN) * (1 - u), 0, 0])
    return g
# ---- 4, 7, 9: das Telefon
def anruf(b, p, name, blick_, T0, T1, T2, WZ_, laut, halt, x=0., y=0., von=0., nick=(-18, -4), start=True):
    s, k = bau(b, p, .0); D = DA[name]; TF = AB[name]; R = welt(); to = Tor(); L = vorne(name, D, to, X=(-5.9, -2.15, 2.15), durch=()); mn = Zulauf(Masse(('j_gelb', 'j_blau', 'j_gruen', 'j_lila', 'j_tuerkis'), ('winkt', 'winkt2')), y1=46.); we = Wetter(name, turm=False); e, m = telefon34(); ho = hoerer(m, 1.05); sn = Schnur(m); fu = licht((1.5, -3.5, 21), (-5.3, 0, 13), 760, (1, .84, .60), 3); fu.visible_camera = False; W, r_ = welt_(x, y, blick_), richt_(blick_); be = lambda t: laut * max([0.] + [math.sin(math.pi * min(1, max(0, (t - a) / (b_ - a)))) ** .4 for a, b_ in WZ_])
    def h(t):
        if t < .21 and start: return ichhaltung(t, x, y, von + (blick_ - von) * z_(t, -.04, .24))
        P = ichhaltung(t, x, y, blick_); u = z_(t, T1, T2); n = be(t); z = zittern(t, .07 * n + .035)
        if t < T1: v = z_(t, T0, T1); g, d, kn = hoerergriff(t, W, r_, 0.); q = mische(W(1.7, 2.6, 11.6), g, v) + [0, .8 * math.sin(math.pi * v), 0]
        else: g, d, kn = hoerergriff(t, W, r_, u, halt); q = g + r_(0, .45 * n, .1 * n) + z
        am_stab(P, 'R', q, d, kn, r_(.9, -.3, -1)); arm(P, 'L', W(-1.5, 3.9, TH + .48), r_(.25, 1, -.05), r_(0, .1, -1), r_(-1, -.3, .2), OFFEN, None, 6.); return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t):
        tor_zeigen(to, TF + t); [f.zeit(t) for f in L]; I.zeit(t); mn.setze(t, 1.3); we.setze(t); u = z_(t, T1, T2); n = be(t)
        if t < T1: setz_mat(ho, REST, (0, 0, -1), (0, -1, 0))
        else: halte(ho, I, 'R', tuple(mische((0, -1, 0), r_(.15, -1, 0), u)))
        bpy.context.view_layer.update(); sn.setze(ho.matrix_world @ Vector((0, 0, -1.32)), (TX + .3, TY - 1.38, TH + .5), .8 + .5 * u); sicht(k, x, y, dreht(t, (0, von), (.26, blick_ - 2), (D, blick_ + 3)) if start else blick_ + 3 * t / D, nick[0] + (nick[1] - nick[0]) * u, t, roll=-5 * math.sin(math.pi * z_(t, 0, .26)) * start + 2.5 * n * (laut > 1.2), dazu=zittern(t, .03 * n) + [.25 * n, 0, 0])
    return g
@szene_
def anruf1(b, p): a = w_('anruf1', 'Abwarten!'); return anruf(b, p, 'anruf1', -94, .30, .58, 1.0, [(a, a + .71)], 1., (.5, 3.6, 14.75), von=-72)
@szene_
def anruf2(b, p): a = w_('anruf2', 'Abwarten'); return anruf(b, p, 'anruf2', -78, .16, .40, .78, [(a, a + .55), (a + .62, a + 1.33)], 1.5, (.55, 3.4, 14.8), 0., .2, nick=(-15, -4))
@szene_
def anruf3(b, p):
    a, c = w_('anruf3', 'Oder'), w_('anruf3', 'Ja'); g_ = anruf(b, p, 'anruf3', -68, .12, .22, .48, [(a, a + 2.05)], 1.15, (.45, 3.15, 14.9), 0., .3, nick=(-14, -3)); k = bpy.context.scene.camera
    def g(t): g_(t); u = z_(t, c - .5, c + .9); k.data.lens = 21 + 5 * u
    return g
# ---- 5: die Menge wächst. Zwischen ihnen wartet der Schattenmann
SMX, SMY = 2.5, 25.
@szene_
def warten(b, p):
    s, k = bau(b, p, -.22); D = DA['warten']; TF = AB['warten']; R = welt(); R['rand'].data.energy *= .7; to = Tor(); L = vorne('warten', D, to, durch=()); T1, T2, T3 = w_('warten', 'Erst'), w_('warten', 'Dann'), w_('warten', 'Dann', 1); ab = lambda y: float(np.interp(y, (12, 17, 19, 33, 35, 70, 74, 150), (-9, -9, T1 + .5, T1 + 1.15, T2 + .15, T2 + 1.0, T3 + .1, T3 + 1.1))); mn = Zulauf(Masse(haltungen=('steht', 'winkt', 'winkt2')), y1=150., frei_=(SMX, SMY)); we = Wetter('warten'); so = licht((0, 20, 46), (0, 52, 8), 16000, (.70, .78, 1.), 22)
    sm = SchattenFigur(lambda t: steht(t, SMX, -SMY, -5, .02, (-8, 0, 0), ph=2), D); [setattr(o, 'location', (0, 0, boden(SMY))) for o in sm.obj]; ge = punkt((SMX - 2.0, SMY - 6, 22), 1500, (1, .80, .52), 1.); I = Ich(lambda t: haende(t, TF + t, to), 1.2, 'ich34'); BL = T1 + 1.15
    def g(t): T = TF + t; tor_zeigen(to, T); [f.zeit(t) for f in L]; I.zeit(min(t, 1.2)); mn.setze(t, .9, ab); we.setze(t); sm.zu(z_(t, BL, BL + .06) - z_(t, BL + .14, BL + .20)); sm.zeit(t); u = z_(t, .55, 2.0); v = z_(t, T2, D); sicht(k, 0, -.3 - 1.2 * u, dreht(t, (0, -60), (.26, 0), (T1 + .6, 4), (T2 + .2, 3), (D, -2)), -12 + 1 * u - 2 * v, t, h=AUGE + 8.8 * u + 5.5 * v, mm=21 + 1.5 * (1 - v) * u, roll=5 * math.sin(math.pi * z_(t, 0, .26)), dazu=bebt(T, .25), vor=VOR + .4)
    return g
# ---- 6, 11: eine Schraube fliegt heraus
def schraube(b, p, name, nr, seite):
    s, k = bau(b, p, -.05, 5.6); D = DA[name]; TF = AB[name]; R = welt(); to = Tor(); L = vorne(name, D, to, X=(-5.9, -2.15, 2.15, 5.9), jacken=('j_gelb', 'j_blau', 'j_tuerkis', 'j_lila'), durch=(0, 3)); mn = Zulauf(Masse(('j_gelb', 'j_blau', 'j_gruen', 'j_creme'), ('winkt', 'winkt2')), y1=40.); we = Wetter(name, x=(-5, 9), y=(1.5, 24)); fu = licht((-3.5, -2, 21), (0, 4, 15.6), 900, (1, .86, .66), 2.); t0 = WEG[nr] - TF; x, z = to.SP[nr]
    def g(t): T = TF + t; tor_zeigen(to, T); [f.zeit(t) for f in L]; mn.setze(t, 1.3); we.setze(t, True); v = z_(t, -.2, t0); y = to.m[1]; kam(k, np.array([x * .25 - .9 * seite * (1 - .3 * v), y - 2.9 + .5 * v, 16.2 - .1 * v]) + wackel(t, .04) + bebt(T, .30), (x * (.20 + .15 * v), y, 15.3 + z * .15), 22, 2.6, hoch=.10)
    return g
@szene_
def schraube1(b, p): return schraube(b, p, 'schraube1', 0, 1)
@szene_
def schraube2(b, p): return schraube(b, p, 'schraube2', 2, -1)
# ---- 8: vorne drücken, hinten schieben
@szene_
def druck(b, p):
    s, k = bau(b, p); D = DA['druck']; TF = AB['druck']; R = welt(); to = Tor(); L = vorne('druck', D, to, X=(-5.7, -2.05, 2.05, 5.7), jacken=('j_creme', 'j_gruen', 'j_gelb', 'j_blau'), durch=(0, 1, 2), y=8.35); mn = Zulauf(Masse(haltungen=('winkt', 'winkt2', 'jubel')), y0=12.9, dicht=1.1, y1=110., saat=4); we = Wetter('druck'); TH2 = w_('druck', 'Hinten')
    I = Ich(lambda t: haende(t, TF + t, to) if t > .15 else ichhaltung(t, 0, -.4, -74 + 74 * z_(t, -.03, .2)), D, 'ich34')
    def g(t): T = TF + t; q = dr(T); tor_zeigen(to, T); [f.zeit(t) for f in L]; I.zeit(t); mn.setze(t, 1.7); we.setze(t); u = z_(t, TH2 - .25, TH2 + .55); sicht(k, 0, .5 - q, dreht(t, (0, -74), (.25, 2), (D, -3)), -15 + 2 * u, t, h=AUGE + 6.5 * u, roll=5 * math.sin(math.pi * z_(t, 0, .25)) + 3.2 * math.sin(t * 2.6), dazu=bebt(T, .40) + zittern(t, .05), vor=vb(T))
    return g
# ---- 10: wenn das Tor bricht
@szene_
def bricht(b, p):
    s, k = bau(b, p); D = DA['bricht']; TF = AB['bricht']; R = welt(); to = Tor(); L = vorne('bricht', D, to, jacken=('j_lila', 'j_tuerkis', 'j_blau', 'j_gelb'), durch=(0, 1, 2, 3), y=8.35); mn = Zulauf(Masse(haltungen=('winkt', 'winkt2', 'jubel')), y0=12.9, dicht=1.1, y1=90., saat=7); we = Wetter('bricht'); t0 = WEG[1] - TF; sp = Z34.splitter(0., 14, 5)
    I = Ich(lambda t: haende(t, TF + t, to), D, 'ich34')
    def g(t): T = TF + t; q = dr(T); tor_zeigen(to, T); [f.zeit(t) for f in L]; I.zeit(t); mn.setze(t, 1.9); we.setze(t, True); sp(t - t0, to.p(.4, 15.)); sicht(k, 0, .5 - q, 4 * math.sin(t * 1.9), -15 + 3 * math.sin(t * 1.3), t, roll=4.5 * math.sin(t * 2.4 + .4), dazu=bebt(T, .55) + zittern(t, .07), vor=vb(T))
    return g
# ---- 12: A oder B
@szene_
def wahl(b, p):
    s, k = bau(b, p, -.02); D = DA['wahl']; TF = AB['wahl']; R = welt(); to = Tor(); L = vorne('wahl', D, to, durch=(0, 3)); mn = Zulauf(Masse(haltungen=('winkt', 'winkt2')), y1=80.); we = Wetter('wahl'); e, m = telefon34(); ho = hoerer(m, 1.05); sn = Schnur(m); fu = licht((1.5, -3.5, 21), (-5.3, 0, 13), 760, (1, .84, .60), 3); fu.visible_camera = False; W, r_ = welt_(0, 0, -96), richt_(-96); A, B_ = w_('wahl', 'A') - .12, w_('wahl', 'B') - .14
    def h(t):
        if A + .1 < t < B_: P = ichhaltung(t, 0, 0, -96); am_stab(P, 'L', W(-.25, 3.6, 14.45) + zittern(t, .03), r_(.25, .05, 1), r_(-.1, 1, .1), r_(-.9, -.3, -1)); return reicht(P)
        P = haende(t, TF + t, to)
        if t >= B_: u = z_(t, B_ + .5, B_ + 1.0); g = st(to.p(0., 15.3)) + np.array([.55, .62, .30 + .225 + .375]); q0 = np.array(P['armR']['ziel']); am_stab(P, 'R', mische(st(to.p(1.9)) + [0, .3, 1.0], g + [0, 0, .9 * (1 - u)], u), (0, 1, .1), (-.5, .1, -1), (1, -1, .3)); P['faustR'] = faust_mix(OFFEN, GRIFF_L, u) if u < 1 else P['faustR']
        return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t): T = TF + t; q = dr(T); tor_zeigen(to, T); [f.zeit(t) for f in L]; I.zeit(t); mn.setze(t, 1.3); we.setze(t, True); an = A + .1 < t < B_; zeige(ho, an); zeige(sn.o, an); an and halte(ho, I, 'L', tuple(r_(.15, -1, 0))); bpy.context.view_layer.update(); an and sn.setze(ho.matrix_world @ Vector((0, 0, -1.32)), (TX + .3, TY - 1.38, TH + .5), 1.2); x = z_(t, A, A + .22) - z_(t, B_, B_ + .24); v = z_(t, B_ + .2, D); sicht(k, 0, (.5 - q) * (1 - x), -96 * x + 2 * math.sin(t * 1.7), -15 + 7 * x + 3 * v, t, roll=-5 * math.sin(math.pi * z_(t, A, A + .22)) + 5 * math.sin(math.pi * z_(t, B_, B_ + .24)), mm=21 + 3 * v, dazu=bebt(T, .4) * (1 - x), vor=vb(T))
    return g
# ---- 13: die Hand am Riegel
ZIEH = w_('riegel', 'machst') + .10
@szene_
def riegel(b, p):
    s, k = bau(b, p, -.05, 5.6); D = DA['riegel']; TF = AB['riegel']; R = welt(); to = Tor(); L = menschen_tor(to, D, TF, X=(-5.9, -2.15, 2.15, 5.9), stoesse=(), durch=(), tempo=.45); mn = Zulauf(Masse(haltungen=('steht',)), y1=60.); we = Wetter('riegel', x=(-5, 9), y=(1.5, 30)); fu = licht((-3.0, -2.5, 21), (0, 4, 15.6), 900, (1, .86, .66), 2.); zu = lambda t: 1.6 * z_(t, ZIEH, ZIEH + .30); bq = lambda t: druckkurve(TF + t * .45)
    def h(t): to.b = bq(t); P = ichhaltung(t, 1.3, -.1, 0); m = st(np.array([0, to.Y - float(to.wolb(0., 15.3)) - .30, 15.3])); u = z_(t, .05, .9); g = m + np.array([.55 + zu(t), .65, .225 + .375]) + zittern(t, .035 * (t < ZIEH)) + np.array([.8, -.9, 1.3]) * (1 - u); am_stab(P, 'R', g, (0, 1, .05), (-.55, .1, -1), (1, -1, .3)); P['faustR'] = faust_mix(OFFEN, GRIFF_L, z_(t, .5, .95)) if t < .95 else P['faustR']; return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t): T = TF + t; to.setze(bq(t) - .5 * z_(t, ZIEH + .2, ZIEH + .4), T=T, weg=WEG, zug=zu(t)); [f.zeit(t) for f in L]; I.zeit(t); mn.setze(t * .45, .6); we.setze(t, True); v = float(weich(t / ZIEH)); y = to.m[1]; kam(k, np.array([-1.1 + .4 * v, y - 3.05 + .4 * v, 16.6 - .2 * v]) + wackel(t, .03) + beben(t, ZIEH + .28, .25), (.35, y, 15.45), 21, 2.9, hoch=.10)
    return g
# ---- 14: das Tor geht auf
@szene_
def auf_(b, p):
    s, k = bau(b, p); D = DA['auf']; TF = AB['auf']; R = welt(); to = Tor(); AU = lambda t: 8.2 * float(np.clip((t + .05) / .75, 0, 1)) ** 1.7 * (1 - .0 * t); L = vorne('auf', D, to, durch=(), los=.02, y=10.4); M = Masse(haltungen=('winkt', 'jubel')); mn = Zulauf(M, y0=15., y1=100.); we = Wetter('auf', lampe=False); go = licht((-4, -10, 30), (0, 14, 15), 0, (1, .80, .46), 9); go.visible_camera = False
    def h(t): P = ichhaltung(t, 0, -1.2, 0); W = welt_(0, -1.2, 0); u = z_(t, .0, .55); [arm(P, q, W(v * (1.6 + 1.9 * u), 3.4 - .7 * u, 14.2 - 1.6 * u), ein((.25 * v, .8, -.5)), ein((-.3 * v, .3, -1)), (v, -1, .2), OFFEN, None, 9.) for q, v in (('L', -1), ('R', 1))]; return reicht(P)
    I = Ich(h, D, 'ich34'); J = [(x[0], x[0].data, M.N[next(a for (a, h_), n in M.N.items() if n == x[0].data), 'jubel'], i * .618 % 1) for i, x in enumerate(mn.L)]
    def g(t):
        a = AU(t); to.setze(2.0 * (1 - z_(t, 0, .3)), auf=a, zug=1.6, T=TF + t, weg=WEG); [f.zeit(t) for f in L]; I.zeit(t); ju = z_(t, .1, .6); mn.setze(t, 1. + .5 * ju, None, .55 * ju); we.setze(t); [setattr(o, 'data', c if t > .4 * f else d) for o, d, c, f in J]; li = z_(t, .1, .8); R['schein'].data.energy = 30000 * (1 + .6 * li); go.data.energy = 8000 * li; s.view_settings.exposure = -.12 + .16 * li; sicht(k, 0, -1.2 - .6 * z_(t, .2, 1.2), 2 * math.sin(t * 1.5), -12 + 9 * z_(t, .2, 1.0), t, roll=3 * math.sin(t * 2.2), dazu=beben(t, .68, .30) + [0, 0, .4 * z_(t, .2, .9)], vor=VOR + .4)
    return g
# ---- 15: alle strömen an uns vorbei, einer umarmt uns
@szene_
def strom(b, p):
    s, k = bau(b, p, .04); D = DA['strom']; R = welt(); hell_(R, .5); to = Tor(); to.setze(0, auf=8.2, zug=1.6, T=99, weg=WEG); go = licht((-4, -10, 30), (0, 14, 15), 8000, (1, .80, .46), 9); go.visible_camera = False; LF = Laeufer(); r = np.random.default_rng(12); A = []; K = LF.jacken; we = Wetter('strom', lampe=False)
    for i in range(84): x = [-6.2, -3.6, 3.2, 6.4, -1.9, 5.0][i % 6] + r.uniform(-.6, .6); a = K[(i * 5 + i // 6) % 6]; A.append((LF.neu(a), a, x, 8 + 1.62 * i + r.uniform(-2, 2), r.uniform(21, 26), r.random()))
    mn = Zulauf(Masse(haltungen=('jubel',)), y0=84., y1=128., saat=3); TU = w_('strom', 'Er') - .25; UX = 1.7
    def hu(t):
        y = 4.6 + 23 * max(0, TU - t); u = z_(t, TU - .35, TU + .08); P = rennt(t, UX, y + 23 * t, 0, 23., .2, 6, (-4, 0, 0)) if t < TU else steht(t, UX, -4.6, 0, .5, (2, -14, 10 + 3 * math.sin(t * 9)), 7); w = P['wurzel']; P['wurzel'] = (w[0], w[1], -y, 0); P['ort'] = P['wurzel']
        for q, v in (('L', 1), ('R', -1)): g = mische((UX + v * 3.1, 15.2 + .4 * math.sin(t * 20), -y + 2.0), (UX - .6 + v * 1.9, 14.9, -y + 3.9), u); arm(P, q, g, ein(mische((v * .7, .5, .5), (-v * .35, .1, 1), u)), ein(mische((-v * .2, -.1, 1), (-v, 0, .2), u)), (v, -.5, -.3), OFFEN, None, 7.)
        return reicht(P)
    F = Buerger('j_gelb', hu, D)
    def h(t): P = ichhaltung(t, 0, 0, 2); W = welt_(0, 0, 2); u = z_(t, TU - .7, TU - .1); [arm(P, q, W(v * (2.0 + .5 * u), 2.7 + .8 * u, 12.0 + 1.9 * u), ein(W(v * .15, .8, .45) - W(0, 0, 0)), ein(W(-v * .5, .25, .8) - W(0, 0, 0)), None, OFFEN, None, 9.) for q, v in (('L', -1), ('R', 1))]; return reicht(P)
    I = Ich(h, D, 'ich34')
    def g(t):
        for o, a, x, y, v, ph in A: yy = y - v * t; e = 5.9 if x > 0 else 5.8; LF.setze(o, a, t, x + math.copysign(max(0, e - abs(x)), x) * float(weich(np.clip((11.5 - yy) / 6.5, 0, 1))), yy, 0, ph); o.hide_render = yy < -1 or o is A[22][0]       # 22 liefe durch 25 hindurch
        F.zeit(t); I.zeit(t); mn.setze(t, 1.4, None, .6); we.setze(t); q = z_(t, TU - .05, TU + .12); sicht(k, 0, 0, dreht(t, (0, -2), (1.2, -7), (TU - .1, 2), (TU + .1, 3), (D, 4)), -4 + 3 * q, t, roll=3.0 * q * math.sin((t - TU) * 4.5), dazu=np.array([0, -.5 * q, 0]) + beben(t, TU, .22))
    return g
# ---- 16: der Hörer baumelt
@szene_
def ende(b, p):
    g_ = Z34.SZ['ende'](b, p); nass(); re = Regen(360, x=(-3.2, 14), y=(-44, 1.5))
    def g(t): g_(t); re.setze(t)
    return g
# ---- Titelbild (kein Teil des Films)
DA['titel'] = 1.
@szene_
def titel(b, p):
    s, k = bau(b, p, -.02, 8.); R = welt(); to = Tor(); T = 46.; to.setze(2.0, T=T, weg=WEG); mn = Zulauf(Masse(haltungen=('winkt', 'winkt2', 'jubel')), 9.0, 100., 9, 1.15); mn.setze(0); m = lack('telefoncreme', (.80, .66, .36), .3, .03); ho = hoerer(m, 1.05); licht((-5, -13, 21), (0, -2, 15), 2800, (1, .86, .66), 4); licht((8, 1, 22), (0, -2, 15), 2200, (1, .10, .05), 3); we = Wetter('tor'); we.setze(.9, True)
    def h(t): P = steht(t, .1, 2.2, 6, .05, (3, -8, -7)); am_stab(P, 'R', (-1.38, 15.85, 3.05), (-.25, .90, -.36), (-.35, .10, 1.), (-1, -.8, -.1)); return arm(P, 'L', (2.9, 13.3, 3.6), (.15, 1, .1), (0, -.1, 1), (1, -.8, -.2), OFFEN, None, 9.)
    f = Mann('petrow', h, 0)
    def g(t): f.zeit(0); halte(ho, f, 'R', (1, .1, -.35)); kam(k, (.2, -9.9, 14.4), (.1, 4, 15.3), 25.5, 8., hoch=.08)
    return g
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle'); L = list(range(round(DA[n] * FPS))) if alle else [min(int(round(float(x) * FPS)), round(DA[n] * FPS) - 1) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png') or not alle]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        try:
            t1 = time.time(); orte_echt.zz.bit_generator.state = ZZ0; f = SZ[n](b, p); print('AUFBAU', n, round(time.time() - t1, 1), flush=True)
            for i in L:
                if alle:
                    try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                    except FileExistsError: continue
                t0 = time.time(); S1.malen(f, i, f'{o}/{i:04d}.t.png', None, 5, 62); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
        except Exception as x:
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-6:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
