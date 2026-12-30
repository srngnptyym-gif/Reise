# Gebaute Orte, hell und bunt: Marktplatz mit Fachwerkhäusern (Tag oder Abend) und Stube (Henker, Bäcker). Alle Häuser eines Platzes liegen in wenigen Netzen, damit das Rechnen schnell bleibt.
from figuren import *; from orte_echt import *; import orte_echt
FACH = (.050, .020, .010); HAUS = dict(ocker=(.78, .43, .10), lachs=(.72, .30, .19), creme=(.80, .66, .42), petrol=(.11, .36, .34), blau=(.24, .42, .56), oliv=(.42, .44, .16)); LADEN = dict(gruen=(.030, .16, .075), blau=(.035, .10, .24), braun=(.14, .060, .022), petrol=(.02, .15, .15))
def glatt(name, c, rau=.85, fleck=.16, gr=.35, glanz=.25):       # ruhige Farbe mit leichten Flecken
    m = mat(name, Roughness=rau, Specular_IOR_Level=glanz); n = N(m); a = n('TexNoise', n('NewGeometry').outputs[0], Scale=gr, Detail=4., Roughness=.6); n.v(n.misch(n.rampe(a, (.32, (0, 0, 0)), (.70, (1, 1, 1))), tuple(x * (1 - fleck) for x in c), tuple(min(1, x * (1 + fleck)) for x in c)), n.b.inputs['Base Color']); return m
class Bau:       # sammelt Kästen und Flächen je Material; T setzt örtliche Koordinaten (u = entlang der Front, n = nach vorn, z hoch) in die Welt um
    def __init__(s): s.D = {}; s.lage(0, 0, 0)
    def lage(s, x, y, grad): a = math.radians(grad); s.T = lambda p: np.stack([x + p[..., 0] * math.cos(a) + p[..., 1] * math.sin(a), y + p[..., 0] * math.sin(a) - p[..., 1] * math.cos(a), p[..., 2]], -1); return s
    def netz(s, m, P, F): V, G, k = s.D.setdefault(m, ([], [], [0])); V.append(s.T(np.asarray(P, float))); G += [[i + k[0] for i in f] for f in F]; k[0] += len(P)
    def box(s, m, c, g, w=0., kipp=0.):       # w: Drehung in der Wandebene (Grad), kipp: Neigung nach vorn
        s.nr = getattr(s, 'nr', 0) + 1; j = (s.nr * 7 % 23) / 23; c = (c[0], c[1] + .05 * j, c[2]); g = (g[0] + .04 * (s.nr * 5 % 17) / 17, g[1], g[2] + .04 * (s.nr * 3 % 19) / 19)       # nie zwei Flächen genau aufeinander, sonst werden sie schwarz
        q = np.array([[a, b, d] for a in (-.5, .5) for b in (-.5, .5) for d in (-.5, .5)]) * np.asarray(g, float); a, k = math.radians(w), math.radians(kipp); q = np.stack([q[:, 0], q[:, 1] * math.cos(k) + q[:, 2] * math.sin(k), -q[:, 1] * math.sin(k) + q[:, 2] * math.cos(k)], 1); q = np.stack([q[:, 0] * math.cos(a) - q[:, 2] * math.sin(a), q[:, 1], q[:, 0] * math.sin(a) + q[:, 2] * math.cos(a)], 1); s.netz(m, q + np.asarray(c, float), [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    def fertig(s, M, rund=.12):
        O = []
        for m, (V, F, _) in s.D.items(): o = netz(m if isinstance(m, str) else 'b', np.concatenate(V), F, M[m], False); bm = o.data; q = o.modifiers.new('r', 'BEVEL'); q.width = rund; q.segments = 1; q.limit_method = 'ANGLE'; O.append(o)
        bpy.context.view_layer.update()
        for o in O:       # Flächen einheitlich nach außen
            bpy.context.view_layer.objects.active = o; import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
        return O
def fensterchen(B_, u, n, z, b, h, laden, licht=False):       # Rahmen, Sprossen, Glas, Läden, Bank
    B_.box('glut' if licht else 'glas', (u, n + .05, z + h / 2), (b, .3, h)); r = .75
    for q in (-1, 1): B_.box('rahmen', (u + q * (b / 2 + r / 2 - .1), n + .35, z + h / 2), (r, .8, h + 2 * r)); B_.box('rahmen', (u, n + .35, z + h / 2 + q * (h / 2 + r / 2 - .1)), (b, .8, r))
    B_.box('rahmen', (u, n + .28, z + h / 2), (.4, .4, h)); [B_.box('rahmen', (u, n + .28, z + h * q), (b, .4, .3)) for q in (.33, .66)]
    B_.box('rahmen', (u, n + .8, z - .9), (b + 2.6, 1.7, .55))
    if laden:
        for q in (-1, 1): B_.box(laden, (u + q * (b * .75 + 1.15), n + .45, z + h / 2), (b * .5, .45, h + .6)); [B_.box(laden + '_d', (u + q * (b * .75 + 1.15), n + .75, z + h * w), (b * .5 - .5, .2, .7)) for w in (.18, .82)]
def haus(B_, x, y, grad, b, farbe, laden, stock=2, h0=25., h1=23., giebel=True, saat=0, tuer=None, tief=30., licht=0.):       # Fachwerkhaus, Front zeigt nach vorn (grad 0 = nach -y)
    B_.lage(x, y, grad); r = np.random.default_rng(saat); vor = 0.; B_.box('sockelputz', (0, -tief / 2, h0 / 2), (b, tief, h0)); B_.box('stein', (0, .25, 2.2), (b + .5, .9, 4.4)); [B_.box('stein', (q * (b / 2 - 1), .3, h0 / 2), (2.4, .9, h0)) for q in (-1, 1)]
    if tuer is None: tuer = r.choice([-1, 0, 1]) * b * .27
    B_.box(laden, (tuer, .2, 9.2), (8.4, .7, 18.4)); [B_.box(laden + '_d', (tuer + w, .62, 9.2), (.25, .2, 17.6)) for w in (-2.1, 0, 2.1)]; [B_.box('stein', (tuer + q * 5.1, .5, 9.6), (1.9, 1.5, 19.2)) for q in (-1, 1)]; B_.box('stein', (tuer, .5, 20.0), (12.6, 1.7, 2.3)); B_.box('stein', (tuer, 1.6, .5), (11, 3.4, 1.0)); B_.box('eisen', (tuer + 2.9, .85, 9.0), (.35, .6, 1.5)); [B_.box('eisen', (tuer - 1.2, .65, z), (5.6, .25, .6)) for z in (4, 14.5)]
    for u in np.linspace(-b / 2 + 7.5, b / 2 - 7.5, max(2, int(b // 14))):
        if abs(u - tuer) > 11: fensterchen(B_, u, .1, 9.5, 5.4, 8.0, None, r.random() < licht)
    z = h0
    for e in range(stock):
        vor += 1.3; B_.box(farbe, (0, vor - tief / 2, z + h1 / 2), (b + .4, tief, h1)); [B_.box('fach', (u, vor - .5, z - .9), (1.3, 2.6, 1.3)) for u in np.linspace(-b / 2 + 1, b / 2 - 1, int(b // 6))]; nf = max(3, int(round(b / 11.5))); X = np.linspace(-b / 2 + .8, b / 2 - .8, nf + 1); B_.box('fach', (0, vor + .25, z + .85), (b + 1.2, .9, 1.7)); B_.box('fach', (0, vor + .25, z + h1 - .7), (b + 1.2, .9, 1.4)); B_.box('fach', (0, vor + .2, z + 8.1), (b, .7, 1.0))
        for u in X: B_.box('fach', (u, vor + .22, z + h1 / 2), (1.35, .8, h1))
        fe = [i for i in range(nf) if (i + e + saat) % 2 == 0] or [0]
        for i in range(nf):
            m = (X[i] + X[i + 1]) / 2; w = X[i + 1] - X[i]
            if i in fe: fensterchen(B_, m, vor + .05, z + 9.6, min(5.6, w * .45), 9.4, laden if w > 12.5 else None, r.random() < licht)
            else:
                hh = h1 - 10; [B_.box('fach', (m, vor + .16, z + 8.6 + hh / 2), (1.0, .6, math.hypot(w - 1.2, hh) - .6), q * math.degrees(math.atan2(w - 1.2, hh))) for q in ((-1, 1) if (i + saat) % 3 else (1,))]
            [B_.box('fach', (m + q * w * .25, vor + .14, z + 4.8), (.85, .55, 7.6), q * 28) for q in (-1, 1)] if (i + e) % 2 else None
        z += h1
    b2 = b + 2.2
    if giebel:
        hg = b2 * .56; P = [(-b2 / 2, vor, z), (b2 / 2, vor, z), (0, vor, z + hg), (-b2 / 2, vor - tief, z), (b2 / 2, vor - tief, z), (0, vor - tief, z + hg)]; B_.netz(farbe, P, [(0, 1, 2), (4, 3, 5), (0, 3, 4, 1)]); L = math.hypot(b2 / 2, hg); w = math.degrees(math.atan2(hg, b2 / 2))
        for q in (-1, 1):
            B_.box('fach', (q * b2 / 4, vor + .3, z + hg / 2 - .4), (L, .9, 1.5), -q * w); k = 13
            for j in range(k): f = (j + .5) / k; B_.box('ziegel' if (j + saat) % 2 else 'ziegel2', (q * (b2 / 2 + 1.6) * (1 - f) + q * .25, vor - tief / 2 + .9, z - 1.0 + (hg + 1.6) * f + 1.0), (L / k * 1.35, tief + 3.6, .7), -q * (w - 6))
        for u in np.linspace(-b2 / 2, b2 / 2, 7)[1:-1]: hh = hg * (1 - abs(u) / (b2 / 2)); B_.box('fach', (u, vor + .2, z + hh / 2), (1.1, .7, hh))
        B_.box('fach', (0, vor + .25, z + hg * .46), (b2 * .52, .8, 1.1)); fensterchen(B_, 0, vor + .1, z + hg * .10, 4.6, hg * .28, None, r.random() < licht)
    else:
        hd = 24.; L = math.hypot(tief / 2 + 2, hd); w = math.degrees(math.atan2(tief / 2 + 2, hd)); k = 12
        for q in (1, -1): [B_.box('ziegel' if (j + saat) % 2 else 'ziegel2', (0, vor - tief / 2 + q * (tief / 2 + 2.4) * (1 - (j + .5) / k), z - .4 + hd * (j + .5) / k), (b2 + 2, .7, L / k * 1.35), 0, -q * (w - 5)) for j in range(k)]
        [B_.netz(farbe, [(q * b / 2, vor, z), (q * b / 2, vor - tief, z), (q * b / 2, vor - tief / 2, z + hd - 1)], [(0, 1, 2)]) for q in (-1, 1)]
        for u in ((-b * .24, b * .24) if b > 40 else (0,)): B_.box(farbe, (u, vor - 5.5, z + 7.4), (8.6, 7, 9.5)); fensterchen(B_, u, vor - 2.0, z + 4.4, 4.4, 5.6, None, r.random() < licht); [B_.box('ziegel', (u + q * 2.6, vor - 5.6, z + 13.9), (6.6, 9.4, .7), -q * 32) for q in (-1, 1)]
def hausstoffe(farben=HAUS, licht=1.):
    M = {k: glatt('p_' + k, c) for k, c in farben.items()}; M.update({k + '_l': glatt('l_' + k, c, .6) for k, c in LADEN.items()}); M.update({k + '_l_d': glatt('ld_' + k, tuple(x * .55 for x in c), .6) for k, c in LADEN.items()})
    M.update(fach=glatt('fachwerk', FACH, .75, .3), rahmen=glatt('rahmen', (.70, .60, .44), .6, .08), stein=glatt('steinquader', (.40, .34, .26), .9, .2), sockelputz=glatt('sockelputz', (.50, .37, .23), .9, .14), ziegel=glatt('ziegel', (.40, .125, .045), .8, .25, .5), ziegel2=glatt('ziegel2', (.31, .085, .032), .8, .25, .5), eisen=mat('eisen_', Base_Color=(.02, .02, .022, 1), Roughness=.4, Metallic=.6), glas=mat('glas_', Base_Color=(.030, .055, .080, 1), Roughness=.12, Specular_IOR_Level=.6)); M['glut'] = licht_stoff('fensterlicht', (1, .62, .24), 2.6 * licht)[0]; return M
def pflasterstoff(c1=(.30, .26, .21), c2=(.44, .39, .31), ring=(.56, .49, .37), mitte=(0, 0)):       # Kopfstein als Muster, helle Ringe um die Platzmitte
    m = mat('pflaster_', Roughness=.75, Specular_IOR_Level=.3); n = N(m); co = n('NewGeometry').outputs[0]; ab = n('Mapping', co, Location=(-mitte[0], -mitte[1], 0)); x = n('SeparateXYZ', ab.outputs[0]); r = n.rechne('SQRT', n.rechne('ADD', n.rechne('MULTIPLY', x.outputs[0], x.outputs[0]), n.rechne('MULTIPLY', x.outputs[1], x.outputs[1]))); vo = n('TexVoronoi', co, Scale=.50, Randomness=.42); vd = n.t.nodes.new('ShaderNodeTexVoronoi'); vd.feature = 'DISTANCE_TO_EDGE'; vd.inputs['Scale'].default_value = .50; vd.inputs['Randomness'].default_value = .42; n.t.links.new(co, vd.inputs[0]); z = n('SeparateColor', vo.outputs[1]).outputs[0]; q = n.misch(z, c1, c2); w = n.rechne('FRACT', n.rechne('DIVIDE', r, 13.)); ri = n.rampe(w, (.80, (0, 0, 0)), (.82, (1, 1, 1)), (.98, (1, 1, 1)), (1., (0, 0, 0)), art='LINEAR'); q = n.misch(n.rechne('MULTIPLY', ri, .75), q, ring); fu = n.rampe(vd.outputs[0], (.03, (0, 0, 0)), (.11, (1, 1, 1))); q = n.misch(fu, (.12, .095, .07), q); n.v(q, n.b.inputs['Base Color']); b = n('Bump', Strength=.55, Distance=.30); n.v(n.rampe(vd.outputs[0], (.02, (0, 0, 0)), (.22, (1, 1, 1))), b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); return m
def himmelsbild(oben=(.10, .30, .66), unten=(.62, .78, .92), wolke=(1, 1, 1), st=1.0, amb=(.62, .74, 1.), ambst=.85, menge=.52):       # gemalter Himmel für die Kamera, ruhiges Umgebungslicht für alles andere
    w = bpy.context.scene.world; n = N.__new__(N); n.m, n.t, n.b = w, w.node_tree, None; bg = w.node_tree.nodes['Background']; d = n('TexCoord').outputs[0]; x = n('SeparateXYZ', d); q = n.misch(n.rampe(x.outputs[2], (.02, (0, 0, 0)), (.55, (1, 1, 1))), unten, oben); mp = n('Mapping', d, Scale=(1.6, 1.6, 4.2)); no = n('TexNoise', mp, Scale=1.7, Detail=6., Roughness=.55); q = n.misch(n.rampe(no, (menge, (0, 0, 0)), (menge + .14, (1, 1, 1))), q, wolke); lp = n('LightPath').outputs[0]; q = n.misch(lp, amb, q); n.v(q, bg.inputs[0]); n.v(n.rechne('ADD', ambst, n.rechne('MULTIPLY', lp, st - ambst)), bg.inputs[1])
def sonne(von, st=4.2, farbe=(1, .90, .74), winkel=1.6): l = bpy.data.lights.new('sonne', 'SUN'); l.energy = st; l.color = farbe; l.angle = math.radians(winkel); o = bpy.data.objects.new('sonne', l); bpy.context.scene.collection.objects.link(o); o.location = von; ziel_auf(o, (0, 0, 0)); return o
def rauf(L): return max(L, key=lambda o: len(o.data.vertices))
def fass(x, y, gr=1.): ho = glatt('fass', (.24, .115, .045), .6, .3, .9); ei = mat('reif', Base_Color=(.05, .05, .055, 1), Metallic=.8, Roughness=.4); dreh('fass', [(.0001, .3), (2.5 * gr, .3), (2.7 * gr, 0), (3.2 * gr, 3 * gr), (3.4 * gr, 4.7 * gr), (3.2 * gr, 6.4 * gr), (2.7 * gr, 9.4 * gr), (2.5 * gr, 9.1 * gr), (.0001, 9.1 * gr)], ho, 28, (x, y, 0)); [dreh('reif', [(r * gr, z * gr), ((r + .12) * gr, z * gr), ((r + .12) * gr, (z + .7) * gr), (r * gr, (z + .7) * gr)], ei, 28, (x, y, 0)) for r, z in ((3.02, 1.6), (3.02, 7.1))]
def stand(B_, x, y, grad, c='streif'):       # Marktstand mit gestreiftem Dach
    B_.lage(x, y, grad); [B_.box('fach', (u, n, 11), (.9, .9, 22)) for u in (-9, 9) for n in (0, -8)]; B_.box('holz', (0, -1, 8.6), (20, 8, .8)); B_.box('holz', (0, 2.6, 4.4), (19.6, .5, 8.2)); [B_.box('tuch1' if i % 2 else 'tuch2', (-9.9 + 2.2 * i, -2.5, 23), (2.2, 14.5, .35), 0, 20) for i in range(10)]; [B_.box('tuch1' if i % 2 else 'tuch2', (-9.9 + 2.2 * i, 4.35, 19.6), (2.2, .3, 2.6)) for i in range(10)]; r = np.random.default_rng(3); [B_.box('kiste', (u, -1, 10), (5.0, 6, 1.9)) for u in (-6.5, 0, 6.5)]
def markt(art='hof', saat=1, versatz=(0, 0, 0)):       # versatz: Platz verschieben und drehen, damit jede Szene einen anderen Hintergrund hat (die Sonne bleibt).
    vorher = set(bpy.data.objects); O_ = markt_(art, saat); neu = set(bpy.data.objects) - vorher - {O_['sonne']}; A = Matrix.Translation((versatz[0], versatz[1], 0)) @ Matrix.Rotation(math.radians(versatz[2]), 4, 'Z'); bpy.context.view_layer.update()
    for o in neu: o.matrix_world = A @ o.matrix_world
    return O_
def markt_(art='hof', saat=1):       # Platz: hinten eine Häuserzeile bei y = 36, links und rechts Zeilen, Brunnen, Stand, Fässer. art: hof (Tag) oder franz (Abend, dazu Stadtmauer mit Turm)
    ab = art == 'franz'; F = dict(HAUS) if not ab else {k: tuple(x * .80 for x in c) for k, c in HAUS.items()}; M = hausstoffe(F); M.update(holz=glatt('standholz', (.32, .17, .07), .7, .25), kiste=glatt('kiste', (.42, .25, .10), .75, .2), tuch1=glatt('markise1', (.80, .72, .54), .8, .06), tuch2=glatt('markise2', (.05, .22, .24), .8, .06), mauer=glatt('stadtmauer', (.42, .31, .22), .9, .22, .22), mauer2=glatt('zinnen', (.50, .38, .27), .9, .2)); B_ = Bau(); li = .55 if ab else .12
    if not ab: Z = [(-66, 40, 34, 'petrol', 'braun', True), (-30, 36, 36, 'ocker', 'gruen', True), (6, 38, 34, 'creme', 'blau', False), (41, 36, 35, 'lachs', 'petrol', True), (77, 40, 34, 'blau', 'braun', False)]
    else: Z = [(-70, 46, 36, 'lachs', 'petrol', True), (-34, 42, 34, 'oliv', 'braun', False), (50, 44, 36, 'ocker', 'blau', True), (88, 46, 36, 'creme', 'gruen', False)]
    for i, (x, y, b, c, l, g) in enumerate(Z): haus(B_, x, y, 0, b, c, l + '_l', 2, giebel=g, saat=saat + i, licht=li)
    for i, (y, c, l, g) in enumerate(((14, 'creme', 'gruen', True), (-22, 'blau', 'braun', False), (-58, 'ocker', 'petrol', True))): haus(B_, -84, y, 90, 35.5, c, l + '_l', 2, giebel=g, saat=saat + 7 + i, licht=li); haus(B_, 90, y, -90, 35.5, ('oliv', 'lachs', 'petrol')[i], ('braun', 'blau', 'gruen')[i] + '_l', 2, giebel=not g, saat=saat + 11 + i, licht=li)
    if ab:       # Stadtmauer und runder Turm in der Lücke
        B_.lage(8, 50, 0); B_.box('mauer', (0, 0, 21), (60, 6, 42)); [B_.box('mauer2', (u, 0, 45), (4.4, 6.4, 7)) for u in np.arange(-27, 28, 8.2)]; B_.box('mauer2', (0, .3, 40.5), (60, 7, 1.6))
    else: stand(B_, -34, 20, 8)
    O = B_.fertig(M); bo = netz('platz', [(-190, -190, 0), (190, -190, 0), (190, 190, 0), (-190, 190, 0)], [(0, 1, 2, 3)], pflasterstoff()); 
    if ab:
        dreh('turm', [(13.5, 0), (13.0, 20), (13, 62), (14.8, 65), (14.8, 74), (.0001, 74)], M['mauer'], 48, (10, 56, 0)); dreh('turmdach', [(16.5, 73), (16.8, 74), (11, 86), (5, 100), (.0001, 116)], M['ziegel'], 48, (10, 56, 0)); T = Bau(); [T.lage(10 + 13 * math.sin(a), 56 - 13 * math.cos(a), math.degrees(a)).box('glas', (0, .15, z), (2.0, .6, 6.5)) for a in (-.7, .15, .9) for z in (34, 55) if a < .5 or z > 50]; T.fertig(M)
        himmelsbild((.16, .20, .46), (1., .50, .24), (1., .66, .46), 1.0, (.78, .66, .80), .62, .50); so = sonne((-30, -34, 30), 3.6, (1, .74, .46), 1.8); fass(-27, 26); fass(-20.5, 27.5, .85)
    else:
        st = M['stein']; dreh('brunnen', [(9.6, 0), (9.6, 7.6), (10.4, 8), (10.4, 9), (8.6, 9), (8.6, 6), (.0001, 6)], st, 8, (31, 16, 0)); dreh('saeule', [(1.7, 5), (1.5, 20), (2.4, 21), (2.4, 22.5), (.9, 23.5), (.0001, 27)], st, 20, (31, 16, 0)); wa = mat('wasser', Base_Color=(.05, .20, .24, 1), Roughness=.08); dreh('wasser', [(.0001, 7.2), (8.6, 7.2)], wa, 32, (31, 16, 0)); fass(-19, 27); himmelsbild(); so = sonne((-26, -40, 44))
    return dict(w=bo, haeuser=O, sonne=so)
# ---- Stube
def fliesen(c1, c2, gr=4.2, fuge=(.20, .16, .12)):       # schräg gelegte Bodenfliesen in zwei Farben
    m = mat('fliesen', Roughness=.35, Specular_IOR_Level=.4); n = N(m); mp = n('Mapping', n('NewGeometry').outputs[0], Rotation=(0, 0, math.pi / 4), Scale=(1 / gr,) * 3); x = n('SeparateXYZ', mp); u, v = [n.rechne('FLOOR', x.outputs[i]) for i in (0, 1)]; s_ = n.rechne('MODULO', n.rechne('ABSOLUTE', n.rechne('ADD', u, v)), 2.); q = n.misch(n.rechne('GREATER_THAN', s_, .5), c1, c2); f = [n.rechne('ABSOLUTE', n.rechne('SUBTRACT', n.rechne('FRACT', x.outputs[i]), .5)) for i in (0, 1)]; k = n.rampe(n.rechne('MAXIMUM', *f), (.470, (0, 0, 0)), (.482, (1, 1, 1)), art='LINEAR'); fl = n('TexNoise', n('NewGeometry').outputs[0], Scale=.5, Detail=5.); q = n.misch(n.rampe(fl, (.4, (.0, .0, .0)), (.75, (.35, .35, .35))), q, tuple(a * .6 for a in c1)); n.v(n.misch(k, q, fuge), n.b.inputs['Base Color']); return m
def krug(x, y, z, r, h, m): return dreh('krug', [(.0001, 0), (r * .7, 0), (r, h * .30), (r * 1.02, h * .52), (r * .62, h * .80), (r * .55, h * .90), (r * .72, h), (r * .60, h), (.0001, h * .9)], m, 24, (x, y, z))
def buendel(x, y, z, m, m2, saat=0):       # Kräuterbündel, hängt an der Decke
    r = np.random.default_rng(saat); V, F = [], []
    for i in range(46): a, d, l = r.uniform(0, 6.3), abs(r.normal(0, .75)), r.uniform(4, 6.4); p = np.array([math.cos(a) * d * .25, math.sin(a) * d * .25, 0]); e = np.array([math.cos(a) * d, math.sin(a) * d, -l]); b = np.array([-math.sin(a), math.cos(a), 0]) * .20; j = len(V); V += [p, p * .5 + e * .5 + b, e, p * .5 + e * .5 - b]; F.append((j, j + 1, j + 2, j + 3))
    o = netz('kraut', np.array(V) + [x, y, z], F, m, False); rohr([(x, y, z - .5), (x, y, z + 3)], .10, m2, 6); return o
def stube(art='henker', tief=15., breit=30., hoch=29., fenster_x=None, regal=True, amb=.80):       # Raum: hinten Wand mit Fenster und Regal, Seitenwände, Balkendecke; vorn offen
    h_ = art == 'henker'; wa = glatt('wandputz', (.080, .235, .270) if h_ else (.80, .47, .15), .9, .12, .2); M = hausstoffe(); M.update(wand=wa, tafel=glatt('taefel', (.150, .066, .026) if h_ else (.36, .17, .065), .5, .2, .4), leiste=glatt('leiste', (.095, .040, .016), .5, .2), decke=glatt('decke', (.62, .52, .36), .9, .06), brett=glatt('regal', (.22, .10, .04), .55, .2), kachel=glatt('kachel', (.020, .20, .115), .16, .2, .8, .5), kachel2=glatt('kachel2', (.030, .27, .16), .16, .2, .8, .5), himmel_=licht_stoff('draussen', (.60, .80, 1.) if h_ else (1, .86, .60), 1.9)[0], glutofen=licht_stoff('ofenglut', (1, .34, .06), 5.)[0], ziegelrot=glatt('ofenstein', (.46, .20, .10), .85, .2)); B_ = Bau(); B_.lage(0, tief, 0); fu = fenster_x if fenster_x is not None else -1.5 if h_ else 13.; f0, f1, z0, z1 = fu - 6.2, fu + 6.2, 13.2, 23.6
    for u0, u1, a, c in ((-breit, f0, 0, hoch), (f1, breit, 0, hoch), (f0, f1, 0, z0), (f0, f1, z1, hoch)): B_.box('wand', ((u0 + u1) / 2, -.5, (a + c) / 2), (u1 - u0, 1, c - a))
    B_.box('himmel_', (fu, -2.2, (z0 + z1) / 2), (f1 - f0 + 2, .3, z1 - z0 + 2)); [B_.box('leiste', (fu + q * 6.4, .2, (z0 + z1) / 2), (1.0, 1.4, z1 - z0 + 2)) for q in (-1, 0, 1)]; [B_.box('leiste', (fu, .2, z), (13.6, 1.4, 1.0)) for z in (z0 - .3, z1 + .3)]; B_.box('leiste', (fu, 1.1, z0 - .9), (15, 3.0, .6))
    for i in range(5):       # Sprossen
        [B_.box('eisen', (fu + q * 3.2 + (i - 2) * 1.18, -.4, (z0 + z1) / 2), (.13, .13, z1 - z0)) for q in (-1, 1)]; B_.box('eisen', (fu, -.4, z0 + (z1 - z0) * (i + .5) / 5), (12.4, .13, .13))
    [B_.box('tafel', (u, .15, 4.6), (4.7, .5, 9.2)) for u in np.arange(-breit + 2.5, breit, 5.)]; B_.box('leiste', (0, .3, 9.5), (2 * breit, 1.0, .8)); B_.box('leiste', (0, .3, .5), (2 * breit, 1.0, 1.0)); B_.box('decke', (0, 30, hoch + .5), (2 * breit, 64, 1)); [B_.box('leiste', (u, 30, hoch - 1.0), (2.0, 62, 2.2)) for u in np.arange(-breit + 5, breit, 10.)]
    for q in (-1, 1): B_.lage(q * breit, tief - 30, 90 * -q); B_.box('wand', (0, -.5, hoch / 2), (64, 1, hoch)); B_.box('tafel', (0, .1, 4.6), (64, .5, 9.2)); B_.box('leiste', (0, .3, 9.5), (64, 1., .8))
    B_.lage(0, tief, 0); r = np.random.default_rng(5)
    if h_:       # Regal mit Krügen links, grüner Kachelofen rechts, Kräuter an der Decke
        for z in (15.5, 21.5) if regal else (): B_.box('brett', (-18.5, 1.9, z), (15, 3.6, .6)); [B_.box('brett', (-18.5 + q * 6.6, 1.5, z - 1.2), (.6, 2.6, 2.0)) for q in (-1, 1)]
        for zz_ in range(4): [B_.box('kachel' if (i + zz_) % 2 else 'kachel2', (14.0 + 3.6 * i, 3.6, 3.4 + 3.6 * zz_), (3.4, 7.2, 3.4)) for i in range(4)]
        for zz_ in range(3): [B_.box('kachel2' if (i + zz_) % 2 else 'kachel', (15.8 + 3.6 * i, 3.0, 17.6 + 3.4 * zz_), (3.4, 5.6, 3.2)) for i in range(3)]
        B_.box('stein', (19.4, 3.8, .8), (16.4, 8.6, 1.6)); B_.box('kachel', (19.4, 3.8, 16.0), (15.8, 8.4, 1.0))
    else:       # Backofen links, Brotregal in der Mitte
        B_.box('ziegelrot', (-19, 3.5, 13), (17, 8, 26)); B_.box('glutofen', (-19, 7.4, 11.6), (7.2, .4, 4.4)); [B_.box('stein', (-19 + q * 4.6, 7.8, 11.4), (1.8, 1.2, 6.0)) for q in (-1, 1)]; B_.box('stein', (-19, 7.8, 14.9), (11, 1.3, 1.8)); B_.box('stein', (-19, 8.6, 8.4), (12, 3.4, 1.0)); [B_.box('brett', (-2.2, 2.2, z), (13, 4.2, .6)) for z in (12.5, 18, 23.5)]; [B_.box('brett', (-2.2 + q * 6.6, 2.0, 18), (.7, 4.2, 12)) for q in (-1, 1)]
    O = B_.fertig(M, .10); netz('fussboden', [(-breit, -50, 0), (breit, -50, 0), (breit, tief, 0), (-breit, tief, 0)], [(0, 1, 2, 3)], fliesen((.58, .47, .31), (.075, .165, .165)) if h_ else fliesen((.66, .52, .33), (.33, .135, .060)))
    if h_:
        T = [glatt(f'ton{i}', c, .35, .15, .8, .4) for i, c in enumerate(((.38, .16, .06), (.62, .50, .32), (.05, .17, .26), (.46, .28, .05)))]
        for z in (15.8, 21.8) if regal else ():
            u = -25.0
            while u < -12.4: q = r.uniform(.95, 1.45); krug(u + q, tief - 1.9, z, q, q * r.uniform(1.9, 2.9), T[r.integers(4)]); u += 2 * q + .45
        kr = [glatt('kraut1', (.10, .22, .05), .8), glatt('kraut2', (.26, .24, .07), .8), glatt('kraut3', (.22, .14, .30), .8)]; [buendel(x, tief - y, hoch - 3.6, kr[i % 3], kr[1], i) for i, (x, y) in enumerate(((-14, 5), (-9.5, 4), (8.5, 5), (-22, 7)))]
    else:
        br = glatt('brotkruste', (.42, .19, .055), .7, .35, 1.4); L = []
        for z in (12.8, 18.3, 23.8): [L.append(dreh('laib', [(.0001, 0), (1.5, .02), (1.9, .5), (1.75, 1.1), (1.1, 1.65), (.0001, 1.85)], br, 24, (u, tief - 2.3, z))) for u in (-6.4, -2.2, 2.0)]
        sa = glatt('mehlsack', (.66, .56, .40), .95, .1); [dreh('sack', [(.0001, 0), (3.0, 0), (3.5, 2.6), (3.2, 6.6), (1.6, 8.4), (1.0, 8.9), (1.7, 9.9), (.0001, 9.6)], sa, 24, (x, tief - y, 0)) for x, y in ((9.5, 4.5), (22.5, 5), (17, 4.2))]
    himmelsbild(st=1., amb=(.92, .90, 1.) if h_ else (1, .92, .80), ambst=amb); fl = licht((fu, tief - 1.2, 18.5), (fu * .5, tief - 20, 8), 2600 * amb / .8, (.72, .86, 1.) if h_ else (1, .84, .60), 9); fl.visible_camera = False; return dict(w=[o for o in O if o.name.startswith('wand')][0], teile=O)
