# Jack the Ripper: Brief, Schreibhand, Zeitungen, Reporter, der sprechende Mann. Wird von szenen14.py geladen.
from szene import *
from reporter import *
from stapel import *
def z01(t, a, b): return float(kv(t, (a, 0), (b, 1)))
def bildstoff(name, datei, rau=.85, hell=1., glanz=.15):       # Bild aus bilder/ über die UV-Karte
    m = mat(name, Roughness=rau, Specular_IOR_Level=glanz); n = N(m); b = n('TexImage', n('UVMap').outputs[0]); b.image = bpy.data.images.load(f'{HE}/bilder/{datei}', check_existing=True); b.interpolation = 'Cubic'; n.t.links.new(b.outputs[0], n.b.inputs['Base Color']); return m
def blatt(name, br, ho, m, nx=26, ny=34, dick=.006):       # Papier als feines Netz mit UV; Punkte werden je Bild gesetzt
    V = [(br * (i / nx - .5), ho * (j / ny - .5), 0) for j in range(ny + 1) for i in range(nx + 1)]; F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]; o = netz(name, V, F, m); uv = o.data.uv_layers.new(name='UVMap'); vi = np.empty(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', vi); P = np.array(V); uv.data.foreach_set('uv', np.stack([P[vi, 0] / br + .5, P[vi, 1] / ho + .5], 1).astype(np.float32).ravel()); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = dick; q.offset = -1; return o, P
def setze(o, P): o.data.vertices.foreach_set('co', np.asarray(P, np.float32).ravel()); o.data.update()
def falten(P, ho, st=.012): return st * (np.exp(-((P[:, 1] / ho - 1 / 6) / .012) ** 2) - np.exp(-((P[:, 1] / ho + 1 / 6) / .012) ** 2))       # zweimal gefaltet
def tisch(holzfarbe=((.034, .014, .007), (.095, .042, .019))): ti = holz(*holzfarbe, .30, .6, 0, 'tisch'); quader((0, -T_KANTE - 3.75, T_OBEN - .3), (26, 7.5, .6), ti, .10); quader((0, -T_KANTE - 7.0, T_OBEN / 2 - .4), (24, .5, T_OBEN - .4), ti, .1); return ti
def oellampe(x, y, z0=T_OBEN, st=26.):       # Petroleumlampe: Messingfuß, Glaszylinder, Flamme
    me = metall((.66, .47, .20), .26, name='messing'); dreh('lfuss', [(.0001, z0), (.62, z0), (.64, z0 + .06), (.40, z0 + .16), (.20, z0 + .32), (.16, z0 + .55), (.34, z0 + .72), (.52, z0 + .95), (.55, z0 + 1.15), (.44, z0 + 1.38), (.26, z0 + 1.48), (.30, z0 + 1.52), (.30, z0 + 1.66), (.12, z0 + 1.70), (.0001, z0 + 1.70)], me, 48, (x, y, 0)); gl = mat('lglas', Base_Color=(1, .97, .92, 1), Roughness=.04, Transmission_Weight=1., IOR=1.08); g = dreh('lglas', [(.27, z0 + 1.62), (.30, z0 + 1.75), (.46, z0 + 2.15), (.44, z0 + 2.40), (.27, z0 + 2.85), (.22, z0 + 3.5), (.23, z0 + 3.9)], gl, 40, (x, y, 0)); g.visible_shadow = False
    m, w = licht_stoff('flamme', (1, .52, .14), st); f = dreh('flamme', [(.0001, 0), (.10, .10), (.13, .28), (.08, .52), (.03, .72), (.0001, .82)], m, 20, (x, y, z0 + 1.72)); f.visible_shadow = False; l = punkt((x, y, z0 + 2.15), 420, (1, .60, .28), .10); return f, w, l
def flackern(t): return 1 + .025 * math.sin(t * 7.1) + .02 * math.sin(t * 11.3 + 1)       # ganz leise, nie als Blitzen sichtbar
def tintenfass(x, y, z0=T_OBEN):
    gl = mat('tglas', Base_Color=(.70, .78, .76, 1), Roughness=.08, Transmission_Weight=.75, IOR=1.3, Coat_Weight=.6); ti_ = mat('tinte', Base_Color=(.30, .006, .008, 1), Roughness=.06, Coat_Weight=1.); dreh('fass', [(.0001, z0 + .01), (.36, z0 + .01), (.40, z0 + .06), (.40, z0 + .42), (.34, z0 + .52), (.19, z0 + .57), (.19, z0 + .68), (.23, z0 + .70), (.23, z0 + .74), (.15, z0 + .74), (.15, z0 + .56)], gl, 40, (x, y, 0)); dreh('tinte', [(.0001, z0 + .05), (.35, z0 + .05), (.35, z0 + .36), (.0001, z0 + .36)], ti_, 40, (x, y, 0))
class Tinte:       # rote Schrift, die beim Schreiben wächst; nass, trocknet nach
    def __init__(s, bahn, dick=.0085):
        s.b = bahn; m = mat('rot', Base_Color=(.34, .006, .007, 1), Roughness=.34, Coat_Weight=.18, Coat_Roughness=.2, Specular_IOR_Level=.3); s.O = []
        for q in bahn.S:
            p = B(q); c = bpy.data.curves.new('strich', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = dick; c.bevel_resolution = 2; c.use_fill_caps = True; sp = c.splines.new('POLY'); sp.points.add(len(p) - 1); d = np.gradient(p, axis=0); d = np.abs(d[:, 1]) / (np.linalg.norm(d, axis=1) + 1e-9)
            for i, (a, w) in enumerate(zip(p, d)): sp.points[i].co = (a[0], a[1], 0, 1); sp.points[i].radius = .72 + .62 * w
            c.bevel_factor_mapping_end = 'SPLINE'; c.materials.append(m); o = bpy.data.objects.new('strich', c); bpy.context.scene.collection.objects.link(o); o.location = (0, 0, BLATT + .002); o.scale = (1, 1, .28); o.visible_shadow = False; s.O.append(o)
    def bild(s, t):
        for i, o in enumerate(s.O): u = s.b.anteil(i, t); o.hide_render = u <= .001; o.data.bevel_factor_end = max(u, .002)
class Halter:       # Federhalter mit Stahlfeder, liegt zwischen Daumen und Zeigefinger
    def __init__(s, k):
        s.k = k; h = holz((.05, .012, .008), (.13, .035, .018), .25, .7, 2, 'halter'); me = metall((.70, .52, .24), .2, name='zwinge'); st_ = metall((.50, .50, .52), .22, name='stahl'); ro = mat('nass', Base_Color=(.32, .006, .007, 1), Roughness=.1, Coat_Weight=1.); s.e = bpy.data.objects.new('halter', None); bpy.context.scene.collection.objects.link(s.e); s.T = []
        for o in (dreh('stiel', [(.044, .40), (.046, .60), (.046, .95), (.040, 1.35), (.028, 1.80), (.016, 2.05), (.0001, 2.07)], h, 24), dreh('zwinge', [(.036, .27), (.046, .29), (.046, .42), (.042, .43)], me, 24), dreh('stahl', [(.003, .0), (.012, .05), (.026, .13), (.033, .20), (.034, .30)], st_, 20), dreh('nass', [(.0045, .0), (.0135, .05), (.0275, .13), (.029, .15)], ro, 20)): o.parent = s.e; s.T.append(o)
    def bild(s, M, spitze=None):
        k = s.k; w = lambda b, q: np.asarray(q) @ M[k.nr[b]][:, :3].T + M[k.nr[b]][:, 3]; g = (w('finger1-3.R', k.b['finger1-3.R'][2]) + w('finger2-3.R', k.b['finger2-3.R'][2])) / 2
        if spitze is None: q = M[k.nr['wrist.R']]; spitze = q[:, :3] @ s.rel + q[:, 3]
        else: q = M[k.nr['wrist.R']]; s.rel = q[:, :3].T @ (np.asarray(spitze) - q[:, 3])
        a, b = B(np.array([spitze, g])); s.e.location = tuple(a); s.e.rotation_euler = Vector(tuple(b - a)).to_track_quat('Z', 'Y').to_euler(); return a
def unsichtbar(L):
    for o in L: o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
# ---- 4: Der Brief fliegt auf den Schreibtisch der Polizei
def brief(b, p):
    from szenen14 import helm
    s = bereit(b, p, bel=.55); himmel(.03, 'interior'); tisch(); fl, fw, fl_ = oellampe(2.75, -4.2); tintenfass(-2.9, -4.9); k_ = Koerper(MANN_); he, _ = gewebe('helmstoff', (.008, .012, .026), (.016, .022, .044), faden=150, rau=.80, sheen=.35, dreck=.1); sil = metall((.62, .62, .60), .28, name='silber'); y0 = k_.v[:k_.nk, 1].max()
    for o, P, _ in helm(k_, he, sil): q = B(P - [0, y0 - .72 - .24, .2]); q = q @ np.array(rot((0, 0, 1), 24)).T; setze(o, q + [-1.75, -2.9, T_OBEN + .02])
    um = bildstoff('umschlag', 'leer.png'); u_, P_ = blatt('umschlag', 1.55, 1.05, um, 8, 6, .02); a = math.radians(-17); setze(u_, P_ @ np.array([[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]]) + [2.45, -7.45, T_OBEN + .025]); o, P = blatt('brief', 2.05, 2.68, bildstoff('brief', 'brief.png')); k = kamera((0, -14, 13), (0, -6, 7.6), 45, 4.); hi = licht((-6, -3, 17), (0, -6, 7.6), 330, (.50, .66, 1), 3); vo = licht((3, -13, 16), (0, -6, 7.6), 260, (1, .86, .70), 3)
    def f(t):
        an = .50; q = max(0., 1 - t / an); fall = q * q * 3.4 + q * .5; nach = max(0., t - an); schub = .38 * math.exp(-nach * 7) if t > an else .38 + 2.6 * q ** 1.3; w = math.radians(-5 - 26 * q - 7 * math.exp(-nach * 7) * (t > an)); kipp = .34 * q ** .6; u = P[:, 0] / 2.05; v = P[:, 1] / 2.68; bi = (.30 + .55 * q) if t < an else .30 * math.exp(-nach * 5.5) * (.75 + .25 * math.cos(nach * 21))
        z = bi * (.9 * v * v + .8 * u * u + .35 * u * v) + falten(P, 2.68, .02) + .02 * np.maximum(0, np.abs(u) - .38) * 6 * (v < -.2); z = z - z.min(); X = np.stack([P[:, 0] * math.cos(w) - P[:, 1] * math.sin(w), P[:, 0] * math.sin(w) + P[:, 1] * math.cos(w), z], 1); X[:, 2] += (X[:, 1] - X[:, 1].min()) * kipp * .6; setze(o, X + [.10 + schub * .5, -6.0 + schub * .9, T_OBEN + .035 + fall]); g = flackern(t); fw.default_value = 26 * g; fl_.data.energy = 420 * g; fl.scale = (1, 1, 1 + .05 * math.sin(t * 5.3))
        e = weich(t / 2.9) if t < 2.9 else 1; kam(k, np.array([.45 - .30 * e, -11.7 + 1.5 * e, 13.6 - .5 * e]) + wackel(t, .02), (.10 - .02 * e, -5.45 - .10 * e, 7.7), 47 + 10 * e, hoch=.19)
    return f
# ---- 5 und 7: Nur der Schatten einer Hand schreibt. „Dear Boss,“ und „Jack the Ripper“
DEAR = Bahn('Dear Boss,', .98, (-.30, 4.45), .10, 1.25); NAME = Bahn('Jack the Ripper', 1.15, BLATT_M, .06, 1.62)
class Schreiber:       # Mensch ohne Stoffrechnung, nur für den Schattenwurf
    def __init__(s, bahn):
        k = s.k = Koerper(MANN_); s.b = bahn; v0 = k.v[:k.nk]; s.T = []
        for n, p, F, W_ in [('sk', v0, [[a for a, _ in q] for q in k.f['body']], k.W[:k.nk])] + [(t.name, t.p, t.F, t.W) for t in (anzug(k),)]: s.T.append((netz('s_' + n, B(p), F, mat('schwarz', Base_Color=(0, 0, 0, 1))), p, W_))
        s.h = Halter(k); s.obj = [q[0] for q in s.T] + s.h.T; unsichtbar(s.obj)
    def bild(s, t):
        a, sp = schreibarm(s.b, t); P = dict(h_reporter(1.0), armR=a); P['armL'] = dict(P['armL'], ziel=np.array([3.4, T_OBEN + .56, 3.2]) - [0, RUNTER, ZUR]); M = s.k.pose(P); s.h.bild(M, sp)
        for o, p, W in s.T: setze(o, B(s.k.beuge(M, p, W)))
def schreibplatz(b, p, bahn, blende=5.):
    s = bereit(b, p, bel=.55); himmel(.03, 'interior'); tisch(); o, P = blatt('blatt', 2.05, 2.68, bildstoff('leer', 'leer.png'), dick=.004); Q = P.copy(); Q[:, 2] = falten(P, 2.68, .010) * (np.abs(P[:, 1]) > .30); w = math.pi; setze(o, np.stack([-Q[:, 0] - .30, -Q[:, 1] - 4.45, Q[:, 2] * .5 + BLATT - .004], 1)); return Tinte(bahn), kamera((0, 0, 12), (0, -4.4, 7.6), 60, blende)
def schreiben(b, p, bahn, dauer):
    ti, k = schreibplatz(b, p, bahn); s_ = Schreiber(bahn); la = punkt((2.3, -6.6, 10.4), 640, (1, .62, .32), .11); hi = licht((-5, -9, 15), (0, -4.4, 7.6), 160, (.50, .66, 1), 4)
    def f(t): s_.bild(t); ti.bild(t); g = flackern(t); la.data.energy = 640 * g; u = t / dauer; q = bahn.ruhig(t, .5); kam(k, np.array([-.30 + .16 - .10 * u, -2.75 - .08 * u, 10.15 - .25 * u]) + wackel(t, .006), (-.38 + .06 * u, -4.40, 7.62), 44, hoch=.12)
    return f
def boss(b, p): return schreiben(b, p, DEAR, 1.4)
def name(b, p): return schreiben(b, p, NAME, 1.9)
# ---- 10 und 11: Die Hand gehört einem Reporter
class Reporter:
    def __init__(s):
        s.M, E = pickle.load(open(f'{LAGER}/reporter.pkl', 'rb')); k = s.k = Koerper(MANN_); a = anzug(k); n1 = k.kopf('neck01')[1]; h = lambda v: n1 + (v - 5.39); q = 1.3
        ja, _ = gewebe('tweed', (.050, .034, .020), (.090, .064, .038), faden=95, rau=.92, sheen=.18, dreck=.3); re, _ = gewebe('revers', (.040, .027, .016), (.074, .052, .031), faden=95, rau=.9, sheen=.18, dreck=.2); he, _ = gewebe('hemd', (.60, .58, .53), (.68, .66, .61), faden=240, rau=.8, sheen=.1, dreck=.15); kr, _ = gewebe('krawatte', (.012, .014, .030), (.020, .024, .050), faden=140, rau=.4, sheen=.5, dreck=.1); hm, _ = schattenhaut(k)
        dz = [(*auflegen(a, [(0, -.45 * q, .45 * q, h(5.28)), (1, -.06, .06, h(3.56))], .085, 20, 40), he, 0, .02, 1), (*auflegen(a, [(0, -.12, .12, h(5.22)), (.12, -.17, .17, h(5.00)), (.17, -.11, .11, h(4.92)), (.86, -.22, .22, h(3.75)), (1, -.02, .02, h(3.50))], .13, 10, 50, .05), kr, 0, .05, 1)]
        for v in (-1, 1): dz.append((*auflegen(a, [(0, *sorted((v * .46 * q, v * .66 * q)), h(5.34)), (.30, *sorted((v * .32 * q, v * .98 * q)), h(4.78)), (.36, *sorted((v * .30 * q, v * .78 * q)), h(4.70)), (.40, *sorted((v * .28 * q, v * .90 * q)), h(4.62)), (1, *sorted((v * .02, v * .16)), h(3.35))], .11, 16, 50, .03), re, 0, .06, 1))
        dz.append((*kragen_rund(k, a, .16, .30), he, 0, .05, 1)); s.D = Darsteller(k, s.M, [(a, E[0], ja, .05)], dz, [('haut', hand_kopf(k, n1 - .1), hm)], buescheln(struppig(anlegen(k, bob(k, n=5200, pony=False, kurz=True, farbe=(.020, .011, .006)), .18), .05), 190, .82, .07), [], (0, 0, 0), 0.)
        for o_, p_, W_ in s.D.ha: o_.data.attributes['dunkel'].data.foreach_set('value', np.where((np.abs(p_[:, 0]) < 2.4) & (p_[:, 1] > 8), 1., 0.).astype(np.float32))
        for o_, _, _ in s.D.dz[1:4]: sm = o_.modifiers.new('steif', 'SMOOTH'); sm.factor = .5; sm.iterations = 12; o_.modifiers.move(len(o_.modifiers) - 1, 0)
        s.h = Halter(k); s.obj = s.D.obj + s.h.T; s.rel_t = HOCH_AB - .02; a_, sp = schreibarm(UNTER, s.rel_t); s.h.bild(s.M[int(s.rel_t * FPS)], sp)
    def bild(s, t):
        i = t * FPS; s.D.bild(i); M = s.D.mi; s.h.bild(M, UNTER.spitze(t) if t < s.rel_t else None); return M
def papiere(): 
    zs = bildstoff('zeitung', 'zeitung.png'); r = np.random.default_rng(2); D = []
    for x, y, w, n in ((-3.3, -6.7, .16 - math.pi, 4), (3.9, -3.0, -.30, 6)):
        for j in range(n): o, P = blatt('zt', 2.6, 1.87, zs, 4, 4, .075); a = w + r.normal(0, .05) + math.pi; setze(o, P @ np.array([[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]]) + [x, y, T_OBEN + .09 + .085 * j]); D.append(o)
    return zs, D
def hand(b, p):       # gleiche Einstellung wie „name“, aber jetzt ist der Mensch zu sehen
    ti, k = schreibplatz(b, p, UNTER, 4.); re = Reporter(); la = punkt((2.3, -6.6, 10.4), 560, (1, .62, .32), .11); hi = licht((-5, -9, 15), (0, -4.4, 7.6), 260, (.50, .66, 1), 4); tintenfass(1.75, -5.9)
    for o in re.D.obj:       # Kopf und Oberkörper sind zu nah an der Kamera; sie werfen nur Schatten
        if o.name.startswith(('haar',)): o.visible_camera = False
    def f(t): re.bild(t); ti.bild(t); g = flackern(t); la.data.energy = 560 * g; u = t / 3.5; kam(k, np.array([1.05 - .25 * u, -3.05 - .15 * u, 10.55 - .30 * u]) + wackel(t, .010), (-.42 + .05 * u, -4.22, 7.72), 36 + 2 * u, hoch=.09)
    return f
HUT_T = 5.35       # da wächst dem Schatten der Zylinder
def rep(b, p):       # der Reporter am Schreibtisch. An der Wand trägt sein Schatten einen Zylinder
    s = bereit(b, p, bel=.60); himmel(.045, 'interior'); tisch(); re = Reporter(); ti = Tinte(UNTER); o, P = blatt('blatt', 2.05, 2.68, bildstoff('leer', 'leer.png'), dick=.004); setze(o, np.stack([-P[:, 0] - .30, -P[:, 1] - 4.45, P[:, 2] + BLATT - .004], 1)); fl, fw, fl_ = oellampe(3.0, -5.2); tintenfass(1.45, -6.2); zs, _ = papiere()
    wa = mat('tapete', Roughness=.85); n = N(wa); co = n('NewGeometry').outputs[0]; x = n('SeparateXYZ', co); st = n.rampe(n.rechne('SINE', n.rechne('MULTIPLY', x.outputs[0], 3.6)), (.45, (.060, .070, .052)), (.55, (.092, .104, .080))); fk = n('TexNoise', co, Scale=.5, Detail=7.); n.v(n.misch(n.rampe(fk, (.4, (0, 0, 0)), (.75, (.6, .6, .6))), st, (.026, .028, .022)), n.b.inputs['Base Color']); W_Y = 6.; wo = netz('wand', [(-40, W_Y, 0), (40, W_Y, 0), (40, W_Y, 46), (-40, W_Y, 46)], [(0, 1, 2, 3)], wa); ho = holz((.030, .012, .006), (.085, .036, .016), .30, .5, 2, 'nuss'); LE = [quader((0, W_Y - .3, 9.4), (90, .8, .5), ho, .1), quader((0, W_Y - .1, 4.6), (90, .4, 9.2), ho, .1)]
    for x_, z_, w_ in ((-5.9, 19.6, .05), (4.6, 15.6, -.04)): q, P_ = blatt('wandzt', 3.9, 2.81, zs, 4, 4, .02); c_, s_ = math.cos(w_), math.sin(w_); setze(q, np.stack([P_[:, 0] * c_ - P_[:, 1] * s_ + x_, np.full(len(P_), W_Y - .05), P_[:, 0] * s_ + P_[:, 1] * c_ + z_], 1)); LE.append(q)
    hut = zylinder(re.k, None, None); HO = [q[0] for q in hut]; k = kamera((0, -20, 12), (0, 0, 12), 40, 5.6); wand = spot((2.6, -10.5, 9.2), (-1.8, W_Y, 17.), 21000, (1, .66, .36), 62, .07, .7); ka = licht((-8, 3.5, 18), (0, 0, 11.5), 1500, (.55, .70, 1), 2.5); fu = licht((-7, -13, 16), (0, -1, 10), 620, (1, .86, .70), 3)
    L_ = (fl_, ka, fu); unsichtbar(HO); bc = bpy.data.collections.new('blocker'); wand.light_linking.blocker_collection = bc; [bc.objects.link(q) for q in HO + re.obj]
    for li in L_:
        c = bpy.data.collections.new('ohne'); li.light_linking.blocker_collection = c; [c.objects.link(q) for q in HO]
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    for li, ob in ((ka, [wo]), (fu, [wo]), (fl_, [wo]), (wand, re.obj + [q for q in bpy.data.objects if q.name.startswith(('tisch', 'lglas'))])):
        c = bpy.data.collections.new('ohne2'); li.light_linking.receiver_collection = c; [c.objects.link(q) for q in ob]
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    y0 = re.k.v[:re.k.nk, 1].max()
    def f(t0):
        t = 3.75 + t0; M = re.bild(t); ti.bild(t); g = flackern(t); fw.default_value = 26 * g; fl_.data.energy = 420 * g; gr = float(kv(t, (HUT_T, 0), (HUT_T + .55, 1))); ne = float(kv(t, (6.3, 0), (6.7, 1), (7.05, 1), (7.5, 0)))
        for o, P_, _ in hut: 
            Q = P_.copy(); z_ = Q[:, 1] - (y0 - .72); Q[:, 1] = (y0 - .72) + z_ * max(gr, .02) - .35 * (1 - gr); Q[:, [0, 2]] *= .55 + .45 * min(1, gr * 2.2); Q = Q @ np.array(rot((1, 0, 0), 9 * ne)).T + np.array([0, y0, 0]) - np.array([0, y0, 0]) @ np.array(rot((1, 0, 0), 9 * ne)).T; setze(o, B(re.k.starr(M, 'head', Q))); o.hide_render = gr <= .02
        u = t0 / 4.2; e = float(weich(u)); kam(k, np.array([-3.4 + 1.1 * e, -17.6 + 1.6 * e, 10.6 + .5 * e]) + wackel(t0, .03), (-.45 - .25 * e, 0, 13.0 + 1.0 * e), 32, hoch=.05)
    return f
# ---- 8: Zeitungen klatschen auf den Stapel, dann regnet es Münzen
def zeitung(b, p):
    s = bereit(b, p, bel=.55); himmel(.03, 'interior'); bo = holz((.030, .018, .010), (.075, .045, .026), .45, .25, 0, 'kiste'); [quader((0, y, -.16), (22, 1.52, .32), bo, .05) for y in np.arange(-9, 14, 1.58)]; zs = bildstoff('zeitung', 'zeitung.png', .8); O = []
    for i in range(N_ZT): o, P = blatt('zt', 3.0, 2.16, zs, 24, 18, HOEHE - .012); O.append((o, P))
    ku = metall((.42, .20, .085), .34, name='kupfer'); sb = metall((.62, .60, .56), .24, name='silber'); C = pickle.load(open(HE + '/muenzen.pkl', 'rb')); K_ = []
    for i in range(C.shape[1]): o = dreh('muenze', [(.0001, .010), (.118, .010), (.122, .013), (.150, .013), (.154, .008), (.154, -.008), (.150, -.013), (.122, -.013), (.118, -.010), (.0001, -.010)], ku if i % 3 else sb, 44); K_.append(o)
    schn = mat('schnur', Base_Color=(.26, .17, .08, 1), Roughness=.9); w_, l_ = licht_stoff('ferne', (1, .55, .22), 9.); [dreh('fern', [(.0001, -.5), (.35, -.35), (.5, 0), (.35, .35), (.0001, .5)], w_, 20, q) for q in ((-3.6, 15, 6.2), (2.2, 19, 7.4), (5.2, 24, 5.4), (-1.2, 26, 5.0))]; k = kamera((0, -7, 6), (0, 0, 1), 50, 4.); la = punkt((-3.4, 1.2, 5.4), 1500, (1, .66, .36), .20); bl = licht((5, 3, 7), (0, 0, 1), 420, (.46, .62, 1), 2.5); vo = licht((1, -8, 7), (0, 0, 1), 260, (1, .86, .70), 3)
    def f(t):
        for i, (o, P) in enumerate(O):
            x0, y0_, w = ZB[i]; ti = ZT[i]; zo = (i + 1) * HOEHE; o.hide_render = t < ti - .32
            if t < ti: q = ti - t; h = .5 * 78 * q * q + 1.2 * q; bi = .30 + .5 * q; ki = .55 * q / .3; w = w + 1.1 * q
            else: q = t - ti; h = 0; bi = .30 * math.exp(-q * 11) * (.7 + .3 * math.cos(q * 34)); ki = 0
            u, v = P[:, 0] / 3.0, P[:, 1] / 2.16; z = bi * (1.6 * u * u + .4 * v * v); z = z - z.min() + ki * (u + .5) * 1.1 + .010 * np.sin(u * 7 + i) * np.abs(v) * 2; c, s_ = math.cos(w), math.sin(w); setze(o, np.stack([P[:, 0] * c - P[:, 1] * s_ + x0, P[:, 0] * s_ + P[:, 1] * c + y0_, z + zo + h], 1))
        i = min(int(t * FPS), len(C) - 2); u = t * FPS - i
        for j, o in enumerate(K_): o.matrix_world = Matrix(C[i][j].tolist()).lerp(Matrix(C[i + 1][j].tolist()), min(max(u, 0), 1)); o.hide_render = bool(C[i][j][2, 3] > OBEN + 5.)
        e = float(weich(t / 4.1)); kam(k, np.array([-.9 + 1.2 * e, -5.3 + .6 * e, 5.4 - .5 * e]) + wackel(t, .015), (.0, .10, .95 + .1 * e), 36 + 2.5 * e, hoch=.03)
    return f
# ---- 6: Der Mann im Zylinder spricht
SP_CUT = 3.125
def spricht(b, p):
    # nur die Finger sind nach der Stoffrechnung noch verbessert worden (Haltungen kommen frisch aus SPR)
    s = bereit(b, p, bel=1.0); gassenort(); w, l = laterne((-4.9, 9, 0), 18.0); w.default_value = 55; l.energy = 12000; M, E = pickle.load(open(f'{LAGER}/spricht.pkl', 'rb')); kk = Koerper(MANN_); M = np.stack([kk.pose(q) for q in SPR()])[:len(M)]; m = Mann(M, E); k = kamera((0, -30, 9), (0, 0, 9), 40, 2.8)
    mond = licht((7.5, 6, 21), (0, 0, 13), 2600, (.42, .60, 1), 3); vorn = licht((-6.5, -13, 15), (0, 0, 12.5), 620, (1, .80, .58), 3); ne = [nebel((x, y, z), (g, h), c, 0, sk, name=f's{i}') for i, (x, y, z, g, h, c, sk) in enumerate([(0, 30, 18, 60, 46, (.62, .66, .80), .09), (0, 14, 12, 50, 34, (.80, .66, .52), .11), (0, 5.5, 8, 46, 24, (.60, .64, .80), .13)])]
    def f(t):
        m.bild(t * FPS)
        for (st_, ve, o), g_, a_ in zip(ne, (1.25, .80, .30), (1.2, -1.5, 1.8)): st_.default_value = g_; ve[0].default_value = 9 + a_ * t * .5
        if t < SP_CUT - 1e-6: u = t / SP_CUT; kam(k, np.array([1.7 - .7 * u, -15.2 + 1.2 * u, 12.2 + .2 * u]) + wackel(t, .04), (-.15, 0, 13.55), 33, hoch=.06)
        else: u = (t - SP_CUT) / 2.1; kam(k, np.array([-3.4 + .5 * u, -9.6 + .5 * u, 12.9 + .1 * u]) + wackel(t, .03), (.15, 0, 14.7), 31, hoch=.09)       # beim Lachen näher heran, leicht von unten
    return f
DAU_T = dict(brief=2.86, boss=1.32, spricht=5.23, name=1.90, zeitung=3.94, hand=3.40, rep=4.02)
