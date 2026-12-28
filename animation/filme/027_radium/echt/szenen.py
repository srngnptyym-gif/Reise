# Radium Girls im echten Stil: echte Kleidung, Dinge und Orte, Gesichter bleiben Schatten. szenen.py <Zielordner> <Breite> <Proben> <Szene[:Sek,Sek|:alle]> …   PROBE=1 nimmt die Standbild-Stoffe
import os, sys; os.environ.setdefault('SCHRIFT', os.path.dirname(os.path.abspath(__file__)) + '/../../../drei_d/werkzeug/schrift.ttf'); from rollen import *
import time
GLUT = (.015, 1., .46); WARM = (1, .66, .36); PROBE = os.environ.get('PROBE') == '1'
def lade(name): return pickle.load(open(f'{LAGER}/{name}{"_p" if PROBE else ""}.pkl', 'rb'))
def kam(k, pos, auf, mm, fokus=None, hoch=0.):       # hoch: Anteil der Bildhöhe, um den alles nach oben rutscht (unten stehen die Untertitel)
    k.location = tuple(pos); ziel_auf(k, tuple(auf)); k.data.lens = mm; k.data.shift_y = -hoch * 16 / 9; k.data.dof.focus_distance = fokus or (Vector(tuple(auf)) - k.location).length; s = bpy.context.scene; s['pixel'] = 36 / mm / max(s.render.resolution_x, s.render.resolution_y); s.update_tag()       # pixel: so groß ist ein Bildpunkt in Entfernung 1
wackel = lambda t, a=.03: np.array([a * math.sin(t * 1.7 + 1), a * math.sin(t * 1.1), a * math.sin(t * 2.3 + 2)])
def bereit(b, p, look='AgX - Medium High Contrast', bel=0.): s = szene(b, round(b * 16 / 18) * 2, p); s.view_settings.look = look; s.view_settings.exposure = bel; s.cycles.seed = 3; s.cycles.use_light_tree = True; return s
def punkt(p, w, c, r=.3): l = bpy.data.lights.new('p', 'POINT'); l.energy = w; l.color = c; l.shadow_soft_size = r; o = bpy.data.objects.new('p', l); bpy.context.scene.collection.objects.link(o); o.location = p; return o
def spot(p, auf, w, c, grad=60, r=.2, weich_=.5): l = bpy.data.lights.new('s', 'SPOT'); l.energy = w; l.color = c; l.shadow_soft_size = r; l.spot_size = math.radians(grad); l.spot_blend = weich_; o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o); o.location = p; ziel_auf(o, auf); return o
def nur_schatten(o, licht_):       # unsichtbar, wirft aber Schatten in genau diesem Licht
    o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
    if licht_.light_linking.blocker_collection is None: c = bpy.data.collections.new('blocker'); licht_.light_linking.blocker_collection = c
    bpy.context.scene.collection.objects.unlink(o) if False else None; return o
HAAR_DICK = .20       # so weit stehen die Haare höchstens vom Kopf ab
class Rolle:       # eine angezogene Figur mit Leuchtstaub-Schalter
    def __init__(s, name, ort=(0, 0, 0), dreh=0., kleid=((.035, .055, .085), (.055, .080, .115)), latz=((.52, .49, .42), (.62, .585, .51)), haar='bob', schleife=True, muster=None, ganz=False, haarfarbe_=(.022, .010, .006), hut=None):
        k = s.k = Koerper(FRAU); M, E = lade(name); b = bluse(k, aermel=5. if name in ('geht', 'stock') else 4.2, puff=.24 if name in ('malt2', 'zahn2') else .20); w = s.w = []; mb, x = gewebe('kleid', *kleid, faden=170, glut=.8, muster=muster); w.append(x); ms, x = gewebe('schuerze', *(latz or ((.5,) * 3,) * 2), faden=150, glut=1., dreck=.6, sheen=.2); w.append(x); mk, x = gewebe('kragen', (.60, .57, .50), (.66, .63, .56), faden=200, glut=.5, dreck=.2); w.append(x); hm, x = schattenhaut(k); w.append(x); y0 = k.kopf('root')[1]; top = k.v[:k.nk, 1].max(); st = [(b, E[0], mb, .03)]; dz = [(*kragen_rund(k, b), mk, 0, .03, 2)]; hd = [('haut', hand_kopf(k, 13.4), hm)]; sr = []
        if latz: dz.append((*auflegen(b, [(0, -.72, .72, y0 + 4.05), (.35, -.80, .80, y0 + 3.2), (1, -1.05, 1.05, y0 + .9)], .10, 44, 60), ms, 0, .03, 1))
        for q in (-1, 1) if latz else (): V = []; [V.append([(q * (.62 - .16 * a) + d, 0, 0) for d in (-.13, -.045, .045, .13)]) for a in np.linspace(0, 1, 14)]; bv = BVHTree.FromPolygons([tuple(p) for p in b.p], [tuple(int(i) for i in f) for f in b.F]); V = np.array(V); Y = np.linspace(y0 + 3.95, y0 + 5.5, 14); [V.__setitem__((a, c), (V[a, c, 0], Y[a], (lambda h: (h.z if h else V[a - 1, c, 2] - .12) + .05)(bv.ray_cast(Vector((V[a, c, 0], Y[a], 8)), Vector((0, 0, -1)))[0]))) for a in range(14) for c in range(4)]; dz.append((*gitter(V), ms, 0, .03, 1))
        if ganz:
            r = rock(k); y1 = r.p[:, 1].max(); st.append((r, E[1], mb, .05)); hd.append(('taille', lambda c, x: y0 + .2 < c[1] < y0 + 3. and abs(c[0]) < 1.7, mb)); hd.append(('beine', lambda c, x: .75 < c[1] < 4.2, mat('strumpf', Base_Color=(.010, .009, .009, 1), Roughness=.6))); sr += schuhe(k, mat('leder', Base_Color=(.016, .010, .007, 1), Roughness=.28, Coat_Weight=.4))
        if ganz and latz:
            se = set(np.where((np.abs(np.arctan2(r.p[:, 0], r.p[:, 2] - .1)) < 1.12) & (r.p[:, 1] > 3.8))[0]); Fv = [q for q in r.F if all(int(a) in se for a in q)]; nr = {a: i for i, a in enumerate(sorted({int(a) for q in Fv for a in q}))}; ps = r.p + normalen(r.p, r.F) * .07; dz.append((ps[list(nr)], np.array([[nr[int(a)] for a in q] for q in Fv]), ms, 1, .03, 1)); dz.append((*band(r, y1 - .20, .55, .10), ms, 1, .03, 1))
        if schleife: sr.append(s.schleife(top))
        if hut: from szenen2 import glocke; sr += glocke(k, *hut)
        fr = bob(k, farbe=haarfarbe_) if haar == 'bob' else dutt(k, farbe=haarfarbe_); fr = unter_hut(k, fr, GLOCKE) if hut else fr; s.D = Darsteller(k, M, st, dz, hd, fr, sr, ort, dreh); s.M = M
    def schleife(s, top):       # grüne Schleife im Haar (Signalfarbe des Films), das Erkennungszeichen der Hauptfigur
        m, _ = gewebe('band', (.012, .30, .13), (.02, .42, .19), faden=190, rau=.45, sheen=.6, dreck=.1, glut=.5); s.band = _.outputs[0]; V, F = [], []
        def fl(f, a, b):
            n = len(V); [V.append(f(u, v)) for u in np.linspace(0, 1, a) for v in np.linspace(-1, 1, b)]; F.extend([[n + i * b + j, n + i * b + j + 1, n + (i + 1) * b + j + 1, n + (i + 1) * b + j] for i in range(a - 1) for j in range(b - 1)])
        for q in (1, -1): fl(lambda u, v: (q * (.05 + .62 * math.sin(math.pi * u) ** .8 * (1 if u < .5 else 1)), v * (.08 + .20 * math.sin(math.pi * u) ** .7) + .05 * math.sin(math.pi * u), (.14 if u < .5 else -.06) * math.sin(math.pi * u)), 15, 6); fl(lambda u, v: (q * (.06 + .34 * u), -.08 - .52 * u, .03 + v * 0 + .04 * math.sin(4 * u)) if False else (q * (.05 + .30 * u) + v * (.06 + .06 * u), -.05 - .50 * u, .05 * math.sin(5 * u)), 8, 4)
        fl(lambda u, v: (.10 * math.cos(6.283 * u), v * .11, .10 * math.sin(6.283 * u)), 13, 4); V = np.array(V); k = s.k; bv = kopf_huelle(k); h, no, _, _ = bv.find_nearest(Vector((.60, top - .34, .86))); h, no = np.array(h), np.array(no); q_ = ein(np.cross([0, 1, 0], no)); o_ = np.cross(no, q_); w_ = math.radians(-12); X_, Y_ = q_ * math.cos(w_) + o_ * math.sin(w_), o_ * math.cos(w_) - q_ * math.sin(w_)
        P = h + no * .27 + (V[:, :1] * X_ + V[:, 1:2] * Y_ + V[:, 2:] * no) * 1.0; unten = V[:, 2].min()
        for i in range(len(P)): ho, no, _, _ = bv.find_nearest(Vector(P[i])); ho, no = np.array(ho), np.array(no); x = (P[i] - ho) @ no; z_ = HAAR_DICK + .05 + (V[i, 2] - unten) * .55; P[i] = P[i] + no * max(0, z_ - x)
        o = netz('schleife', B(P), F, m); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .03; q.offset = 1; sub(o, 1); return (o, P, 'head')
    def an(s, st): [setattr(w.outputs[0], 'default_value', st * f) for w, f in zip(s.w, (1.2, .66, .8, 1.15))]; hasattr(s, 'band') and setattr(s.band, 'default_value', st * .8)
    def welt(s, i, b, p): return s.D.ganz(s.k.starr(s.D.mi, b, np.asarray(p, float)))
class Pinsel:
    def __init__(s, rolle):
        s.r = rolle; h = holz((.10, .03, .012), (.26, .09, .035), .3, .6, 2, 'stiel'); me = metall((.75, .62, .38), .22); s.e = bpy.data.objects.new('pinsel', None); bpy.context.scene.collection.objects.link(s.e); m, w, _ = farbe('spitze', 4.); s.w = w.outputs[0]
        for o in (dreh('stiel', [(.035, .42), (.055, .7), (.06, 1.1), (.045, 1.9), (.022, 2.7), (.0001, 2.75)], h, 20), dreh('zwinge', [(.034, .24), (.044, .26), (.042, .42), (.036, .44)], me, 20), dreh('haare', [(.0001, 0), (.012, .03), (.030, .12), (.040, .20), (.034, .26)], m, 20)): o.parent = s.e
        s.fr = []; r_ = np.random.default_rng(8)       # abstehende Haare, bevor sie angespitzt sind
        for i in range(26): a = r_.uniform(0, 6.3); w_ = r_.uniform(.05, .20); l = r_.uniform(-.10, .06); o = rohr([(.03 * math.cos(a), .03 * math.sin(a), .22), ((.035 + .3 * w_) * math.cos(a), (.035 + .3 * w_) * math.sin(a), .10), ((.02 + w_) * math.cos(a + .2), (.02 + w_) * math.sin(a + .2), l)], .009, m, 8); o.parent = s.e; s.fr.append(o)
        s.franse(0)
    def franse(s, u): [(setattr(o, 'scale', (max(u, .01), max(u, .01), 1)), setattr(o, 'hide_render', u < .02)) for o in s.fr]
    def bild(s, i, ziel):
        k = s.r.k; g = (s.r.welt(i, 'finger1-3.R', k.b['finger1-3.R'][2]) + s.r.welt(i, 'finger2-3.R', k.b['finger2-3.R'][2])) / 2; d = Vector(tuple(np.asarray(ziel) - g)).normalized(); s.e.location = Vector(tuple(np.asarray(ziel))); s.e.rotation_euler = (-d).to_track_quat('Z', 'Y').to_euler(); return s.e.location
sys.path.append(HE + '/..'); from szenen3d import uhr, farbe, schrift, stell, topf
def tod():       # Umriss eines Kapuzenmanns mit Sense, 1 hoch, nur als Schattenwurf
    P = [(-.20, 0), (-.23, .2), (-.20, .42), (-.17, .60), (-.12, .70), (-.115, .78), (-.09, .86), (-.03, .93), (.03, .955), (.075, .90), (.10, .82), (.105, .74), (.13, .68), (.19, .60), (.24, .50), (.33, .52), (.335, .485), (.25, .44), (.21, .40), (.22, .2), (.26, 0)]; S = [(.315, 0), (.335, 1.02), (.355, 1.02), (.345, 0)]; K = [(.35, 1.03)] + [(.35 - .52 * u, 1.03 + .06 * math.sin(math.pi * u * .8) - .17 * u * u) for u in np.linspace(.1, 1, 12)] + [(.35 - .52 * u, .965 + .05 * math.sin(math.pi * u * .8) - .115 * u * u) for u in np.linspace(1, .05, 12)]
    V, F = [], []
    for q in (P, S, K): n = len(V); V += [(x, 0, z) for x, z in q]; F.append(list(range(n, len(V))))
    return netz('tod', V, F, mat('schwarz', Base_Color=(0, 0, 0, 1)), False)
# ---- 1: Gasse bei Nacht. Das Licht geht aus, die Frau leuchtet weiter
def strasse(b, p):
    s = bereit(b, p, bel=1.15); hi = himmel(.07, 'night'); pflaster(-26, 26, -24, 13.5); mauer(-34, 34, 15.5, 66, loch=[(9.5, 17.5, 9, 23)]); ho = holz((.020, .016, .013), (.045, .034, .026), .5); quader((13.5, 15.6, 9.3), (9.6, 1.6, .7), putz((.13, .12, .11))); [quader(p_, g_, putz((.13, .12, .11)), .06) for p_, g_ in (((9.0, 15.35, 16.4), (2.2, 1.3, 14.4)), ((18.0, 15.35, 16.4), (2.2, 1.3, 14.4)), ((13.5, 15.3, 23.9), (11.6, 1.5, 1.4)))]; fenster(10, 17, 10, 22.6, 15.9, 2, 3, ho, .5, .5); g = mat('scheibe', Base_Color=(.004, .005, .007, 1), Roughness=.05); netz('gl', [(9.6, 16.1, 9.4), (17.4, 16.1, 9.4), (17.4, 16.1, 23), (9.6, 16.1, 23)], [(0, 1, 2, 3)], g, False); quader((0, 14.0, .25), (70, 1.6, .9), putz((.10, .095, .09)), .1); ei = metall((.05, .045, .04), .6, .7, 'rohr'); rohr([(-15, 14.2, 0), (-15, 14.2, 44)], .5, ei); [dreh('schelle', [(.5, z), (.66, z), (.66, z + .5), (.5, z + .5)], ei, 20, (-15, 14.2, 0)) for z in (6, 16, 26)]
    km = holz((.05, .032, .02), (.12, .078, .048), .7, 0., 0, 'kiste'); [quader((x + dx, y, z), (4.4, 3.8, .95), km, .05).__setattr__('rotation_euler', (0, 0, r)) for x, y, z0, r in ((-10.6, 11.6, .1, .1),) for dx, z in ((0, z0 + .5), (0, z0 + 1.55), (0, z0 + 2.6))]
    vor = set(bpy.data.objects); w, l = laterne((-5.4, 4.6, 0), 17.5); LAT = list(set(bpy.data.objects) - vor); R = Rolle('steht', (0, 0, 0), 4., ganz=True); k = kamera((0, -20, 9), (0, 0, 9), 40, 2.2)
    mond = licht((8, 7, 37), (0, -1, 9), 7500, (.42, .60, 1), 3); mond2 = licht((-16, -12, 34), (3, 10, 6), 3000, (.35, .52, 1), 6); gr = punkt((0, -2.6, 8.6), 0, GLUT, 1.2); wand = spot((-6.5, -9, 5.5), (5.5, 15, 20), 0, (.10, 1, .55), 124, .10, .9)
    ds = tod(); sch = nur_schatten(ds, wand); ds.location = (2.4, 4.6, -20); ds.scale = (16.5, 1, 16.5); ds.rotation_euler = (0, 0, .25); bc = wand.light_linking.blocker_collection; bc.objects.link(ds); c = bpy.data.collections.new('ohnefrau'); wand.light_linking.receiver_collection = c; [c.objects.link(o) for o in [*R.D.obj, *LAT]]
    for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    for li in (mond, mond2, gr, bpy.data.objects['gas']):
        c = bpy.data.collections.new('ohne'); li.light_linking.blocker_collection = c; c.objects.link(ds); c.collection_objects[-1].light_linking.link_state = 'EXCLUDE'
    ne = [nebel((x, y, z), (g, h), c, 0, sk, name=f'n{i}') for i, (x, y, z, g, h, c, sk) in enumerate([(-6, 9, 16, 60, 40, (.55, .68, 1), .10), (4, 3, 4, 60, 14, (.5, .7, .95), .13), (0, -9, 2.5, 50, 9, (.45, .7, .85), .15)])]
    def f(t):
        i = round(t * FPS); an = float(1 - kv(t, (.72, 0), (.95, 1))); du = float(kv(t, (.80, 0), (1.55, 1))); R.D.bild(i); R.an(11 * du); w.default_value = 60 * an + .4; l.energy = 5200 * an; mond.data.energy = 7500 * (.6 + .4 * du); gr.data.energy = 90 * du; z = float(kv(t, (2.9, 0), (4.1, 1))); zs = float(kv(t, (2.75, 0), (3.35, .8), (3.8, 1))); wand.data.energy = 72000 * zs; mond2.data.energy = 3000 * (1 - .75 * zs); mond.data.energy *= 1 - .6 * zs; ds.location.z = -15.5 + 17.9 * z; ds.rotation_euler[1] = .02 * math.sin(t * 2.2)
        for (st, ve, o), g_, a in zip(ne, (.10, .07, .05), (1.5, 2.2, -2.6)): st.default_value = g_ * (.35 + .65 * an + .15 * du); ve[0].default_value = a * t * .5
        if t < 1.90: u = float(kv(t, (-.5, 0), (2.6, 1))); kam(k, np.array([2.6 - 1.6 * u, -21.5 + 5.6 * u, 6.0 + 3.4 * u]) + wackel(t, .06), (.2 + .3 * u, 0, 8.4 + 2.2 * u), 33, hoch=.03)       # ganz, Fahrt hinein
        elif t < 3.0: u = float(kv(t, (1.4, 0), (3.6, 1))); m = (R.welt(i, 'wrist.L', R.k.kopf('wrist.L') + R.k.hand['L'][1] * .8) + R.welt(i, 'wrist.R', R.k.kopf('wrist.R') + R.k.hand['R'][1] * .8)) / 2; kam(k, m + [3.4 - 1.9 * u, -8.2 + 1.2 * u, 2.6 - .5 * u] + wackel(t, .03), m + [0, .4, .9], 40, hoch=.04)       # nah: die leuchtenden Hände
        else: u = float(kv(t, (2.4, 0), (5.4, 1))); kam(k, np.array([-3.4 + 1.5 * u, -17.5 - 2.2 * u, 3.6 + .3 * u]) + wackel(t, .06), (3.9 + .3 * u, 3, 13.4 + 1.6 * u), 26, hoch=.12)       # von unten: hinter ihr wächst der Schatten
    return f
PLATZ = ((3.62, -4.72, .4), (4.92, -4.55, -.5), (3.70, -3.30, 1.9)); TOPF_ = (4.80, -3.20)       # rechts neben jeder Frau: drei fertige Uhren und der Farbtopf
# ---- 2: Werkstatt. Fenster im Rücken, deshalb sind die Gesichter dunkel; dann geht das Licht aus und die Uhren leuchten
def werkstatt(b, p, mund=False):
    s = bereit(b, p, bel=.35); hi = himmel(.09, 'interior'); dielen(-50, 50, -26, 40); ho = holz((.040, .022, .012), (.10, .056, .030), .45); wp = putz((.30, .285, .24)); netz('wand', [(-60, 34, 0), (60, 34, 0), (60, 34, 9.5), (-60, 34, 9.5)], [(0, 1, 2, 3)], wp); netz('oben', [(-60, 34, 33), (60, 34, 33), (60, 34, 46), (-60, 34, 46)], [(0, 1, 2, 3)], wp); fe = mat('stahlrahmen', Base_Color=(.018, .024, .022, 1), Roughness=.5); him, hs = licht_stoff('himmel', (.80, .90, 1), 5.); nh = N(him); gh = nh('NewGeometry').outputs[0]; wh = nh('TexNoise', nh('Mapping', gh, Scale=(.03, 1., .06)), Scale=1., Detail=2.); hf = nh.misch(nh.rampe(wh, (.25, (0, 0, 0)), (.75, (1, 1, 1))), (.66, .72, .80), (.92, .94, .97)); hd_ = nh('MixRGB', 0., hf, (.05, .11, .26)); nh.v(hd_, nh.b.inputs['Emission Color']); netz('himmel', [(-60, 36, 9), (60, 36, 9), (60, 36, 34), (-60, 36, 34)], [(0, 1, 2, 3)], him); [netz('seite', [(v * 47.6, -30, 0), (v * 47.6, 36, 0), (v * 47.6, 36, 46), (v * 47.6, -30, 46)], [(0, 1, 2, 3)], wp) for v in (-1, 1)]
    PF = []
    for x in (-46, -23, 0, 23, 46):
        if x < 40: fenster(x + 1.6, x + 21.4, 9.5, 33, 34, 5, 5, fe, .28, .4)
        quader((x, 33.7, 22), (3.4, 1.4, 27), wp); PF.append(bpy.context.object)
    quader((0, 33.2, 9.2), (120, 1.8, .6), ho); bk = holz((.075, .040, .020), (.18, .10, .052), .48, .15, 0, 'bank')
    voll, w, _ = farbe('voll', 2.6); U = uhr(voll); W = [w.outputs[0]]; je = {i: farbe(f'mal{i}', 1.6, 1) for _, _, i in MAL}; U2 = uhr(voll, je={i: m for i, (m, _, _) in je.items()}); Rs = []; Ps = []; LL = []
    def bank(y, x0, x1):
        for i in range(3): quader(((x0 + x1) / 2, y - 2.25 - i * 1.32, TISCH - .22), (x1 - x0, 1.29, .44), bk, .04)
        quader(((x0 + x1) / 2, y - 4.75, TISCH - 1.4), (x1 - x0, .35, 2.2), bk)
        for x in np.arange(x0 + 2, x1, 14): quader((x, y - 4.4, TISCH / 2 - .4), (.9, .9, TISCH - .8), bk); quader((x, y - 1.6, TISCH / 2 - .4), (.9, .9, TISCH - .8), bk)
    AB = 6.6; bank(0, -40, 34); bank(17, -44, 40); r_ = np.random.default_rng(4); FA = [(((.035, .055, .085), (.055, .080, .115)), 'bob', (.022, .010, .006)), (((.075, .055, .038), (.105, .078, .055)), 'dutt', (.060, .022, .009)), (((.045, .070, .058), (.066, .098, .080)), 'dutt', (.020, .012, .008))]
    for i, (x, rol, fa) in enumerate(((0, 'leckt' if mund else 'malt1', 0), (AB, 'leckt' if mund else 'malt2', 1), (-AB, 'leckt' if mund else 'malt2', 2))): kl, ha, hf = FA[fa]; r = Rolle(rol, (x, 0, 0), (0, -5, 6)[i], kleid=kl, haar=ha, schleife=i == 0, haarfarbe_=hf); Rs.append(r); q = Pinsel(r); Ps.append(q); W.append(q.w)
    for x in (-2 * AB, 2 * AB): 
        c = bpy.data.collections.new('frau' + str(x)); [c.objects.link(o) for o in Rs[2 if x > 0 else 1].D.obj + list(Ps[2 if x > 0 else 1].e.children) + [Ps[2 if x > 0 else 1].e]]; stell_(c, x + (AB if x > 0 else -AB), 0)
    c2 = [bpy.data.collections.new('h' + str(i)) for i in range(3)]; [[c.objects.link(o) for o in R.D.obj if not o.name.startswith('schleife')] for c, R in zip(c2, Rs)]; ox = (0, AB, -AB); [stell_(c2[i % 3], x - ox[i % 3], 17.0) for i, x in enumerate((-20, -11, -2, 7, 16))]
    for r, x in zip(Rs, ox):
        q = stell(U2, 0, 0); q.location = tuple(r.D.ganz(np.array([UHR_ORT[0], UHR_ORT[2], -UHR_ORT[1]]))); q.scale = (UHR_GR,) * 3; q.rotation_euler = (UHR_DREH[0], 0, UHR_DREH[2] + math.radians((0, -5, 6)[Rs.index(r)])); r.uhr = q
        for dx, y, w_ in PLATZ: q = stell(U, x + dx, y, w_ + r_.uniform(-.3, .3), TISCH - .1 + .1 * .52); q.scale = (.52,) * 3       # fertige Uhren liegen einzeln, nichts steckt ineinander
        kl = dreh('klotz', [(.0001, 0), (.80 * UHR_GR, 0), (.80 * UHR_GR, 1), (.0001, 1)], bk, 40); kv_ = np.array([v.co[:] for v in kl.data.vertices]); wz = r.uhr.matrix_basis; bo = r.uhr.location; no_ = Vector((0, 0, 1)); no_.rotate(r.uhr.rotation_euler); kv_ = np.array([(bo.x + a, bo.y + b_, TISCH - .02 if c < .5 else bo.z - .10 * UHR_GR - (no_.x * a + no_.y * b_) / no_.z) for a, b_, c in kv_]); kl.data.vertices.foreach_set('co', kv_.astype(np.float32).ravel()); kl.data.update()       # Holzauflage unter der Uhr
        vor = set(bpy.data.objects); W.append(topf(x + TOPF_[0], TOPF_[1], .55, 4.).outputs[0]); [setattr(o.location, 'z', TISCH) for o in set(bpy.data.objects) - vor]
    for x in np.arange(-26, 30, 6.1): q = stell(U, x + r_.uniform(-1, 1), 13.6, 0, TISCH - .1 + .1 * .52); q.scale = (.52,) * 3
    em = mat('email', Base_Color=(.035, .10, .075, 1), Roughness=.22, Coat_Weight=.6); inn = mat('weiss', Base_Color=(.8, .78, .7, 1), Roughness=.5); bi, bs = licht_stoff('birne', (1, .72, .40), 30.)
    for y in (-2.8, 14.):
        for x in (-19, -4.7, 9.6, 24): z = 20.5; dreh('schirm', [(.35, z + 1.6), (.5, z + 1.4), (1.1, z + 1.), (2.5, z), (2.6, z - .05)], em, 48, (x, y, 0)); dreh('schirm2', [(2.5, z - .04), (1.05, z + .92), (.3, z + 1.3)], inn, 48, (x, y, 0)); dreh('birne', [(.0001, z - .25), (.35, z - .1), (.42, z + .2), (.2, z + .7)], bi, 20, (x, y, 0)); rohr([(x, y, z + 1.5), (x, y, 46)], .06, fe); l = spot((x, y, z + .1), (x, y, 0), 700, (1, .74, .46), 125, .5, .6); LL.append(l)
    netz('decke', [(-60, -30, 42), (60, -30, 42), (60, 36, 42), (-60, 36, 42)], [(0, 3, 2, 1)], putz((.16, .15, .13))); [quader((x, 4, 40.6), (1.6, 64, 2.8), ho) for x in range(-48, 50, 16)]
    sonne = licht((-14, 33, 27), (2, 0, 8), 30000, (.92, .95, 1), 20); c = bpy.data.collections.new('ohnepfeiler'); sonne.light_linking.receiver_collection = c; [c.objects.link(o) for o in PF]       # sonst heller Fleck am Pfeiler
    for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    fuell = licht((-10, -18, 20), (0, -1, 9), 1500, (.70, .82, 1), 14); gr = [punkt((x, -3.6, TISCH + 1.2), 0, GLUT, .8) for x in (-AB, 0, AB)]
    st = [nebel((x, 16, 20), (13, 44), (1, .95, .84), 0, form='strahl', dreh_=(math.radians(62), 0, math.radians(8)), rand=.45, name=f'st{i}') for i, x in enumerate((-26, -4, 18))]; k = kamera((0, -18, 12), (0, 0, 10), 40, 2.0)
    if mund: from szenen2 import mund_ablauf; return mund_ablauf(s, k, Rs, Ps, W, je, hs, him, sonne, fuell, bs, LL, st, wp)
    def f(t):
        i = round(t * FPS); an = float(1 - kv(t, (4.35, 0), (5.05, 1))); du = 1 - an
        for a, b_, z in MAL: _, v, kk = je[z]; kk.outputs[0].default_value = -.26 + .62 * (1 if z == 10 else .85) * min(max((t - a) / (b_ - a), 0), 1); v.outputs[0].default_value = 1.6 * an + 7 * du
        for r, q in zip(Rs, Ps):
            r.D.bild(i); r.an(13 * du); q.bild(i, r.D.ganz(spitze(t)))
        for v, a, c in zip(W, [.5] + [1.6] * 3 + [1.2] * 3, [4.2] + [7] * 3 + [5] * 3): v.default_value = a * an + c * du
        hs.default_value = 1.25 * an + .40 * du; hd_.inputs[0].default_value = du; sonne.data.energy = 30000 * an + 5200 * du; sonne.data.color = (.92 * an + .30 * du, .95 * an + .5 * du, 1); fuell.data.energy = 900 * an + 90 * du; bs.default_value = 30 * an + .05
        for l in LL: l.data.energy = 900 * an
        for l in gr: l.data.energy = 60 * du
        for v, _, _ in st: v.default_value = .16 * an
        if t < 2.05: u = float(kv(t, (-.8, 0), (2.9, 1))); kam(k, np.array([-12.6 + 3.4 * u, -13.6 + 1.6 * u, 13.4 - .9 * u]) + wackel(t, .05), (-1.0 + 1.0 * u, -.6, 10.3), 36, 15., .12)
        elif t < 4.10: u = float(kv(t, (1.4, 0), (4.8, 1))); m = Rs[0].uhr.location; kam(k, np.array([m.x + 2.5 - 1.5 * u, m.y - 5.1 + .7 * u, m.z + 3.4 + .2 * u]) + wackel(t, .02), (m.x - .15, m.y + .55, m.z + .55 + .3 * u), 42, hoch=.19)
        else: u = float(kv(t, (3.6, 0), (6.9, 1))); kam(k, np.array([10.4 - 2.6 * u, -13.6 - .8 * u, 13.2 + 1.2 * u]) + wackel(t, .05), (-.4, 1.0, 10.0), 31, hoch=.13)
    return f
def geldschein():       # eigener Fantasie-Schein als Bild: Rahmen, Rosetten, Zahl, Gerichtsgebäude statt Porträt
    from PIL import Image, ImageDraw, ImageFont
    b, h = 1200, 516; im = Image.new('RGB', (b, h), (198, 196, 168)); z = ImageDraw.Draw(im); g, g2, he_ = (38, 74, 48), (92, 124, 92), (170, 176, 142); f = lambda s: ImageFont.truetype(os.environ['SCHRIFT'], s); r_ = np.random.default_rng(1)
    for y in range(40, h - 40, 7): z.line([(x, y + 5 * math.sin(x * .022 + y * .05)) for x in range(40, b - 38, 8)], fill=he_, width=2)
    z.rectangle((16, 16, b - 17, h - 17), outline=g, width=12); z.rectangle((38, 38, b - 39, h - 39), outline=g2, width=5)
    def rosette(x, y, r):
        z.ellipse((x - r, y - r, x + r, y + r), fill=(182, 188, 156), outline=g, width=4)
        for k in range(3): z.line([(x + (r * (.62 + .30 * math.cos(w * 9 + k * 2.1))) * math.cos(w), y + (r * (.62 + .30 * math.cos(w * 9 + k * 2.1))) * math.sin(w)) for w in np.linspace(0, 2 * math.pi, 220)], fill=g2, width=2)
    for x in (175, b - 175): rosette(x, h // 2, 128); z.text((x, h // 2), '100', font=f(112), fill=g, anchor='mm')
    for x in (92, b - 92):
        for y in (78, h - 78): z.text((x, y), '100', font=f(46), fill=g, anchor='mm')
    z.ellipse((420, 82, b - 420, h - 82), fill=(188, 190, 160), outline=g, width=8); z.polygon([(490, 215), (600, 140), (710, 215)], fill=g); z.rectangle((490, 220, 710, 236), fill=g); z.rectangle((480, 350, 720, 370), fill=g); [z.rectangle((500 + i * 38, 242, 516 + i * 38, 346), fill=g) for i in range(6)]
    z.text((600, 60), 'HUNDERT', font=f(40), fill=g, anchor='mm'); z.text((600, h - 58), 'DOLLAR', font=f(40), fill=g, anchor='mm'); p = f'{LAGER}/schein.png'; im.save(p); return p
def geldstoff():       # oben der gedruckte Schein, an den Seiten feine Papierkanten
    m = mat('schein', Roughness=.82, Specular_IOR_Level=.2); n = N(m); co = n('TexCoord'); x = n('SeparateXYZ', co.outputs[0]); b = n('TexImage', n('CombineXYZ', x.outputs[0], x.outputs[1], 0.)); b.image = bpy.data.images.load(geldschein(), check_existing=True); nz = n.rechne('ABSOLUTE', n('SeparateXYZ', co.outputs[1]).outputs[2]); nah = fern(n, .016, 2.5, 6.); st = n.rechne('MULTIPLY', n.rechne('ADD', n.rechne('MULTIPLY', n.rechne('SINE', n.rechne('MULTIPLY', x.outputs[2], 22.)), .5), .5), n.rechne('ADD', n.rechne('MULTIPLY', nah, .7), .1)); n.v(n.misch(n.rampe(nz, (.5, (0, 0, 0)), (.8, (1, 1, 1))), n.misch(st, (.50, .49, .38), (.17, .20, .13)), b.outputs[0]), n.b.inputs['Base Color']); return m
def stell_(c, x, y): o = bpy.data.objects.new('i', None); o.instance_type = 'COLLECTION'; o.instance_collection = c; o.location = (x, y, 0); bpy.context.scene.collection.objects.link(o); return o
# ---- 3: der Chef. Er sagt „harmlos“, sein Schatten an der Wand sagt die Wahrheit
def chef(b, p, zahlt=False):
    s = bereit(b, p, bel=.45); hi = himmel(.05, 'interior'); k_ = Koerper(CHEF); M, E = lade('zahlt' if zahlt else 'chef'); a = anzug(k_); n1 = k_.kopf('neck01')[1]; y0 = k_.v[:k_.nk, 1].max(); h = lambda v: n1 + (v - 5.39)
    ja, _ = gewebe('anzug', (.018, .019, .026), (.030, .031, .040), faden=120, rau=.9, sheen=.12, dreck=.2, muster='streif'); re, _ = gewebe('revers', (.012, .012, .015), (.018, .018, .022), faden=160, rau=.55, sheen=.15, dreck=.1); he, _ = gewebe('hemd', (.66, .65, .62), (.72, .71, .68), faden=240, rau=.8, sheen=.1, dreck=.1); kr, _ = gewebe('krawatte', (.008, .055, .030), (.012, .080, .042), faden=140, rau=.4, sheen=.5, dreck=.1); go = metall((.85, .62, .26), .18, name='gold'); hm, _ = schattenhaut(k_); q = 1.35
    dz = [(*auflegen(a, [(0, -.45 * q, .45 * q, h(5.28)), (1, -.06, .06, h(3.56))], .085, 20, 40), he, 0, .02, 1), (*auflegen(a, [(0, -.15, .15, h(5.30)), (.12, -.20, .20, h(5.06)), (.17, -.13, .13, h(4.98)), (.86, -.27, .27, h(3.62)), (1, -.02, .02, h(3.36))], .13, 10, 50, .05), kr, 0, .05, 1)]
    for v in (-1, 1): dz.append((*auflegen(a, [(0, *sorted((v * .46 * q, v * .66 * q)), h(5.34)), (.30, *sorted((v * .32 * q, v * .98 * q)), h(4.78)), (.36, *sorted((v * .30 * q, v * .78 * q)), h(4.70)), (.40, *sorted((v * .28 * q, v * .90 * q)), h(4.62)), (1, *sorted((v * .02, v * .16)), h(3.35))], .11, 16, 50, .03), re, 0, .06, 1)); V = kragen_rund(k_, a, .16, .30); 
    kp = np.asarray(dz[1][0], float); kp = kp[kp[:, 2] > .6 * kp[:, 2].max()]; oben = kp[kp[:, 1] > kp[:, 1].max() - .08].mean(0) + [0, .02, .05]; pr = [(.07, -.20), (.12, -.16), (.165, .0), (.18, .10), (.15, .17), (.05, .19)]       # Knoten, haftet am Hemd
    dz.append((np.array([oben + [r_ * math.cos(w), y_, r_ * .72 * math.sin(w)] for r_, y_ in pr for w in np.linspace(0, 2 * math.pi, 16, False)]), np.array([[i * 16 + j, i * 16 + (j + 1) % 16, (i + 1) * 16 + (j + 1) % 16, (i + 1) * 16 + j] for i in range(len(pr) - 1) for j in range(16)]), kr, 0, 0, 2))
    dz.append((*V, he, 0, .05, 1)); hut = zylinder(k_, mat('seide', Base_Color=(.0030, .0030, .0040, 1), Roughness=.85, Specular_IOR_Level=.06), kr); D = Darsteller(k_, M, [(a, E[0], ja, .05)], dz, [('haut', hand_kopf(k_, n1 - .1), hm)], unter_hut(k_, anlegen(k_, bob(k_, n=1000, pony=False, kurz=True, farbe=(.30, .29, .27)), .08), ZYLINDER), hut); sm = D.dz[1][0].modifiers.new('steif', 'SMOOTH'); sm.factor = .5; sm.iterations = 14; D.dz[1][0].modifiers.move(len(D.dz[1][0].modifiers) - 1, 0)       # Krawatte ist steifer als die Jacke darunter
    wa = n_ = mat('tapete', Roughness=.8, Sheen_Weight=.2); n = N(wa); co = n('NewGeometry').outputs[0]; x = n('SeparateXYZ', co); st = n.rampe(n.rechne('SINE', n.rechne('MULTIPLY', x.outputs[0], 3.6)), (.45, (.050, .052, .050)), (.55, (.082, .084, .078))); fl = n('TexNoise', co, Scale=.5, Detail=7.); n.v(n.misch(n.rampe(fl, (.4, (0, 0, 0)), (.75, (.6, .6, .6))), st, (.022, .022, .021)), n.b.inputs['Base Color']); netz('wand', [(-40, 11, 0), (40, 11, 0), (40, 11, 46), (-40, 11, 46)], [(0, 1, 2, 3)], wa); ho = holz((.030, .012, .006), (.085, .036, .016), .30, .5, 2, 'nuss'); [quader((x, 10.8, 4.6), (4.6, .6, 9.2), ho, .1) for x in np.arange(-36, 40, 5.0)]; quader((0, 10.5, 9.4), (90, 1.2, .6), ho, .1)
    ti = holz((.040, .016, .008), (.11, .048, .021), .22, .8, 0, 'tisch'); quader((0, -4.8, TISCH - .3), (28, 7.4, .6), ti, .12); quader((0, -7.9, TISCH / 2 - .4), (26, .6, TISCH - .4), ti, .1); [quader((x, -8.25, TISCH / 2 - .5), (7.2, .3, 5.2), ti, .14) for x in (-8.6, 0, 8.6)]; le = mat('leder', Base_Color=(.020, .055, .035, 1), Roughness=.45, Coat_Weight=.2); quader((0, -4.6, TISCH + .02), (13, 4.6, .06), le, .02)
    lm, ls = licht_stoff('schirm', (.05, .75, .28), 1.6); lm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.01, .12, .05, 1); lm.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1.; X, Y = 4.7, -5.3; dreh('lfuss', [(1.1, TISCH), (1.15, TISCH + .15), (.5, TISCH + .3), (.18, TISCH + .5), (.14, TISCH + 3.2), (.2, TISCH + 3.3)], go, 40, (X, Y, 0)); V, F = [], []; na = 24
    xs = 1.78 * np.sin(np.linspace(-math.pi / 2, math.pi / 2, 31))
    for i, xx in enumerate(xs): r = max(.002, 1 - abs(xx / 1.78) ** 5) ** .5; V += [(X + xx, Y + r * math.cos(w) * .95, TISCH + 3.1 + r * math.sin(w) * .85) for w in np.linspace(-.12, math.pi + .12, na)]
    F = [[i * na + j, i * na + j + 1, (i + 1) * na + j + 1, (i + 1) * na + j] for i in range(30) for j in range(na - 1)]; o = netz('lschirm', V, F, lm); o.modifiers.new('d', 'SOLIDIFY').thickness = .08; lam = licht((X, Y, TISCH + 3.3), (X, Y, 0), 90, (1, .74, .42), 2.2); [setattr(lam.data, 'shape', 'RECTANGLE'), setattr(lam.data, 'size_y', .8)]
    pl = quader((-.6, -7.2, TISCH + .56), (4.1, .22, 1.05), mat('messing', Base_Color=(.80, .60, .28, 1), Metallic=1., Roughness=.33), .05); pl.rotation_euler = (-.20, 0, 0); sc = schrift('CHEF', 1.0, mat('schw', Base_Color=(.010, .008, .006, 1), Roughness=.4), .012, .004); sc.data.space_character = 1.22; sc.location = (-.6, -7.2 - .135 * math.cos(.2), TISCH + .56 + .135 * math.sin(.2)); sc.rotation_euler = (math.pi / 2 - .20, 0, 0)
    ge = geldstoff(); pa = mat('banderole', Base_Color=(.62, .52, .34, 1), Roughness=.8)
    r_ = np.random.default_rng(3)
    for x, y, nn in ((-7.2, -5.2, 5), (-9.7, -5.6, 3), (-7.6, -3.3, 4), (-5.2, -6.4, 2)):
        for j in range(nn): w = r_.normal(0, .06); [quader((x + r_.normal(0, .05), y, TISCH + .22 + j * .42 + i * .066), (2.2 - r_.random() * .03, .95, .058), ge, .01).__setattr__('rotation_euler', (0, 0, w + r_.normal(0, .012))) for i in range(6)]; quader((x, y, TISCH + .38 + j * .42), (.42, .99, .41), pa, .01).rotation_euler = (0, 0, w)
    ci = holz((.05, .022, .010), (.11, .055, .026), .8, 0., 2, 'tabak'); ze = bpy.data.objects.new('zig', None); bpy.context.scene.collection.objects.link(ze); em, es = licht_stoff('glutz', (1, .13, .015), 5.); 
    for o in (dreh('zig', [(.0001, -1.0), (.10, -.96), (.135, -.8), (.14, .55), (.13, .60)], ci, 24), dreh('bauch', [(.143, -.50), (.146, -.49), (.146, -.22), (.143, -.21)], go, 24), dreh('gl', [(.13, .60), (.12, .68), (.06, .74), (.0001, .75)], em, 24)): o.parent = ze
    lampe_ = [bpy.data.objects['lfuss'], o_l := bpy.data.objects['lschirm']]; k = kamera((0, -20, 11), (0, 0, 11), 40, 7.); vo = spot((3.7, -9.8, 9.7), (-2.6, 11, 21), 15000, (1, .80, .56), 120, .07, .6); ka = licht((-9, 6, 19), (0, 0, 11.5), 3000, (.55, .70, 1), 2.5); kb = licht((8, 5, 18), (0, 0, 11), 2200, (1, .74, .48), 2.); fu = licht((-9, -13, 17), (0, -1, 9.5), 1100, (1, .86, .70), 3)
    au = np.array([-.36, y0 - 1.02, 0.]); bv_ = BVHTree.FromPolygons([tuple(p_) for p_ in k_.v[:k_.nk]], [[int(a_) for a_, _ in f_] for f_ in k_.f['body']]); ri = np.array([(au[0] + .235 * math.cos(w), au[1] + .235 * math.sin(w)) for w in np.linspace(0, 2 * math.pi, 24, False)]); rz_ = np.array([bv_.ray_cast(Vector((*p_, 6)), Vector((0, 0, -1)))[0].z for p_ in ri]); eb = np.linalg.lstsq(np.c_[ri - au[:2], np.ones(24)], rz_, rcond=None)[0]; au[2] = eb[2] + max(0, (rz_ - np.c_[ri - au[:2], np.ones(24)] @ eb).max()) + .0; ez = ein(np.array([-eb[0], -eb[1], 1.])); ex = ein(np.cross((0, 1, 0), ez)); ER = np.stack([ex, np.cross(ez, ex), ez], 1)       # Monokel liegt auf Braue und Wange auf, statt darin zu stecken
    mo = dreh('monokel', [(.200, .02), (.215, .055), (.24, .07), (.262, .055), (.262, .01), (.24, -.02), (.21, -.01)], mat('monokel', Base_Color=(.80, .56, .20, 1), Metallic=.35, Roughness=.42, Emission_Color=(.80, .52, .16, 1), Emission_Strength=.10), 48); mv = np.array([v.co[:] for v in mo.data.vertices]); mg = dreh('mglas', [(.0001, .03), (.12, .022), (.205, .0)], mat('mglas', Base_Color=(.02, .02, .025, 1), Roughness=.03, Coat_Weight=1.), 40); mgv = np.array([v.co[:] for v in mg.data.vertices]); D.starr += [(o, au + q_ @ ER.T, 'head') for o, q_ in ((mo, mv), (mg, mgv))]
    ho_ = []; 
    for v in (-1, 1):
        C = np.array([(v * (.95 + .75 * math.sin(u * 1.9)), y0 - .55 + 2.9 * u, .3 + .1 * u) for u in np.linspace(0, 1, 16)]); P = np.array([[c + .40 * (1 - u) ** .8 * np.array([math.cos(w), 0, math.sin(w)]) for w in np.linspace(0, 2 * math.pi, 14)] for c, u in zip(C, np.linspace(0, 1, 16))]); V, F = gitter(P); o = netz('horn', B(V), F, mat('sch', Base_Color=(0, 0, 0, 1))); ho_.append((o, V, np.array([v * .95, y0 - .55, .3]))); o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
    for li in (ka, kb, fu):       # die Wand sieht nur die Tischlampe, damit der Schatten klar steht
        c = bpy.data.collections.new('ohnewand'); li.light_linking.receiver_collection = c; [c.objects.link(o) for o in bpy.data.objects if o.name.startswith('wand') or (o.name.startswith('Cube') and o.location.y > 10)]
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    for li in (lam, ka, kb, fu):
        c = bpy.data.collections.new('ohne'); li.light_linking.blocker_collection = c; [c.objects.link(o) for o, _, _ in ho_]
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    c = bpy.data.collections.new('ohnelampe'); vo.light_linking.blocker_collection = c; [c.objects.link(o) for o in lampe_]
    for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    ra = [nebel((0, 0, 0), (1.1, 6.4), (.75, .78, .85), 0, .9, rand=.5, name=f'r{i}') for i in range(2)]
    if zahlt: from szenen2 import zahlt_ablauf; return zahlt_ablauf(k, k_, D, M, ze, es, ra, ho_, pl, sc, ge, pa, vo, (lam, ka, kb, fu))
    def f(t):
        i = min(round(t * FPS), len(M) - 1); D.bild(i); u = float(kv(t, (1.05, 0), (1.75, 1)))
        for o, V, c in ho_: o.data.vertices.foreach_set('co', D.ganz(k_.starr(M[i], 'head', c + (V - c) * max(u, .01) * [1, 1, 1])).astype(np.float32).ravel()); o.data.update()
        g = [D.ganz(k_.starr(M[i], b_, k_.b[b_][1])) for b_ in ('finger2-2.R', 'finger3-2.R', 'finger2-3.R')]; hd = D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R') + k_.hand['R'][1] * .55 + k_.hand['R'][0] * 1.15)); ax = D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R') + k_.hand['R'][1])) - D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R'))); pa_ = D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R') + k_.hand['R'][1])) - D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R'))); fi_ = D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R') + k_.hand['R'][0])) - D.ganz(k_.starr(M[i], 'wrist.R', k_.kopf('wrist.R'))); d = Vector(tuple(fi_ * .259 - pa_ * .966)).normalized(); m_ = (g[0] + g[1]) / 2 + fi_ * .10; ze.location = Vector(tuple(m_)); ze.scale = (.82, .82, 1); ze.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sp_ = ze.location + d * .8; es.default_value = 4.5 + .6 * math.sin(t * 3)
        for j, (v, ve, o) in enumerate(ra): o.location = (sp_.x + .25 * j, sp_.y + .1 * j, sp_.z + 3.4); v.default_value = .16; ve[2].default_value = -t * 3.4; ve[0].default_value = 3. * j + .3 * math.sin(t)
        if t < .98: q = float(kv(t, (-.5, 0), (1.5, 1))); kam(k, np.array([2.6 - 1.6 * q, -18.6 + 2.0 * q, 12.4 - .3 * q]) + wackel(t, .05), (-1.0, 0, 11.6 + .2 * q), 33, hoch=.21)
        else: q = float(kv(t, (.6, 0), (2.9, 1))); kam(k, np.array([-2.2 + .9 * q, -18.2 + 3.4 * q, 9.6 + .3 * q]) + wackel(t, .05), (-.9, 0, 12.2 + .7 * q), 28.5, hoch=.21 + .07 * q)
    return f
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); DAU = dict(strasse=4.75, werkstatt=6.10, chef=2.45, mund=4.65, zaehne=2.95, radium=4.25, blei=2.4, gericht=2.6, zahlen=1.95, grab=4.25); import szenen2; G_ = {**globals(), **vars(szenen2)}; teil, von = (int(x) for x in os.environ.get('TEIL', '0/1').split('/'))
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); L = list(range(round(DAU[n] * FPS)))[teil::von] if w in ('', 'alle') else [int(float(x) * FPS) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png')]
        if not L: continue
        t0 = time.time(); f = G_[n](b, p); print(n, 'gebaut', round(time.time() - t0, 1), flush=True)
        for i in L:
            if w in ('', 'alle'):       # jedes Bild nimmt sich nur ein Programm; so können jederzeit weitere mithelfen
                try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            t0 = time.time(); bpy.context.scene.cycles.seed = i + 1; f(i / FPS); bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
