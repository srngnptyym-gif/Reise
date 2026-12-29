# Schlichte Figuren (Wunsch des Nutzers, 29.12.2026): glatte Kleidung ohne Gewebe und ohne Stoffrechnung, Haare als eine Form, Gesichter schwarz.
import os, sys; T2 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [T2, T2 + '/../echt']
import figuren as FI; from dinge29 import *; from bewegung29 import *
PL2 = json.load(open(T2 + '/ton/plan.json')); DAU2 = {a: c - b for a, b, c in PL2['schnitt']}; WZ = {a: [(w[0].strip('.,:?'), w[1] - b) for q in PL2['worte'] for w in q['worte'] if b - 1e-6 <= w[1] < c] for a, b, c in PL2['schnitt']}
def wort(sz, w, n=0): return [t for x, t in WZ[sz] if x == w][n]       # Zeitpunkt eines Wortes in der Szene
def glattstoff(name, c, rau=.72, sheen=.25): return mat(name, Base_Color=(*[min(1, x) for x in c], 1), Roughness=rau, Sheen_Weight=sheen, Sheen_Roughness=.5, Specular_IOR_Level=.3)
FARBE = dict(henker=(.0045, .0045, .0058), vater=(.52, .27, .035), herr=(.12, .025, .20), leinen=(.62, .54, .40), grau=(.23, .21, .19), moos=(.045, .155, .060), rost=(.42, .125, .035), blau=(.030, .115, .27), braun=(.105, .058, .032), petrol=(.012, .135, .140))
F_['petrol'] = ((.012, .135, .140), (.012, .135, .140)); _n = {id(v): k for k, v in F_.items()}
def _tuch(n, c1, c2, **w): k = next((k for k, v in F_.items() if np.allclose(v, (c1, c2))), None); return glattstoff(n, FARBE[k] if k else tuple(np.mean((c1, c2), 0) * 1.3), sheen=.03 if k == 'henker' else .15)
FI.tuch = _tuch; FI.gewebe = lambda n, c1, c2, **w: (_tuch(n, c1, c2), None); FI.leder = lambda n, c1, c2, *a, **w: glattstoff(n, tuple(np.mean((c1, c2), 0) * 1.6), .5, 0.)
for a in ART.values(): a['haar'] = None       # keine einzelnen Strähnen
ART.update(schwager=dict(k='mann', stoff='petrol', rock=(5.0, .14), hut='filz', kragen=0, guertel=1), schwager_ohne=dict(k='mann', stoff='petrol', rock=(5.0, .14), hut=None, kragen=0, guertel=1), kaiser=dict(k='chef', stoff='henker', rock=(1.2, .30), hut=None, kragen=1, guertel=0), gast=dict(k='mann', stoff='rost', rock=(5., .14), hut=None, kragen=0, guertel=1), gast2=dict(k='chef', stoff='blau', rock=(5., .14), hut='kappe', kragen=0, guertel=1), gast3=dict(k='mann', stoff='leinen', rock=(5., .14), hut='barett', kragen=0, guertel=1), gast4=dict(k='mann', stoff='moos', rock=(5., .14), hut=None, kragen=0, guertel=1))
HUT = (.36, .070, .012); HAAR = dict(gast=(.16, .055, .018), gast4=(.030, .018, .012), schwager_ohne=(.05, .028, .014))
def haarform(k, m, dick=.17):       # Haare wie aus einem Guss: Kopfhaut nach außen versetzt, mit breiten Wellen
    y0 = k.v[:k.nk, 1].max() - 7.86; li = lambda z: np.interp(z, [-.6, .1, .35, .62, .95, 1.15, 1.3], [6.45, 6.55, 6.95, 7.12, 7.36, 7.46, 7.5])
    def wahl(c, x): y = c[1] - y0; return y > li(c[2]) and not (abs(c[0]) > .80 and y < 7.05 and c[2] > -.05)
    o, ix = koerper_teil(k, 'haarform', wahl, m); P = k.v[ix].copy(); c = np.array([0, y0 + 6.95, .05]); d = P - c; r = np.linalg.norm(d, axis=1, keepdims=True); d /= r; a = np.arctan2(d[:, 0], d[:, 2] + .3); P += d * (dick + .055 * np.sin(a * 7 + 3 * d[:, 1]) + .03 * np.sin(a * 13 + 1))[:, None]; return o, ix, P
class Puppe(Figur):
    """h: Haltung je Zeit, dauer in Sekunden (0 = steht still)"""
    def __init__(s, art, h, dauer=0., hoch=0.):
        H = [h(i / FPS) for i in range(max(1, int(math.ceil(dauer * FPS)) + 2))]; super().__init__(art, H, None); k = s.k
        for o in s.obj:       # ruhige Oberflächen
            for q in o.modifiers:
                if q.type == 'SMOOTH': q.iterations = 6; q.factor = .5
            for m in o.data.materials:
                for n in m.node_tree.nodes if m and m.use_nodes else ():
                    if n.type == 'BUMP': n.inputs['Strength'].default_value = .06
        if art in HAAR: o, ix, P = haarform(k, glattstoff('haar_' + art, HAAR[art], .5, .1)); s.obj.append(o); s.L.append(('haut', o, (P, k.W[ix])))
        if art == 'schwager':
            for o in s.obj:
                if o.name.startswith('hut'): o.data.materials[0] = glattstoff('hut_s', HUT if 'guertel' not in o.data.materials[0].name else (.03, .02, .012), .7)
        s.hoch = hoch; [setattr(o, 'location', (0, 0, hoch)) for o in s.obj]
    def zeit(s, t): return s.bild(t * FPS)
def hutding(name='hut', c=HUT, krempe=1.62, hoch=.95, art='filz', r=.98):       # einzelner Hut als Gegenstand; Ursprung = Mitte der Öffnung, z nach oben
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e); m, b = glattstoff(name, c, .7), glattstoff(name + 'b', tuple(x * .18 for x in c), .6)
    if art == 'filz': T = [([(.99, -.06), (1.03, -.02), (1.3, -.03), (krempe, .02), (krempe + .03, .05), (krempe, .08), (1.3, .05), (1.07, .10), (1.04, .30), (1.0, .62), (.90, hoch - .10), (.62, hoch), (.3, hoch - .03), (.001, hoch - .05)], m, .07), ([(1.075, .09), (1.085, .11), (1.065, .26), (1.05, .28)], b, 0)]
    elif art == 'barett': T = [([(1.00, -.10), (1.035, .0), (1.03, .16), (1.12, .24), (krempe * .92, .26), (krempe, .38), (krempe * .97, .52), (krempe * .78, .74), (krempe * .5, .86), (krempe * .25, .90), (.001, .91)], m, .06), ([(1.03, -.11), (1.075, -.08), (1.075, .12), (1.03, .15)], b, 0)]
    else: T = [([(1.0, -.04), (1.07, .0), (1.09, .12), (1.06, .22), (1.02, .25), (1.01, .34), (.93, hoch - .06), (.70, hoch + .10), (.36, hoch + .18), (.001, hoch + .20)], m, .05)]
    for i, (p, mm, w) in enumerate(T): V, F = ringe(p, 72, w, 2 + i); o = netz(name, np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1) * r, F, mm); o.parent = e; sub(o, 1)
    return e
def sitzend2(t, x=0., dreh=0., kopf=(4, 0, 0), ph=0., z=ZUR):       # sitzt am Tisch, Arme hängen
    P = rumpf(t, 3., 0, 0, kopf, ph=ph); P['wurzel'] = (x, RUNTER, z, dreh); P['ort'] = (x, 0, z, dreh); P.update(armL=haengt(1, t, ph), armR=haengt(-1, t, ph + 1), faustL=LOCKER, faustR=LOCKER, daumenL=(0, 0), daumenR=(0, 0), spreizL=2.5, spreizR=2.5); return P
def huelle(P, z, dick=.13, n=90):       # Seil eng um eine Puppe: Umriss der Kleidung auf Höhe z, etwas nach außen gerückt
    dg = bpy.context.evaluated_depsgraph_get(); V = []
    for o in P.obj:
        e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]; V.append(v[np.abs(v[:, 2] - z) < .35, :2]); e.to_mesh_clear()
    from scipy.spatial import ConvexHull
    V = np.vstack(V); h = V[ConvexHull(V).vertices]; m = h.mean(0); h = np.vstack([h, h[:1]]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]; u = np.linspace(0, l[-1], n); q = np.stack([np.interp(u, l, h[:, i]) for i in (0, 1)], 1); d = q - m; q = q + d / np.linalg.norm(d, axis=1, keepdims=True) * dick
    for _ in range(6): q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
    return np.c_[q, z + .10 * np.sin(np.linspace(0, 2 * math.pi, n) + z)]
def goldtext(text, gr, m, dick=.05, schrift=None):       # geprägte Schrift, liegt flach (x rechts, y oben, z nach vorn)
    c = bpy.data.curves.new('text', 'FONT'); c.body = text; c.size = gr; c.extrude = dick; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.font = bpy.data.fonts.load(schrift or '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'); o = bpy.data.objects.new('text', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); return o
