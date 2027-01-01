# Pompeji in der Ich-Sicht: Figuren, Dinge und Orte. Benutzt die Bausteine vom Henker und vom Atomalarm (bau32), ohne dort etwas zu ändern.
import os, sys, types; P33 = os.path.dirname(os.path.abspath(__file__)); _b = os.path.abspath(P33 + '/../032_petrow/henkerstil'); sys.path.insert(0, _b)
_m = types.ModuleType('bau32'); _m.__file__ = _b + '/bau32.py'; _m.PLAN33 = repr(P33 + '/ton/plan.json'); sys.modules['bau32'] = _m; exec(compile(open(_m.__file__).read().replace("repr(P32 + '/ton/plan.json')", 'PLAN33'), _m.__file__, 'exec'), _m.__dict__)
from bau32 import *; import bmesh
import szenen32 as Z32; from szenen32 import gehen, stoss, setz_mat, halte, am_ohr
AUGE = 16.1; VOR = 1.55       # Augenhöhe und wie weit die Kamera vor der Körpermitte sitzt
# ---- Leute: einfache Tuniken, Gesichter schwarz
FARBE.update(ich=(.60, .53, .40), gehilfe=(.78, .46, .08), t_gruen=(.07, .24, .10), t_blau=(.05, .17, .36), t_rost=(.48, .17, .05), t_creme=(.66, .58, .42), t_lila=(.24, .09, .26), t_petrol=(.02, .20, .21), rock62=(.20, .11, .05)); F_.update({k: (FARBE[k],) * 2 for k in ('ich', 'gehilfe', 't_gruen', 't_blau', 't_rost', 't_creme', 't_lila', 't_petrol', 'rock62')})
for a in ('ich', 'gehilfe', 't_gruen', 't_blau', 't_rost', 't_creme', 't_lila', 't_petrol'): ART[a] = dict(k='mann', stoff=a, rock=(5.4, .15), hut=None, kragen=0, guertel=1)
ART.update(forscher=dict(k='mann', stoff='rock62', rock=(4.2, .12), hut='filz', kragen=0, guertel=0), forscher2=dict(k='chef', stoff='t_petrol', rock=(4.2, .12), hut='filz', kragen=0, guertel=0), ich62=dict(k='mann', stoff='rock62', rock=(5., .1), hut=None, kragen=0, guertel=0))
HAAR.update(gehilfe=(.20, .085, .025), t_gruen=(.03, .018, .012), t_blau=(.10, .05, .02), t_rost=(.02, .014, .01), t_creme=(.05, .028, .016), t_lila=(.28, .25, .22), t_petrol=(.14, .06, .02))
def gruppe(f, *a, **w): vor = set(bpy.data.objects); r = f(*a, **w); return r, [o for o in bpy.data.objects if o not in vor]
def kissen_auf(P, m=None, kipp=0., dreh_=0., gurt=True):       # weiches Kissen auf dem Kopf, mit einem Band unter dem Kinn
    k = P.k; v = k.v[:k.nk]; y0 = v[:, 1].max(); mz = .25; m = m or glattstoff('kissenrot', (.66, .016, .010), .9, .3); n = 26; V, F = [], []; G = np.linspace(-1, 1, n)
    for s_ in (1, -1):
        for a in G:
            for b_ in G: r = max(abs(a), abs(b_)); ecke = 1 + .10 * (abs(a * b_)) ** 2; h = (max(1 - r ** 3.2, 0)) ** .55; d = .62 * h * (1 - .28 * math.exp(-(a * a + b_ * b_) / .18) * (s_ < 0)); V.append((a * 2.15 * ecke, s_ * d + .05 * math.sin(a * 5 + b_ * 3) * h, b_ * 1.65 * ecke))
    for q in range(2):
        for i in range(n - 1):
            for j in range(n - 1): a = q * n * n + i * n + j; f = [a, a + 1, a + n + 1, a + n]; F.append(f if q == 0 else f[::-1])
    V = np.array(V) @ eul((kipp, dreh_, 5)).T + [0, y0 + .48, mz - .05]; o = netz('kissen', B(V), F, m, True); merke(o, B(V)); sub(o, 1); P.obj.append(o); P.L.append(('starr', o, (V, 'head'))); R = []
    if gurt:
        A = np.linspace(-.02, 1.02, 40); C = np.array([(1.13 * math.cos(math.pi * a) * (1 + .06 * math.sin(math.pi * a)), y0 + .25 - 2.75 * math.sin(math.pi * a) ** .8 if 0 < a < 1 else y0 + .25, .42 + .25 * math.sin(math.pi * a)) for a in A]); C = np.vstack([C, [[x, y0 + 1.12, .30] for x in np.linspace(-2.0, 2.0, 24)]])[:40]
        t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); z = np.array([0, 0, 1.3]); x = np.cross(t, z); x /= np.linalg.norm(x, axis=1, keepdims=True); W = np.stack([C + x * .04 + z * .17, C + x * .04 - z * .17, C - x * .02 - z * .17, C - x * .02 + z * .17], 1).reshape(-1, 3); F = [[i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + (j + 1) % 4, (i + 1) * 4 + j] for i in range(len(C) - 1) for j in range(4)]; o = netz('gurt', B(W), F, glattstoff('gurt', (.70, .64, .50)), True); merke(o, B(W)); P.obj.append(o); P.L.append(('starr', o, (W, 'head')))
    P.obj[-1].location = P.obj[-2 if gurt else -1].location = (0, 0, P.hoch); return P
def reicht(P, lang=5.05):       # Handgelenk höchstens eine Armlänge von der Schulter, sonst verschwindet der Arm
    for q, v in (('L', 1), ('R', -1)):
        a = P['arm' + q]; c = np.array([v * 1.75, 13.75, .1]); d = np.asarray(a['ziel'], float) - c; l = np.linalg.norm(d)
        if l > lang: a['ziel'] = tuple(c + d * lang / l)
    return P
class Ich(Puppe):       # wir selbst: nur Arme, Hände und Schürze sind zu sehen
    def __init__(s, h, dauer=0., art='ich', hoch=0.): super().__init__(art, lambda t: reicht(h(t)), dauer, hoch); s.kopf_o.hide_render = True; [setattr(o, 'hide_render', True) for o in s.kragen.obj]
def ichhaltung(t, x=0., y=0., blick=0., tief=.05):       # Stand in der Welt: blick = Drehung in Grad, 0 = nach +y (in die Szene), positiv = nach rechts
    return steht(t, x, -y, 180 - blick, tief, (0, 0, 0))
def welt_(x, y, blick): w = math.radians(blick); R = np.array([math.cos(w), -math.sin(w)]); V = np.array([math.sin(w), math.cos(w)]); return lambda r, v, h: np.array([x + R[0] * r + V[0] * v, h, -(y + R[1] * r + V[1] * v)])       # (rechts, voraus, hoch) -> Bühnenkoordinaten
def richt_(blick): w = math.radians(blick); return lambda r, v, h: np.array([math.cos(w) * r + math.sin(w) * v, h, -(-math.sin(w) * r + math.cos(w) * v)])
def augen(k, x, y, blick, nick=0., mm=21, roll=0., hoch=.10, h=AUGE, vor=VOR, fokus=None, dazu=(0, 0, 0)):       # Kamera = unsere Augen; nick: positiv = nach oben
    w, n = math.radians(blick), math.radians(nick); p = np.array([x + math.sin(w) * vor, y + math.cos(w) * vor, h]) + np.asarray(dazu); d = np.array([math.sin(w) * math.cos(n), math.cos(w) * math.cos(n), math.sin(n)]); kam(k, p, p + d * 20, mm, fokus or 12., hoch); k.rotation_euler = (Matrix.Rotation(math.radians(roll), 4, Vector(d)) @ k.rotation_euler.to_matrix().to_4x4()).to_euler(); return p
# ---- rundes Brot aus Pompeji: acht Ecken, Kerbe um den Rand
def laibnetz(saat=0):
    nr, na = 15, 64; r_ = np.random.default_rng(saat); V, F = [], []; pr = [(u, .80 * (1 - u ** 3.4) ** .5 + .05 * (1 - u)) for u in np.linspace(.0, .94, 10)] + [(1.0, .30), (.965, .20), (1.0, .10), (.93, 0.), (0.001, 0.)]
    for i, (r, z) in enumerate(pr):
        for j in range(na):
            a = 2 * math.pi * j / na; d = abs(((a / (math.pi / 4) + .5) % 1) - .5) * (math.pi / 4) * r; kerbe = .17 * math.exp(-(d / .055) ** 2) * (i < 10) * min(1, r * 2.2) + (.12 * math.exp(-(r / .12) ** 2) if i < 10 else 0); w = (1 + .025 * math.sin(3 * a + saat) + .03 * math.cos(8 * a) * float(np.clip((r - .4) / .4, 0, 1))) * (1 - .045 * math.exp(-(d / .09) ** 2) * (r > .8)); kerbe = min(kerbe, max(z - .34, 0)) if i < 10 else 0; V.append((r * w * math.cos(a), r * w * math.sin(a), z - kerbe + .015 * math.sin(5 * a + saat) * r))
    for i in range(nr - 1):
        for j in range(na): F.append([i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j][::-1])
    return np.array(V), F
def brotstoff(name='kruste33', hell=(.62, .30, .085), dunkel=(.30, .105, .022), glut=0.):
    m = mat(name, Roughness=.72, Specular_IOR_Level=.3); n = N(m); co = n('TexCoord').outputs[3]; a = n('TexNoise', co, Scale=1.6, Detail=5., Roughness=.6); f = n('TexNoise', co, Scale=9., Detail=4.); q = n.misch(n.rampe(a, (.34, (0, 0, 0)), (.68, (1, 1, 1))), dunkel, hell); x = n('SeparateXYZ', co); mehl = n.rampe(n.rechne('ADD', f, n.rechne('MULTIPLY', x.outputs[2], .22)), (.72, (0, 0, 0)), (.90, (1, 1, 1))); q = n.misch(n.rechne('MULTIPLY', mehl, .35), q, tuple(min(1, c * 1.9 + .05) for c in hell)); n.v(q, n.b.inputs['Base Color']); b = n('Bump', Strength=.35, Distance=.05); n.v(f, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); return m
def kohlestoff(): m = brotstoff('kohle33', (.050, .047, .050), (.010, .010, .012)); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .62; return m
_L = {}
def laib(x, y, z, r, m, w=0., saat=0):
    k = (m.name, saat % 3, r)
    if k not in _L: V, F = laibnetz(saat % 3); o = netz('laib33', V, F, m, True); _L[k] = o.data
    else: o = bpy.data.objects.new('laib33', _L[k]); bpy.context.scene.collection.objects.link(o)
    o.location = (x, y, z); o.scale = (r, r, r * .95); o.rotation_euler = (0, 0, w); return o
def platz81(a=2.16):       # 81 Plätze, dicht gepackt um die Mitte
    P = [(i * a + (j % 2) * a / 2, j * a * .866) for i in range(-9, 10) for j in range(-9, 10)]; P.sort(key=lambda p: p[0] ** 2 + p[1] ** 2); return np.array(P[:81])
# ---- Backofen: gemauerter Bogen in der Wand bei y = Y, dahinter die Kuppel mit den Broten
def bogenfront(cx, y, z0, w, hs, X0, X1, Z1, tief, m, m_innen, n=36):       # Wand von X0 bis X1, z0 bis Z1 mit Bogenöffnung (halbe Breite w, gerade Höhe hs)
    I = [(cx - w, z0), (cx - w, z0 + hs * .5), (cx - w, z0 + hs)] + [(cx - w * math.cos(a), z0 + hs + w * .82 * math.sin(a)) for a in np.linspace(0, math.pi, n)[1:-1]] + [(cx + w, z0 + hs), (cx + w, z0 + hs * .5), (cx + w, z0)]; I = np.array(I); c = np.array([cx, z0 + hs * .6]); O = []
    for p in I: d = p - c; d = d / np.linalg.norm(d); L = [s_ for s_ in ((X1 - c[0]) / d[0] if d[0] > 1e-6 else 1e9, (X0 - c[0]) / d[0] if d[0] < -1e-6 else 1e9, (Z1 - c[1]) / d[1] if d[1] > 1e-6 else 1e9, (z0 - c[1]) / d[1] if d[1] < -1e-6 else 1e9)]; O.append(c + d * min(L))
    O = np.array(O); O[0] = (X0, z0); O[-1] = (X1, z0)
    for e in ((X0, Z1), (X1, Z1)): j = np.argmin(np.linalg.norm(O - e, axis=1)); O[j] = e
    k = len(I); V = [(x, y, z) for x, z in I] + [(x, y, z) for x, z in O]; netz('ofenfront', V, [[i, i + 1, k + i + 1, k + i] for i in range(k - 1)], m, False); V = [(x, y, z) for x, z in I] + [(x, y + tief, z) for x, z in I]; netz('ofenbogen', V, [[i, k + i, k + i + 1, i + 1] for i in range(k - 1)], m_innen, False)
OFEN = dict(x=0., y=8.5, z=10.4, w=4.3, hs=2.4, t=2.4, r=11.4)       # Mitte, Wand, Ofenboden, halbe Breite, gerade Höhe, Mauerdicke, Kuppelradius
def ofen(kohle=False, glut=1., brote=True, leer_=(), X0=-30, X1=30, Z1=34, wand=None, licht_=True, teller=True):
    o = OFEN; zi = glatt('ofenziegel', (.50, .20, .085), .85, .22, .5); zi2 = glatt('ofenziegel2', (.62, .29, .13), .85, .2, .6); inn = glatt('kuppel', (.34, .15, .075) if not kohle else (.20, .17, .15), .9, .25, .4); bo = glatt('ofenboden', (.42, .22, .12) if not kohle else (.30, .27, .24), .9, .25, .5); wa = wand or glatt('ofenwand', (.80, .47, .15), .9, .10, .12); bogenfront(o['x'], o['y'], o['z'], o['w'], o['hs'], X0, X1, Z1, o['t'], wa, inn); quader(((X0 + X1) / 2, o['y'] + .5, o['z'] / 2), (X1 - X0, 1., o['z']), wa, .02); r_ = np.random.default_rng(3)
    for i, a in list(enumerate(np.linspace(0, math.pi, 13)))[1:-1]: s_ = quader((0, 0, 0), (1.9, .7, 1.12), (zi, zi2)[i % 2], .10); s_.location = (o['x'] - (o['w'] + .95) * math.cos(a), o['y'] - .12, o['z'] + o['hs'] + (o['w'] * .82 + .95) * math.sin(a)); s_.rotation_euler = (0, a, 0)
    for q in (-1, 1): [quader((o['x'] + q * (o['w'] + 1.0), o['y'] - .15, o['z'] + .74 + 1.46 * j), (1.9, .7, 1.38), (zi, zi2)[(j + (q > 0)) % 2], .10) for j in range(2)]
    quader((o['x'], o['y'] - 1.3, o['z'] - .55), (15, 3.6, 1.1), glatt('ofensims', (.46, .36, .24), .8, .15), .12); cy = o['y'] + o['t'] + o['r'] - 1.2; A = np.linspace(0, math.pi / 2, 14); ku = dreh('kuppel', [(o['r'] * math.cos(a) ** .38 if a < 1.57 else .0001, 7.8 * math.sin(a) ** .75) for a in A], inn, 64, (o['x'], cy, o['z'])); bogenfront(o['x'], o['y'] + o['t'], o['z'], o['w'], o['hs'], -13, 13, o['z'] + 9.6, .01, inn, inn); [quader(c_, g_, inn, 0.) for c_, g_ in (((o['x'], cy, o['z'] + 9.3), (28, 28, .4)), ((o['x'], cy + 13, o['z'] + 4), (28, .4, 12)), ((-13.4, cy, o['z'] + 4), (.4, 28, 12)), ((13.4, cy, o['z'] + 4), (.4, 28, 12)))]; bm = bmesh.new(); bm.from_mesh(ku.data); w_ = o['w'] + .1; weg = [f for f in bm.faces if (lambda c: c.y < -o['r'] * .55 and abs(c.x) < w_ and c.z < o['hs'] + o['w'] * .8)(f.calc_center_median())]; bmesh.ops.delete(bm, geom=weg, context='FACES'); bm.to_mesh(ku.data); bm.free(); quader((o['x'], o['y'] + 14, o['z'] - .5), (2 * o['r'] + 2, 30, .98), bo, .0); R = {}
    if brote:
        m = kohlestoff() if kohle else brotstoff(); R['brote'] = [laib(o['x'] + p[0], cy + .3 + p[1], o['z'], 1.02, m, r_.uniform(0, 6.3), i) if i not in leer_ else None for i, p in enumerate(platz81(2.14))]; R['platz'] = [(o['x'] + p[0], cy + .3 + p[1]) for p in platz81(2.14)]
    if glut > 0 and licht_: R['glut'] = [punkt((o['x'] + q * 7.5, cy + 4.5, o['z'] + 3.4), 2300 * glut, (1, .34, .06), 1.6) for q in (-1, 1)] + [licht((o['x'], cy - 2, o['z'] + 6.4), (o['x'], cy - 6, o['z']), 1900 * glut, (1, .46, .14), 6)]; [setattr(l, 'visible_camera', False) for l in R['glut']]; gm, R['gs'] = licht_stoff('glut33', (1, .30, .04), 7. * glut); R['g0'] = [(l, l.data.energy) for l in R['glut']]; [dreh('glutstueck', [(.0001, -.3), (.5, -.1), (.45, .3), (.0001, .5)], gm, 8, (o['x'] + 10.3 * math.sin(a), cy + 10.3 * math.cos(a) - .2, o['z'] + .2)) for a in np.linspace(-1.7, 1.7, 34)]
    R['cy'] = cy; return R
def eisentuer():       # Ofentür aus Eisen mit zwei Griffen, Mitte = Ursprung, Griffe zeigen nach -y
    o = OFEN; ei = metall((.20, .19, .20), .5, name='ofeneisen'); w = o['w'] + .55; P = [(-w, 0)] + [(-w * math.cos(a), o['hs'] + w * .84 * math.sin(a)) for a in np.linspace(0, math.pi, 32)] + [(w, 0)]; n = len(P); V = [(x, -.16, z) for x, z in P] + [(x, .16, z) for x, z in P]; T = [netz('platte', V, [list(range(n)), list(range(n, 2 * n))[::-1]] + [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)], ei, False)]; gr = metall((.44, .42, .42), .35, name='griffeisen')
    for q in (-1, 1): T.append(rohr([(q * 1.6, -.1, 1.9), (q * 1.6, -1.25, 1.9), (q * 1.6, -1.35, 2.1), (q * 1.6, -1.35, 4.1), (q * 1.6, -1.25, 4.3), (q * 1.6, -.1, 4.3)], .17, gr, 12)); T += [dreh('niete', [(.0001, -.05), (.22, -.04), (.16, .08), (.0001, .1)], gr, 12, (0, 0, 0)) for _ in range(0)]
    for q in (-.62, .62): T.append(quader((0, -.20, o['hs'] * .9 + q * 2.6), (2 * w * .93, .12, .5), gr, .05))
    return leer('eisentuer', *T)
# ---- Backstube: wir stehen in der Mitte und sehen nach +y auf den Ofen; rechts (x = RX) ist der Laden zur Straße offen
RX = 14.; TUER = (-9.5, 6.2, 27.)       # offene Seite: y von, y bis, Höhe
def backstube(kohle=False, glut=1., bel=-.62, brote=True, regal=True, dunkel=0., amb=.80, **w):
    M = dict(wand=glatt('wand33', (.78, .44, .11), .9, .10, .12), sockel=glatt('sockel33', (.035, .24, .25), .7, .12, .3), strich=glatt('strich33', (.86, .78, .60), .8, .05), holz=glatt('holz33', (.27, .115, .040), .6, .25, .5), decke=glatt('decke33', (.70, .58, .38), .9, .06)); B_ = Bau(); R = ofen(kohle, glut, brote, wand=M['wand'], X0=-22, X1=RX + 3, Z1=31, **w); y = OFEN['y']
    B_.lage(0, y, 0); [B_.box('sockel', ((a + b_) / 2, .12, 4.3), (b_ - a, .5, 8.6)) for a, b_ in ((-22, -7.6), (7.6, RX))]; [B_.box('strich', ((a + b_) / 2, .16, 8.9), (b_ - a, .5, .45)) for a, b_ in ((-22, -7.6), (7.6, RX))]; B_.lage(-16, y - 20, 90); B_.box('wand', (0, -.5, 15.5), (44, 1, 31)); B_.box('sockel', (0, .1, 4.3), (44, .5, 8.6)); B_.box('strich', (0, .14, 8.9), (44, .5, .45)); B_.lage(RX, 0, -90); t0, t1, th = TUER
    B_.box('wand', (-(t1 + 20) / 2, -1, 15.5), (20 - t1, 2, 31)); B_.box('wand', (-(t0 - 25) / 2, -1, 15.5), (25 + t0, 2, 31)); B_.box('wand', (0, -1, (th + 31) / 2), (60, 2, 31 - th)); B_.box('holz', (-(t0 + t1) / 2, -1, th - .5), (t1 - t0 + 2, 2.6, 1.2)); B_.box('sockel', (-(t1 + 20) / 2, -.9, 4.3), (20 - t1 + .2, 2.4, 8.6)); B_.box('strich', (-(t1 + 20) / 2, -.9, 8.9), (20 - t1 + .22, 2.45, .45))
    B_.lage(0, 0, 0); B_.box('decke', (0, 8, 31.5), (60, 50, 1)); [B_.box('holz', (0, -u, 30.2), (60, 1.5, 1.8)) for u in np.arange(-22, 8, 6.)]
    if regal:
        B_.lage(0, y, 0); [B_.box('holz', (-13.2, 1.7, z), (8.6, 3.2, .5)) for z in (12.6, 17.2, 21.8)]; [B_.box('holz', (-13.2 + q * 4.0, 1.5, 15), (.5, 3.0, 15)) for q in (-1, 1)]; m = brotstoff('kruste34'); r = np.random.default_rng(8)
        if not kohle: [laib(-15.8 + 2.6 * i, y - 1.8, z + .25, 1.18, m, r.uniform(0, 6), i + int(z)) for z in (12.6, 17.2, 21.8) for i in range(3)]
    B_.fertig(M, .08); T = [glatt(f'ton33{i}', c, .5, .15, .8, .4) for i, c in enumerate(((.52, .22, .08), (.66, .50, .30), (.06, .24, .27)))]; R['kruege'] = [krug(x, y_, z, r_, h, T[i % 3]) for i, (x, y_, z, r_, h) in enumerate(((9.0, y - 1.5, 0, 1.5, 6.5), (11.9, y - 2.0, 0, 1.3, 5.4), (-6.3, y - 1.2, OFEN['z'], .62, 1.5), (6.4, y - 1.2, OFEN['z'], .70, 1.8), (7.9, y - 1.0, OFEN['z'] * 0, .9, 3.6)))]; sa = glatt('sack33', (.70, .60, .44), .95, .1); [dreh('sack', [(.0001, 0), (2.4, 0), (2.9, 2.2), (2.6, 5.4), (1.3, 6.9), (.8, 7.3), (1.4, 8.1), (.0001, 7.9)], sa, 24, (x, y_, 0)) for x, y_ in ((-9.5, 2.5), (-12.5, -3.5))]; netz('fussboden', [(-30, -40, 0), (RX + 2, -40, 0), (RX + 2, y + 1, 0), (-30, y + 1, 0)], [(0, 1, 2, 3)], fliesen((.64, .50, .32), (.36, .15, .07), 3.6)); return R
# ---- Vesuv mit der Wolke wie eine Pinie
def hoehenstoff(name, *stufen, rau=.95, z0=0., z1=1., bump=.5, skala=.06, glut=None):       # Farbe nach Höhe (Objektkoordinaten)
    m = mat(name, Roughness=rau, Specular_IOR_Level=.1); n = N(m); co = n('TexCoord').outputs[3]; z = n.rechne('DIVIDE', n.rechne('SUBTRACT', n('SeparateXYZ', co).outputs[2], z0), z1 - z0); no = n('TexNoise', co, Scale=skala, Detail=7., Roughness=.62); u = n.rechne('ADD', z, n.rechne('MULTIPLY', n.rechne('SUBTRACT', no, .5), .30)); q = n.rampe(u, *stufen, art='LINEAR'); f = n('TexNoise', co, Scale=skala * 3.2, Detail=6., Roughness=.65); q = n.misch(n.rampe(f, (.36, (.0, .0, .0)), (.66, (.55, .55, .55))), q, tuple(c * 1.5 for c in stufen[len(stufen) // 2][1])); n.v(q, n.b.inputs['Base Color']); b = n('Bump', Strength=bump, Distance=3.); n.v(f, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); v = None
    if glut: g = n.rampe(z, *glut, art='LINEAR'); n.v(g, n.b.inputs['Emission Color']); v = n('Value'); v.outputs[0].default_value = 1.; n.v(v.outputs[0], n.b.inputs['Emission Strength']); v = v.outputs[0]
    return m, v
def vesuv(x=0., y=420., hoch=96., breit=210., asche=False, kappe=1.):
    g, h = 72, 120; r_ = np.random.default_rng(5); ph = r_.uniform(0, 6.3, 6); V = []
    for i in range(g):
        u = (i / (g - 1)) ** 1.1
        for j in range(h): a = 2 * math.pi * j / h; rip = sum(math.sin(a * f + p) * s_ for f, p, s_ in ((7, ph[0], .035), (13, ph[1], .03), (23, ph[2], .018))) * math.sin(math.pi * min(1, u * 1.3)) ; z = hoch * ((1 - u) ** 1.55 + rip); z = min(z, hoch * .90 * kappe - 5 * max(0, 1 - u * 14)) if u < .10 else z; V.append((breit * u * math.cos(a), breit * u * math.sin(a) * .8, z))
    F = [[i * h + j, i * h + (j + 1) % h, (i + 1) * h + (j + 1) % h, (i + 1) * h + j][::-1] for i in range(g - 1) for j in range(h)]
    m, _ = hoehenstoff('vesuv', (.0, (.075, .16, .045)), (.28, (.10, .17, .055)), (.50, (.20, .15, .085)), (.85, (.17, .11, .085)), z1=hoch) if not asche else hoehenstoff('vesuv', (.0, (.36, .34, .33)), (.5, (.30, .28, .28)), (.9, (.24, .22, .22)), z1=hoch); o = netz('vesuv', V, F, m, True); o.location = (x, y, 0); return o
def qualm(P, name='qualm', stufen=None, z1=260., glut=True, sub_=3, saat=0):       # P: [(x, y, z, r)] viele Ballen zu einer großen Wolke
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub_, radius=1.); E = np.array([v.co[:] for v in bm.verts]); Fe = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); r_ = np.random.default_rng(saat); V, F = [], []
    for i, (x, y, z, r) in enumerate(P): p = r_.uniform(0, 6.3, (3, 3)); d = sum(s_ * np.sin(E @ (r_.normal(size=(3,)) * f) + p[j, 0]) for j, (f, s_) in enumerate(((2.6, .13), (4.4, .09), (7.5, .06)))); V.append(E * (r * (1 + d))[:, None] + [x, y, z]); F.append(Fe + i * len(E))
    m, v = hoehenstoff(name, *(stufen or ((.0, (.20, .075, .045)), (.14, (.17, .11, .09)), (.45, (.20, .165, .15)), (1., (.30, .26, .25)))), z1=z1, bump=.9, skala=.035, glut=((.0, (1., .16, .02)), (.10, (.75, .09, .01)), (.26, (.05, .008, .003)), (.40, (0, 0, 0))) if glut else None); o = netz(name, np.concatenate(V), np.concatenate(F).tolist(), m, True); return o, v
def pinie(x=0., y=420., z=84., gr=1., saat=1):       # Ausbruch: Stamm und Schirm
    r = np.random.default_rng(saat); P = []
    for h in np.arange(0, 190, 8.5): R_ = 9 + h * .055; P += [(R_ * .9 * math.cos(a), R_ * .9 * math.sin(a), h, r.uniform(.85, 1.15) * (10 + h * .055)) for a in r.uniform(0, 6.3, 3)]
    for i in range(70): a, q = r.uniform(0, 6.3), r.uniform(0, 1) ** .6; P.append((118 * q * math.cos(a), 95 * q * math.sin(a), 196 + 26 * (1 - q) + r.uniform(-9, 12) + 10 * q, r.uniform(20, 34) * (1.12 - .45 * q)))
    o, v = qualm(P, 'pinie', saat=saat); o.location = (x, y, z); o.scale = (gr,) * 3; return o, v
# ---- Steine aus dem Himmel
class Steine:
    def __init__(s, n, x=(-20, 20), y=(2, 60), z=46., v=78., gr=(.16, .42), saat=0, boden=0., voll=.0):       # voll: Anteil, der schon liegt
        r = np.random.default_rng(saat); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.); s.E = np.array([q.co[:] for q in bm.verts]); Fe = np.array([[q.index for q in f.verts] for f in bm.faces]); bm.free(); s.n = n; s.g = r.uniform(*gr, n); s.P = np.c_[r.uniform(*x, n), r.uniform(*y, n)]; s.t0 = np.where(r.random(n) < voll, -9., r.uniform(-.55, 3.4, n)); s.z, s.v, s.b = z, v * r.uniform(.85, 1.15, n), boden; s.R = [np.array(Matrix.Rotation(a, 3, Vector(q))) for a, q in zip(r.uniform(0, 6, n), r.normal(size=(n, 3)))]; s.w = r.uniform(-.8, .8, (n, 2)); s.o = netz('steine33', np.concatenate([s.E * g for g in s.g]), np.concatenate([Fe + i * len(s.E) for i in range(n)]).tolist(), glatt('bims', (.46, .42, .39), .95, .2, 1.), False); s.setze(0)
    def setze(s, t):
        V = []
        for i in range(s.n):
            q = t - s.t0[i]; z = s.z - s.v[i] * q; f = s.z / s.v[i]
            if q < 0: z = s.z + 200
            x, y = s.P[i]
            if q > f: k = min(q - f, .5); z = s.b + s.g[i] * .6 + max(0, 9 * k - 32 * k * k) * .5; x += s.w[i, 0] * k * 3; y += s.w[i, 1] * k * 3
            V.append(s.E @ s.R[i].T * s.g[i] + [x, y, z])
        s.o.data.vertices.foreach_set('co', np.concatenate(V).ravel()); s.o.data.update()
# ---- die Straße: bunte Häuser, hohe Gehsteige, Trittsteine; läuft nach +y
ROEM = dict(ocker=(.82, .48, .12), lachs=(.74, .33, .20), creme=(.84, .72, .48), tuerkis=(.10, .40, .39), blau=(.20, .40, .56), oliv=(.44, .46, .17))
def roemhaus(B_, x, y, grad, b, farbe, sockel, h=38., laden=1, markise=None, saat=0, licht=0.):
    B_.lage(x, y, grad); r = np.random.default_rng(saat); B_.box(farbe, (0, -15, h / 2), (b, 30, h)); B_.box(sockel, (0, .15, 5.2), (b + .1, .6, 10.4)); B_.box('strich', (0, .2, 10.8), (b + .1, .6, .5)); B_.box('strich', (0, .5, h - .7), (b + .6, 1.2, 1.2)); q_ = b * .24 * (1 if saat % 2 else -1)
    if laden: B_.box('dunkel' if r.random() > licht else 'glut', (q_, .30, 11.0), (12.5, .6, 17.0)); [B_.box('holz', (q_ + s_ * 6.6, .55, 10.6), (.9, .9, 19)) for s_ in (-1, 1)]; B_.box('holz', (q_, .55, 20.0), (14.2, .9, 1.0)); B_.box('stein', (q_ - 1.6, 1.9, 4.6), (9.2, 3.2, 9.2)); B_.box('strich', (q_ - 1.6, 1.9, 9.4), (9.6, 3.6, .5))
    if markise:
        for i in range(8): B_.box(markise if i % 2 else 'strich', (q_ - 7 + 2 * i, 3.9, 20.3), (2.0, 7.6, .25), 0, 24); B_.box(markise if i % 2 else 'strich', (q_ - 7 + 2 * i, 7.35, 17.9), (2.0, .22, 1.9))
    t = -q_ * 1.15; B_.box('tuer', (t, .28, 8.2), (6.2, .6, 16.4)); [B_.box('strich', (t + s_ * 3.6, .5, 8.5), (1.0, .9, 17)) for s_ in (-1, 1)]; B_.box('strich', (t, .5, 17.3), (8.4, .9, 1.2))
    for u in np.linspace(-b * .33, b * .33, 3): hell_ = r.random() < licht; B_.box('glut' if hell_ else 'dunkel', (u, .2, h * .72), (3.2, .5, 4.4)); [B_.box('holz', (u + s_ * 1.95, .45, h * .72), (.6, .7, 5.4)) for s_ in (-1, 1)]; [B_.box('holz', (u, .45, h * .72 + s_ * 2.5), (4.4, .7, .6)) for s_ in (-1, 1)]
    B_.netz(farbe, [(-b / 2, .0, h - .2), (b / 2, .0, h - .2), (b / 2, -24, h - .2), (-b / 2, -24, h - .2), (-b / 2, .0, h + 1.2), (b / 2, .0, h + 1.2), (b / 2, -19, h + 8.6), (-b / 2, -19, h + 8.6)], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)]); k = 7
    for j in range(k): B_.box('ziegel' if (j + saat) % 2 else 'ziegel2', (0, 3.6 - 3.4 * j, h + .9 + 1.35 * j), (b + 2.6, 4.2, .7), 0, 21)
    for u in np.arange(-b / 2, b / 2 + 1, 2.9): B_.box('ziegel2', (u, 3.9, h + .75), (.9, 3.8, .9), 0, 21)
def strassenstoffe(dunkel=0.): d = 1 - .25 * dunkel; M = {k: glatt('r_' + k, tuple(c * d for c in v), .9, .14, .14) for k, v in ROEM.items()}; M.update(s_rot=glatt('s_rost', (.34, .10, .05), .8, .15), s_blau=glatt('s_blau', (.05, .16, .28), .8, .15), s_gruen=glatt('s_gruen', (.05, .20, .12), .8, .15), s_gelb=glatt('s_gelb', (.58, .34, .06), .8, .15), strich=glatt('strich33', (.86, .78, .60), .8, .05), dunkel=glatt('dunkel33', (.035, .030, .035), .8), tuer=glatt('tuer33', (.20, .085, .03), .6, .25, .5), holz=glatt('holz33', (.27, .115, .040), .6, .25, .5), stein=glatt('stein33', (.62, .55, .44), .85, .15), ziegel=glatt('dach1', (.56, .20, .075), .8, .22, .5), ziegel2=glatt('dach2', (.44, .14, .05), .8, .22, .5), gehweg=glatt('gehweg', (.52, .45, .35), .9, .18, .3), m_blau=glatt('m_blau', (.06, .22, .40), .8, .05), m_gruen=glatt('m_gruen', (.06, .28, .16), .8, .05), m_gelb=glatt('m_gelb', (.80, .46, .07), .8, .05), glut=licht_stoff('fenster33', (1, .58, .20), 2.4)[0]); return M
def strasse(breit=23., laenge=150., licht=0., dunkel=0., y0=-45., saat=0, niedrig=True):
    B_ = Bau(); K = list(ROEM); so = ('s_rot', 's_blau', 's_gruen', 's_gelb'); ma = ('m_blau', None, 'm_gruen', 'm_gelb', None); i = saat
    for q, grad in ((-1, 90), (1, -90)):
        y = y0; j = 0 if q < 0 else 3
        while y < laenge:
            b = (34, 30, 37, 31, 35)[(i + j) % 5]; h = (40, 33, 44, 36)[(i + 2 * j) % 4] * (1 - .28 * max(0, min(1, y / laenge)) if niedrig else 1); roemhaus(B_, q * breit, y + b / 2, grad, b - .6, K[(i * 2 + j) % 6], so[(i + j * 3) % 4], h, 1, ma[(i + j) % 5], i + 3 * j, licht); y += b; i += 1
        B_.lage(q * (breit - 3.2), 0, 0); B_.box('gehweg', (0, 0, .8), (7.0, 2 * laenge, 1.6)); B_.box('strich', (-q * 3.3, 0, .82), (.6, 2 * laenge, 1.66))
    O = B_.fertig(strassenstoffe(dunkel), .10); netz('pflaster', [(-60, -120, 0), (60, -120, 0), (60, 420, 0), (-60, 420, 0)], [(0, 1, 2, 3)], pflasterstoff((.20, .19, .20), (.34, .31, .30), (.27, .25, .24))); st = glatt('tritt', (.42, .39, .37), .85, .2, .5)
    for yy in (33,): [dreh('trittstein', [(.0001, 1.5), (2.2, 1.45), (2.5, 1.2), (2.6, 0)], st, 22, (x, yy, 0)) for x in (-9.5, -3.2, 3.2, 9.5)]
    return O
class Himmel:       # Himmel, der sich verdunkeln lässt: dunkel(u) von 0 (Tag) bis 1 (Aschenacht)
    def __init__(s, oben=(.055, .25, .66), unten=(.60, .80, .95), wolke=(1, .97, .92), amb=(.70, .80, 1.), ambst=.55, menge=.56, nacht=(.030, .022, .026), horizont=(.60, .17, .05), st=1.1, nachtamb=.42):
        himmelsbild(oben, unten, wolke, st, amb, ambst, menge); w = bpy.context.scene.world; n = N.__new__(N); n.m, n.t, n.b = w, w.node_tree, None; bg = w.node_tree.nodes['Background']; c0, s0 = bg.inputs[0].links[0].from_socket, bg.inputs[1].links[0].from_socket; z = n('SeparateXYZ', n('TexCoord').outputs[0]).outputs[2]; d = n('TexCoord').outputs[0]; no = n('TexNoise', n('Mapping', d, Scale=(2.2, 2.2, 5.)), Scale=1.6, Detail=6., Roughness=.6); z2 = n.rechne('ADD', z, n.rechne('MULTIPLY', n.rechne('SUBTRACT', no, .5), .22)); q = n.rampe(z2, (.0, horizont), (.10, tuple(c * .42 for c in horizont)), (.26, tuple(c * 1.6 for c in nacht)), (.60, nacht), art='LINEAR'); s.v = n('Value'); n.v(n.misch(s.v.outputs[0], c0, q), bg.inputs[0]); n.v(n.rechne('MULTIPLY', s0, n.rechne('SUBTRACT', 1., n.rechne('MULTIPLY', s.v.outputs[0], 1 - nachtamb))), bg.inputs[1]); lp = n('LightPath').outputs[0]; n.v(n.rechne('ADD', n.rechne('MULTIPLY', lp, 1.), n.rechne('MULTIPLY', n.rechne('SUBTRACT', 1., lp), bg.inputs[1].links[0].from_socket)), bg.inputs[1]); s.dunkel(0)
    def dunkel(s, u): s.v.outputs[0].default_value = float(u)
def ascheflocken(n=160, box=((-14, 14), (3, 40), (2, 30)), saat=0, gr=(.03, .09)):
    r = np.random.default_rng(saat); P = np.stack([r.uniform(*q, n) for q in box], 1); g = r.uniform(*gr, n); ph = r.uniform(0, 6.3, n); D = []
    for i in range(n): R = np.array(Matrix.Rotation(r.uniform(0, 6.3), 3, Vector(r.normal(size=3)))); w = np.sort(r.uniform(0, 2 * math.pi, 6)); l = r.uniform(.55, 1., 6); D.append((np.c_[np.cos(w) * l, np.sin(w) * l, np.zeros(6)] @ R.T) * g[i])
    D = np.concatenate(D); o = netz('flocken', np.repeat(P, 6, 0) + D, [list(range(6 * i, 6 * i + 6)) for i in range(n)], glatt('flocke', (.50, .47, .45), .95), False)
    def setze(t, v=2.2): q = P.copy(); H_ = box[2][1] - box[2][0]; q[:, 2] = box[2][0] + (q[:, 2] - box[2][0] - v * t) % H_; q[:, 0] += .5 * np.sin(t * 1.3 + ph); o.data.vertices.foreach_set('co', (np.repeat(q, 6, 0) + D).ravel()); o.data.update()
    setze(0); return setze
