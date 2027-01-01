# Mauerfall in der Ich-Sicht: Figuren, Dinge und der Grenzübergang. Lädt die Bausteine von Pompeji (bau33) und Atomalarm (bau32) mit dem Schnittplan dieses Films, ohne dort etwas zu ändern.
import os, sys, types, math
P34 = os.path.dirname(os.path.abspath(__file__)); _a = os.path.abspath(P34 + '/../033_pompeji'); sys.path.insert(1, _a)
def _lade(name, tausch=()):
    m = types.ModuleType(name); m.__file__ = P34 + f'/{name}.py'; sys.modules[name] = m; q = open(f'{_a}/{name}.py').read()
    for x, y in tausch: assert x in q, x; q = q.replace(x, y)
    exec(compile(q, f'{_a}/{name}.py', 'exec'), m.__dict__); return m
# Mützenband und Schulterstücke graugrün, runder Messingknopf statt Abzeichen
_lade('bau33', [("'PLAN33')", "'PLAN33').replace('(.015, .12, .52)', '(.020, .060, .028)').replace('(.02, .10, .36)', '(.05, .09, .05)').replace('HEMD = (.62, .58, .42)', 'HEMD = (.27, .31, .21)')")]); _lade('szenen33')
from bau33 import *; from szenen33 import puls, beben, zittern, schritt, rennt, laufarme, wackel; import bmesh
VOR = 1.35; FARBE.update(uniform=(.125, .165, .105)); F_.update(uniform=(FARBE['uniform'],) * 2)
# ---- Leute 1989: bunte Jacken, Jeans, Mützen und Schals. Kein Rot, das gehört nur dem Schlagbaum
JACKE = dict(j_gelb=(.86, .52, .04), j_tuerkis=(.03, .42, .42), j_blau=(.04, .20, .62), j_lila=(.30, .10, .44), j_gruen=(.06, .38, .14), j_creme=(.74, .66, .48), j_jeans=(.16, .30, .48), j_ocker=(.56, .30, .07))
FARBE.update(JACKE); F_.update({k: (c,) * 2 for k, c in JACKE.items()})
for i, k in enumerate(JACKE): ART[k] = dict(k='chef' if i in (2, 7) else 'mann', stoff=k, rock=(8.1, .07), hut='kappe' if i in (0, 3, 6) else None, kragen=1 if i in (1, 4, 7) else 0, guertel=0)
HAAR.update(j_tuerkis=(.10, .042, .014), j_blau=(.05, .028, .014), j_gruen=(.16, .07, .022), j_creme=(.03, .018, .010), j_ocker=(.05, .03, .02)); ART['ich34'] = dict(k='mann', stoff='uniform', rock=(7.6, .06), hut=None, kragen=0, guertel=0); FARBE['ich34'] = FARBE['uniform']
WARMES = (1, .74, .42)
def boden(y): return .060 * max(0., y - 7.)       # die Straße steigt an, damit man die hinteren Köpfe sieht
# ---- Schlagbaum
class Schlagbaum:
    PX, Y, Z, L, R = 9.6, 4.9, 13.35, 17.0, .40
    def __init__(s):
        s.S = np.linspace(-3.2, s.L, 102); s.n = 18; V = np.zeros((len(s.S) * s.n, 3)); F, M = [], []
        for i in range(len(s.S) - 1):
            for j in range(s.n): F.append([i * s.n + j, i * s.n + (j + 1) % s.n, (i + 1) * s.n + (j + 1) % s.n, (i + 1) * s.n + j]); M.append(int((s.S[i] + 40) // 2.2) % 2)
        F += [list(range(s.n))[::-1], [(len(s.S) - 1) * s.n + j for j in range(s.n)]]; M += [0, 0]
        s.o = netz('schlagbaum', V, F, lack('sbrot', (.80, .012, .008), .35, .10), True); s.o.data.materials.append(lack('sbweiss', (.86, .85, .82), .35, .03)); s.o.data.polygons.foreach_set('material_index', M); s.w = 0.; s.b = 0.; s.riss = 0.
        gr = glatt('sbpfosten', (.30, .33, .34), .6, .08); quader((s.PX, s.Y + 1.1, 6.6), (1.5, 1.5, 13.6), gr, .15); quader((s.PX, s.Y - 1.1, 6.6), (1.5, .5, 13.6), gr, .12); s.g = leer('gewicht', quader((0, 0, 0), (2.4, 1.3, 2.6), glatt('sbgewicht', (.10, .11, .12), .6), .15)); s.setze()
    def p(s, x):       # Mitte des Baums bei Weltkoordinate x (waagerecht gedacht)
        return s.c(s.PX - x)
    def c(s, l):
        u = np.clip(l / s.L, 0, 1); b = s.b * math.sin(math.pi * u ** .9) ** 1.3 + s.riss * math.exp(-abs(l - 7.6) / 2.2); w = math.radians(s.w); return np.array([s.PX - l * math.cos(w), s.Y - b, s.Z + l * math.sin(w) - .10 * b])
    def setze(s, biegung=0., winkel=0., riss=0.):
        s.b, s.w, s.riss = biegung, winkel, riss; C = np.array([s.c(l) for l in s.S]); t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); x = np.cross(t, [0, 1, 0]); x /= np.linalg.norm(x, axis=1, keepdims=True); y = np.cross(t, x); A = np.linspace(0, 2 * math.pi, s.n, False); V = C[:, None] + s.R * (x[:, None] * np.cos(A)[None, :, None] + y[:, None] * np.sin(A)[None, :, None]); s.o.data.vertices.foreach_set('co', V.reshape(-1, 3).astype(np.float32).ravel()); s.o.data.update(); q = s.c(-3.3); s.g.location = tuple(q); s.g.rotation_euler = (0, math.radians(winkel), 0)
SCHIEBT = {'1': (.15, .30, .25), '2': (.30, .62, .45), '3': (.30, .66, .48), '4': (.32, .68, .5), '5': (.36, .70, .5)}
def st(p): return np.array([p[0], p[2], -p[1]])       # Blender -> Bühne
def am_baum(P, q, sb, x, seite=1, dh=0.):       # Hand drückt gegen den Baum, Finger oben drüber. seite 1 = wir (von Westen), -1 = die Menge
    c = st(sb.p(x)); s_ = 1 if (q == 'R') == (seite > 0) else -1
    return arm(P, q, c + np.array([.12 * s_, -.66 + dh, (1.0) * seite]), ein((-.16 * s_, .88, -.42 * seite)), ein((0, -.30, -1. * seite)), ein((s_ * (.8 if seite > 0 else .12), -1, .3 * seite)), SCHIEBT, (18, 6), 5.)
# ---- viele Leute: jede Haltung wird einmal eingefroren und dann oft hingestellt
HUTFARBE = dict(j_gelb=(.03, .20, .46), j_lila=(.80, .46, .05), j_jeans=(.70, .62, .46))
class Buerger(Mann):       # Mensch in bunter Jacke, Strickmütze in klarer Farbe
    def __init__(s, art, h, dauer=0.):
        super().__init__(art, h, dauer)
        for o in s.obj:
            if o.name.startswith('hut'): o.data.materials[0] = glattstoff('strick_' + art, HUTFARBE[art], .9, .3)
def einfrieren(P, name):
    for o in P.obj:       # ohne Feinunterteilung, sonst reicht der Speicher nicht für vier Rechner
        for q in list(o.modifiers):
            if q.type in ('SUBSURF', 'SOLIDIFY') and not o.name.startswith('kragen'): o.modifiers.remove(q)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, LI, LS, MI, MA, k = [], [], [], [], [], 0
    for o in P.obj:
        if o.hide_render or o.type != 'MESH': continue
        e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); ls = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', ls); mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi)
        V.append(v.reshape(-1, 3)); LI.append(li + k); k += len(v) // 3; LS.append(ls); MI.append(np.clip(mi, 0, max(len(o.data.materials) - 1, 0)) + len(MA)); MA += list(o.data.materials) or [None]; e.to_mesh_clear()
    V, LI, LS, MI = map(np.concatenate, (V, LI, LS, MI)); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(LI)); me.loops.foreach_set('vertex_index', LI); me.polygons.add(len(LS)); me.polygons.foreach_set('loop_start', np.r_[0, np.cumsum(LS)[:-1]].astype(np.int32)); [me.materials.append(m) for m in MA]; me.polygons.foreach_set('material_index', MI.astype(np.int32)); me.update(calc_edges=True); me.shade_smooth(); return me
def weg_damit(P):
    for o in P.obj: d = o.data; bpy.data.objects.remove(o, do_unlink=True); d.users == 0 and isinstance(d, bpy.types.Mesh) and bpy.data.meshes.remove(d)
def winkt(P, t, q='R', hoch=18.6, aus=2.3, faust=OFFEN):       # ein Arm hoch
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); v = 1 if q == 'L' else -1; g = np.asarray(w[:3]) + R @ np.array([v * aus, hoch, 1.0]); return arm(P, q, g, R @ ein((.15 * v, 1, .15)), R @ np.array([-.2 * v, 0, 1]), R @ np.array([v, -.3, -.2]), faust, None, 8.)
def jubelt(P, t, a=0.): winkt(P, t, 'L', 18.2 + a, 2.7); return winkt(P, t, 'R', 18.5 - a, 2.7)
def faltet(P, t): return P
HALTUNG = dict(steht=lambda t: steht(t, kopf=(-3, 6, 0)), winkt=lambda t: winkt(steht(t, kopf=(-4, -6, 3), vor=3), t), winkt2=lambda t: winkt(steht(t, kopf=(-4, 8, -3), vor=3), t, 'L', 18.3, 1.7), jubel=lambda t: jubelt(steht(t, kopf=(-10, 4, 2)), t))
class Masse:       # N[(Jacke, Haltung)] = eingefrorenes Netz; stelle(x, y, dreh) gibt ein Objekt
    def __init__(s, jacken=tuple(JACKE), haltungen=('steht', 'winkt', 'winkt2')):
        s.N = {}; s.nr = 0
        for a in jacken:
            for h in haltungen: P = Buerger(a, HALTUNG[h], 0); P.zeit(0); s.N[a, h] = einfrieren(P, f'm_{a}_{h}'); weg_damit(P)
    def stelle(s, a, h, x, y, dreh_=0., gr=1.): o = bpy.data.objects.new('mensch', s.N[a, h]); bpy.context.scene.collection.objects.link(o); o.location = (x, y, boden(y)); o.rotation_euler = (0, 0, math.radians(dreh_)); o.scale = (gr,) * 3; return o
class Laeufer:       # Laufbewegung als Schleife aus eingefrorenen Haltungen
    N_ = 12
    def __init__(s, jacken=tuple(JACKE)[:6], jubel=(1, 4, 5)):
        s.N = {}
        for i, a in enumerate(jacken):
            T = [j * .56 / s.N_ for j in range(s.N_)]; P = Buerger(a, lambda t, i=i: (jubelt if i in jubel else laufarme)(rennt(t, 0, 0, 0, 0., 0, 7, (-4, 0, 0)), t, *(() if i in jubel else (0.,))), .56)
            for j, t in enumerate(T): P.zeit(t); s.N[a, j] = einfrieren(P, f'l_{a}_{j}')
            weg_damit(P)
        s.jacken = jacken
    def neu(s, a): o = bpy.data.objects.new('laeufer', s.N[a, 0]); bpy.context.scene.collection.objects.link(o); return o
    def setze(s, o, a, t, x, y, dreh_=0., ph=0.): o.data = s.N[a, int(((t / .56 + ph) % 1) * s.N_) % s.N_]; o.location = (x, y, boden(y)); o.rotation_euler = (0, 0, math.radians(dreh_))
def menge(M, dicht=1., y0=12.4, y1=92., saat=0, arten=None, breit=15.):       # Reihen bis nach hinten; gibt eine Funktion zurück, die sie wogen lässt
    arten = arten or tuple(dict.fromkeys(h for _, h in M.N)); r = np.random.default_rng(saat); L = []; y = y0; j = 0; K = list(dict.fromkeys(a for a, _ in M.N)); i = 0
    while y < y1:
        b = breit + .10 * y; X = np.arange(-b, b, 4.3 / dicht) + (j % 2) * 2.1
        for x in X: a = K[(i * 3 + j) % len(K)]; i += 1; o = M.stelle(a, arten[int(r.integers(len(arten)))], x + r.uniform(-.6, .6), y + r.uniform(-.7, .7), r.uniform(-14, 14) + x * 1.1, r.uniform(.95, 1.05)); L.append((o, o.location.copy(), o.rotation_euler.z, r.uniform(0, 6.3), r.uniform(.8, 1.25)))
        y += 4.9 / dicht + .035 * y; j += 1
    def wogt(t, g=1., schub=0., spring=0.):
        for o, l, d, ph, f in L: s_ = math.sin(t * 5.2 * f + ph); o.location = l + Vector((.35 * g * math.sin(t * 2.3 * f + ph * 2), -.30 * g * (math.sin(t * 3.1 + l.y * .12) + .4 * s_) - schub, (.10 * g * abs(s_)) + spring * abs(math.sin(t * 7.0 * f + ph)))); o.rotation_euler = (math.radians(1.6 * g * s_ + 3 * g), math.radians(1.8 * g * math.sin(t * 4.1 * f + ph)), d)
    return wogt
# ---- der Übergang: wir stehen bei (0, 0), Osten = +y, Brücke nach Westen = -y, links das Häuschen mit dem Telefon
TX, TY, TH = -5.35, -1.0, 12.2       # Telefon auf dem Fensterbrett, TH = Höhe der Platte
CREME = (.78, .70, .50)
def telefon34(m=None): m = m or lack('telefoncreme', (.80, .66, .36), .3, .03); return telefon(TX, TY, TH, 1.0, 90, mit=False, m=m), m
def hausblock(B_, x, y, grad, b, farbe, h, saat, licht=.55, tief=24.):       # Berliner Mietshaus: Sockel, Reihen heller Fenster, Gesims
    B_.lage(x, y, grad); r = np.random.default_rng(saat); B_.box(farbe, (0, -tief / 2, h / 2), (b, tief, h)); B_.box('sockel', (0, .12, 4), (b + .2, .7, 8)); B_.box('sims', (0, .3, h - .5), (b + .8, 1.4, 1.4)); B_.box('sims', (0, .2, 12.2), (b + .3, .8, .7)); n = max(2, int(b // 7.5)); X = (np.arange(n) - (n - 1) / 2) * (b / n)
    for z in np.arange(18, h - 5, 10.5):
        for x_ in X: f = ('warm', 'warm2', 'kalt')[r.integers(3)] if r.random() < licht else 'scheibe'; B_.box('sims', (x_, .15, z), (4.4, .5, 6.6)); B_.box(f, (x_, .36, z), (3.5, .3, 5.6)); B_.box('sims', (x_, .55, z), (.35, .2, 5.6)); B_.box('sims', (x_, .6, z - 3.5), (5.0, .9, .5))
def stoffe34():
    M = {k: glatt('h_' + k, c, .9, .12, .12) for k, c in dict(ocker=(.62, .36, .10), tuerkis=(.10, .32, .33), creme=(.62, .54, .36), blau=(.12, .22, .40), oliv=(.30, .34, .14), lila=(.26, .16, .34)).items()}; M.update(sockel=glatt('h_sockel', (.13, .14, .17), .9, .1), sims=glatt('h_sims', (.66, .60, .48), .8, .08), scheibe=mat('h_scheibe', Base_Color=(.02, .035, .07, 1), Roughness=.2), warm=licht_stoff('f_warm', (1, .62, .22), 2.6)[0], warm2=licht_stoff('f_warm2', (1, .80, .42), 1.9)[0], kalt=licht_stoff('f_kalt', (.45, .75, 1.), 1.3)[0], stahl=glatt('stahl34', (.10, .24, .26), .55, .12, .3), mast=glatt('mast34', (.16, .18, .20), .5, .08), lampe=licht_stoff('lampe34', (1, .80, .50), 14.)[0], wand=glatt('bude', (.06, .36, .36), .7, .06, .2), rahmen=glatt('budrahmen', CREME, .6, .05), innen=glatt('budinnen', (.78, .52, .20), .9, .08), dach=glatt('buddach', (.10, .12, .14), .7), brett=glatt('budbrett', (.42, .20, .07), .45, .15, .5), dunkel=glatt('bd', (.05, .05, .06), .6)); return M
def grenze(ost=True, west=True, innen=True, laternen=(18, 46, 80), hauslicht=.6):
    B_ = Bau(); M = stoffe34(); R = {}
    if ost:       # Mietshäuser links und rechts der Menge, dahinter quer
        K = ('ocker', 'tuerkis', 'creme', 'blau', 'oliv', 'lila')
        for q, grad in ((-1, 90), (1, -90)):
            y = 16
            for i in range(4): b = (30, 34, 28, 36)[(i + (q > 0)) % 4]; hausblock(B_, q * (25 + i * 1.5), y + b / 2, grad, b - .5, K[(i * 2 + (q > 0) * 3) % 6], (52, 60, 47, 56)[(i + 2 * (q > 0)) % 4], i + 5 * (q > 0), hauslicht); y += b
        [hausblock(B_, x, 152, 0, 38, K[i % 6], h, 20 + i, hauslicht) for i, (x, h) in enumerate(((-58, 62), (-20, 74), (19, 66), (58, 78)))]
    for y in laternen if ost else ():
        for q in (-1, 1): x = q * 19.5; B_.lage(0, 0, 0); B_.box('mast', (x, -y, 20), (.55, .55, 40)); B_.box('mast', (x - q * 3.0, -y, 40), (6.4, .4, .45)); B_.box('lampe', (x - q * 5.4, -y, 39.5), (3.0, 1.0, .5)); punkt((x - q * 5.4, y, 37.6), 16000, WARMES, 1.)
    if west:       # Stahlbrücke: zwei Bögen, Ständer, Lampen, dahinter die hellen Häuser im Westen
        for q in (-1, 1):
            n = 15; Y = np.linspace(-34, -176, n); H_ = 8 + 36 * np.sin(np.linspace(.12, math.pi - .12, n)); rohr([(q * 15, y, h) for y, h in zip(Y, H_)], .95, M['stahl'], 12); rohr([(q * 15, y, h * .74) for y, h in zip(Y, H_)], .7, M['stahl'], 12); B_.lage(0, 0, 0)
            for i, (y, h) in enumerate(zip(Y, H_)):
                B_.box('stahl', (q * 15, -y, h / 2), (.8, .8, h))
                if i % 3 == 1: B_.box('lampe', (q * 13.6, -y, min(h * .74, 24) - 1.), (1.9, .9, .9)); punkt((q * 12.6, y, min(h * .74, 24) - 2.), 9000, WARMES, .8)
            B_.box('stahl', (q * 15, 100, 6), (.7, 150, .8)); B_.box('stahl', (q * 15, 100, 10), (.7, 150, .6))
        K = ('creme', 'blau', 'ocker', 'lila', 'tuerkis'); [hausblock(B_, x, -232, 180, 36, K[i], h, 40 + i, .92) for i, (x, h) in enumerate(((-74, 60), (-37, 74), (0, 58), (37, 80), (74, 62)))]
    # Häuschen links
    B_.lage(0, 0, 0); bx0, bx1, by0, by1, h = -20., -7.0, -9., 2.9, 27.
    f0, f1, fz = -5.6, 2.45, 22.0; w = .6       # Fensteröffnung in y und oben
    B_.box('wand', (bx1 - w / 2, -(by0 + by1) / 2, TH / 2 - .1), (w, by1 - by0, TH - .2)); B_.box('wand', (bx1 - w / 2, -(by0 + by1) / 2, (fz + h) / 2), (w, by1 - by0, h - fz)); B_.box('wand', (bx1 - w / 2, -(by0 + f0) / 2, h / 2), (w - .02, f0 - by0, h - .1)); B_.box('wand', (bx1 - w / 2, -(f1 + by1) / 2, h / 2), (w - .02, by1 - f1, h - .1))
    B_.box('wand', ((bx0 + bx1) / 2, -by1 + .3, h / 2), (bx1 - bx0 - .1, .6, h - .05)); B_.box('wand', ((bx0 + bx1) / 2, -by0 - .3, h / 2), (bx1 - bx0 - .1, .6, h - .05)); B_.box('dach', ((bx0 + bx1) / 2, -(by0 + by1) / 2, h + .5), (bx1 - bx0 + 3., by1 - by0 + 3., 1.1)); B_.box('rahmen', (bx1 + .05, -(by0 + by1) / 2, h - 3.6), (.5, by1 - by0 + .1, .5))
    for a, g in (((bx1 + .05, -f0, (TH + fz) / 2), (.8, .55, fz - TH)), ((bx1 + .05, -f1, (TH + fz) / 2), (.8, .55, fz - TH)), ((bx1 + .05, -(f0 + f1) / 2, fz), (.85, f1 - f0 + .5, .6))): B_.box('rahmen', a, g)
    B_.box('brett', (-5.45, -(f0 + f1) / 2, TH - .22), (3.3, f1 - f0 + .8, .44)); [B_.box('rahmen', (-6.1, -y, TH - 1.3), (1.5, .35, 1.8)) for y in (f0 + .8, f1 - .8)]
    if innen:       # drinnen: ockerfarbene Wand, Regal mit Ordnern, Kalender, Lampe
        B_.box('innen', (bx0 + 3.2, -(by0 + by1) / 2, h / 2), (.5, by1 - by0 - 1.3, h - .5)); [B_.box('innen', ((bx0 + bx1) / 2, -y, h / 2), (bx1 - bx0 - 1.5, .3, h - .6)) for y in (by0 + .9, by1 - .9)]; B_.box('rahmen', ((bx0 + bx1) / 2, -(by0 + by1) / 2, h - .6), (bx1 - bx0 - 1.3, by1 - by0 - 1.3, .5)); B_.box('brett', (bx0 + 4.5, 5.2, 16.4), (2.2, 5.0, .4)); [B_.box(('blau', 'tuerkis', 'creme', 'oliv', 'lila')[i % 5], (bx0 + 4.5, 7.2 - .78 * i, 18.1), (1.7, .62, 3.0)) for i in range(6)]; B_.box('brett', (bx0 + 4.5, 5.2, 21.6), (2.2, 5.0, .4)); [B_.box(('creme', 'ocker', 'blau')[i % 3], (bx0 + 4.5, 6.9 - 1.1 * i, 22.9), (1.5, .9, 2.2)) for i in range(4)]
        ka = blattpapier('kalender', (.92, .88, .76)); quader((bx0 + 3.62, .2, 19.2), (.14, 3.0, 4.0), ka, .03); quader((bx0 + 3.74, .2, 20.75), (.10, 3.0, .9), M['tuerkis'], .02); o = schrift3('9', 3.0, glatt('kalz', (.03, .035, .05), .8)); o.location = (bx0 + 3.74, .2, 18.65); o.rotation_euler = (math.pi / 2, 0, math.pi / 2)
        R['innen'] = [punkt((-10.5, -1.6, 24.6), 2600, (1, .78, .44), .7), spot((-9.5, 1.0, 25.), (-5.2, 0, 12.), 3800, (1, .82, .52), 70, .5, .7)]; dreh('budlampe', [(.25, 1.1), (.5, 1.0), (1.5, .1), (1.45, 0), (.4, .8)], lack('budschirm', (.80, .46, .06), .35), 32, (-12.5, -1.6, 24.0))
    s_ = schrift3('PASSKONTROLLE', 1.75, glatt('budschrift', (.92, .88, .74), .6), .05); s_.location = (bx1 + .06, -3.0, h - 2.1); s_.rotation_euler = (math.pi / 2, 0, math.pi / 2)
    B_.fertig(M, .07); g = np.r_[np.linspace(-240, 0, 9), np.linspace(7, 160, 20)]; X = (-120, 120); as_ = mat('asphalt', Roughness=.42, Specular_IOR_Level=.5); n = N(as_); co = n('NewGeometry').outputs[0]; a = n('TexNoise', co, Scale=.16, Detail=4., Roughness=.6); n.v(n.misch(n.rampe(a, (.35, (0, 0, 0)), (.68, (1, 1, 1))), (.055, .060, .075), (.115, .115, .13)), n.b.inputs['Base Color']); n.v(n.rampe(a, (.40, (.28,) * 3), (.62, (.60,) * 3)), n.b.inputs['Roughness']); netz('strasse', [(x, y, boden(y) - .01) for y in g for x in X], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(g) - 1)], as_, False); st_ = glatt('streifen', (.66, .64, .56), .8, .1); [quader((-.6, y, .0), (.5, 6, .06), st_, .0) for y in np.arange(-150, -8, 12.)]
    himmelsbild((.006, .012, .055), (.10, .085, .20), (.16, .13, .26), 1.0, (.42, .52, 1.), .17, .52); R['schein'] = spot((-7, -15, 33), (0, 22, 13), 42000, (1, .84, .62), 74, 2., .8); R['rand'] = licht((16, 34, 38), (0, 8, 14), 15000, (.50, .64, 1.), 9); R['E'] = {k: R[k].data.energy for k in ('schein', 'rand')}; return R
def menschen_vorn(sb, D, X=(-6.7, -2.3, 2.2, 6.7, 11.2), jacken=('j_gelb', 'j_blau', 'j_tuerkis', 'j_lila', 'j_creme'), ruck=None, los=99., y=8.5):       # erste Reihe: drückt mit beiden Händen gegen den Baum. ruck(t) = (Biegung, Winkel, Riss)
    L = []; ruck = ruck or (lambda t: (0, 0, 0))
    for i, (x, a) in enumerate(zip(X, jacken)):
        def h(t, x=x, i=i):
            b = ruck(t); alt = (sb.b, sb.w, sb.riss); sb.b, sb.w, sb.riss = b; u = z_(t, los + .05 * i, los + .30 + .05 * i); k = math.sin(t * 5.5 + i * 1.9); P = steht(t, x, -(y + .7 * (i % 2) - b[0] * .8 + .12 * k), 0 + 4 * math.sin(i * 2.), .18, tuple(mische((9 + 5 * k, 7 * math.sin(t * 2.2 + i), 4 * k), (-10, 5 * k, 0), u)), (13 + 3 * k) * (1 - u), 0, 0, i); beine(P, (1.1, .9), (-1.1, -1.2))
            if u < 1: am_baum(P, 'L', sb, x + .95, -1); am_baum(P, 'R', sb, x - .95, -1)
            if u > 0:
                for q, v in (('L', 1), ('R', -1)): p0 = np.array([x + v * .95, 12.5, -(y - 1.9)]); g = mische(p0, (x + v * 2.5, 18.0 + .5 * math.sin(t * 9 + i), -(y - .9)), u); arm(P, q, g, ein((.15 * v, 1, .2)), ein((-.2 * v, 0, 1)), (v, -.4, -.2), faust_mix(SCHIEBT, OFFEN, u), None, 7.)
            sb.b, sb.w, sb.riss = alt; return reicht(P)
        L.append(Buerger(a, h, D))
    return L
