# Der Pestdoktor: alle Szenen. szenen28.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle|:halb20]   (umgebung.sh vorher laden; halb20 = ab Bild 20 nur jedes zweite Bild)
from doktor import *; from tiere import *; import orte_echt
GELB = (1, .62, .30); MOND = (.36, .56, .80); GIFT = (.42, .70, .10)
def z01(t, a, b): return float(kv(t, (a, 0), (b, 1)))
def nur_in(licht_, obj, alle):       # obj werfen nur in licht_ Schatten und sind sonst unsichtbar
    bc = licht_.light_linking.blocker_collection or bpy.data.collections.new('blocker'); licht_.light_linking.blocker_collection = bc
    for o in obj: o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; bc.objects.link(o)
    for li in alle:
        c = bpy.data.collections.new('ohne'); li.light_linking.blocker_collection = c; [c.objects.link(o) for o in obj]
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
def ohne_licht(licht_, obj, art='receiver_collection'):       # obj bekommen von diesem Licht nichts ab (receiver) oder werfen darin keinen Schatten (blocker)
    c = bpy.data.collections.new('ohne'); setattr(licht_.light_linking, art, c); [c.objects.link(o) for o in obj]
    for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
# ---- schlichte römische Gasse: Putzwände, Steinsockel, eine Tür, Läden, Pflaster. Läuft entlang y, Wände bei x = -WL und x = WR
def kalk(name, c1, c2, c3):       # alter Putz: Flecken, dunkel vom Boden her, feine Risse
    m = mat(name, Roughness=.93, Specular_IOR_Level=.15); n = N(m); co = n('NewGeometry').outputs[0]; g = n('TexNoise', co, Scale=.10, Detail=6., Roughness=.6); f = n('TexNoise', co, Scale=.9, Detail=7., Roughness=.68); z = n('SeparateXYZ', co).outputs[2]; q = n.misch(n.rampe(g, (.36, (0, 0, 0)), (.64, (1, 1, 1))), c1, c2); ab = n.rampe(n.rechne('ADD', g, n.rechne('MULTIPLY', f, .35)), (.72, (0, 0, 0)), (.76, (1, 1, 1))); q = n.misch(ab, q, c3); nass = n.rampe(n.rechne('ADD', n.rechne('DIVIDE', z, 16.), n.rechne('MULTIPLY', f, .45)), (.18, (1, 1, 1)), (.52, (0, 0, 0))); q = n.misch(n.rechne('MULTIPLY', nass, .75), q, tuple(x * .22 for x in c1)); q = n.misch(n.rechne('MULTIPLY', n.rampe(f, (.45, (0, 0, 0)), (.8, (1, 1, 1))), .5), q, tuple(x * .4 for x in c1)); n.v(q, n.b.inputs['Base Color']); b = n('Bump', Strength=.35, Distance=.10); n.v(n.rechne('ADD', n.rechne('MULTIPLY', f, .6), n.rechne('MULTIPLY', ab, -.5)), b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); return m
WR, WL = 8.0, 9.5; TY = 0.       # rechte Wand mit der Tür bei y = TY
def gasse_rom(y0=-34, y1=52, boden=True):
    if boden: pflaster(-WL - .5, WR + .5, y0, y1)
    k1, k2 = kalk('kalk', (.20, .105, .050), (.27, .155, .080), (.13, .070, .045)), kalk('kalk2', (.17, .115, .070), (.23, .165, .105), (.12, .065, .042)); st = putz((.10, .092, .080), .85); ho = holz((.020, .013, .009), (.050, .032, .020), .6, .05, 2, 'tuerholz'); ei = metall((.035, .032, .030), .5, .9, 'eisen'); la = holz((.018, .022, .016), (.040, .048, .034), .65, .05, 2, 'laden')
    H = 60
    def wand(x, v, m, loch):       # Wand mit Aussparungen (y0, y1, z0, z1), v = Richtung nach innen
        L = sorted(loch); y = y0 - 6
        for a, b, c, d in L: netz('wand', [(x, y, 0), (x, a, 0), (x, a, H), (x, y, H)], [(0, 1, 2, 3)], m, False); netz('wand', [(x, a, d), (x, b, d), (x, b, H), (x, a, H)], [(0, 1, 2, 3)], m, False); c > 0 and netz('wand', [(x, a, 0), (x, b, 0), (x, b, c), (x, a, c)], [(0, 1, 2, 3)], m, False); y = b
        netz('wand', [(x, y, 0), (x, y1 + 6, 0), (x, y1 + 6, H), (x, y, H)], [(0, 1, 2, 3)], m, False)
        for a, b, c, d in L: T = -v * 1.3; netz('laibung', [(x, a, c), (x + T, a, c), (x + T, a, d), (x, a, d), (x, b, c), (x + T, b, c), (x + T, b, d), (x, b, d)], [(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7), (0, 4, 5, 1)], st, False)
    wand(WR, -1, k1, [(TY - 3.4, TY + 3.4, 0, 20.5), (18, 24, 13, 24), (-24, -18, 13, 24)]); wand(-WL, 1, k2, [(8, 14, 13, 24), (30, 36, 13, 24), (-16, -10, 13, 24)])
    # Tür: Bohlen, zwei Eisenbänder, Rahmen aus Stein
    B_ = [quader((WR + .62, TY + (i - 2.5) * 1.12, 10.2), (.36, 1.08, 20.2), ho, .05) for i in range(6)]
    for z in (4.2, 15.6): quader((WR + .40, TY, z), (.12, 6.6, .85), ei, .03); [quader((WR + .33, TY + (i - 2.5) * 1.12, z), (.10, .22, .22), ei, .05) for i in range(6)]
    for y_ in (TY - 3.9, TY + 3.9): quader((WR - .12, y_, 10.4), (.8, 1.1, 20.8), st, .08)
    quader((WR - .16, TY, 21.4), (.9, 9.4, 1.5), st, .1); quader((WR - .55, TY, .12), (1.7, 8.4, .7), st, .08)
    for x, v, L in ((WR, -1, ((18, 24), (-24, -18))), (-WL, 1, ((8, 14), (30, 36), (-16, -10)))):       # geschlossene Läden, bei einem scheint Licht durch die Ritzen
        for i, (a, b) in enumerate(L):
            [quader((x - v * .25, (a + b) / 2 + q * 1.5, 18.5), (.28, 2.9, 10.8), la, .05) for q in (-1, 1)]; [quader((x - v * .08, (a + b) / 2 + q * 1.5, z), (.12, 2.6, .6), la, .03) for q in (-1, 1) for z in (15.5, 21.5)]; quader((x + v * .15, (a + b) / 2, 12.6), (1.0, 7.0, .8), st, .06)
        quader((x + v * .25, 10, .9), (.7, 92, 2.0), st, .08)
def drehen_setzen(vorher, grad, ort):       # alles seit vorher drehen und verschieben
    A = Matrix.Translation(ort) @ Matrix.Rotation(math.radians(grad), 4, 'Z'); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - vorher:
        if o.parent is None: o.matrix_world = A @ o.matrix_world
def schleier(L, name='n'): return [nebel((x, y, z), (g, h), c, 0, sk, name=f'{name}{i}') for i, (x, y, z, g, h, c, sk) in enumerate(L)]
def wehen(ne, t, st, v, vor=0.):
    for (s_, ve, o), g, a in zip(ne, st, v): s_.default_value = g; ve[0].default_value = vor + a * t * .5
BO_ = {}
def pfoten(x, y, dreh=0., gr=1.):       # Höhe, auf der die Ratte mit den Füßen auf den Steinen steht (Strahlen von oben auf das Pflaster)
    if 'o' not in BO_: BO_['o'] = [o for o in bpy.data.objects if o.name.startswith('pflaster')]; BO_['bv'] = []; dg = bpy.context.evaluated_depsgraph_get(); [BO_['bv'].append(BVHTree.FromObject(o, dg)) for o in BO_['o']]
    c, s_ = math.cos(math.radians(dreh)), math.sin(math.radians(dreh)); H = []
    for a, b in ((-.24, -.6), (.24, -.6), (-.39, .35), (.39, .35), (0, 0)):
        X, Y = x + (a * c - b * s_) * gr, y + (a * s_ + b * c) * gr; h = [q[0][2] for q in (bv.ray_cast(o.matrix_world.inverted() @ Vector((X, Y, 5)), Vector((0, 0, -1))) for o, bv in zip(BO_['o'], BO_['bv'])) if q[0] is not None]; H.append(max(h) if h else 0.)
    return float(np.sort(H)[-2]) - .01
def handlampe(p, w=2600., f=GELB, r=.35): return punkt(p, w, f, r)
# ---- 1: Er klopft. Dann dreht er den Schnabel zu uns
def klopf(b, p):
    s = bereit(b, p, bel=.9); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-40, 30); drehen_setzen(v, -90, (0, -TUER + WR - .44, 0)); d = Doktor('klopft'); k = kamera((0, -30, 9), (0, 0, 9), 50, 2.8)       # Türblatt liegt bei WR + .44
    hint = licht((-26, 7, 22), (0, -1, 14), 15000, MOND, 5); warm = licht((8, -4.6, 21), (0, -3, 14), 1500, GELB, 2.2); vo = licht((13, 8, 13), (0, 0, 15), 1300, (.50, .68, .95), 4); fl = licht((-5, -5, 7), (0, -3, 14), 500, GIFT, 3)
    ne = schleier([(-30, 0, 15, 60, 44, (.30, .52, .62), .08), (-14, 0, 9, 40, 24, (.34, .50, .40), .11)]); [setattr(o, 'rotation_euler', (math.pi / 2, 0, math.pi / 2)) for _, _, o in ne]
    def f(t):
        d.bild(t * FPS); wehen(ne, t, (1.5, .55), (1.2, -1.5)); q = d.kopf()
        ru = sum(math.exp(-(t - a) * 16) * math.sin((t - a) * 60) * (t >= a) for a in KLOPF) * .05
        if t < 29.5 / FPS: kam(k, np.array([11.4 - .9 * t, -1.0 + ru, 14.5 + ru]) + wackel(t, .035), np.array([0, -2.35, 14.4]), 40 + 2.5 * t, hoch=.05)
        else: u = t - 30 / FPS; kam(k, np.array([8.6 - .55 * u, -3.3 + .25 * u, 15.0]) + wackel(t, .03), q + [.25, .30, -.30], 40 + 4 * u, hoch=.09)
    return f
# ---- 2: Rom bei Nacht. Rauch über den Dächern, die Fenster verlöschen
def kuppel(p, r, m, m2, li):       # große Kuppel wie auf dem Petersdom: Trommel mit Säulen, Rippen, Laterne
    x, y, z = p; dreh('trommel', [(r * 1.12, 0), (r * 1.12, r * .12), (r * 1.0, r * .14), (r * 1.0, r * .62), (r * 1.10, r * .66), (r * 1.10, r * .74), (r * .98, r * .78), (r * .98, r * .92)], m, 72, p); [dreh('saeule', [(r * .045, 0), (r * .045, r * .48)], m, 10, (x + r * 1.06 * math.cos(a), y + r * 1.06 * math.sin(a), z + r * .14)) for a in np.linspace(0, 2 * math.pi, 32, False)]
    pr = [(r * .97 * math.cos(w) ** .92, r * .92 + r * 1.16 * math.sin(w)) for w in np.linspace(0, math.pi / 2 * .90, 22)]; dreh('kuppel', pr, m2, 96, p)
    for a in np.linspace(0, 2 * math.pi, 16, False): rohr([(x + (q + r * .01) * math.cos(a), y + (q + r * .01) * math.sin(a), z + h) for q, h in pr], r * .022, m)
    h = r * 2.07; dreh('laterne', [(r * .20, h), (r * .20, h + r * .05), (r * .13, h + r * .06), (r * .13, h + r * .30), (r * .17, h + r * .32), (r * .12, h + r * .38), (r * .03, h + r * .55), (r * .055, h + r * .58), (r * .055, h + r * .62), (.001, h + r * .66)], m, 24, p); quader((x, y, z + h + r * .76), (r * .018, r * .018, r * .22), m, .01); quader((x, y, z + h + r * .79), (r * .11, r * .018, r * .018), m, .01)
def rom(b, p):
    s = bereit(b, p, bel=.9); himmel(.03, 'night'); r = np.random.default_rng(11); st = putz((.13, .12, .11), .9); bl = mat('blei', Base_Color=(.060, .075, .085, 1), Roughness=.5, Metallic=.3); zi = holz((.050, .022, .013), (.110, .048, .028), .8, .0, 0, 'dachziegel'); W_ = [kalk(f'h{i}', *c) for i, c in enumerate((((.16, .090, .048), (.22, .13, .07), (.11, .06, .04)), ((.14, .10, .07), (.19, .145, .10), (.10, .06, .045)), ((.13, .066, .040), (.19, .10, .058), (.09, .05, .035))))]; lm = []; kuppel((14, 420, 26), 62, st, bl, None); quader((14, 415, 12), (170, 60, 62), st, .5)
    N_ = 0; Z = []
    for j, y in enumerate((44, 78, 118, 166, 222, 286)):       # Häuserreihen, nach hinten kleiner
        x = -70 - j * 22 + r.uniform(0, 10)
        while x < 80 + j * 24:
            bx, by, h = r.uniform(16, 26), r.uniform(16, 24), r.uniform(-2, 14) + (0 if abs(x) > 14 else -6 - (3 if j < 2 else 0)); c = (x + bx / 2, y + r.uniform(-5, 5)); quader((c[0], c[1], h - 30), (bx, by, 60), W_[r.integers(3)], .15); g = r.uniform(3.2, 5.2); q = netz('dach', [(c[0] - bx / 2 - .9, c[1] - by / 2 - .9, h), (c[0] + bx / 2 + .9, c[1] - by / 2 - .9, h), (c[0] + bx / 2 + .9, c[1] + by / 2 + .9, h), (c[0] - bx / 2 - .9, c[1] + by / 2 + .9, h), (c[0] - bx / 2 - .9, c[1], h + g), (c[0] + bx / 2 + .9, c[1], h + g)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], zi, False); so = q.modifiers.new('d', 'SOLIDIFY'); so.thickness = .5
            if j < 3: V, F = [], []; [(F.append([len(V) + i for i in range(4)]), V.extend([(c[0] - bx / 2 - .9 + u, c[1] - by / 2 - 1.0, h + .1), (c[0] - bx / 2 - .9 + u + .32, c[1] - by / 2 - 1.0, h + .42), (c[0] - bx / 2 - .9 + u + .32, c[1], h + g + .42), (c[0] - bx / 2 - .9 + u, c[1], h + g + .1)])) for u in np.arange(0, bx + 1.6, .95)]; netz('rillen', V, F, zi, False)
            for i in range(int(r.integers(2, 5))):
                if r.random() < .75: w, l = licht_stoff(f'fe{len(Z)}', (1, .36, .07), 0.); fx, fz = c[0] + (i - 1.5) * bx * .22, h - r.uniform(3.5, 9.5); netz('fenster', [(fx - .85, c[1] - by / 2 - .1, fz - 1.3), (fx + .85, c[1] - by / 2 - .1, fz - 1.3), (fx + .85, c[1] - by / 2 - .1, fz + 1.3), (fx - .85, c[1] - by / 2 - .1, fz + 1.3)], [(0, 1, 2, 3)], w, False); Z.append((l, r.uniform(1.9, 3.35), 1.25 + j * .25))
            x += bx + r.uniform(-1, 3)
    mond = licht((-160, 520, 300), (0, 200, 0), 2.2e7, (.45, .62, .95), 60); vorn = licht((90, -60, 120), (0, 120, 0), 900000, (.40, .52, .75), 60); glut = licht((40, 300, -5), (14, 420, 60), 260000, GIFT, 60); mo, _ = licht_stoff('mond', (.72, .82, 1.), 1.15); netz('mond', [(-128 + 44 * math.cos(a), 900, 300 + 44 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 48, False)], [list(range(48))], mo, False); k = kamera((0, -30, 30), (0, 200, 30), 30)
    ne = schleier([(0, 760, 130, 1500, 620, (.18, .30, .46), .0050), (0, 350, 34, 760, 150, (.30, .46, .30), .010), (0, 195, 14, 420, 70, (.26, .40, .26), .020), (0, 96, 1, 240, 40, (.24, .38, .24), .035)], 'r'); ra = schleier([(-46, 262, 74, 44, 190, (.42, .48, .40), .020), (58, 210, 66, 36, 170, (.40, .46, .40), .024), (-8, 330, 90, 50, 210, (.40, .46, .42), .016)], 'rauch')
    def f(t):
        for l, a, st_ in Z: l.default_value = st_ * (1 - weich((t - a) / .28)) + .002
        for (s_, ve, o), g, a in zip(ne, (.55, .9, .8, .55), (14, 9, -6, 5)): s_.default_value = g * (1 + .35 * z01(t, 2.3, 3.4)); ve[0].default_value = a * t * .5
        for i, (s_, ve, o) in enumerate(ra): s_.default_value = .62; ve[1].default_value = -t * (5 + i); ve[0].default_value = i * 30.
        u = t / 3.7; kam(k, np.array([-9 + 7 * u, -42 + 34 * u, 21 + 5 * u]) + wackel(t, .10), (6 + 3 * u, 300, 58 - 3 * u), 27, hoch=.02)
    return f
# ---- 3: Er kommt aus dem Nebel. Hinter ihm huscht eine Ratte vorbei
def doktor(b, p):
    s = bereit(b, p, bel=1.0); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-44, 46); drehen_setzen(v, 0, (0, -4, 0)); d = Doktor('geht'); R = Ratte(9000); k = kamera((0, -30, 6), (0, 0, 9), 40, 2.8)
    hint = licht((-1, 32, 30), (0, -4, 8), 26000, MOND, 5); la = handlampe((-7.6, 10, 17.5), 9000, GELB); vorn = licht((9, -36, 20), (0, -14, 11), 5200, (1, .80, .58), 5); fl = licht((-9, -26, 4), (0, -14, 9), 900, GIFT, 5)
    ne = schleier([(0, 30, 17, 60, 46, (.46, .60, .66), .08), (0, 14, 10, 50, 30, (.46, .58, .46), .11), (0, 3, 6, 46, 18, (.42, .56, .50), .13)])
    def f(t):
        d.bild((t + .55) * FPS); wehen(ne, t, (1.35, .75, .34), (1.2, -1.5, 1.8)); u = t / 2.62; w = z01(t, .75, 1.62); R.stelle(t, (6.2 - 14.6 * w, 1.5 - 1.5 * w, .04), -84, 1. if 0 < w < 1 else 0.); zf = float(d.kopf()[1]); kam(k, np.array([-7.9 + .5 * u, -30.0 + .4 * u, 4.4 + .8 * u]) + wackel(t, .05), (.3, zf + 1.2, 10.6 + 1.0 * u), 31 + 3 * u, hoch=.04)
    return f
# ---- 4: Der Schnabel wird aufgeschnitten: Kräuter. Dann zieht grüner Gestank vorbei
def kraeuter(X, V, n=1700):       # Blätter, Lavendel, Nelken und Halme, dicht in den Schnabel gestopft
    r = np.random.default_rng(6); na, m = V.shape[:2]; R = np.linalg.norm(V - X[:, None], axis=2); T = {q: ([], []) for q in 'gblh'}
    def ort(rand=.68): i = 4 + (na - 15) * r.random() ** 1.5; a = int(i); u = i - a; j = r.integers(m); ra = math.sqrt(r.random()) * rand; c = X[a] * (1 - u) + X[a + 1] * u; return c + (V[a, j] - X[a]) * ra, R[a].mean()
    def rein(q, v, f): V_, F = T[q]; o = sum(len(x) for x in V_); V_.append(v); F.extend([[a + o for a in x] for x in f])
    for _ in range(n):
        c, g = ort(); d = ein(r.normal(0, 1, 3) * [1, 1, 1.4]); s_ = ein(np.cross(d, r.normal(0, 1, 3))); w = np.cross(d, s_); q = r.random(); L = min(.30, g * .75) * r.uniform(.6, 1.1)
        if q < .55:       # Blatt
            B_ = L * r.uniform(.22, .38); U = np.linspace(-1, 1, 7); P = np.array([c + d * L * u * .5 + s_ * B_ * e * (1 - u * u) ** .7 * .5 + w * (.10 * L * u * u + abs(e) * .10 * B_) for u in U for e in (-1, 0, 1)]); rein('g' if r.random() < .7 else 'b', P, [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(6) for j in range(2)])
        elif q < .78:       # Lavendel: Stiel mit Blütenkränzen
            v, f = tropfen(c - d * L * .6, c, .008, 5); rein('h', v, f)
            for i in range(5): a = r.uniform(0, 6.3, 3); [rein('l', *tropfen(c + d * L * .12 * i, c + d * L * .12 * i + (s_ * math.cos(x) + w * math.sin(x)) * .045 + d * .03, .017, 5)) for x in a]
        else: v, f = tropfen(c - d * L * .7, c + d * L * .7, .007, 4); rein('h', v, f)
    F_ = dict(g=((.045, .085, .020), (.11, .17, .045)), b=((.10, .075, .025), (.20, .15, .055)), l=((.12, .06, .19), (.24, .13, .33)), h=((.20, .16, .07), (.34, .28, .13))); O = []
    for q, (v, f) in T.items(): m_ = mat('kraut' + q, Roughness=.75, Subsurface_Weight=.12, Subsurface_Scale=.03); n_ = N(m_); t = n_('TexNoise', n_('NewGeometry').outputs[0], Scale=7., Detail=3.); n_.v(n_.misch(n_.rampe(t, (.35, (0, 0, 0)), (.65, (1, 1, 1))), *F_[q]), n_.b.inputs['Base Color']); O.append((np.concatenate(v), f, m_))
    return O
def aufschneiden(m, wert, glut=True):       # das Material wird auf der uns zugewandten Seite (x > 0) bis zur Stelle wert durchsichtig; am Rand glimmt es
    n = N(m); t = m.node_tree; co = n('Attribute', attribute_name='ruhe').outputs[1]; x = n('SeparateXYZ', co); no = n('TexNoise', co, Scale=3.2, Detail=4.); z = n.rechne('MULTIPLY', x.outputs[1], -1.); w = n('Value'); wert.append(w.outputs[0]); a = n.rechne('ADD', n.rechne('SUBTRACT', w, z), n.rechne('MULTIPLY', n.rechne('SUBTRACT', no, .5), .22)); a0 = n.rechne('SUBTRACT', z, .98); s_ = n.rechne('SUBTRACT', x.outputs[0], .03); d = n.rechne('MINIMUM', n.rechne('MINIMUM', a, a0), s_); weg = n.rechne('GREATER_THAN', d, 0.); ra = n.rampe(n.rechne('ABSOLUTE', d), (.0, (1, 1, 1)), (.045, (0, 0, 0))); aus = [l for l in t.links if l.to_node.type == 'OUTPUT_MATERIAL'][0]; q = aus.from_socket; ziel = aus.to_socket
    if glut: n.b.inputs['Emission Color'].default_value = (*GIFT, 1); g = n('Value'); wert.append(g.outputs[0]); n.v(n.rechne('MULTIPLY', ra, g), n.b.inputs['Emission Strength'])
    mi = n('MixShader'); tr = n('BsdfTransparent'); t.links.new(weg.outputs[0], mi.inputs[0]); t.links.new(q, mi.inputs[1]); t.links.new(tr.outputs[0], mi.inputs[2]); t.links.new(mi.outputs[0], ziel)
def schnabel(b, p):
    s = bereit(b, p, bel=.9); himmel(.10, 'night'); d = Doktor('bitte'); K = d.k; W1, W2 = [], []; aufschneiden(d.m.sc, W1); [aufschneiden(o.data.materials[0], W2, False) for o, _, _ in d.m.T if o.name.startswith(('naht', 'luft'))]; so = [x for x in d.m.T if x[0].name.startswith('schnabel')][0][0]; q_ = so.modifiers.new('dick', 'SOLIDIFY'); q_.thickness = .035; q_.offset = -1
    O = [];
    for v, f, m in kraeuter(d.m.X, d.m.V): o = netz('kraut', B(v), f, m, False); d.m.T.append((o, v, None)); O.append(o)
    netz('hg', [(-14, 30, -10), (-14, -40, -10), (-14, -40, 50), (-14, 30, 50)], [(0, 1, 2, 3)], kalk('hg', (.055, .040, .026), (.080, .060, .040), (.04, .028, .02)), False); k = kamera((9, -2, 15), (0, -2, 15), 60, 2.4)
    warm = licht((8, -10, 21), (0, -2.0, 15), 1700, (1, .80, .56), 2.5); kalt = licht((-7, 4, 19), (0, -1, 15), 2300, MOND, 3); unten = licht((6, -4, 9), (0, -2, 14.6), 260, GIFT, 2); innen = punkt((2.6, -3.4, 15.6), 60, (1, .9, .7), .5)
    ne = schleier([(-5.0, -3, 15, 16, 18, (.36, .62, .10), .30), (2.6, -4.4, 14.4, 12, 11, (.36, .66, .10), .42), (3.4, -3.6, 15.2, 10, 8, (.42, .72, .12), .55)], 'gift'); [setattr(o, 'rotation_euler', (math.pi / 2, 0, math.pi / 2)) for _, _, o in ne]
    def f(t):
        d.bild(4 + 6 * math.sin(t * .9)); a = z01(t, .75, 1.75); [setattr(o, 'hide_render', a <= 0) for o in O]; [w.__setattr__('default_value', .9 + 3.4 * a) for w in [W1[0]] + W2]; W1[1].default_value = 7. * (1 - z01(t, 1.6, 2.2)) * (a > 0); g = z01(t, 2.9, 4.1); innen.data.energy = 60 * a
        for (s_, ve, o), st_, v_ in zip(ne, (.10 + .22 * g, .30 * g, .26 * g), (2.2, 3.4, 4.6)): s_.default_value = st_; ve[1].default_value = -v_ * t * .6; ve[2].default_value = .2 * t
        q = d.kopf(); u = weich(t / 4.6); kam(k, q + [8.6 - 1.6 * u, -3.9 + 1.5 * u, .9 - .5 * u] + wackel(t, .02), q + [0, -1.35 - .35 * math.sin(math.pi * u), -.35], 50 + 4 * u, hoch=.10)
    return f
# ---- 4b: Gestank macht krank: grüner Dunst kriecht durch die Gasse, das Licht geht aus
def gestank(b, p):
    s = bereit(b, p, bel=1.0); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-40, 40); drehen_setzen(v, 0, (0, 2, 0)); k = kamera((0, -26, 3), (0, 0, 5), 32, 2.8); ei = metall((.030, .028, .026), .5, .9, 'eisen2'); X, Y, Z = 5.6, -6.0, 13.6
    rohr([(WR + .1, Y, Z + 3.0), (X + .6, Y, Z + 3.2), (X, Y, Z + 2.9)], .12, ei); rohr([(WR + .1, Y, Z + 1.6), (X + 1., Y, Z + 3.0)], .09, ei); dreh('hut', [(.95, Z + 1.75), (1.0, Z + 1.85), (.35, Z + 2.5), (.10, Z + 2.6), (.10, Z + 2.9), (.0001, Z + 2.92)], ei, 6, (X, Y, 0)); dreh('fuss', [(.0001, Z - .35), (.62, Z - .3), (.70, Z - .1), (.62, Z), (.0001, Z)], ei, 6, (X, Y, 0)); [rohr([(X + .62 * math.cos(a), Y + .62 * math.sin(a), Z), (X + .88 * math.cos(a), Y + .88 * math.sin(a), Z + 1.8)], .05, ei) for a in np.arange(6) * math.pi / 3]; fm, fw = licht_stoff('flamme', (1, .55, .16), 60.); fo = dreh('flamme', [(.0001, 0), (.10, .12), (.14, .32), (.08, .66), (.0001, 1.0)], fm, 16, (X, Y, Z + .15)); fo.visible_shadow = False; l = punkt((X - .1, Y - .1, Z + .7), 6500, GELB, .3)
    hint = licht((-1, 34, 28), (0, -4, 6), 7000, MOND, 5); gr = [licht((x, y, 1.6), (x, y - 6, 6), 0., GIFT, 5) for x, y in ((-3, 8), (3, -4), (-2, -15))]
    ne = schleier([(0, 30, 16, 60, 44, (.40, .56, .62), .08)] + [(0, y, 1.0 + 1.6 * i, 34, 12 + 2 * i, (.32, .62, .08), .13 - .008 * i) for i, y in enumerate((16, 8, 1, -6, -12.5, -18))])
    def f(t):
        g = z01(t, -.6, 2.2); aus = z01(t, 1.78, 2.14); wehen(ne[:1], t, (1.2,), (1.2,))
        for i, ((s_, ve, o), y) in enumerate(zip(ne[1:], (16, 8, 1, -6, -12.5, -18))): a = weich((g * 1.55 - i * .17) / .5); s_.default_value = .50 * a * (1 - .07 * i); ve[0].default_value = (-1) ** i * 1.1 * t; ve[1].default_value = .6 * t; o.location.y = y - 3.2 * t * .8; o.location.z = -2.6 + 3.6 * a + .5 * i
        for q, li in enumerate(gr): li.data.energy = 1500 * weich((g * 1.5 - .22 * q) / .6)
        fl = 1 + .03 * math.sin(t * 6); l.data.energy = 6500 * fl * (1 - aus) + 1; fw.default_value = 60. * (1 - aus) + .01; fo.scale = (1 - .6 * aus, 1 - .6 * aus, (1 + .05 * math.sin(t * 5)) * (1 - .75 * aus)); kam(k, np.array([-3.4 + .5 * t, -29.0 + .9 * t, 3.4 + .25 * t]) + wackel(t, .04), (1.6, 0, 7.2), 27, hoch=.05)
    return f
# ---- Krankenzimmer: Bett, Decke, ein Kranker mit Schattengesicht, eine Kerze
from decke import *
def zimmer():       # schlicht: Dielen, eine Putzwand, Balken
    dielen(-26, 26, -30, 12, 2.2, holz((.030, .018, .011), (.065, .040, .024), .6, .05, 1, 'diele')); w = kalk('zimmer', (.16, .115, .070), (.22, .165, .105), (.11, .075, .05)); netz('wand', [(-40, 7.5, 0), (40, 7.5, 0), (40, 7.5, 40), (-40, 7.5, 40)], [(0, 1, 2, 3)], w, False); ba = holz((.022, .014, .009), (.050, .032, .020), .65, .05, 1, 'balken'); [quader((x, -10, 29), (2.0, 40, 2.2), ba, .12) for x in range(-24, 28, 8)]; netz('decke_', [(-40, 8, 30), (40, 8, 30), (40, -40, 30), (-40, -40, 30)], [(0, 1, 2, 3)], w, False); return ba
def kerze(p, h=1.7):       # gibt (Licht, Flamme)
    x, y, z = p; dreh('wachs', [(.0001, 0), (.24, 0), (.22, h * .9), (.17, h), (.0001, h - .05)], mat('wachs', Base_Color=(.62, .52, .34, 1), Roughness=.45, Subsurface_Weight=.6, Subsurface_Scale=.15), 24, p); dreh('teller', [(.0001, -.02), (.62, -.02), (.72, .12), (.68, .14), (.0001, .02)], metall((.30, .22, .12), .4, name='teller'), 32, p); m, w = licht_stoff('flamme', (1, .55, .16), 34.); fo = dreh('flamme', [(.0001, 0), (.055, .06), (.075, .16), (.045, .34), (.0001, .52)], m, 16, (x, y, z + h + .04)); fo.visible_shadow = False; l = punkt((x, y, z + h + .35), 900, (1, .58, .26), .12); return l, fo
def flackern(l, fo, t, w=900.): f = 1 + .025 * math.sin(t * 5.1) + .015 * math.sin(t * 8.3 + 1); l.data.energy = w * f; fo.scale = (1, 1, .97 + .06 * math.sin(t * 5.1)); fo.rotation_euler = (.05 * math.sin(t * 3.1), .06 * math.sin(t * 2.3 + 1), 0)
# ---- 5: Blick des Kranken: der Schnabel beugt sich über uns
def atmen(b, p):
    s = bereit(b, p, bel=.9); himmel(.04, 'interior'); zimmer(); d = Doktor('bett'); k = kamera((4, -8, 8), (1, -3, 15), 35, 2.8); l, fo = kerze((-3.8, -10.0, 9.2)); hint = licht((-7, 6, 25), (1, -3, 15), 2600, MOND, 3); fl = licht((8, -12, 12), (1.5, -4, 14.6), 420, (1, .72, .44), 3); gr = licht((2, -9, 6), (1.5, -4, 14), 90, GIFT, 2)
    def f(t):
        d.bild(t * FPS); flackern(l, fo, t, 1300); q = d.kopf(); u = t / 2.25; sp = d.welt('head', d.m.X[-1]); kam(k, np.array([3.3 - .3 * u, -8.0 + .2 * u, 8.3 + .4 * u]) + wackel(t, .045), q * .6 + sp * .4 + [-.10, 0, .10], 26 + 3 * u, hoch=.10)
    return f
# ---- 6: Anfassen? Lieber nicht. Der Stock stupst; am Bettpfosten sitzt die Ratte
def stock(b, p):
    s = bereit(b, p, bel=.9); himmel(.05, 'interior'); ba = zimmer(); d = Doktor('bett'); be = Bett(ba, d.k); l, fo = kerze((-9.6, -5.2, 9.0)); quader((-9.6, -5.2, 4.4), (3.0, 3.0, 8.8), ba, .1); R = Ratte(16000); k = kamera((0, -30, 14), (0, -4, 11), 35, 3.5); hint = licht((12, 4, 26), (0, -2, 13), 3200, MOND, 3); vorn = licht((-7, -24, 22), (0, -6, 9), 4200, (1, .76, .50), 4); wa = licht((9, -20, 9), (0, -8, 8), 700, (.8, .7, .5), 4)
    def f(t):
        d.bild((t + BETT_AB) * FPS); flackern(l, fo, t, 1500); an = max(max(0., 1 - abs(t + BETT_AB - a) / .16) ** 1.5 for a in STUPS); be.stelle(t, d.spitze, an, t - (STUPS[0] - BETT_AB)); R.stelle(t, be.pfosten, 38, 0., (6, 8 * math.sin(t * 1.3), 0))
        if t < 35.5 / FPS: u = t / 1.5; kam(k, np.array([-4.2 + .5 * u, -19.5 + .8 * u, 13.4]) + wackel(t, .035), (1.75, -6.2, 10.3), 24.5 + 2.0 * u, hoch=.07)
        else: u = (t - 1.5) / 1.5; kam(k, np.array([-9.6 + 1.6 * u, -28.5 + 1.2 * u, 16.4 - .5 * u]) + wackel(t, .05), (.55, -5.6, 10.0), 34 + 1.2 * u, hoch=.14)
    return f
# ---- 7: Er übersieht den wahren Täter: die Ratte sitzt vor seinen Füßen, ihr Schatten wird zum Tod
def ratte(b, p):
    s = bereit(b, p, bel=.9); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-30, 30); drehen_setzen(v, 0, (0, 8.5, 0)); d = Doktor('geht'); R = Ratte(60000); T_ = tod(); k = kamera((8, -9, 1), (0, -9, 1), 30, 2.8); RO = np.array([1.2, -9.2, 0.])
    kalt = licht((3, 14, 26), (-2, -8, 4), 9000, MOND, 4); warm = licht((9, -17, 7), (0, -9, 2), 1700, GELB, 2.5); wand = spot((19, -14.0, 1.5), (-WL, -7.4, 6.5), 90000, (1, .62, .34), 40, .10, .8); nur_in(wand, [T_], (kalt, warm)); ohne_licht(wand, d.obj + R.obj); bc = wand.light_linking.blocker_collection; [bc.objects.link(o) for o in R.obj + d.obj]; gr = licht((3, -5, 2.4), (1, -9, .6), 60, GIFT, 1.5)
    ne = schleier([(0, 0, 0, 50, 24, (.34, .50, .42), .11)]); ne[0][2].rotation_euler = (math.pi / 2, 0, math.pi / 2); ne[0][2].location = (-8.6, -8, 8)
    def f(t):
        d.bild((t + .10) * FPS); [setattr(o, 'location', (-3.4, 0, 0)) for o in d.obj if o.parent is None]; d.e.location = d.e.location + Vector((-3.4, 0, 0)); wehen(ne, t, (.30,), (1.2,)); a = z01(t, .75, 1.25); g = z01(t, 1.95, 2.95); RO[2] = BO_.setdefault('z', None) if BO_.get('z') is not None else BO_.update(z=pfoten(RO[0], RO[1], 118)) or BO_['z']; R.stelle(t, RO, 118, 0., (-10 * a + 2, -34 * (1 - a) + 26 * a, 4 * a)); L = np.array(wand.location); W_ = np.array([-WL, -6.2, .2]); u = .62; q = L + (W_ - L) * u; T_.location = tuple(q); hoe = (1.6 + 10.6 * g) * u; T_.scale = (hoe, 1, hoe); T_.rotation_euler = (0, 0, math.pi / 2 + .12); T_.hide_render = g <= .01; T_.location.z = .2 * u + 1.5 * (1 - u) - .15
        zo = weich((t - 3.30) / .40) ** 2; kp = R.kopfort; kam(k, np.array([8.2 - .9 * t / 3.7, -10.4 + .4 * t / 3.7, 1.15]) * (1 - zo) + (RO + [3.1, .2, 1.1]) * zo + wackel(t, .025), np.array([-3.0, -8.6 - .1 * t, 3.3 + .8 * g]) * (1 - zo) + (RO + [0, .42, .52]) * zo, 27 + 17 * zo, fokus=7. * (1 - zo) + 3.0 * zo, hoch=.215 * (1 - zo) + .10 * zo)
    return f
# ---- 8: Tief im Fell sitzt der Floh
def floh(b, p):
    s = bereit(b, p, bel=.8); himmel(.10, 'interior'); r = np.random.default_rng(4); F = Floh(); h0 = -boden_floh(F); hs = mat('haut', Base_Color=(.20, .105, .080, 1), Roughness=.6, Subsurface_Weight=.4, Subsurface_Scale=.1); xs = np.linspace(-7, 7, 60); H = lambda x, y: .10 * np.sin(x * .8 + 1) * np.cos(y * .7) - .012 * (x * x + y * y); V = [(x, y, H(x, y)) for x in xs for y in xs]; o = netz('haut', V, [[i * 60 + j, (i + 1) * 60 + j, (i + 1) * 60 + j + 1, i * 60 + j + 1] for i in range(59) for j in range(59)], hs)
    n = 2600; q = r.uniform(-6.5, 6.5, (n, 2)); weg = (np.abs(q[:, 0] - .05 * np.sin(q[:, 1])) < .34) & (q[:, 1] < 1.6) & (q[:, 1] > -2.2); q = q[~weg]; n = len(q); vor = (q[:, 0] < -.30) & (q[:, 1] < 1.0); L = np.where(vor, r.uniform(.12, .34, n), r.uniform(1.6, 2.7, n));       # zur Kamera hin nur Stoppeln, sonst verdecken Haare den Floh
    u = np.linspace(0, 1, 9); ri = np.stack([r.normal(.10, .12, n), r.normal(.62, .14, n), np.full(n, 1.)], 1); S = np.stack([q[:, 0], q[:, 1], H(q[:, 0], q[:, 1]) - .05], 1)[:, None] + (L[:, None] * u)[..., None] * ri[:, None] + np.stack([0 * u, .55 * u ** 2, -.42 * u ** 2], 1)[None] * L[:, None, None]; ho = haare('fell', S, haarfarbe((.030, .017, .009), .42), .040, .3); k = kamera((-4, -2, 1), (0, 0, .5), 60, 5.)
    licht((-6, -5, 7), (0, 0, .6), 700, (1, .80, .56), 1.6); licht((5, 6, 5), (0, 0, .6), 330, (.45, .66, 1), 2); netz('hg', [(-30, 14, -25), (90, 14, -25), (90, 14, 40), (-30, 14, 40)], [(0, 1, 2, 3)], mat('hg', Base_Color=(.05, .032, .02, 1), Roughness=1., Emission_Color=(.030, .017, .010, 1), Emission_Strength=.8), False); licht((-3, 3, 1.4), (0, 0, .4), 60, GIFT, 1.)
    def f(t):
        y = 1.15 - .95 * z01(t, .05, 1.10); A = np.array(Matrix.Rotation(.06 * math.sin(t * 9), 3, 'Z')); st = z01(t, 1.45, 1.6); F.stelle(t * 1.5, A, (.05 * math.sin(y), y, H(0, y) + h0 + .02 - .05 * st), 0., 1. - .8 * z01(t, 1.0, 1.2)); bi = np.exp(-((S[..., 1] - y) / 1.0) ** 2 - (S[..., 0] / .75) ** 2) * u[None]; Q = S.copy(); Q[..., 0] += np.sign(S[..., 0]) * .22 * bi + .035 * np.sin(t * 2.2 + S[..., 1]) * u; ho.data.points.foreach_set('position', Q.astype(np.float32).ravel()); ho.data.update_tag(); w = t / 1.75; kam(k, np.array([-3.9 + .7 * w, -2.5 + .5 * w, 1.25 - .15 * w]) + wackel(t, .02), (0, .30 - .15 * w, .42), 46 + 6 * w, fokus=None, hoch=.08)
    return f
# ---- 9: 1898 sieht man ihn unter dem Mikroskop
def spaeter(b, p):
    s = bereit(b, p, bel=.9); himmel(.08, 'interior'); me = metall((.62, .40, .14), .20, name='messing'); sw_ = metall((.030, .028, .026), .35, .8, 'schwarz'); gl = klarglas(); ho = holz((.050, .024, .012), (.12, .062, .032), .35, .3, 0, 'tisch'); quader((0, 0, -.3), (60, 40, .6), ho, .05); netz('wand', [(-60, 16, -5), (60, 16, -5), (60, 16, 50), (-60, 16, 50)], [(0, 1, 2, 3)], kalk('w', (.035, .045, .038), (.055, .068, .056), (.03, .035, .03)), False)
    quader((0, .9, .22), (1.7, 2.7, .42), sw_, .10); quader((0, 1.75, 1.7), (.42, .42, 2.7), sw_, .08); T = (0, .15); quader((T[0], T[1] + .45, 1.50), (1.6, 1.8, .11), sw_, .04); dreh('tubus', [(.0001, 2.02), (.10, 2.02), (.13, 2.10), (.13, 2.42), (.20, 2.46), (.20, 2.62), (.28, 2.66), (.28, 2.78), (.245, 2.80), (.245, 4.05), (.30, 4.07), (.30, 4.20), (.22, 4.24), (.22, 4.75), (.29, 4.78), (.31, 4.95), (.22, 5.0), (.0001, 4.99)], me, 48, (*T, 0)); quader((T[0], 1.0, 3.35), (.34, 1.3, .30), me, .06); quader((0, 1.55, 3.0), (.30, .30, 1.3), me, .05)
    for x in (-.36, .36): o = dreh('trieb', [(.0001, -.10), (.26, -.10), (.28, -.05), (.28, .05), (.26, .10), (.0001, .10)], me, 40, (x, 1.45, 3.1)); o.rotation_euler = (0, math.pi / 2, 0)
    o = dreh('spiegel', [(.0001, 0), (.40, .02), (.44, .06), (.40, .09), (.0001, .05)], metall((.9, .9, .88), .04), 40, (T[0], T[1], .80)); o.rotation_euler = (.55, 0, 0); hz = quader((T[0], T[1], 1.585), (1.9, .62, .035), gl, .008); [quader((x, T[1] + .30, 1.63), (.10, .85, .03), me, .01) for x in (-.62, .62)]
    F = Floh(.17); h = -boden_floh(F) * .17; lm, lw = licht_stoff('licht', (1, .86, .55), 5.); o = dreh('kreis', [(.0001, 0), (.16, 0)], lm, 32, (T[0], T[1], 1.562)); lampe = punkt((-3.6, -1.2, 3.9), 170, (1, .62, .30), .3); licht((4, 6, 8), (0, 0, 2.5), 420, (.45, .66, 1), 2); licht((-1.6, -5, 5.5), (0, 0, 2.2), 120, (1, .86, .66), 2); un = spot((T[0], T[1], 1.0), (T[0], T[1], 3), 14, (1, .86, .55), 50, .05); k = kamera((0, -6, 4), (0, 0, 3), 50, 2.8)
    r = np.random.default_rng(3); quader((3.0, 1.2, .28), (2.2, 3.0, .5), mat('buch', Base_Color=(.09, .025, .018, 1), Roughness=.6), .04).rotation_euler = (0, 0, .3); quader((3.0, 1.2, .29), (2.1, 3.06, .40), mat('papier', Base_Color=(.42, .36, .25, 1), Roughness=.9), .01).rotation_euler = (0, 0, .3)
    def f(t):
        u = weich(t / 2.15); F.stelle(t, np.array(Matrix.Rotation(-.9, 3, 'Z')), (T[0], T[1], 1.604 + h), 0., .55); a = np.array([-1.9, -5.4, 5.6]); e = np.array([-.55, -1.20, 1.98]); kam(k, a * (1 - u) + e * u + np.array([.9, .4, 0]) * math.sin(math.pi * u) + wackel(t, .012), np.array([0, .3, 3.7]) * (1 - u) + np.array([T[0] + .02, T[1], 1.70]) * u, 40 + 12 * u, hoch=.07)
    return f
# ---- 9b: Und das Verrückte: der glänzende Mantel schwingt vorbei
def mantel(b, p):
    s = bereit(b, p, bel=.9); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-34, 34); drehen_setzen(v, 0, (0, -2, 0)); d = Doktor('geht'); k = kamera((9, -9, 5), (0, -9, 6), 34, 2.4); hint = licht((-7, 9, 20), (0, -11, 7), 9000, MOND, 3); warm = licht((8, -22, 12), (0, -10, 7), 2600, GELB, 2.2); gr = licht((5, -6, 1.5), (0, -11, 5), 80, GIFT, 2); ne = schleier([(0, 10, 10, 50, 30, (.44, .58, .50), .10)])
    def f(t):
        d.bild((t + 1.5) * FPS); wehen(ne, t, (.7,), (1.2,)); y = -float(d.D.mi[d.k.nr['root']][2, 3]); u = t / 1.2; kam(k, np.array([7.3 - .3 * u, y - 8.6, 3.0 + .9 * u]) + wackel(t, .03), (-.2, y + .2, 5.0 + 1.5 * u), 34 + 2 * u, hoch=.03)
    return f
# ---- 10: Der Mantel ist voller Wachs, der Floh rutscht ab
def wachs(b, p):
    s = bereit(b, p, bel=.85); himmel(.12, 'interior'); n1, n2 = 260, 340; x = np.linspace(-5, 5, n1); z = np.linspace(-7, 7, n2); X, Z_ = np.meshgrid(x, z, indexing='ij'); Hf = lambda x, z: .55 * np.sin(x * 1.05 + .28 * np.sin(z * .45)) + .16 * np.sin(x * 2.3 + z * .22 + 1) + .05 * np.sin(x * .8 + z * 1.1); Y = -Hf(X, Z_); V = np.stack([X, Y, Z_], -1).reshape(-1, 3); m = mat('wachstuch', Roughness=.46, Coat_Weight=.75, Coat_Roughness=.16, Specular_IOR_Level=.5); n = N(m); co = n('NewGeometry').outputs[0]; sx = n('SeparateXYZ', co); w1, w2 = [n.rechne('SINE', n.rechne('MULTIPLY', q, 90.)) for q in (sx.outputs[0], sx.outputs[2])]; ge = n.rechne('MULTIPLY', w1, w2); fl = n('TexNoise', co, Scale=1.1, Detail=6., Roughness=.6); wa = n.rampe(fl, (.44, (0, 0, 0)), (.60, (1, 1, 1))); f_ = n.misch(wa, (.012, .011, .010), (.040, .034, .024)); n.v(f_, n.b.inputs['Base Color']); fa = n.rechne('MULTIPLY', n.rechne('SUBTRACT', 1., n.rechne('MULTIPLY', wa, .85)), fern(n, .10, 3., 8.)); b1 = n('Bump', Distance=.018); n.v(n.rechne('MULTIPLY', fa, .22), b1.inputs['Strength']); n.v(ge, b1.inputs['Height']); b2 = n('Bump', Strength=.45, Distance=.05); n.v(fl, b2.inputs['Height']); n.v(b1.outputs[0], b2.inputs['Normal']); n.v(b2.outputs[0], n.b.inputs['Normal']); n.v(n.rampe(wa, (0., (.60,) * 3), (1., (.26,) * 3)), n.b.inputs['Roughness'])
    i, j = np.meshgrid(np.arange(n1 - 1), np.arange(n2 - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); netz_np('tuch', V, np.stack([i * n2 + j, (i + 1) * n2 + j, (i + 1) * n2 + j + 1, i * n2 + j + 1], 1), m); wm = mat('wachstropfen', Base_Color=(.42, .32, .15, 1), Roughness=.22, Subsurface_Weight=.7, Subsurface_Scale=.25, Coat_Weight=.6); r = np.random.default_rng(9)
    for a, c, l in ((-1.75, 1.9, 1.5), (-.25, 3.2, 2.1), (1.25, 2.3, 1.2), (2.15, .4, 1.6), (-2.6, -.9, 1.3), (.75, -2.4, 1.1), (3.1, 3.0, 1.9), (-1.0, -3.6, 1.4)):       # Wachsnasen, die heruntergelaufen sind
        zz_ = np.linspace(c + l, c, 26); u = np.linspace(0, 1, 26); xx = a + .06 * np.sin(zz_ * 2 + a * 5); P = np.stack([xx, -Hf(xx, zz_) - .01, zz_], 1); ra = np.interp(u, (0, .1, .55, .82, .94, 1), (.02, .075, .06, .13, .115, .01)) * 1.15; v = rohrnetz(P, ra, 14); o = netz('nase', v, rohrflaechen(26, 14), wm); sub(o, 1)
    F = Floh(.95); h = -boden_floh(F) * .95; k = kamera((0, -8, 0), (0, 0, 0), 50, 4.); licht((-6, -7, 6), (0, 0, 0), 900, (1, .82, .60), 1.4); licht((7, -3, 5), (0, 0, 0), 1100, (.50, .70, 1), 1.6); licht((0, -6, -7), (0, 0, -1), 160, GIFT, 2)
    def lage_(px, pz, kopfab=0.):       # Floh sitzt auf dem Tuch: Achsen aus der Fläche
        e = .06; no = ein(np.array([-(Hf(px + e, pz) - Hf(px - e, pz)) / (2 * e), -1., -(Hf(px, pz + e) - Hf(px, pz - e)) / (2 * e)])); vo = ein(np.array([math.sin(kopfab), 0, math.cos(kopfab)]) - no * (np.array([math.sin(kopfab), 0, math.cos(kopfab)]) @ no)); return np.stack([np.cross(-vo, no), -vo, no], 1), np.array([px, -Hf(px, pz), pz]) + no * (h + .015)
    LAND, AB = 1.70, 2.22
    def f(t):
        rt = max(0, t - AB); px, pz = .42, .62 - (.18 * rt + 1.9 * rt ** 2.1) - .0; A, o = lage_(px, pz, .25 + .5 * z01(t, AB, 3.25)); st, za = 0., 0.
        if t < LAND: u = np.clip((t - LAND + .42) / .42, 0, 1); o0 = np.array([4.8, -4.4, -1.6]); o = o0 * (1 - u) + o * u + np.array([0, -1.2, 2.6]) * 4 * u * (1 - u) * .5; Q = np.array(Matrix.Rotation(1.2 * (1 - u), 3, 'X')); A = Q @ A; st = 1 - .9 * weich((u - .75) / .25); F_an = u > 0
        else: F_an = True; za = 1.6 * z01(t, AB - .25, AB + .1); st = .25 * math.exp(-(t - LAND) * 9) * math.cos((t - LAND) * 30)
        [setattr(q, 'hide_render', not F_an) for q in F.obj]; F.stelle(t * 2.4, A, o, st, za); u = weich((t + .1) / 1.8); w = z01(t, AB + .1, 3.3); kam(k, np.array([-2.6 + 2.2 * u, -8.2 + 1.2 * u, 2.9 - 1.9 * u - .75 * w]) + wackel(t, .02), (-.9 + 1.2 * u, -.2, 2.2 - 1.6 * u - .9 * w), 42 + 4 * u, hoch=.08)
    return f
# ---- 11: Er geht davon. Hinter ihm die Ratte, an der Wand läuft der Tod mit
def geht(b, p):
    s = bereit(b, p, bel=1.0); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-60, 34); drehen_setzen(v, 0, (0, -26, 0)); d = Doktor('geht'); R = Ratte(24000); T_ = tod(); k = kamera((0, 12, 6), (0, -20, 9), 34, 2.8); hint = licht((2, -52, 30), (0, -14, 9), 26000, MOND, 5); la = handlampe((5.4, -34, 17.5), 4200, GELB); vorn = licht((-3, 16, 16), (0, -10, 7), 3000, (.62, .74, .95), 5); rl = punkt((0, 0, 3), 420, (1, .74, .48), .5); wand = spot((22, 4, 7.5), (-WL, -14, 9), 300000, (1, .62, .34), 62, .10, .8); nur_in(wand, [T_], (hint, la, vorn, rl)); ohne_licht(wand, d.obj + R.obj)       # in diesem Licht steht nur der Tod
    ne = schleier([(0, -48, 17, 60, 46, (.46, .60, .66), .08), (0, -34, 9, 50, 26, (.44, .58, .46), .11), (0, -22, 4, 46, 12, (.42, .56, .48), .13)])
    zu = orte_echt.zz.bit_generator.state; v = set(bpy.data.objects); pflaster(-WL - .5, WR + .5, 34.76, 52); drehen_setzen(v, 0, (0, -26, 0)); orte_echt.zz.bit_generator.state = zu       # Anbau: am Anfang sah man sonst den Rand des Pflasters
    for o in set(bpy.data.objects) - v:
        if o.name.startswith('wasser'): o.location.y -= .76; o.location.z -= .002
    def f(t):
        d.bild((t + .35) * FPS); wehen(ne, t, (1.3, .7, .30), (1.2, -1.5, 1.8)); y = -float(d.D.mi[d.k.nr['root']][2, 3]); ry = y + 5.2; R.stelle(t, (1.1 + .25 * math.sin(t * 2), ry, .04), 4 * math.sin(t * 2.2), 1., gr=1.15); rl.location = (3.4, ry + 2.6, 3.6); a = z01(t, 1.45, 2.35); L = np.array(wand.location); W_ = np.array([-WL, ry - 13.5, .3]); u = .60; q = L + (W_ - L) * u; T_.location = tuple(q); hh = (1.2 + 12.6 * a) * u; T_.scale = (-hh * 1.65, 1, hh); T_.rotation_euler = (0, 0, math.pi / 2); T_.location.z = .3 * u + L[2] * (1 - u) - .2 - .6 * (1 - a) * 0; T_.hide_render = a <= .01
        u = t / 3.63; kam(k, np.array([3.6 - .6 * u, y + 19.5 + .8 * u, 4.6 + .5 * u]) + wackel(t, .05), (-2.6 - .4 * u, y - 3, 9.2), 30, hoch=.05)
    return f
# ---- 12: Die Tür geht auf. „Der Nächste, bitte.“
def bitte(b, p):
    s = bereit(b, p, bel=.95); himmel(.05, 'night'); v = set(bpy.data.objects); gasse_rom(-20, 46); drehen_setzen(v, 0, (0, 6, 0)); d = Doktor('bitte'); k = kamera((0, -18, 14), (0, 0, 14), 40, 2.8); ho = holz((.020, .013, .009), (.050, .032, .020), .6, .05, 2, 'blatt'); st = putz((.05, .045, .04), .9); T = bpy.data.objects.new('angel', None); s.collection.objects.link(T); T.location = (-4.2, -9.0, 0)
    for i in range(6): o = quader((.7 + i * 1.38, 0, 11), (1.34, .35, 23), ho, .05); o.parent = T
    ei = metall((.035, .032, .030), .5, .9, 'eisen')
    for z in (6, 17): o = quader((4.1, -.22, z), (8.0, .10, .8), ei, .03); o.parent = T
    [quader((x, -9.0, 12), (3.0, 1.6, 26), st, .1) for x in (-5.8, 5.8)]; quader((0, -9.0, 24.4), (14, 1.6, 3.0), st, .1); hint = licht((-2, 26, 30), (0, 0, 13), 20000, MOND, 5); la = handlampe((-6.6, 10, 17.5), 6000, GELB); warm = licht((4.5, -15.5, 12.5), (0, 0, 14), 1500, (1, .66, .36), 1.8); gr = licht((-4, -10, 6), (0, 0, 13), 240, GIFT, 2); ne = schleier([(0, 24, 16, 60, 44, (.46, .60, .66), .08), (0, 9, 9, 46, 24, (.44, .58, .46), .11)])
    def f(t):
        d.bild(t * FPS); wehen(ne, t, (1.4, .6), (1.2, -1.5)); T.rotation_euler = (0, 0, -math.radians(4 + 100 * z01(t, -.12, .55))); q = d.kopf(); u = t / 2.92; kam(k, np.array([.9 - .5 * u, -20.5 + 2.4 * u, 14.0 + .3 * u]) + wackel(t, .05), (q[0] * .5 + .25, q[1], 13.7 + .35 * u), 36 + 5 * u, hoch=.05)
    return f
DAU = {a: c - b_ for a, b_, c in json.load(open(HE + '/../ton/plan.json'))['schnitt']}
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state       # Zufall je Szene gleich, sonst flackert der Boden
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle') or w.startswith('halb'); ab_ = int(w[4:] or 0) if w.startswith('halb') else 10 ** 6; n_ = round(DAU[n] * FPS); L = [i for i in range(n_ + (ab_ < 10 ** 6)) if i <= ab_ or (i - ab_) % 2 == 0] if alle else [int(round(float(x) * FPS)) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png')]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        orte_echt.zz.bit_generator.state = ZZ0; f = globals()[n](b, p)
        for i in L:
            if alle:
                try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            t0 = time.time(); bpy.context.scene.cycles.seed = i + 1; f(i / FPS); bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
