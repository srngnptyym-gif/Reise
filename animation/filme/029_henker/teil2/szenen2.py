# Der Henker von Nürnberg, Teil 2: alle Einstellungen, schlichte Figuren. szenen2.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from orte2 import *; import time; import szenen29 as S1
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__] = f; return f
def stoss(t, t0, a=.10, f=60): return a * math.exp(-max(t - t0, 0) * 9) * math.sin(max(t - t0, 0) * f) * (t > t0)
FL = lambda t: 1 + .03 * math.sin(t * 7.1) + .02 * math.sin(t * 11.3 + 1)
# ---- 1 bis 3: am Tisch mit dem Schwager
def stubentisch(b, p, schwager):
    B_ = buehne(b, p, 'henker', 1.0, haupt=(-9, -19, 24), auf=(0, -3, 9), watt=70000, kwatt=9000, kante=FEUER, fuell=700, amb=.75, regal=False, fenster_x=-14.); tischplatte(20.); [stuhl(x, .9, w) for x, w in ((-3.4, -30), (3.4, 30))]; ks, li, fw = kerze(0, -4.6, T_OBEN, hoch=2.6); becher(-3.4, -4.2, T_OBEN); becher(3.0, -4.0, T_OBEN, (.05, .17, .20)); br = Brot((1.5, .9, .8)); br.setze((.4, -6.3, T_OBEN), 0.); hk = metall((.06, .06, .07), .45, name='haken'); [quader((3.4 + q * 1.1, 12.9, 24.6), (.35, 1.2, .35), hk, .05) for q in (-1, 1)]
    if schwager: e, _ = schwert(); e.location = (3.4, 12.6, 25.0); e.rotation_euler = (math.pi, 0, 0)
    return B_, ks, li
@szene_
def tisch(b, p):
    B_, ks, li = stubentisch(b, p, True); D = DA['tisch']; f = Puppe('franz', lambda t: sitzend2(t, -3.4, 34, (3, 14, 0)), D); f.roete(2.); s = Puppe('schwager', lambda t: sitzend2(t, 3.4, -34, (3 + 3 * z_(t, .7, 1.0), -14, -3 * z_(t, .7, 1.0)), 1.3), D); k = B_['k']
    def g(t): f.zeit(t); s.zeit(t); ks(2.6, t); li.data.energy = 420 * FL(t); u = t / D; kam(k, np.array([0, -24.5 + 2.2 * u, 14.2 - .3 * u]) + wackel(t, .03), (0, -1.5, 12.6), 36, 21, hoch=.05)
    return g
@szene_
def leer(b, p):       # gleiches Bild, nur der Hut ist noch da
    B_, ks, li = stubentisch(b, p, False); D = DA['leer']; f = Puppe('franz', lambda t: sitzend2(t + 2, -3.4, 34, (3, 14, 0)), D); f.roete(2.); k = B_['k']; h = hutding(r=1.15); h.location = (3.5, -5.6, T_OBEN + .08); h.rotation_euler = (0, 0, .5); w0 = wort('leer', 'hingerichtet') - .1
    def g(t): f.zeit(t); ks(2.6, t); li.data.energy = 420 * FL(t + 2); q = float(weich((t - w0) / .75)); kam(k, mische((0, -22.3, 13.9), (5.0, -14.6, 12.6), q) + wackel(t + 1.7, .03), mische((0, -1.5, 12.6), (3.5, -4.6, 9.2), q), 36 + 3 * q, float(21 - 11.6 * q), hoch=.05 + .13 * q)
    return g
@szene_
def dienst(b, p):       # er sieht uns an
    B_, ks, li = stubentisch(b, p, False); D = DA['dienst']; w = wort('dienst', 'Dienstlich'); f = Puppe('franz', lambda t: sitzend2(t + 4, -3.4, 34, (3 - 2 * z_(t, .02, w + .22), 14 - 46 * z_(t, .02, w + .22), 0)), D); k = B_['k']; k.data.dof.aperture_fstop = 5.;
    def g(t): f.zeit(t); ks(2.6, t); li.data.energy = 420 * FL(t + 4); u = t / D; kam(k, np.array([-2.2, -13.6 + 1.6 * u, 13.4]) + wackel(t, .02), (-2.9, 0, 12.0), 42, 12.6, hoch=.04)
    return g
# ---- 4, 6: die Stadt am Fluss
@szene_
def stadt(b, p):
    s, k = grund(b, p, .15); mp = fluss(); D = DA['stadt']; f = Puppe('franz', lambda t: steht_schwert(t), D, 15.1); f.roete(2.); e, _ = schwert(); X = np.array([-15., -4., 15.1])
    for o in f.obj: o.location = (X[0], X[1], X[2])
    licht((-22, -22, 36), (-15, -4, 26), 9000, (1, .72, .48), 5)
    def g(t):
        f.zeit(t); schwert_setzen(e, f, True); e.matrix_world = Matrix.Translation(tuple(X)) @ e.matrix_world; mp.inputs['Location'].default_value = (t * .10, t * .05, 0); u = float(weich((t + .3) / 2.5)); v = t / D; kam(k, mische((34, -92, 12), (-9.5, -25.5, 25.0), u) + np.array([0, 1.6 * v, 0]) + wackel(t, .05), mische((8, 0, 34), (-14.6, -4, 26.2), u), 26 + 8 * u, float(np.linalg.norm(mische((34, -92, 12), (-9.5, -25.5, 25.0), u) - mische((8, 0, 34), (-14.6, -4, 26.2), u))), hoch=.04)
    return g
def steht_schwert(t): return h_steht(.3 + t * .9)
@szene_
def fluss_(b, p):
    s, k = grund(b, p, .15); mp = fluss(); D = DA['fluss']
    def g(t): mp.inputs['Location'].default_value = (t * .10 + .5, t * .05, 0); u = t / D; kam(k, np.array([36 - 5 * u, -58 + 3 * u, 5.0 + .8 * u]) + wackel(t, .05), (19, 0, 34 + 1.5 * u), 23, 60, hoch=.03)
    return g
SZ['fluss'] = SZ.pop('fluss_')
# ---- 5: Geld
@szene_
def geld(b, p):
    B_ = buehne(b, p, 'henker', 1.0, haupt=(-8, -15, 20), auf=(0, -4, 8), watt=60000, kwatt=9000, kante=FEUER, fuell=500, amb=.7, regal=False); tischplatte(26., 9.); e, _ = schwert(); d_ = ein(np.array([1, .20, 0])); x_ = np.cross([0, 0, 1.], d_); e.matrix_world = Matrix([[x_[j], (0, 0, 1)[j], d_[j], (-1.0, -9.5, T_OBEN + .30)[j]] for j in range(3)] + [[0, 0, 0, 1]]); m = metall((.95, .62, .16), .26, name='gold_'); D = DA['geld']; r = np.random.default_rng(4); C = []; k = B_['k']
    S = [(-2.4, -6.6, 9), (-.6, -6.0, 17), (1.3, -6.5, 12), (.2, -7.9, 5), (2.9, -6.0, 7)]; L = [(j, x, y) for x, y, n in S for j in range(n)]; L.sort(key=lambda q: q[0] + r.uniform(0, .8)); n = len(L)
    for i, (j, x, y) in enumerate(L): o = muenze(0, 0, 0, .78, m); C.append((o, np.array([x + r.normal(0, .035), y + r.normal(0, .035), T_OBEN + .145 * j]), .02 + i / n * (D - .42)))
    def g(t):
        for o, z, t0 in C: q = np.clip((t - t0) / .17, 0, 1); o.hide_render = bool(q <= 0); o.location = tuple(z + [0, 0, 7.5 * (1 - q * q) + .10 * math.exp(-max(t - t0 - .17, 0) * 30) * abs(math.sin(max(t - t0 - .17, 0) * 50))]); o.rotation_euler = ((1 - q) * 1.1, (1 - q) * .8, 0)
        u = t / D; kam(k, np.array([2.4 - 1.2 * u, -17.2 + 1.2 * u, 12.2 - .7 * u]) + wackel(t, .02), (.1, -5.6, 9.0), 42, 11.8, hoch=.20)
    return g
# ---- 7: keiner will neben ihm sitzen
@szene_
def bank(b, p):
    B_ = buehne(b, p, 'brot', 1.0, haupt=(-9, -20, 24), auf=(0, -3, 9), watt=80000, kwatt=9000, kante=FEUER, fuell=800, amb=.75); tischplatte(48.); D = DA['bank']; w = wort('bank', 'sitzen') + .10; k = B_['k']; G = [(-3.9, 'gast', -1), (3.9, 'gast2', 1), (-7.8, 'gast3', -1), (7.8, 'gast4', 1)]; F = []
    weg = lambda i, t: float(weich((t - w - (.02 * i if i < 2 else -.05 + .02 * (i - 2))) / .55)) * 9.5       # die Äußeren rücken zuerst, so schiebt sich niemand ineinander
    for i, (x, a, v) in enumerate(G):
        def h(t, i=i, x=x, v=v): q = weg(i, t); d = (weg(i, t + .06) - weg(i, t - .06)); return sitzend2(t, x + v * q, -v * 10, (4 - 3 * z_(t, .05, .3), -v * 40 * z_(t, .02 + .04 * i, .28 + .04 * i), v * 2.5 * d), i * .7)
        c = becher(0, 0, 0, ((.30, .14, .05), (.05, .17, .20), (.38, .24, .06), (.10, .20, .08))[i]); F.append((Puppe(a, h, D), c, x, v, i))
    f = Puppe('franz', lambda t: sitzend2(t, 0, 0, (4, 16 * z_(t, w + .35, w + .55) - 32 * z_(t, w + .75, w + 1.0), 0), 2.), D); f.roete(2.); becher(.9, -4.2, T_OBEN); ks, li, fw = kerze(-1.6, -5.4, T_OBEN, hoch=1.6)
    def g(t):
        f.zeit(t); ks(1.6, t); li.data.energy = 300 * FL(t)
        for q, c, x, v, i in F: q.zeit(t); c.location = (x + v * weg(i, t) + v * .3, -4.1, T_OBEN)
        u = t / D; kam(k, np.array([0, -26.5 + 1.6 * u, 14.6 - .3 * u]) + wackel(t, .03), (0, -1.5, 11.9), 34, 24.5, hoch=.06)
    return g
# ---- 8, 9: Kerker
@szene_
def kerker_(b, p):
    s, k, mo = kerker(b, p); D = DA['kerker']; f = Puppe('franz', lambda t: steht(t, -3.9, 9.2, 166, kopf=(0, 0, 0)), D); f.roete(2.); w = wort('kerker', 'Gefesselt') - .10; q = Puppe('schwager', lambda t: steht(t, 1.1, 0, -10, kopf=(13 - 13 * z_(t, .5, 1.1), 0, 0), ph=2), D); q.zeit(0); [Seil(130, .17).setze(huelle(q, z)) for z in (9.9, 10.55, 11.2, 11.85)]; h = spot((-13, -19, 22), (1, 0, 11), 62000, (1, .74, .46), 32, .6, .7); licht((12, 3, 20), (1, 0, 13), 5000, (.55, .75, 1.), 3)
    def g(t):
        f.zeit(t); q.zeit(t); h.data.energy = 62000 * FL(t)
        if t < w: u = t / w; kam(k, np.array([2.6 - .9 * u, -25.5 + 1.8 * u, 13.8]) + wackel(t, .03), (.3, 0, 11.6), 34, 24.5, hoch=.05)
        else: u = (t - w) / (D - w); kam(k, np.array([2.8, -12.6 + .8 * u, 10.2]) + wackel(t, .03), (1.1, 0, 12.9), 32, 11.6, hoch=.11)
    return g
SZ['kerker'] = SZ.pop('kerker_')
@szene_
def striche(b, p):
    s, k, mo = kerker(b, p); D = DA['striche']; ro = mat('kreide_r', Base_Color=(.62, .012, .010, 1), Roughness=.9, Emission_Color=(.62, .01, .008, 1), Emission_Strength=.25); we = mat('kreide_w', Base_Color=(.80, .78, .70, 1), Roughness=.95); r = np.random.default_rng(6); K = []
    def strich(x, z, h, b_, m, t0, w=0.): o = quader((0, 0, -h / 2), (b_, .10, h), m, .04); o.location = (x, 5.95, z + h / 2); o.rotation_euler = (0, math.radians(w + r.normal(0, 1.6)), 0); K.append((o, t0))
    a, c = wort('striche', 'Drei') + .05, wort('striche', 'Zwölf') + .02
    for i in range(3): strich(-2.6 + 2.6 * i, 17.4, 5.6, .62, ro, a + .13 * i, -5)
    x = -5.2
    for i in range(12): strich(x if i % 5 != 4 else x - 2.0, 11.2, 3.2 if i % 5 != 4 else 4.6, .28, we, c + .055 * i, 0 if i % 5 != 4 else 62); x += .95 if i % 5 != 4 else .95
    spot((-10, -22, 17), (0, 6, 14.5), 90000, (1, .78, .52), 34, .3, .7); q = Puppe('schwager', lambda t: steht(t, 4.2, 6.0, 10, kopf=(14, 0, 0)), D)
    for o in q.obj: o.visible_camera = False
    def g(t):
        q.zeit(t)
        for o, t0 in K: u = float(np.clip((t - t0) / .09, 0, 1)); o.hide_render = bool(u <= 0); o.scale = (1, 1, max(u, .01))
        u = t / D; kam(k, np.array([-1.4 + 1.2 * u, -17.6 + 1.6 * u, 13.4 - .6 * u + stoss(t, a, .05) + stoss(t, a + .26, .05)]) + wackel(t, .02), (.1, 6, 14.0 - .5 * u), 40, 23, hoch=.04)
    return g
# ---- 10: das Rad
@szene_
def rad_(b, p):
    s, k = huegel(b, p); D = DA['rad']; e = rad(); w = wort('rad', 'einunddreißig'); f = Puppe('franz', lambda t: steht(t, -4.9, 1.0, 16, kopf=(-2, 22 - 30 * z_(t, w + .5, w + .9), 0)), D, 1.6); f.roete(2.)
    def g(t):
        f.zeit(t); q = float(weich(np.clip((t + .35) / (w + .40), 0, 1) ** .8)); x = 26 - 23.0 * q + .55 * math.exp(-max(t - w, 0) * 4.5) * math.sin(max(t - w, 0) * 9) * (t > w); e.location = (x, -.2, 1.6 + 5.2); e.rotation_euler = (0, x / 5.2, 0); u = t / D; kam(k, np.array([-.2 + .5 * u, -24.2 + 1.8 * u, 4.4]) + wackel(t, .04) + [0, 0, stoss(t, w, .08)], (.2, 0, 11.2), 27, 23., hoch=.0)
    return g
SZ['rad'] = SZ.pop('rad_')
# ---- 11: er schreibt es auf
class Zeilen(Bahn):
    def __init__(s, *Z):
        s.S, s.L, s.Z = [], [], []
        for z in Z: q = Bahn(*z); s.S += q.S; s.L += q.L; s.Z += q.Z
        s.ende = s.Z[-1][1]
@szene_
def buch_(b, p):
    D = DA['buch']; a, c, d = [wort('buch', x) for x in ('Name', 'Tat', 'Strafe')]; ba = Zeilen(('Friedrich Werner', 1.95, (-.32, 5.35), .04, a + .05), ('3 Morde', 1.05, (.08, 4.72), a + .14, c + .10), ('31 mal das Rad', 1.75, (-.24, 4.08), c + .20, d + .42)); h = lambda t: sitzt(t, (24, -4, 0), 0., schreibarm(ba, t)[0])
    B_ = S1.pultbuehne(b, p, 16000); f = Puppe('franz', h, D); f.roete(2.); buch(); ti = S1.dunkle_tinte(Tinte(ba, .0135)); fe = S1.Feder(f, ba); S1.ohne_kamera(f, ('kopf', 'hut', 'kragen', 'haar')); ks, li, fw = kerze(3.6, -8.2, BLATT - BU_D - .04, hoch=2.2); k = B_['k']; k.data.dof.aperture_fstop = 8.
    def g(t): f.zeit(t); fe.bild(t); ti.bild(t); li.data.energy = 330 * FL(t); ks(2.2, t); u = t / D; kam(k, np.array([1.05 - .35 * u, -2.35 + .1 * u, 11.7 - .45 * u]) + wackel(t, .010), (-.28, -4.62 + .25 * u, 7.62), 37 + 3 * u, hoch=.06)
    return g
SZ['buch'] = SZ.pop('buch_')
# ---- 12: die Hüte
@szene_
def huete(b, p):
    N_ = 11; s, k, H, ab = hutwand(b, p, N_); D = DA['huete']; w = wort('huete', 'nie'); so = spot((0, 0, 0), (0, 1, 0), 38000, (1, .82, .58), 50, .7, .8); [haenge(e, i * ab, w=(-6, 4, -2, 7)[i % 4]) for i, e in enumerate(H)]; X = (N_ - 1) * ab; m = hutding
    def g(t):
        u = float(weich(np.clip((t + .30) / (w + .30), 0, 1))); x = -1. + (X - .8) * u; q = float(np.clip((t - w + .05) / .22, 0, 1)); e = H[-1]; sch = 16 * math.exp(-max(t - w - .17, 0) * 5) * math.sin(max(t - w - .17, 0) * 13) * (q >= 1); haenge(e, X, 14.3 + 9 * (1 - q * q), -1.45 - 2.2 * (1 - q), sch + 40 * (1 - q)); e.rotation_euler = (math.radians(66 - 60 * (1 - q)), math.radians(sch + 40 * (1 - q)), 0)
        so.location = (x - 9, -20, 26); ziel_auf(so, (x + .5, 0, 13)); z = t / D; kam(k, np.array([x + 1.2, -18.5 + 2.2 * z, 14.0]) + wackel(t, .03), (x + .3, 0, 13.6), 39, 18, hoch=.04)
    return g
# ---- 13: das Buch geht zu
gt = lambda: mat('goldschrift', Base_Color=(1., .72, .24, 1), Roughness=.5, Metallic=.15, Emission_Color=(1., .62, .18, 1), Emission_Strength=.25)
def rahmen(x, b_, l, z, m, d=.07): return [quader((x, q * l / 2, z), (b_ + d, d, .05), m, .015) for q in (-1, 1)] + [quader((x + q * b_ / 2, 0, z), (d, l, .05), m, .015) for q in (-1, 1)]
def blatt_mit_schrift(e, b_, l, z):       # Zeilen aus dunklen Strichen: gelesen wird hier nichts
    m = glatt('zeilen', (.06, .035, .02), .9); r = np.random.default_rng(8)
    for j in range(11):
        x = -b_ / 2 + .3
        while x < b_ / 2 - .5: w = r.uniform(.25, .75); w = min(w, b_ / 2 - .25 - x); o = quader((x + w / 2, l / 2 - .5 - j * .47, z), (w, .085, .012), m, 0.); o.parent = e; x += w + .14
@szene_
def zu(b, p):
    B_ = buehne(b, p, 'henker', 1.0, haupt=(-9, -16, 21), auf=(0, -5, 8), watt=60000, kwatt=8000, kante=FEUER, fuell=400, amb=.6, regal=False); tischplatte(26., 9.); D = DA['zu']; w = wort('zu', 'Tagebuch') + .04; le = glatt('deckel', (.115, .016, .012), .5, .15, .8, .5); go = metall((.90, .58, .16), .28, name='dgold'); pa = glatt('papier', (.70, .60, .42), .9, .08, 1.); H_, B2, L2 = .95, 4.6, 6.0; T = [quader((0, 0, .12), (B2 + .3, L2 + .3, .22), le, .06), quader((.06, 0, .12 + H_ / 2 + .05), (B2, L2, H_), pa, .05), quader((-B2 / 2 - .1, 0, H_ / 2 + .2), (.26, L2 + .3, H_ + .42), le, .08)]; e = bpy.data.objects.new('band', None); c = bpy.data.objects.new('deckel', None); [bpy.context.scene.collection.objects.link(o) for o in (e, c)]
    c.location = (-B2 / 2 - .1, 0, H_ + .30); V = [quader((B2 / 2 + .1, 0, 0), (B2 + .3, L2 + .3, .22), le, .06)] + [quader((B2 / 2 + .1 + q * 2.0, z * 2.75, .12), (.6, .6, .09), go, .03) for q in (-1, 1) for z in (-1, 1)] + rahmen(B2 / 2 + .1, B2 - .9, L2 - .9, .12, go); tx = goldtext('TAGEBUCH', .80, gt()); tx.location = (B2 / 2 + .1, .15, .13); V.append(tx); ro = quader((0, 0, 0), (3.9, .13, .06), mat('strich_r', Base_Color=(.75, .012, .010, 1), Roughness=.6, Emission_Color=(.75, .01, .008, 1), Emission_Strength=.35), .02); ro.location = (B2 / 2 + .1, .15, .24); ro.rotation_euler = (0, 0, math.radians(13)); V.append(ro); blatt_mit_schrift(e, B2 - .3, L2 - .3, .12 + H_ + .055)
    for o in V: o.parent = c
    for o in T + [c]: o.parent = e
    e.location = (-.2, -6.0, T_OBEN); e.rotation_euler = (0, 0, math.radians(-9)); w2 = w + .16; ks, li, fw = kerze(4.2, -4.2, T_OBEN, hoch=2.2); k = B_['k']; k.data.dof.aperture_fstop = 6.
    def g(t): q = float(np.clip((t - w + .34) / .34, 0, 1)) ** 2.2; c.rotation_euler = (0, math.radians(-138 * (1 - q) - 3 * abs(math.sin(max(t - w, 0) * 24)) * math.exp(-max(t - w, 0) * 14) * (t > w)), 0); u2 = float(np.clip((t - w2) / .12, 0, 1)); ro.hide_render = bool(u2 <= 0); ro.scale = (max(u2, .01), 1, 1); li.data.energy = 420 * FL(t) * (1 - .55 * math.exp(-max(t - w, 0) * 6) * (t > w)); ks(2.2, t); u = t / D; kam(k, np.array([1.6 - .6 * u, -17.2 + 1.8 * u, 16.4 - .4 * u + stoss(t, w, .12)]) + wackel(t, .02), (.1, -5.6, 9.0), 40, 13.5, hoch=.14)
    return g
# ---- 14, 16, 17: vor dem Tor
def h_buch(t, z=0., tief=.05, kopf=(2, 0, 0)):       # hält das Buch flach vor der Brust, eine Hand genügt
    P = steht(t, 0, z, 0, tief, kopf); return arm(P, 'R', (-1.15, 11.35 + .03 * math.sin(t * 2), z + 3.17), ein((.98, .10, .06)), ein((.02, 0, -1)), (-1, -.9, .1), {'1': .10, '2': .10, '3': .12, '4': .14, '5': .16}, (0, 0), 4.)
@szene_
def bewerbung(b, p):
    s, k, T_ = tor(b, p); D = DA['bewerbung']; w = wort('bewerbung', 'Bewerbung'); f = Puppe('franz', lambda t: h_buch(t, 8., kopf=(10 - 12 * z_(t, w - .35, w), 0, 0)), D); f.roete(2.); le = glatt('deckel', (.115, .016, .012), .5, .15, .8, .5); go = metall((.90, .58, .16), .28, name='dgold'); pa = glatt('papier', (.70, .60, .42), .9, .08, 1.); B3 = [quader((.15, -9.75, 11.6), (3.3, .62, 4.2), pa, .04), quader((.10, -10.12, 11.6), (3.6, .14, 4.5), le, .05), quader((.10, -9.40, 11.6), (3.6, .14, 4.5), le, .05)]; tx = goldtext('BEWERBUNG', .50, gt()); tx.location = (.10, -10.21, 12.55); tx.rotation_euler = (math.pi / 2, 0, 0); R_ = [quader((.10, -10.20, 11.6 + q * 1.95), (3.2, .05, .06), go, .01) for q in (-1, 1)] + [quader((.10 + q * 1.6, -10.20, 11.6), (.06, .05, 3.96), go, .01) for q in (-1, 1)]
    for o in (*B3, *R_, tx): o.location.y -= .42       # vor die Kragenspitze
    spot((-12, -32, 24), (0, -8, 11), 90000, (1, .80, .58), 30, .6, .7); licht((9, 4, 26), (0, -8, 14), 12000, (1, .62, .34), 4)
    def g(t): f.zeit(t); tx.hide_render = t < w; q = 1 + .5 * math.exp(-max(t - w, 0) * 16); tx.scale = (q, q, 1); u = float(weich(t / D)); kam(k, np.array([-1.6 + 1.5 * u, -31.5 + 9.0 * u, 9.6 + 2.6 * u]) + wackel(t, .03), (0, -8, 13.6 - .5 * u), 34, float(22 - 9 * u), hoch=.05 + .07 * u)
    return g
def zwei(D, z=30.):       # Vater und Kind von hinten
    f = Puppe('franz', lambda t: steht(t, 4.1, z, 180, kopf=(-10, 0, 0)), D); f.roete(2.); c = Puppe('kind', lambda t: steht_kind(t, -3.7, z, 180, (-16, 0, 0)), D); c.roete(1.6, 1.6); return f, c
def steht_kind(t, x, z, dreh, kopf=(0, 0, 0), ph=.8):
    P = rumpf(t, 0, 0, 0, kopf, ph=ph); P['wurzel'] = P['ort'] = (x, -.02, z, dreh); k = koerper('kind'); y = k.kopf('foot.L')[1]; R = rot((0, 1, 0), dreh); o = np.array([x, 0, z])
    for q, v in (('L', 1), ('R', -1)): P['bein' + q] = dict(ziel=lok(P['wurzel'], o + R @ np.array([.75 * v, y, .1 * v])), pol=(.1 * v, 0, 1), fuss=(0, 10 * v, 0)); P['arm' + q] = dict(ziel=(1.75 * v, 6.9, .5), pol=(.6 * v, -.1, -1), finger=(-.05 * v, -.95, .25), flaeche=(-.93 * v, .02, -.15)); P['faust' + q] = LOCKER; P['daumen' + q] = (0, 0); P['spreiz' + q] = 2.
    return P
@szene_
def ehre(b, p):
    s, k, T_ = tor(b, p); D = DA['ehre']; f, c = zwei(D); spot((-20, -62, 40), (0, -24, 8), 260000, (1, .80, .58), 30, 1., .8); spot((0, -30, 60), (0, 20, 24), 160000, (1, .74, .50), 60, 1., .8)
    def g(t): f.zeit(t); c.zeit(t); u = float(weich(t / D)); kam(k, np.array([-3 + 2 * u, -62 + 3 * u, 6.5 + 1.5 * u]) + wackel(t, .05), (0, 0, 13 + 5 * u), 26, 34, hoch=.08)
    return g
@szene_
def tor_(b, p):       # das Tor geht auf, im Licht steht jemand mit Krone
    s, k, T_ = tor(b, p); D = DA['tor']; f, c = zwei(D); a = wort('tor', 'wer') - .1; spot((-20, -62, 40), (0, -24, 8), 200000, (1, .80, .58), 30, 1., .8); hl = spot((0, 35, 40), (0, -24, 0), 0., (1, .78, .46), 60, .5, .6); q = Puppe('kaiser', lambda t: steht(t, 0, -26, 0, kopf=(2, 0, 0)), D); kr = krone(metall((.95, .62, .16), .25, name='kgold')); y0 = koerper('chef').v[:koerper('chef').nk, 1].max(); GR, HO = 1.75, 6.
    for o in q.obj: o.scale = (GR,) * 3; o.location = (0, 26 * (GR - 1) * -1, HO)
    kr.scale = (GR * 1.02,) * 3; kr.location = (0, 26.1, HO + (y0 - .75) * GR); st = glatt('stufe', (.36, .30, .26), .5, .1); [quader((0, 30 - i, 1 + 2 * i), (23.6, 10 + 2 * (2 - i) * 2, 2), st, .1) for i in range(3)]
    def g(t):
        f.zeit(t); c.zeit(t); q.zeit(t); u = float(weich((t - a) / 1.5)); hl.data.energy = 900000 * u
        for e, v in T_: e.rotation_euler = (0, 0, math.radians(v * 82 * u))
        z = t / D; kam(k, np.array([-1 + 1 * z, -59 + 9 * z, 8.0 + .6 * z]) + wackel(t, .05), (0, 0, 18 - 1.5 * z), 26 + 3 * z, 34, hoch=.08 + .02 * z)
    return g
SZ['tor'] = SZ.pop('tor_')
# ---- 15: ehrlos
@szene_
def ehrlos(b, p):
    B_ = buehne(b, p, 'hof', 1.0, versatz=(26, -42, -102)); k = B_['k']; k.data.dof.aperture_fstop = 6.; D = DA['ehrlos']; w = wort('ehrlos', 'Kinder'); f = Puppe('franz', lambda t: steht(t, 2.7, -.3, -4, kopf=(2 + 14 * z_(t, w - .3, w + .1), -4 - 22 * z_(t, w - .3, w + .1), 0)), D); f.roete(2.); c = Puppe('kind', lambda t: steht_kind(t, -2.6, .8, 6, (-4 + 16 * z_(t, w + .25, w + .55), 26 * z_(t, w + .25, w + .55), 0)), D); G = [Puppe(a, lambda t, x=x, z=z, d=d: steht(t, x, z, d, ph=x), D) for a, x, z, d in (('gast', -8.5, -17, 172), ('gast2', -4.2, -20, 188), ('gast4', 8.6, -18, 176))]
    def g(t): [q.zeit(t) for q in (f, c, *G)]; c.roete(-.25, -.25 + 1.75 * z_(t, w, w + .62)); u = float(weich((t - w + .55) / .75)); v = t / D; kam(k, mische((1.6, -23.5, 12.6), (-1.0, -14.6, 9.4), u) + wackel(t, .03) + np.array([0, 1.2 * v, 0]), mische((.4, 0, 12.0), (-.9, 0, 8.6), u), 34, float(23 - 8.5 * u), hoch=.06 + .07 * u)
    return g
SCHNELL2 = dict(huete=(0., wort('huete', 'nie') - .25), stadt=(.1, 1.7), leer=(9, 9))
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle'); L = list(range(round(DA[n] * FPS))) if alle else [int(round(float(x) * FPS)) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png') or not alle]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        t1 = time.time(); orte_echt.zz.bit_generator.state = ZZ0; f = SZ[n](b, p); print('AUFBAU', n, round(time.time() - t1, 1), flush=True)
        for i in L:
            if alle:
                try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            t0 = time.time(); S1.malen(f, i, f'{o}/{i:04d}.t.png', SCHNELL2.get(n) if alle else None, 5, 62); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
