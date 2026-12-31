# Atomalarm 1983 im Henker-Stil: alle Einstellungen. szenen32.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
from bau32 import *
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def stoss(t, t0, a=.10, f=60): return a * math.exp(-max(t - t0, 0) * 9) * math.sin(max(t - t0, 0) * f) * (t > t0)
def bau(b, p, bel=-.62): s = bereit(b, p, bel=bel); rasch(); return s, kamera((0, -30, 12), (0, 0, 12), 45, 5.6)
def setz_mat(e, ort, x, z):       # Ding mit Achsen: z entlang z, x möglichst entlang x (Blender-Koordinaten)
    z = Vector(z).normalized(); x = Vector(x); x = (x - z * x.dot(z)).normalized(); y = z.cross(x); e.matrix_world = Matrix([[x[j], y[j], z[j], ort[j]] for j in range(3)] + [[0, 0, 0, 1]]) @ Matrix.Diagonal((*e.get('gr', (1, 1, 1)), 1))
def halte(e, f, q='R', zu=(1, 0, 0), hoch=0.): g, _, _, d = handlage(f, q); setz_mat(e, B(np.array([g]))[0] + [0, 0, hoch], B(np.array([zu], float))[0], B(np.array([d]))[0])
SCHNURROT = (.55, .015, .010)
def papier(e, x, y, w=0., z=T_OBEN + .05): e.location = (x, y, z); e.rotation_euler = (0, 0, math.radians(w)); return e
def am_ohr(P, u=1., x=0., g0=None, d0=(1, 0, 0), v0=(0, .15, 1)):       # rechte Hand hält den Hörer ans Ohr (u=1) oder kommt von g0
    g1, d1, v1 = np.array([x - 1.40, 11.80, .82]), ein(np.array([-.30, .86, -.42])), np.array([-.35, .10, 1.])
    if g0 is None or u >= 1: return am_stab(P, 'R', g1, d1, v1, (-1, -.8, -.1))
    b_ = np.array([-.8, .6, 1.2]) * math.sin(math.pi * u); return am_stab(P, 'R', mische(g0, g1, u) + b_, ein(mische(d0, d1, u)), mische(v0, v1, u), (-1, -.8, -.1))
def ohrschnur(s, e, ziel): a = e.matrix_world @ Vector((.0, 0, -1.32)); s.setze(a, ziel, .9)
def tischdinge(prot=(1.9, -5.0, -6), glas=(4.3, -4.0), tel=(-3.9, -4.6, 14), tisch=(22., 6.5), c=(.20, .082, .030)):
    R = {}; tischplatte(*tisch, c=c)
    if prot: R['prot'] = papier(protokoll(.62), *prot)
    if glas: R['glas'] = teeglas(*glas, T_OBEN)
    if tel: R['tel'] = telefon(tel[0], tel[1], T_OBEN, 1.05, tel[2])
    return R
OFFENE = {'1': .0, '2': .02, '3': .03, '4': .05, '5': .08}
# ---- 1: Alarm. Von der ersten Sekunde an rot, er fährt hoch, Papiere fliegen
@szene_
def alarm(b, p):
    s, k = bau(b, p); D = DA['alarm']; Z = zentrale(karte_x=1.5, karte_z=20.0, schrank=((-17, 'blau', 9.), (-6.2, 'orange', 11.2), (6.4, 'gelb', 11.2), (17, 'creme', 9.))); td = tischdinge(prot=(1.7, -4.6, -8), glas=None, tel=(-3.3, -4.2, 16)); la = Lampe(-5.6, 5.2, 11.2, 1.6, 110000); la2 = Lampe(6.2, 5.2, 11.2, 1.6, 110000)
    def h(t): u = float(kv(t, (-.2, .25), (.16, 1), (.9, 1), (1.4, .93))); P = sitzend2(t, 0, 0, tuple(kv(t, (-.1, (14, 0, 0)), (.18, (-9, 0, 0)), (.75, (-5, 26, 0)), (1.15, (-5, 22, 0)), (1.5, (-3, -20, 0)))), z=-.45 - .35 * u); [frei(P, q, u, (v * 2.75, 12.5 + .12 * math.sin(t * 21) * u, 2.5), (v * .28, 1, .12), (-.12 * v, -.1, 1), OFFENE, (v, -.9, -.1), (0, 0, .4), t, 9.) for q, v in (('L', 1), ('R', -1))]; return P
    rl = licht((0, -15, 21), (0, 0, 11), 0, (1, .06, .03), 6); f = Mann('petrow', h, D); r = np.random.default_rng(4); pa = blattpapier(); S = [(quader((0, 0, 0), (1.9, 2.6, .03), pa, .005), (-1) ** i * r.uniform(2.7, 3.9), r.uniform(-6.9, -6.3), r.uniform(9, 17), (-1) ** i * r.uniform(.5, 3), r.uniform(-260, 260, 3)) for i in range(6)]; e, ho, m = td['tel']; h0 = ho.location.copy()
    def g(t):
        f.zeit(t); la.setze(t + .30); la2.setze(t + .72); q = .5 + .5 * math.cos(2 * math.pi * .95 * t); rl.data.energy = 5000 * q; hell(Z, .86 - .30 * q)
        for i, (o, x, y, vz, vx, w) in enumerate(S): q = t + .10; z = T_OBEN + .1 + vz * q - 13 * q * q; o.location = (x + vx * q, y, max(z, T_OBEN + .12 + .05 * i)); o.rotation_euler = [math.radians(a * min(q, vz / 13)) * (1 if z > T_OBEN + .9 else 0) for a in w]
        j = abs(math.sin(t * 34)); ho.location = h0 + Vector((0, 0, .20 * j)); ho.rotation_euler = (.10 * math.sin(t * 60), math.pi / 2, 0); u = float(weich(t / .5)); v = t / D; kam(k, np.array([.5 - .6 * v, -15.9 + 1.3 * u + 1.0 * v, 13.0 + stoss(t, 0, .22)]) + wackel(t, .04), (0, -.6, 11.9), 35, 17, hoch=.115)
    return g
# ---- 2: Petrow stellt sich vor
@szene_
def petrow(b, p):
    s, k = bau(b, p); D = DA['petrow']; Z = zentrale(karte_x=None, uhr=(3.1, 16.6, 2.2), schrank=((-15.5, 'gelb', 9.), (-4.6, 'blau', 8.6), (5.0, 'orange', 9.6), (16, 'creme', 9.))); td = tischdinge(prot=(1.8, -4.3, 6), glas=(-3.2, -3.8), tel=(4.3, -4.4, -18)); la = Lampe(-5.4, 5.2, 8.7, 1.4, 16000)
    def h(t): u = float(kv(t, (.20, 0), (.52, 1), (1.45, 1), (1.85, .15))); P = sitzend2(t, 0, 8, tuple(kv(t, (0, (6, -10, 0)), (.5, (-2, 6, 0)), (1.4, (-2, 6, 0)), (1.9, (12, 0, 0))))); return frei(P, 'R', u, (-2.05, 12.55, 1.35), (.80, .58, .10), (.15, -.35, .92), OFFENE, (-1, -.55, .1), (-.5, 0, .9), t, 0.)
    f = Mann('petrow', h, D)
    def g(t): f.zeit(t); la.setze(t + .2); zeiger(Z['uhr'], 0, 15, t * 6 // 1 * 6); v = float(weich(t / D)); kam(k, np.array([2.6 - 1.4 * v, -15.4 + 1.8 * v, 12.7]) + wackel(t, .03), (-.35, 0, 12.0), 36, 15, hoch=.115)
    return g
# ---- 3: Abend vor dem Bunker, er geht zur Schicht
def gehen(t, x, z0, dreh, T=1.06, a=1.75, ph=0.):       # schlichter Gang: v = Strecke je Sekunde
    v = 2 * a / (.6 * T); s_ = v * t; w = math.radians(dreh); X, Zz = x + math.sin(w) * s_, z0 + math.cos(w) * s_; P = steht(t, X, Zz, dreh, .16 + .07 * math.cos(4 * math.pi * (t / T + ph)), (2, 0, 0), 3, 4 * math.sin(2 * math.pi * (t / T + ph))); F = []
    for o in (0., .5):
        q = (t / T + ph + o) % 1; F.append((a - 2 * a * q / .6, 0.) if q < .6 else (-a + 2 * a * float(weich((q - .6) / .4)), .95 * math.sin(math.pi * (q - .6) / .4)))
    beine(P, (.62, F[0][0]), (-.62, F[1][0]), F[0][1], F[1][1], 6)
    for q, vz, j in (('L', 1, 1), ('R', -1, 0)): P['arm' + q] = haengt(vz, t, 0, .55 + 1.15 * F[j][0] / a)
    return P
@szene_
def bunker(b, p):
    s, k, so = gelaende(b, p); D = DA['bunker']; f = Mann('petrow', lambda t: gehen(t, -3.4, 21., 178), D); sb = sonnenball(6, 172, 112, 13., 4., (1., .72, .22)); [wolke3(x, y, z, g_, i) for i, (x, y, z, g_) in enumerate(((-36, 150, 80, 5.0), (16, 160, 72, 4.2), (56, 165, 104, 4.4)))]
    LE = [Mann(a, lambda t, x=x, y=y, d=d, i=i: steht(t, x, -y, d + 14 * z_(t, .2 + .1 * i, .9 + .1 * i) * (-1 if d > 0 else 1), kopf=(2, 6 * math.sin(t * 1.4 + i), 0), ph=i), D) for i, (a, x, y, d) in enumerate((('tech1', -20.5, 5, 52), ('tech3', -16.0, 6.5, -30), ('tech5', 7.4, 4.8, 38), ('chef', 17.6, 6.2, -48), ('tech2', 21.4, 4.2, -40), ('tech4', -11.6, 8.5, 40)))]; sm = SchattenFigur(lambda t: steht(t, 12.5, -7.2, -10, kopf=(0, -4, 6 * z_(t, .9, 1.2)), ph=3), D)       # Schichtwechsel: alle sehen zu Petrow, der Schattenmann sieht uns an
    def g(t):
        f.zeit(t); sm.zu(z_(t, 1.0, 1.05) - z_(t, 1.12, 1.18)); sm.zeit(t); [q.zeit(t) for q in LE]; u = float(weich((t + .2) / (D + .2))); kam(k, mische((-9, -46, 5.6), (3, -39, 8.2), u) + wackel(t, .05), mische((0, 0, 17.0), (0, 0, 15.6), u), 28, 40, hoch=.13)
    return g
# ---- 4: Dienstplan, sein Schild rutscht von FREI zu DIENST
@szene_
def frei_(b, p):
    s, k = bau(b, p); D = DA['frei']; zentrale(karte_x=None, tief=3., schrank=(), lampen=(), haupt=(-9, -20, 26), auf=(0, 2, 15), watt=52000); ra = lack('planrahmen', (.36, .14, .04), .4); quader((0, 2.6, 14.6), (13.0, .7, 15.6), ra, .15); quader((0, 2.35, 14.6), (12.0, .5, 14.6), glatt('plan', (.070, .20, .17), .9, .08), .05); quader((0, 2.08, 13.9), (.10, .05, 12.2), glatt('strich', (.7, .7, .6), .8), 0.)
    def text(t_, x, z, g_, c, y=2.05, name='sch'): o = schrift3(t_, g_, glatt(name, c, .8, .02)); o.location = (x, y, z); o.rotation_euler = (math.pi / 2, 0, 0); return o
    text('FREI', -3.05, 20.4, 1.9, (.35, .75, .40)); text('DIENST', 3.05, 20.4, 1.9, (.90, .62, .12), name='s2'); quader((0, 2.08, 19.0), (11.2, .05, .10), glatt('strich2', (.7, .7, .6), .8), 0.)
    def tafel(n, x, z, c, w): e = leer('tafel_', quader((0, 0, 0), (5.0, .28, 1.75), glatt('ts' + n, c, .6, .04), .08), ort=(x, 1.85, z)); o = text(n, 0, 0, 1.35, (.05, .04, .05), -.16, 'st' + n); o.parent = e; e.rotation_euler = (0, math.radians(w), 0); return e
    tafel('IWANOW', -3.0, 17.3, (.80, .74, .56), 1); tafel('ORLOW', 3.0, 17.3, (.80, .74, .56), -1.5); tafel('BELOW', 3.1, 14.9, (.80, .74, .56), 1); T_ = tafel('PETROW', -3, 14.6, (.95, .60, .08), 0); a = wort('frei', 'er') - .10; e_ = a + .30
    def g(t): u = float(weich((t - a) / .30)); T_.location = (-3.0 + 6.05 * u, 1.85 - 1.3 * math.sin(math.pi * u), 14.7 - 2.3 * u + 1.1 * math.sin(math.pi * u)); T_.rotation_euler = (0, math.radians(14 * math.sin(math.pi * u) - 3 * u) + stoss(t, e_, .12, 45), 0); v = t / D; kam(k, np.array([-3.4 + 3.2 * v, -15.4 + 1.6 * v, 14.6 + stoss(t, e_, .10)]) + wackel(t, .03), (-.2 + .3 * v, 2, 16.6), 36, 17.5, hoch=.115)
    return g
# ---- 5: Weltkarte, die erste Rakete
@szene_
def anflug(b, p):
    s, k = bau(b, p); D = DA['anflug']; Z = zentrale(karte_x=1.0, karte_z=19.5, karte_b=36., watt=70000, schrank=((-19, 'orange', 7.4), (-9, 'gelb', 7.4), (9.5, 'creme', 7.4), (19, 'blau', 7.4))); K = Z['karte']; ba = Bahnen(K, 1, .95, .17); f = Mann('petrow', lambda t: steht(t, .1, 5.6, 182, kopf=(-8, 26 - 26 * z_(t, .3, 1.9), 0)), D); a = .22
    def g(t): f.zeit(t); u = float(np.clip((t - a) / (D - a - .05), 0, 1)); u = u * (.55 + .45 * u) * .93; ba.setze(0, u); v = float(weich(t / D)); x = K.p(-105, 44)[0] * (1 - v) + K.p(38, 50)[0] * v; kam(k, np.array([-4.4 + 2.2 * v, -23.0 + 2.6 * v, 16.0]) + wackel(t, .04), (-3.9 + 2.0 * v, 11, 19.6), 35, 31, hoch=.05)
    return g
# ---- 6: noch eine, die Mannschaft springt auf
@szene_
def zwei(b, p):
    s, k = bau(b, p); D = DA['zwei']; Z = zentrale(karte_x=None, start=(0, 21.5, 3.6), schrank=((-15.5, 'creme', 9.), (-5.4, 'gelb', 9.4), (5.4, 'orange', 9.4), (15.5, 'blau', 9.))); tischplatte(24., 5.5, c=(.055, .20, .38)); la = Lampe(0, -4.2, T_OBEN, 1.0, 26000)
    def h(x, d, ph): return lambda t: steht(t, x, .2, d, .05 + 3.2 * (1 - z_(t, -.10 + ph, .24 + ph)), tuple(kv(t, (0, (14, 0, 0)), (.30 + ph, (-6, -d * .8, 0)))), 14 * (1 - z_(t, 0 + ph, .28 + ph)), 0, 0, x)
    L = [Mann('tech1', h(-3.25, 16, 0), D), Mann('tech2', h(3.25, -16, .06), D)]; kn = [quader((x, -5.4 + .8 * j, T_OBEN + .10), (.55, .5, .22), licht_stoff(f'kn{i}{j}', c, .7)[0], .08) for i, (x, c) in enumerate(((-6, (1, .7, .2)), (-4.7, (.3, .9, .5)), (-3.4, (1, .9, .7)), (3.4, (1, .7, .2)), (4.7, (.3, .9, .5)), (6, (1, .9, .7)))) for j in range(2)]
    def g(t): [q.zeit(t) for q in L]; la.setze(t + .1); Z['start'].default_value = 7. * float(np.clip((t - .04) / .06, 0, 1)); v = t / D; kam(k, np.array([-.5 + .7 * v, -20.5 + 1.8 * v, 13.4]) + wackel(t, .04) + [0, 0, stoss(t, .2, .12)], (0, 0, 14.6), 34, 20.5, hoch=.10)
    return g
# ---- 7: fünf
@szene_
def fuenf(b, p):
    s, k = bau(b, p); D = DA['fuenf']; Z = zentrale(karte_x=0, karte_z=19.5, karte_b=44., schrank=(), lampen=((-9, 2),), watt=76000, auf=(2, 11, 20)); K = Z['karte']; ba = Bahnen(K, 5, 1.15, .16, 1.6); T0 = (-2, -1.2, wort('fuenf', 'Dann'), wort('fuenf', 'sind') - .02, wort('fuenf', 'fünf') - .08); m = K.p(*MOSKAU, .5); mo, ms = licht_stoff('ziel', (1., .06, .025), 2.5); ri = [dreh('zielring', [(r, -.05), (r + .20, -.05), (r + .20, .05), (r, .05)], mo, 48, tuple(m)) for r in (.55, 1.25)]; [setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)) for o in ri]
    def g(t):
        for i in range(5): q = t - T0[i]; ba.setze(i, (.80 - .05 * i) * float(weich(np.clip(q / .34, 0, 1))) + .06 * max(t, 0) if q > 0 else 0)
        z = 1 + .12 * math.sin(t * 9); [setattr(o, 'scale', (z, z, 1)) for o in ri]; v = t / D; kam(k, np.array([10.5 - 1.6 * v, -10.0 + 1.2 * v, 20.5]) + wackel(t, .04) + [0, 0, stoss(t, T0[4] + .06, .20)], (-1.8, 11, 24.6), 32, 23, hoch=.11)
    return g
# ---- 8: der Computer
@szene_
def sicher(b, p):
    s, k = bau(b, p); D = DA['sicher']; Z = zentrale(karte_x=None, tief=9., schrank=((-14, 'gelb', 12.), (14, 'orange', 12.)), haupt=(-10, -20, 24), auf=(0, 0, 13)); cr, bl, du = lack('ccreme', (.76, .66, .42), .35), lack('cblau', (.05, .24, .42), .35), lack('cdunkel', (.03, .04, .05), .3); quader((0, 2.9, 11), (13., 6, 22), cr, .35); quader((0, -.30, 16.2), (11.8, .3, 10.6), bl, .12); quader((0, -.85, 5.0), (13., 1.7, 10.0), cr, .25); quader((0, -1.75, 8.3), (11.4, .2, 1.9), du, .1); quader((0, -1.0, 10.02), (8.0, .9, .12), du, .03); me, ta = metall((.80, .80, .78), .3), lack('band_', (.16, .06, .025), .4); S = []
    for x in (-3.2, 3.2):
        T = [dreh('sp', [(.0001, 0), (1.75, 0), (1.75, .16), (.0001, .16)], ta, 64), dreh('sr', [(1.75, -.05), (2.0, -.05), (2.0, .22), (1.75, .22)], me, 64), dreh('sk', [(.0001, .16), (.6, .16), (.5, .42), (.0001, .42)], me, 32)]
        for a in (0, 2.094, 4.189): q = quader((0, 0, 0), (1.3, .30, .08), me, .03); q.location = (1.12 * math.cos(a), 1.12 * math.sin(a), .20); q.rotation_euler = (0, 0, a); T.append(q)
        S.append(leer('spule', *T, ort=(x, -.48, 19.0)))
    LA = [(licht_stoff(f'cl{i}', c, 1.), dreh('cl', [(.0001, -.1), (.42, -.1), (.42, .14), (.25, .26), (.0001, .29)], du, 24, (0, 0, 0))) for i, c in enumerate(((1, .65, .15), (.25, 1, .5), (1, .9, .7), (1, .65, .15), (.25, 1, .5), (1, .9, .7), (1, .06, .03)))]
    for i, ((m, _), o) in enumerate(LA): o.data.materials[0] = m; o.location = (-4.5 + 1.5 * i, -1.88, 8.3); o.rotation_euler = (math.pi / 2, 0, 0)
    fo = leer('zettel_', quader((0, 0, -3.3), (7.4, .05, 6.6), blattpapier(), .005)); ti = glatt('dr', TINTE, .9); ro = lack('drot', ROT, .7, .1)
    for t_, z, g_, m in (('ANGRIFF:', -1.35, 1.7, ti), ('SICHER', -3.9, 2.9, ro)): o = schrift3(t_, g_, m); o.location = (0, -.05, z); o.rotation_euler = (math.pi / 2, 0, 0); o.parent = fo
    w = wort('sicher', 'sicher')
    def g(t):
        [setattr(o, 'rotation_euler', (math.pi / 2, -t * 5.5 * (1 if i else 1.15), 0)) for i, o in enumerate(S)]; [setattr(st_, 'default_value', .5 + 2.6 * (math.sin(t * 6 + i * 2.1) > 0) if i < 6 else 6. * z_(t, .5, .6)) for i, ((m, st_), o) in enumerate(LA)]
        u = float(np.clip((t + .12) / (w + .08), 0, 1)); u = (math.floor(u * 8) + min(1, (u * 8 % 1) * 2)) / 8 if u < 1 else 1.; fo.location = (0, -.85, 10.1 + 6.3 * u); v = t / D; kam(k, np.array([-4.2 + 2.8 * v, -20.0 + 2.6 * v, 13.6]) + wackel(t, .03) + [0, 0, stoss(t, w, .10)], (0, 0, 13.4), 35, 21, hoch=.10)
    return g
# ---- 9: die Hand über dem roten Telefon
@szene_
def anruf(b, p):
    s, k = bau(b, p); D = DA['anruf']; Z = zentrale(karte_x=None, schrank=((-10, 'orange', 9.), (0, 'creme', 9.6), (10, 'gelb', 9.))); k.data.dof.aperture_fstop = 4.; tischplatte(); T = telefon(-1.2, -4.6, T_OBEN, 1.25, 6); papier(protokoll(.62), 3.0, -4.9, 5)
    def h(t): u = float(kv(t, (-.25, .35), (.62, 1.), (D, 1.))); z_i = np.array([-1.15, T_OBEN + 3.75 + .035 * math.sin(t * 38) * u, 3.55]); P = sitzend2(t, .9, 0, (20, 10, 0)); P = rumpf(t, 10, 0, 0, (16, 12, 0)); P['wurzel'] = (.9, RUNTER, ZUR - .2, 0); P['ort'] = (.9, 0, ZUR, 0); P.update(armL=haengt(1, t), faustL=LOCKER, daumenL=(0, 0), spreizL=2.5); return arm(P, 'R', mische((-1.9, 12.2, 3.0), z_i, u), (.10, -.18, 1), (.02, -1, -.15), (-1, -.3, -.2), {'1': .12, '2': .16, '3': .16, '4': .20, '5': .26}, (0, 0), 7.)
    f = Mann('petrow', h, D); la = Lampe(6.0, 5.0, 9., 1.3, 26000)
    def g(t): f.zeit(t); la.setze(t + .5); v = float(weich(t / D)); kam(k, np.array([1.6 - .9 * v, -14.6 + 1.9 * v, 13.0 - .5 * v]) + wackel(t, .02), (-1.0, -4.3, 10.6), 40, 10.2, hoch=.10)
    return g
# ---- 10: Moskau, das Silo öffnet sich
@szene_
def silo(b, p):
    s, k, so = gelaende(b, p, turm=False, tor_farbe=(.05, .22, .40)); D = DA['silo']; be, st_, gb = glatt('silob', (.62, .60, .54), .85, .08), lack('silodeckel', (.80, .50, .06), .35), glatt('siloi', (.05, .06, .07), .8); X, Y = -1.0, -10.; dreh('siloring', [(4.0, -3), (4.0, 1.3), (5.6, 1.3), (6.0, .9), (6.0, -1)], be, 64, (X, Y, 0)); dreh('siloin', [(3.98, -6), (3.98, 1.25)], gb, 48, (X, Y, 0)); de = leer('deckel', dreh('d', [(.0001, 1.1), (3.6, .95), (4.9, .5), (5.0, .1), (.0001, 0)], st_, 64, (5.0, 0, 0)), quader((5.0, 0, 1.0), (7.4, .8, .35), lack('ds', (.30, .17, .02), .4), .08), quader((5.0, 0, 1.0), (.8, 7.4, .35), lack('ds2', (.30, .17, .02), .4), .08), ort=(X + 4.6 - 9.6 + 10, Y, 1.35)); [setattr(o, 'location', (o.location.x - 10.0, o.location.y, o.location.z)) for o in de.children]; ra = rakete(3.4); r = np.random.default_rng(2); DM = [(wolke3(0, 0, 0, 1., 20 + i % 4, n=7), i * 2 * math.pi / 9 + .3, r.uniform(0, .5), r.uniform(.55, .95)) for i in range(9)]; [wolke3(x, y, z, g_, i + 5) for i, (x, y, z, g_) in enumerate(((-30, 150, 74, 5.0), (26, 160, 92, 5.6)))]
    def g(t):
        u = float(weich((t + .15) / .75)); de.rotation_euler = (0, math.radians(100 * u), 0); ra.location = (X, Y, -6.5 + 17. * float(np.clip((t - .08) / D, 0, 1)) ** 1.25); ra.rotation_euler = (0, 0, t * .2)
        for o, a, t0, gr in DM: q = max(t + .25 - t0 * .4, 0); R_ = 5.6 + 5.0 * q * gr; o.location = (X + R_ * math.cos(a), Y + R_ * math.sin(a) + 1.5, .2 + .8 * q * gr); o.rotation_euler = (0, 0, a + 1.57); o.scale = (max(.01, .85 * gr * min(q * 2.6, 1.2)),) * 3
        v = t / D; kam(k, np.array([-9.0 + 4 * v, -42.0 + 2. * v, 6.4]) + wackel(t, .05) + [0, 0, stoss(t, .55, .10)], (-.6, -6, 10.6), 30, 33, hoch=.09)
    return g
# ---- 11: nur fünf? Hinter ihm der Schatten einer Rakete
def umriss_rakete(n=240):
    P = np.array([(0, 6.6), (.55, 5.9), (1.05, 4.9), (1.35, 3.8), (1.45, 2.6), (1.45, -2.6), (3.1, -4.6), (3.1, -6.3), (1.5, -5.4), (.9, -5.4), (.8, -6.0)], float); Q = np.vstack([P, P[::-1] * [-1, 1]]); return rand_(np.vstack([Q, Q[:1]]), n)
def umriss_wolke(n=240):
    K = [(-3.9, -1.3, 2.0), (-1.9, .6, 2.5), (.7, 1.2, 2.9), (3.1, .1, 2.2), (4.8, -1.4, 1.7), (.3, -1.0, 2.6)]; A = np.linspace(0, 2 * math.pi, 720, False); R = []
    for a in A: d = np.array([math.sin(a), math.cos(a)]); R.append(max([(c @ d + math.sqrt(max(r * r - c @ c + (c @ d) ** 2, 0))) for x, y, r in K for c in (np.array([x, y + .2]),) if r * r - c @ c + (c @ d) ** 2 >= 0] + [.5]))
    P = np.c_[np.sin(A) * R, np.maximum(np.cos(A) * R, -2.3)]; return rand_(np.vstack([P, P[:1]]), n)
def rand_(Q, n): l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; u = np.linspace(0, l[-1], n, False); return np.stack([np.interp(u, l, Q[:, i]) for i in (0, 1)], 1)
def schattenform(P2): o = netz('schattenform', np.c_[P2[:, 0], np.zeros(len(P2)), P2[:, 1]], [list(range(len(P2)))], glatt('sf', (0, 0, 0)), False); o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; return o
@szene_
def nurfuenf(b, p):
    s, k = bau(b, p); D = DA['nurfuenf']; Z = zentrale(karte_x=None, schrank=((-16, 'gelb', 9.), (16, 'orange', 9.)), lampen=((9, 2),), watt=42000, amb=.62); Z['wl'].data.energy = 0; tischdinge(prot=(1.0, -4.3, -5), glas=(-3.0, -3.6), tel=(5.2, -4.9, -16)); L0 = np.array([9., -24, 21.]); w = spot(L0, (-3.8, 11, 18.5), 230000, (1, .88, .66), 30, .15, .5); sf = schattenform(umriss_rakete())
    def h(t): u = float(kv(t, (-.20, .70), (.10, 1), (D, 1))); P = sitzend2(t, .6, -4, tuple(kv(t, (0, (0, 10, 0)), (.5, (-3, -8, 6)), (D, (-3, -6, 9))))); return frei(P, 'L', u, (3.25 + .05 * math.sin(t * 5), 12.6, 2.9), (.10, 1, .08), (-.06, -.08, 1), OFFENE, (1, -.8, -.1), (0, 0, .7), t, 11.)
    f = Mann('petrow', h, D)
    def g(t): f.zeit(t); q = .22; c = L0 + (np.array([-4.6, 11, 16.4 + 1.6 * t / D]) - L0) * q; sf.location = tuple(c); sf.scale = (q * .74, 1, q * .74); sf.rotation_euler = (0, math.radians(8), 0); v = t / D; kam(k, np.array([-.6 + .5 * v, -16.2 + 1.8 * v, 12.8]) + wackel(t, .03), (.15, 0, 12.5), 35, 15.5, hoch=.11)
    return g
# ---- 12: der Lieferschein
@szene_
def geizig(b, p):
    s, k = bau(b, p, -.75); D = DA['geizig']; zentrale(karte_x=None, watt=50000, auf=(0, -6, 8)); tischplatte(26, 14, c=(.24, .10, .036)); k.data.dof.aperture_fstop = 9.; e = formular('LIEFERSCHEIN', [('1 WELTUNTERGANG', 1.55, .72, 0), ('BESTELLT:', .30, .62, -2.7), ('GELIEFERT:', -.75, .62, -2.7)], 6.4, 7.6, kopf=1.08); papier(e, 0, -7.6, 1.5); ti, ro = glatt('ti2', (.02, .06, .30), .8), lack('ro2', ROT, .6, .12); X = []
    for t_, x, y, g_, m in (('1.000', 1.55, .30, .86, ti), ('5', 1.55, -.78, 1.15, ro)): o = schrift3(t_, g_, m); o.location = (x, y, .045); o.parent = e; X.append(o)
    w = wort('geizig', 'geizig'); R = [(rakete(.66), -2.5 + 1.25 * i, .30 + .17 * i) for i in range(5)]
    def g(t):
        for r, x, t0 in R: q = float(np.clip((t - t0) / .16, 0, 1)); n = max(t - t0 - .16, 0); zeige(r, q > 0); r.location = (x, -2.7, T_OBEN + .1 + 1.52 + 7 * (1 - q * q) + .12 * math.exp(-n * 15) * abs(math.sin(n * 30))); r.rotation_euler = (0, .10 * math.exp(-n * 8) * math.sin(n * 26 + x), 0)
        v = t / D; kam(k, np.array([-.8 + 1.4 * v, -19.4 + 1.2 * v, 19.6 - .6 * v]) + wackel(t, .02) + [0, 0, stoss(t, w + .02, .14)], (0, -6.0, 8.6), 38, 17, hoch=.125)
    return g
# ---- 13, 14: er greift zum Hörer und meldet
@szene_
def meldet(b, p):
    s, k = bau(b, p); D = DA['meldet']; Z = zentrale(karte_x=-2.5, karte_z=20.5, schrank=((-16, 'orange', 9.), (-6, 'creme', 8.6), (6, 'blau', 9.), (16, 'gelb', 9.))); tischplatte(); T = telefon(-2.7, -4.7, T_OBEN, 1.1, 8, mit=False); ho = hoerer(T[2], 1.05); sn = Schnur(T[2]); papier(protokoll(.62), 1.9, -4.8, -4); G0 = np.array([-2.6, T_OBEN + 2.25, 3.95])
    def h(t): u = float(kv(t, (-.05, 0), (.10, .02), (.62, 1))); P = sitzend2(t, 0, 0, tuple(kv(t, (0, (16, -14, 0)), (.6, (2, 4, -3)))), z=-.45); q = 9 * (1 - u); [P.__setitem__(a, (P[a][0] + q * w_, *P[a][1:])) for a, w_ in (('spine05', .3), ('spine04', .35), ('spine02', .35))]; return am_ohr(P, u, 0, G0)
    f = Mann('petrow', h, D); la = Lampe(6.2, 5.2, 9., 1.35, 26000)
    def g(t): f.zeit(t); la.setze(t + .1); u = float(kv(t, (-.05, 0), (.10, .02), (.62, 1))); halte(ho, f, 'R', tuple(mische((0, -1, -.3), (1, .1, -.35), u))); bpy.context.view_layer.update(); ohrschnur(sn, ho, (-3.9, -4.6, T_OBEN + .6)); v = t / D; kam(k, np.array([-3.4 + 1.6 * v, -16.4 + 1.6 * v, 12.8]) + wackel(t, .03), (-.6, -.4, 11.5), 36, 16, hoch=.10)
    return g
@szene_
def fehlalarm(b, p):
    s, k = bau(b, p); D = DA['fehlalarm']; Z = zentrale(karte_x=None, start=(4.6, 18.4, 2.3), schrank=((-15, 'blau', 10.), (-4.6, 'gelb', 10.4), (6, 'creme', 10.), (17, 'orange', 9.))); tischplatte(30.); T = telefon(-4.6, -4.6, T_OBEN, 1.0, 10, mit=False); ho = hoerer(T[2], 1.05); sn = Schnur(T[2]); Z['start'].default_value = 5.
    def h(t): n = 5 * math.sin(math.pi * float(np.clip((t - .10) / .35, 0, 1))) + 4 * math.sin(math.pi * float(np.clip((t - .55) / .35, 0, 1))); return am_ohr(sitzend2(t, 0, 0, (-3 + n * 0, 5, -3)))
    f = Mann('petrow', h, D)
    def g(t): f.zeit(t); halte(ho, f, 'R', (1, .1, -.35)); bpy.context.view_layer.update(); ohrschnur(sn, ho, (-5.2, -4.5, T_OBEN + .6)); v = t / D; kam(k, np.array([-3.0 + 1.0 * v, -11.8 + 1.2 * v, 12.4]) + wackel(t, .02), (-.35, 0, 12.0), 38, 12, hoch=.13)
    return g
# ---- 15: die Münze
@szene_
def muenze_(b, p):
    s, k = bau(b, p); D = DA['muenze']; Z = zentrale(karte_x=2, schrank=((-9, 'orange', 9.), (0, 'gelb', 9.6), (9, 'blau', 9.))); k.data.dof.aperture_fstop = 4.5; tischplatte(24, 9); go = metall((1., .70, .24), .42, name='muenzgold'); g2 = glatt('muenzdunkel', (.12, .045, .008), .6, .05); R_ = 1.55; T = [dreh('mz', [(.0001, -.10), (R_ * .86, -.10), (R_ * .88, -.16), (R_ * .98, -.16), (R_, -.13), (R_, .13), (R_ * .98, .16), (R_ * .88, .16), (R_ * .86, .10), (.0001, .10)], go, 72, (0, 0, 0))]
    for t_, v, g_ in (('JA', 1, 1.65), ('NEIN', -1, 1.18)): o = schrift3(t_, g_, g2, .04); o.location = (0, 0, .12 * v); o.rotation_euler = (0, 0, 0) if v > 0 else (math.pi, 0, 0); T.append(o)
    e = leer('muenze', *T); f = Mann('petrow', lambda t: sitzend2(t, 0, 0, (14, 0, 6 * math.sin(t * 2))), D); teeglas(4.2, -5.0, T_OBEN)
    def g(t): f.zeit(t); a = 2 * math.pi * (1.9 * t - .22 * t * t) + .55; w = .07; e.matrix_world = Matrix.Translation((.2 * math.sin(t * 2), -6.2, T_OBEN + R_ * math.cos(w))) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(math.pi / 2 + w, 4, 'X'); v = t / D; kam(k, np.array([1.4 - 1.0 * v, -16.8 + 1.0 * v, 11.3]) + wackel(t, .015), (0, -6.2, 10.0), 40, 10.6, hoch=.09)
    return g
# ---- 16: warten, die Uhr tickt
@szene_
def recht(b, p):
    s, k = bau(b, p); D = DA['recht']; Z = zentrale(karte_x=None, uhr=(-2.6, 18.6, 4.0), schrank=((-14, 'creme', 9.), (14, 'gelb', 9.))); f = Mann('petrow', lambda t: steht(t, 3.5, .6, -28 - 20 * z_(t, .1, .5), kopf=(-10, -26 * z_(t, .05, .45) - 6, -4), ph=.5), D); la = Lampe(9, 5, 9., 1.4, 20000)
    def g(t): f.zeit(t); la.setze(t + .4); q = t * 4 + .2; j = math.floor(q); zeiger(Z['uhr'], 0, 17, 43 + j + (1 - math.exp(-(q - j) * 16) * math.cos((q - j) * 30)) - 1); v = t / D; kam(k, np.array([1.8 - .8 * v, -17.4 + 2.0 * v, 14.0]) + wackel(t, .03), (.1, 2, 16.6), 34, 18, hoch=.11)
    return g
# ---- 17: die Beschwerdestelle
@szene_
def keiner(b, p):
    s, k = bau(b, p); D = DA['keiner']; Z = zentrale(karte_x=None, wand=(.62, .30, .07), schrank=(), lampen=((0, -1),), tief=8., watt=60000); tischplatte(15, 5, c=(.055, .22, .26)); stuhl(-.6, 3.4, 14, (.30, .12, .035)); go = metall((.95, .62, .18), .25, name='glocke'); dreh('glocke', [(.0001, 0), (1.05, 0), (1.05, .12), (.95, .16), (.92, .5), (.70, .95), (.30, 1.18), (.12, 1.2), (.12, 1.45), (.0001, 1.5)], go, 48, (3.0, -4.4, T_OBEN)); W_ = quader((0, 0, 0), (10.4, .5, 2.9), glatt('tafelgruen', (.045, .22, .15), .6, .06), .12); o = schrift3('BESCHWERDEN', 1.95, glatt('tafelschrift', (.90, .86, .70), .7, .02), .03); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -.27, 0); ta = leer('tafelhaengt', W_, o); ke = [rohr([(0, 0, 0), (0, 0, 9)], .07, metall((.4, .4, .4), .4), 8) for _ in range(2)]; w = wort('keiner', 'mehr') - .02; ho, w0 = quader((-3.2, -4.3, T_OBEN + .5), (2.0, 1.4, 1.0), lack('kasten', (.72, .26, .035), .4), .1), None
    def g(t):
        q = max(t - w, 0); a = math.radians(24) * (1 - math.exp(-q * 9) * math.cos(q * 15)) if q > 0 else 0.; L_ = 4.6; P0 = np.array([-L_, -1.2, 18.9]); ta.location = tuple(P0 + np.array([L_ * math.cos(a) + 1.2 * math.sin(a) * 0, 0, -L_ * math.sin(a)])); ta.rotation_euler = (0, a, 0); ke[0].location = (-L_, -1.2, 19.6); ke[1].location = (L_, -1.2, 19.6 + 3.0 * min(q * 8, 1)); ke[1].rotation_euler = (0, .25 * math.sin(q * 11) * math.exp(-q * 3), 0)
        v = t / D; kam(k, np.array([2.2 - 1.8 * v, -21.0 + 3.0 * v, 14.0]) + wackel(t, .03), (0, -.5, 14.4), 36, 20, hoch=.10)
    return g
# ---- 18, 19: Stille. Er steckt hinter dem Tisch, dann geht der Alarm aus
def duck(t, u):       # u = 1 geduckt, 0 aufgerichtet
    P = sitzend2(t, .4, 0, (6 * u, 0, 0)); P['wurzel'] = (.4, RUNTER - 2.75 * u, ZUR - .5 * u, 0); P['ort'] = P['wurzel']; y = 12.2 - 2.75 * u; [frei(P, q, u, (v * 1.75 + .4, y + 1.0, .15), (-.62 * v, .75, .05), (-.75 * v, -.55, .2), {'1': .1, '2': .2, '3': .2, '4': .24, '5': .28}, (v, -.4, .2), (0, 0, .5), t, 4.) for q, v in (('L', 1), ('R', -1))]; return P
@szene_
def stille(b, p):
    s, k = bau(b, p); D = DA['stille']; Z = zentrale(karte_x=-1, karte_z=20, schrank=((-16, 'gelb', 9.), (-6, 'blau', 8.8), (6, 'creme', 8.8), (16, 'orange', 9.))); tischplatte(); f = Mann('petrow', lambda t: duck(t, 1.), D); la = Lampe(-2.7, -5.2, T_OBEN, 1.7, 46000); papier(protokoll(.62), 2.6, -5.0, 8); T = .515
    def g(t): f.zeit(t); an = 1 - z_(t, T, T + .06); la.setze(min(t, T) + .15, an); hell(Z, .42 + .50 * z_(t, T + .10, T + .40)); v = t / D; kam(k, np.array([-.8 + .5 * v, -16.4 + 1.6 * v, 11.4]) + wackel(t, .02) + np.array([.04 * math.sin(t * 60), 0, 0]) * an, (-.3, -2, 10.1), 38, 13.5, hoch=.10)
    return g
@szene_
def nichts(b, p):
    s, k = bau(b, p); D = DA['nichts']; Z = zentrale(karte_x=3, karte_z=20, schrank=((-16, 'gelb', 9.), (-6, 'blau', 8.8), (6, 'creme', 8.8), (16, 'orange', 9.)), watt=74000); tischplatte(); f = Mann('petrow', lambda t: (lambda P: P)(duck(t, 1 - .92 * z_(t, .0, .42)) | {}), D); la = Lampe(-4.2, -4.6, T_OBEN, 1.2, 0); papier(protokoll(.62), 2.4, -5.0, 8); tl = [f]
    def g(t): f.zeit(t); la.setze(0, 0); v = t / D; kam(k, np.array([1.4 - .8 * v, -17.0 + 1.6 * v, 12.4]) + wackel(t, .03), (0, -.6, 11.6), 36, 16.4, hoch=.11)
    return g
# ---- 20: der Angreifer
def satellit(gr=1.):
    w, g_, bl = lack('satw', (.82, .80, .74), .35), metall((.95, .62, .18), .3, name='satgold'), lack('satblau', (.03, .16, .46), .15); T = [dreh('sk', [(.0001, -1.6), (.9, -1.5), (1.0, -1.2), (1.0, 1.2), (.7, 1.5), (.0001, 1.6)], w, 32), dreh('sg', [(1.02, -.5), (1.06, -.45), (1.06, .45), (1.02, .5)], g_, 32), dreh('sl', [(.0001, -2.3), (.65, -2.2), (.55, -1.5), (.0001, -1.4)], lack('linse', (.02, .03, .06), .05), 32)]
    for v in (-1, 1): T.append(quader((v * 1.5, 0, 0), (1.2, .15, .15), g_, .02)); T += [quader((v * (2.75 + 1.55 * i), 0, 0), (1.45, .08, 2.3), bl, .03) for i in range(2)]; T += [quader((v * (2.75 + 1.55 * i), -.05, z), (1.45, .06, .05), w, 0.) for i in range(2) for z in (-.4, .4)]
    e = leer('satellit', *T); e.scale = (gr,) * 3; return e
@szene_
def sonne_(b, p):
    s, k = grund(b, p, .05); D = DA['sonne']; himmelsbild((.045, .22, .66), (1., .62, .30), (1., .86, .70), 1.05, (.62, .70, 1.), .55, .66); wm = wolkenstoff(.02); ba = sonnenball(9, 120, 0, 18., 6.5, (1., .66, .16)); ha = [dreh('hof', [(.0001, 0), (R_, 0)], None or hof(st_, i), 96, (9, 126 + i, 0)) for i, (R_, st_) in enumerate(((34, .8), (62, .35)))]; [setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)) for o in ha]; W3 = [wolke3(x, y, z, g_, i + 2, m=wm) for i, (x, y, z, g_) in enumerate(((-22, 90, -13, 5.2), (20, 84, -15, 5.6), (-2, 70, -18, 5.0), (-26, 56, -20, 4.8), (28, 54, -21, 4.8), (2, 42, -18, 4.0), (-14, 30, -19, 3.8), (15, 26, -19, 3.8), (0, 14, -17, 3.2), (-9, 4, -16, 2.8), (9, 0, -16, 2.8), (-3, -8, -17.5, 2.6), (6, -14, -16.5, 2.0), (-7, -15, -16.8, 2.0)))]; sonne((8, 60, 24), 2.6, (1, .62, .30), 3.); sonne((-14, -30, 26), 3.6, (1, .84, .68), 3.); sa = satellit(1.15); a = wort('sonne', 'Angreifer')
    def g(t): u = float(weich((t + .25) / (D * .8))); z = -7 + 21 * u; ba.location.z = z; [setattr(o.location, 'z', z) for o in ha]; sa.location = (-6.4 + .8 * t, -2, 10.6 - .2 * t); sa.rotation_euler = (.5, .35 + .1 * t, -.5); [setattr(o.location, 'x', o.location.x + .02) for o in W3]; v = t / D; kam(k, np.array([0, -34 + 2.5 * v, 2.0]) + wackel(t, .05), (0, 20, 3.6), 34, 90, hoch=.08)
    return g
def hof(st, i): m = bpy.data.materials.new(f'hof{i}'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); n = N.__new__(N); n.m, n.t, n.b = m, t, None; x = n('SeparateXYZ', n('TexCoord').outputs[3]); q = n.rechne('SQRT', n.rechne('ADD', n.rechne('MULTIPLY', x.outputs[0], x.outputs[0]), n.rechne('MULTIPLY', x.outputs[1], x.outputs[1]))); k = n.rechne('POWER', n.rechne('SUBTRACT', 1., n.rechne('DIVIDE', q, (34., 62.)[i]), clamp=True), 1.8); e = n('Emission', (1., .55, .16), n.rechne('MULTIPLY', k, st)); tr = n('BsdfTransparent'); ad = n('AddShader'); t.links.new(e.outputs[0], ad.inputs[0]); t.links.new(tr.outputs[0], ad.inputs[1]); t.links.new(ad.outputs[0], n('OutputMaterial').inputs[0]); return m
# ---- 21: der Schatten der Rakete ist nur eine Wolke
@szene_
def wolken(b, p):
    s, k, so = gelaende(b, p, turm=False, ecken=False, amb=.52); D = DA['wolken']; so.data.angle = math.radians(.5); v_ = np.array([-24., -30, 30]); v_ /= np.linalg.norm(v_); A, C = umriss_rakete() * 1.22, umriss_wolke() * 1.12; sf = schattenform(A); q0 = np.array([-17.6, 14, 9.2]) + v_ * 42; f = Mann('petrow', lambda t: steht(t, -7.9, -1.4, 214 - 40 * z_(t, .55, 1.0), kopf=(-12, 24, 0)), D); [wolke3(x, y, z, g_, i + 3) for i, (x, y, z, g_) in enumerate(((-44, 120, 62, 5.4), (4, 130, 72, 6.0), (-20, 150, 92, 5.)))]; w = wort('wolken', 'auf')
    def g(t): f.zeit(t); u = float(weich((t - w - .10) / .34)); P = A * (1 - u) + C * u; sf.data.vertices.foreach_set('co', np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]].ravel()); sf.data.update(); sf.location = tuple(q0 + [1.2 * t, 0, 0]); v = t / D; kam(k, np.array([-11.6 + 1.0 * v, -17.0 + 1.0 * v, 8.0]) + wackel(t, .04), (-13.7, 10, 13.6), 28, 20, hoch=.08)
    return g
# ---- 22: der Orden
def orden(gr=1.): go = mat('ordengold', Base_Color=(.72, .30, .018, 1), Roughness=.32, Metallic=.5); r = np.array([(math.sin(a) * (1.25 if i % 2 == 0 else .92), math.cos(a) * (1.25 if i % 2 == 0 else .92)) for i, a in enumerate(np.linspace(0, 2 * math.pi, 24, False))]); st_ = netz('strahl', np.r_[np.c_[r[:, 0], np.full(24, -.08), r[:, 1]], np.c_[r[:, 0], np.full(24, .08), r[:, 1]]], [list(range(24))[::-1], list(range(24, 48))] + [[i, (i + 1) % 24, 24 + (i + 1) % 24, 24 + i] for i in range(24)], go, False); o = dreh('scheibe', [(.0001, .20), (.70, .20), (.78, .14), (.80, 0)], mat('ordeng2', Base_Color=(.86, .42, .035, 1), Roughness=.28, Metallic=.5), 40, (0, 0, 0)); o.rotation_euler = (math.pi / 2, 0, 0); ba = [quader((x, 0, 2.2), (.32, .06, 2.2), glatt('ob' + n, c, .7, .04), .01) for x, n, c in ((-.32, 'a', (.02, .12, .52)), (0, 'b', (.85, .60, .10)), (.32, 'c', (.02, .12, .52)))]; e = leer('orden', st_, o, *ba); e.scale = (gr,) * 3; return e
@szene_
def retter(b, p):
    s, k = bau(b, p); D = DA['retter']; Z = zentrale(karte_x=-1, karte_z=19.5, karte_b=38, schrank=((-20, 'gelb', 8.), (20, 'blau', 8.)), watt=80000); f = Mann('petrow', lambda t: steht(t, -1.9, 0, 6, .02, tuple(kv(t, (0, (0, 0, 0)), (.35, (-8, 10, 0)), (1, (-6, 14, 0)))), -6, 0), D)
    G = lambda t: np.array([2.9 - 1.0 * z_(t, -.1, .45), 14.0 + .05 * math.sin(t * 6), 3.2])
    c = Mann('chef', lambda t: am_stab(steht(t, 5.4, 1.2, -52, kopf=(4, -6, 0), ph=2), 'R', G(t), (.25, 0, 1), (-.9, .1, .3), (.3, -1, -.2)), D); e = orden(1.05)
    def g(t): f.zeit(t); c.zeit(t); q = G(t); e.location = (q[0] - .1, -q[2] - .1, q[1] - 3.55); e.rotation_euler = (0, .16 * math.sin(t * 7.5) * math.exp(-t * 1.2), .5 * math.sin(t * 4)); v = t / D; kam(k, np.array([.8 - .2 * v, -16.6 + 1.6 * v, 14.0]) + wackel(t, .03), (1.0, 0, 14.3), 36, 15.5, hoch=.13)
    return g
def vor_(P, w): [P.__setitem__(a, (P[a][0] + w * q, *P[a][1:])) for a, q in (('spine05', .3), ('spine04', .35), ('spine02', .35))]; return P
# ---- 23: der Stempel
@szene_
def ruege(b, p):
    s, k = bau(b, p, -.75); D = DA['ruege']; zentrale(karte_x=None, watt=54000, auf=(0, -6, 8)); tischplatte(26, 12, y0=-2.5, c=(.24, .10, .036)); k.data.dof.aperture_fstop = 9.; e = formular('BESCHEID', [('PETROW, S.', 1.75, .80, 0), ('WELT GERETTET:', .60, .62, -2.7), ('BELOHNUNG:', -.45, .62, -2.7)], 6.4, 7.6, kopf=1.15); papier(e, 0, -6.4, -1.5); o = schrift3('JA', .82, glatt('ti3', (.02, .06, .30), .8)); o.location = (2.15, .60, .045); o.parent = e; ro = lack('ro3', ROT, .6, .15); st_ = [schrift3('RÜGE', 1.75, ro)]; st_[0].location = (.2, -1.75, .05); st_ += [quader((.2 + x, -1.75 + y, .05), g_, ro, .01) for x, y, g_ in ((0, .88, (4.1, .13, .03)), (0, -.88, (4.1, .13, .03)), (2.0, 0, (.13, 1.8, .03)), (-2.0, 0, (.13, 1.8, .03)))]; dr = leer('druck', *st_); dr.parent = e; dr.rotation_euler = (0, 0, .10); T = wort('ruege', 'Rüge'); sp = stempelding(1.2)
    def lage(t): h_ = float(kv(t, (T - .42, 6.5), (T - .16, 7.2))) if t < T - .16 else 7.2 * (1 - float(np.clip((t - T + .16) / .16, 0, 1)) ** 2) if t < T else 9.0 * float(weich((t - T - .10) / .28)); return np.array([.25 + .55 * h_ * .55, T_OBEN + .1 + h_, 8.05 - .25 * h_])
    def g(t): q = lage(t); sp.location = (q[0], -q[2], q[1]); sp.rotation_euler = (0, 0, .10); zeige(dr, t >= T); v = t / D; kam(k, np.array([-1.6 + .8 * v, -19.6 + .8 * v, 20.6]) + wackel(t, .02) + [0, 0, stoss(t, T, .26)], (0, -6.3, 8.8), 38, 17, hoch=.125)
    return g
# ---- 24: das leere Protokoll
@szene_
def protokoll_(b, p):
    s, k = bau(b, p); D = DA['protokoll']; Z = zentrale(karte_x=None, start=None, schrank=((-14, 'orange', 9.), (-4.6, 'creme', 9.6), (5, 'blau', 9.), (15, 'gelb', 9.6))); e = protokoll(.82); w = wort('protokoll', 'nicht'); GR = 1.0
    def G(t): u = z_(t, -.15, .30); return np.array([2.35 - .15 * u, 10.0 + 1.7 * u, 3.2 + .3 * u])
    f = Mann('petrow', lambda t: steht(t, -3.7, 0, 24, kopf=tuple(kv(t, (0, (4, 20, 0)), (.8, (10, 22, 4)), (1.3, (18, 14, 8))))), D); c = Mann('chef', lambda t: am_stab(steht(t, 4.7, .2, -14, kopf=(2, -24 + 6 * math.sin(t * 9) * (t > w), 0), ph=1), 'R', G(t), (0, 1, 0), (-1, 0, .15), (-1, -1, -.2)), D)
    def g(t): f.zeit(t); c.zeit(t); q = G(t); a = .10 * math.sin((t - w) * 24) * math.exp(-max(t - w, 0) * 3) * (t > w); e.location = (q[0] - 1.95, -q[2] - .30, q[1] + .3); e.rotation_euler = (math.radians(84), a, 0); v = t / D; kam(k, np.array([-1.2 + 1.2 * v, -19.6 + 2.4 * v, 13.4]) + wackel(t, .03), (.5, 0, 13.2), 35, 16, hoch=.11)
    return g
# ---- 25, 26: die Ausrede
def rotweg(m, u): b_ = m.node_tree.nodes['Principled BSDF']; c = tuple(mische(ROT, (.42, .44, .46), u)); b_.inputs['Base Color'].default_value = (*c, 1); b_.inputs['Emission Color'].default_value = (*c, 1)
def mik(P, u, t): return am_stab(P, 'L', mische((2.9, 8.9, 3.0), (1.75, 10.65, 2.45), u) + [0, .03 * math.sin(t * 5), 0], (-.30, .92, .0), (.45, .1, 1), (1, -.8, -.1))
@szene_
def ausrede(b, p):
    s, k = bau(b, p); D = DA['ausrede']; Z = zentrale(karte_x=None, wand=(.60, .32, .08), schrank=((-14, 'blau', 9.), (-4, 'gruen', 9.6), (6, 'creme', 9.), (16, 'blau', 9.))); tischplatte(); pr = papier(protokoll(.95), .2, -5.3, -3); st_ = leer('stift', dreh('st', [(.0001, -1.7), (.09, -1.4), (.14, -1.3), (.14, 1.6), (.0001, 1.65)], lack('stift', (.02, .12, .42), .3), 20)); ho = hoerer(None, 1.05); mi = mikrofon(1.0)
    def h(t): P = am_ohr(sitzend2(t, 0, 0, (16 - 10 * z_(t, .5, .9), 0, 0))); return mik(P, z_(t, .30, .75), t)
    f = Mann('petrow', h, D)
    def g(t): f.zeit(t); halte(ho, f, 'R', (1, .1, -.35)); halte(mi, f, 'L', (0, 0, 1)); q = min(t, .55); st_.location = (3.6 - 1.2 * q, -6.2, T_OBEN + .16); st_.rotation_euler = (math.pi / 2, 0, .35 + 0 * q); v = t / D; kam(k, np.array([2.0 - 1.0 * v, -17.5 + 1.0 * v, 14.9 - .8 * v]) + wackel(t, .02), (0, -2.6, 10.3), 37, 15, hoch=.10)
    return g
@szene_
def hand(b, p):
    s, k = bau(b, p); D = DA['hand']; Z = zentrale(karte_x=1.2, karte_z=20.5, schrank=((-16, 'orange', 9.), (-6, 'gelb', 8.6), (6.4, 'creme', 8.6), (16, 'blau', 9.)), watt=72000); tischplatte(); T = telefon(-4.5, -4.6, T_OBEN, 1.0, 12, mit=False); ho = hoerer(T[2], 1.05); sn = Schnur(T[2]); mi = mikrofon(1.05); papier(protokoll(.80), .6, -5.0, 4); w, w2 = wort('hand', 'keine'), wort('hand', 'frei')
    def h(t): sc = float(kv(t, (w - .10, 0), (w + .14, 1), (w2 - .1, 1), (w2 + .25, .35))); P = am_ohr(sitzend2(t, 0, 0, (-3 - 3 * sc, 0, 9 * sc))); P['clavicle.L'] = (0, 0, 9 * sc); P['clavicle.R'] = (0, 0, -9 * sc); return mik(P, 1. + .10 * sc, t)
    f = Mann('petrow', h, D)
    def g(t): f.zeit(t); halte(ho, f, 'R', (1, .1, -.35)); halte(mi, f, 'L', (0, 0, 1)); bpy.context.view_layer.update(); ohrschnur(sn, ho, (-5.1, -4.5, T_OBEN + .6)); rotweg(T[2], z_(t, w2 + .05, w2 + .5)); v = float(weich(t / D)); kam(k, np.array([-.7 + .5 * v, -16.4 + 1.7 * v, 12.9]) + wackel(t, .02), (-.25, -.6, 11.7), 36, 15.5, hoch=.115)
    return g
# ---- Titelbild (kein Teil des Films)
DA['titel'] = 1.
@szene_
def titel(b, p):
    s, k = bau(b, p); Z = zentrale(karte_x=None, schrank=((-15, 'blau', 10.), (-5.0, 'gelb', 10.8), (6, 'orange', 10.8), (17, 'creme', 9.)), watt=70000); tischplatte(30.); T = telefon(-4.6, -4.6, T_OBEN, 1.0, 10, mit=False); ho = hoerer(T[2], 1.05); sn = Schnur(T[2]); la = Lampe(3.9, 1.5, 10.8, 1.25, 60000); quader((3.9, 1.5, 10.5), (3.0, 3.0, .6), lack('brett32', (.05, .06, .07), .4), .08); f = Mann('petrow', lambda t: am_ohr(sitzend2(t, 0, 0, (-4, 4, -4))), 0)
    def g(t): f.zeit(0); la.setze(0); la.st.default_value = .45; halte(ho, f, 'R', (1, .1, -.35)); bpy.context.view_layer.update(); ohrschnur(sn, ho, (-5.2, -4.5, T_OBEN + .6)); kam(k, (-1.0, -11.6, 12.6), (.15, 0, 12.0), 37, 12, hoch=.12)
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
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-4:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
