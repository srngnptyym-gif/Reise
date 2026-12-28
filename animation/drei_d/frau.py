import os
# Beispiel 1: Radium Girl (frei erfundene Person, 1920er). Ein Bild: frau.py <Datei> <Breite> <Proben> <Bildnummern …>   (30 Bilder je Sekunde)
import sys, time; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from mensch import *
from mathutils.bvhtree import BVHTree
from karten import karten
rng = np.random.default_rng(7)
E1 = 'expression/units/caucasian/'
GRUND = {'macrodetails/caucasian-female-young': 1, 'macrodetails/universal-female-young-averagemuscle-averageweight': .55, 'macrodetails/universal-female-young-averagemuscle-minweight': .45,
  'head/head-oval': .5, 'eyes/l-eye-scale-incr': .45, 'eyes/r-eye-scale-incr': .45, 'chin/chin-width-decr': .35, 'cheek/l-cheek-bones-incr': .5, 'cheek/r-cheek-bones-incr': .5,
  'mouth/mouth-upperlip-volume-incr': .7, 'mouth/mouth-lowerlip-volume-incr': .6, 'nose/nose-scale-horiz-decr': .5, 'mouth/mouth-scale-horiz-incr': .25}
P = {'laecheln': {E1 + 'mouth-corner-puller': 1}, 'zaehne': {E1 + 'mouth-parling': 1}, 'offen': {E1 + 'mouth-open': 1}, 'hoch': {E1 + 'mouth-upward-retraction': 1}, 'breit': {E1 + 'mouth-retraction': 1},
  'zuL': {E1 + 'eye-left-closure': 1}, 'zuR': {E1 + 'eye-right-closure': 1}, 'slit': {E1 + 'eye-left-slit': 1, E1 + 'eye-right-slit': 1}, 'auf': {E1 + 'eye-left-opened-up': 1, E1 + 'eye-right-opened-up': 1},
  'brauen': {E1 + 'eyebrows-left-extern-up': .5, E1 + 'eyebrows-right-extern-up': .5, E1 + 'eyebrows-left-up': .7, E1 + 'eyebrows-right-up': .7}}
glatt = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))
def drehe(p, kipp=0, dreh=0, nick=0):       # Kopf bewegen (Grad), Hals läuft weich mit; MakeHuman-Koordinaten
    c = np.array([0, 5.75, .15]); k = glatt((p[..., 1] - 5.3) / .95)[..., None]; q = p - c
    for a, (i, j) in ((nick, (1, 2)), (dreh, (2, 0)), (kipp, (0, 1))):
        w = np.radians(a) * k[..., 0]; x, y = q[..., i].copy(), q[..., j].copy(); q[..., i] = x * np.cos(w) - y * np.sin(w); q[..., j] = x * np.sin(w) + y * np.cos(w)
    return q + c
class Teil:       # Netz, das jedes Bild neue Punkte bekommt
    def __init__(s, o, idx=None): s.o, s.idx = o, idx
    def setze(s, p): s.o.data.vertices.foreach_set('co', B(p).astype(np.float32).ravel()); s.o.data.update()
def attr(o, name, w): a = o.data.attributes.new(name, 'FLOAT', 'POINT'); a.data.foreach_set('value', np.asarray(w, np.float32))

GLUT = (.015, 1., .46)
STIL = os.environ.get('STIL') == '1'       # gezeichneter Stil: große Augen, kleine Nase, kräftige Strähnen, keine Hauttiefe
def dehne(p, c, k, r0, r1): q = p - np.array(c); d = np.linalg.norm(q, axis=-1); w = 1 - glatt((d - r0) / (r1 - r0)); return p + q * (np.array(k) - 1) * w[..., None]
def stilform(p, augen):
    p = dehne(p, (0, 6.56, 1.35), (.86, .88, .86), .12, .55); p = dehne(p, (0, 6.37, 1.30), (.86, 1.06, 1.), .24, .52); p = p.copy(); k = glatt((6.55 - p[:, 1]) / .5) * glatt((p[:, 1] - 5.75) / .25); p[:, 0] *= 1 - .10 * k
    for c in augen: p = dehne(p, c, (1.34,) * 3, .21, .56); w = 1 - glatt((np.linalg.norm(p - c, axis=1) - .3) / .32); p = p + w[:, None] * np.array([np.sign(c[0]) * .045, .0, .0])
    for x in (.50, -.50): p = dehne(p, (x, 6.50, .95), (1.07, 1.05, 1.07), .10, .50)       # rundere Wangen
    return p
class Frau(Mensch):
    def __init__(s):
        super().__init__(GRUND, P); s.werte = []       # Knoten, deren Wert je Bild gesetzt wird
        v = s.v; s.nk = 13380; ohr = (np.abs(v[:, 0]) > .745) & (v[:, 1] > 6.3) & (v[:, 1] < 7.2) & (v[:, 2] < .75); v[ohr, 0] = np.sign(v[ohr, 0]) * (.745 + (np.abs(v[ohr, 0]) - .745) * .12)       # Ohren liegen unter dem Haar flach an
        # ---- Haut
        lip = sum(np.abs(ziel(f'mouth/mouth-{a}lip-volume-incr')).max(1) / np.abs(ziel(f'mouth/mouth-{a}lip-volume-incr')).max() for a in ('upper', 'lower'))
        gl = lambda c, r: np.exp(-(((v - np.array(c)) / np.array(r)) ** 2).sum(1))
        rot = .8 * (gl((.48, 6.52, 1.15), (.26, .2, .5)) + gl((-.48, 6.52, 1.15), (.26, .2, .5))) + .5 * gl((0, 6.5, 1.6), (.16, .12, .2)); lid = gl((.3, 6.86, 1.2), (.24, .07, .4)) + gl((-.3, 6.86, 1.2), (.24, .07, .4))
        staub = gl((.5, 6.45, 1.1), (.3, .3, .5)) + gl((-.42, 6.6, 1.1), (.3, .25, .5)) + gl((0, 6.6, 1.5), (.14, .3, .3)) + .6 * gl((.1, 6.1, 1.2), (.3, .2, .5)) + .35 * gl((0, 7.1, 1.3), (.5, .2, .5)) + .3
        v0 = v.copy()
        if STIL:
            au = [(lambda e: (e.min(0) + e.max(0)) / 2)(v0[s.gruppe_v(f'helper-{g}-eye')]) for g in 'lr']; s.v = v = stilform(v0, au); s.posen = {k: stilform(v0 + d, au) - v for k, d in s.posen.items()}
        s.haut = mat('haut', Roughness=.42, Subsurface_Weight=.0 if STIL else 1., Subsurface_Scale=.045, IOR=1.4); n = N(s.haut); n.b.inputs['Subsurface Radius'].default_value = (1, .32, .16)
        co = n('Attribute', attribute_name='ruhe').outputs[1]; A = lambda a: n('Attribute', attribute_name=a).outputs[2]; fl = n('TexNoise', co, Scale=5., Detail=6., Roughness=.6); fe = n('TexNoise', co, Scale=38., Detail=3.)
        f = n.misch(n.rampe(fl, (.35, (0, 0, 0)), (.68, (1, 1, 1))), (.70, .44, .335), (.63, .355, .262)); f = n.misch(n.rechne('MULTIPLY', n.rampe(fe, (.52, (0, 0, 0)), (.72, (1, 1, 1))), .16), f, (.42, .20, .13))
        f = n.misch(n.rechne('MULTIPLY', A('rot'), .55), f, (.66, .24, .19)); f = n.misch(n.rechne('MULTIPLY', A('lid'), .38), f, (.30, .15, .14)); f = n.misch(n.rechne('MULTIPLY', n.rampe(A('lippe'), (.03, (0, 0, 0)), (.22, (1, 1, 1))), .70), f, (.42, .085, .08))
        ka = karten(); bi = bpy.data.images.new('karten', ka.shape[1], ka.shape[0], float_buffer=True); bi.colorspace_settings.name = 'Non-Color'; bi.pixels.foreach_set(ka.astype(np.float32).ravel()); bi.update()
        xyz = n('SeparateXYZ', co); kt = n('TexImage', n('CombineXYZ', n.rechne('MULTIPLY_ADD', xyz.outputs[0], .5, .5), n.rechne('MULTIPLY_ADD', xyz.outputs[2], 1 / 2.3, -5.6 / 2.3), 0.)); kt.image = bi; kt.extension = 'EXTEND'; ks = n('SeparateColor', kt.outputs[0])
        f = n.misch(n.rechne('MULTIPLY', ks.outputs[1], .40), f, (.33, .135, .07)); f = n.misch(n.rechne('MULTIPLY', ks.outputs[0], .13 if STIL else .24), f, (.30, .10, .07))
        n.v(f, n.b.inputs['Base Color']); por = n('TexVoronoi', co, Scale=46., feature='F1'); falt = n('TexNoise', co, Scale=24., Detail=6., Roughness=.7)
        b1 = n('Bump', Strength=.16, Distance=.012); n.v(por, b1.inputs['Height']); b2 = n('Bump', Strength=.22, Distance=.014); n.v(falt, b2.inputs['Height']); n.v(b1.outputs[0], b2.inputs['Normal']); b3 = n('Bump', Strength=.22 if STIL else .75, Distance=.035, invert=True); n.v(ks.outputs[0], b3.inputs['Height']); n.v(b2.outputs[0], b3.inputs['Normal']); n.v(b3.outputs[0], n.b.inputs['Normal'])
        n.v(n.misch(n.rampe(A('lippe'), (.03, (0, 0, 0)), (.22, (1, 1, 1))), n.rampe(fl, (.3, (.36,) * 3), (.7, (.5,) * 3)), (.24, .24, .24)), n.b.inputs['Roughness'])
        s.leuchtstaub(n, co, A('staub'), 62.)
        st = n.b.inputs['Emission Strength'].links[0].from_socket; s.lipw, s.know = n('Value'), n('Value'); s.lipw.outputs[0].default_value = s.know.outputs[0].default_value = 0
        lf = n.rechne('MULTIPLY', n.rechne('MULTIPLY', n.rampe(A('lippe'), (.05, (0, 0, 0)), (.32, (1, 1, 1))), n.rampe(n('TexNoise', co, Scale=5., Detail=3.), (.30, (.55,) * 3), (.64, (1, 1, 1)))), s.lipw)
        n.v(n.rechne('ADD', n.rechne('ADD', st, lf), n.rechne('MULTIPLY', ks.outputs[2], s.know)), n.b.inputs['Emission Strength'])
        k = s.teil('koerper', 'body', s.haut); sub(k, 2); k['idx'] = 0
        s.lipi = np.where(np.asarray(lip)[:s.nk] > .3)[0]
        for a, w in (('lippe', lip), ('rot', rot), ('lid', lid), ('staub', staub)): attr(k, a, w[:s.nk])
        k.data.attributes.new('ruhe', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', B(v0[:s.nk]).astype(np.float32).ravel())
        s.koerper = Teil(k)
        s.bvh = BVHTree.FromPolygons([tuple(p) for p in v[:s.nk]], [[a for a, _ in p] for p in s.f['body']])
        # ---- Augen
        am = augenhaut((.07, .14, .17), (.26, .36, .33)); s.augen = []
        for g in 'lr':
            e = v[s.gruppe_v(f'helper-{g}-eye')]; c = (e.min(0) + e.max(0)) / 2; r = (e.max(0) - e.min(0)).max() / 2; s.augen.append((auge(B(c), r * .975, am, 'auge_' + g), c, r))
        s.zaehne_bauen(); s.haare_bauen(); s.kleid_bauen(); s.pinsel_bauen()
    def formen(s, o, wie): pass       # Mimik wird je Bild direkt in die Punkte gerechnet
    def leuchtstaub(s, n, co, maske, sk):       # feiner Leuchtstaub: nur sichtbar, wenn der Wert 'dunkel' hochgeht
        vo = n('TexVoronoi', co, Scale=sk, feature='F1'); gr = n('TexNoise', co, Scale=sk * .22, Detail=2.); pu = n.rampe(vo, (.0, (1, 1, 1)), (.20, (0, 0, 0))); wo = n('TexNoise', co, Scale=sk * .07, Detail=6., Roughness=.72)
        z = n('SeparateColor', vo.outputs[1]); wahl = n.rampe(z.outputs[0], (.25, (0, 0, 0)), (1., (1, 1, 1))); w = n('Value'); w.outputs[0].default_value = 0; s.werte.append(w)
        st = n.rechne('MULTIPLY', n.rechne('MULTIPLY', pu, wahl), n.rechne('MULTIPLY', n.rampe(gr, (.36, (.03,) * 3), (.66, (1, 1, 1))), maske)); st = n.rechne('ADD', st, n.rechne('MULTIPLY', n.rechne('MULTIPLY', n.rampe(wo, (.47, (0, 0, 0)), (.74, (1, 1, 1))), maske), .008)); st = n.rechne('MULTIPLY', st, w)
        n.b.inputs['Emission Color'].default_value = (*GLUT, 1); n.v(st, n.b.inputs['Emission Strength'])
    def zaehne_bauen(s):
        m = mat('zahn', Roughness=.12, Subsurface_Weight=.4, Subsurface_Scale=.03, Coat_Weight=.5); n = N(m); a = n('Attribute', attribute_name='glut', attribute_type='OBJECT').outputs[2]; co = n('TexCoord').outputs[3]
        fl = n('TexNoise', co, Scale=14., Detail=3.); d = n.rampe(n.rechne('ADD', n.rechne('MULTIPLY', a, 1.25), n.rechne('MULTIPLY', n.rechne('SUBTRACT', fl, .5), .9)), (.35, (0, 0, 0)), (.6, (1, 1, 1)))
        n.v(n.misch(d, (.74, .66, .52), (.50, .80, .60)), n.b.inputs['Base Color']); w = n('Value'); s.zahnlicht = w; n.b.inputs['Emission Color'].default_value = (*GLUT, 1); n.v(n.rechne('MULTIPLY', n.rechne('MULTIPLY', d, w), n.rechne('MULTIPLY', n.rampe(fl, (.3, (.6,) * 3), (.7, (1, 1, 1))), n.rampe(n('LayerWeight', Blend=.5).outputs[1], (.30, (1, 1, 1)), (.72, (.12,) * 3)))), n.b.inputs['Emission Strength'])
        gm = mat('gaumen', Base_Color=(.42, .10, .09, 1), Roughness=.25, Subsurface_Weight=.5, Subsurface_Scale=.04); s.zahn = []; s.gaumen = []
        for wo, br, ho, r in (('upper', (.100, .080, .086, .078, .074, .1), (.150, .134, .140, .12, .11, .10), 1), ('lower', (.054, .06, .07, .07, .07, .1), (.095, .095, .102, .09, .085, .08), -1)):
            gi = s.gruppe_v(f'helper-{wo}-teeth'); g = s.v[gi]; o = s.teil('g' + wo, f'helper-{wo}-teeth', gm); sub(o, 1); mi = g.mean(0); s.gaumen.append((Teil(o), gi, mi + np.array([0, .035 * r, -.045])))
            zv = g[:, 2].max() - .02; kante = (g[:, 1].min() - .052 if r > 0 else g[:, 1].max() - .03); bg = lambda x: zv - 2.6 * x * x - 6 * x ** 4
            for sg in (1, -1):
                x = 0.
                for j in range(6):
                    xm = x + br[j] * .5 * .94; st = np.arctan(5.2 * xm + 24 * xm ** 3); xm = x + br[j] / 2 * np.cos(st * .8); x += br[j] * np.cos(st * .9) * 1.0
                    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=1); z = bpy.context.object; z.name = f'zahn_{wo}_{sg}_{j}'; q = np.empty(len(z.data.vertices) * 3); z.data.vertices.foreach_get('co', q); q = q.reshape(-1, 3)
                    e = .34; q = np.sign(q) * np.abs(q) ** e; q /= np.maximum(1, (np.abs(q) ** 6).sum(1) ** (1 / 6))[:, None]; u = q[:, 2] * r       # Zahnform: Kasten mit runden Kanten, zum Zahnfleisch schmaler
                    spitz = {2: .28}.get(j, .05); q[:, 0] *= br[j] * .515 * (1 - .10 * np.clip(u, -1, 1)); q[:, 1] *= .045 * (1 + .15 * u); q[:, 2] = q[:, 2] * ho[j] / 2 + (r * spitz * ho[j] * .5 * (np.abs(q[:, 0]) / (br[j] / 2)) ** 1.5 * (u < 0))
                    c, si = np.cos(st * sg), np.sin(st * sg); qq = np.stack([q[:, 0] * c + q[:, 1] * si, q[:, 2], -(q[:, 0] * si * 1. - q[:, 1] * c) * 1.], -1); qq[:, 2] = -q[:, 0] * si + q[:, 1] * c
                    lag = [0, .006, -.004, .004, .008, .01][j]; mitte = np.array([sg * xm, kante + r * (ho[j] / 2 + lag), bg(xm) - .02]); z.data.shade_smooth(); z.data.materials.append(m); z['glut'] = 0.
                    s.zahn.append((Teil(z), qq + mitte, gi, wo, sg * xm, z))
    def haare_bauen(s):
        hm = haarfarbe((.055, .022, .011), .28); v = s.v; mitte = np.array([0, 7.0, .35]); f = [[a for a, _ in p] for p in s.f['body']]; tri = np.array([t for q in f for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])) if len(q) == 4]); c = v[tri].mean(1)
        zs = c[:, 2]; linie = np.interp(zs, [-.6, .1, .35, .62, .95, 1.15, 1.3], [6.45, 6.55, 6.95, 7.12, 7.36, 7.46, 7.5]); ok = (c[:, 1] > linie) & ~((np.abs(c[:, 0]) > .77) & (c[:, 1] < 7.05) & (zs > -.05)); tri = tri[ok]
        fl = np.linalg.norm(np.cross(v[tri[:, 1]] - v[tri[:, 0]], v[tri[:, 2]] - v[tri[:, 0]]), axis=1); n = 2600; w = tri[rng.choice(len(tri), n, p=fl / fl.sum())]; r = rng.random((n, 2)); r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r)
        wz = v[w[:, 0]] * (1 - r.sum(1))[:, None] + v[w[:, 1]] * r[:, :1] + v[w[:, 2]] * r[:, 1:]; krone = np.array([.0, 7.9, .05]); p = 15; str_ = np.zeros((n, p, 3))
        for i in range(n):
            x = wz[i].copy(); ho, no, _, _ = s.bvh.find_nearest(Vector(x)); no = np.array(no); ra = x - krone; ra[1] = 0; ra /= np.linalg.norm(ra) + 1e-6; az = abs(math.degrees(math.atan2(x[0], x[2] - .25)))
            pony = glatt((58 - az) / 8) * (x[1] > 7.3); end = 6.22 + 1.0 * pony + rng.normal(0, .045) + .12 * glatt((az - 120) / 40); off = .05 + .13 * rng.random() ** .8 * (1 - .45 * pony); d = no * .5 + ra * .8; pf = [x.copy()]; lauf = 0
            for k in range(90):
                d = d * .72 + np.array([0, -1, 0]) * .30 + ra * .10 * max(0, 1 - k / 14); d /= np.linalg.norm(d); x = x + d * .035; lauf += .035
                ho, no, _, dist = s.bvh.find_nearest(Vector(x)); ho, no = np.array(ho), np.array(no); sd = (x - ho) @ no; o = off * min(1, lauf / .22)
                if sd < o: x = x + no * (o - sd); d = d - no * min(0, d @ no) * .9
                if x[1] < 6.75 and not pony > .5: x[[0, 2]] += -(x[[0, 2]] - np.array([0, .45])) * .010 * (6.75 - x[1]) / .5
                pf.append(x.copy())
                if x[1] < end: break
            pf = np.array(pf); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pf, axis=0), axis=1))]; t = np.linspace(0, u[-1], p); str_[i] = np.stack([np.interp(t, u, pf[:, a]) for a in range(3)], -1)
        m = 9 if STIL else 20; kind = np.repeat(str_, m, 0); N_ = len(kind); u = np.linspace(0, 1, p)[None, :, None]; ver = rng.normal(0, 1, (N_, 1, 3)) * .030; ver2 = rng.normal(0, 1, (N_, 1, 3)) * .020
        kr = np.sin(u * rng.uniform(3, 9, (N_, 1, 1)) + rng.uniform(0, 6, (N_, 1, 1))) * rng.normal(0, .010, (N_, 1, 3)); kind = kind + ver * (1 - .45 * u) + ver2 * u + kr * u; kurz = rng.random((N_, 1, 1)) ** 4 * .25
        kind[:, :, 1] += (kurz * u)[..., 0] * .4; fl_ = rng.random(N_) < .02; kind[fl_] += (rng.normal(0, .07, (fl_.sum(), 1, 3)) * u ** 1.5); s.haar = (kind, haare('haar', B(kind), hm, .0070 if STIL else .0034, .35))
        bm = haarfarbe((.045, .022, .013), .4); L = []
        for sg in (1, -1):       # Augenbrauen: schmal, 1920er
            for _ in range(400):
                a = rng.random(); x = .135 + .355 * a; y = 6.962 + .075 * STIL + .058 * math.sin(math.pi * (a * .80 + .02)) - .045 * a * a + rng.normal(0, .0095 * (1 - .55 * a)) * (1.25 - .8 * a); h = s.bvh.ray_cast(Vector((sg * x, y, 3)), Vector((0, 0, -1)))
                if h[0] is None: continue
                w = np.array(h[0]); no = np.array(h[1]); ri = np.array([sg * (.55 + .6 * a), .75 - 1.15 * a + rng.normal(0, .12), 0]); ri -= no * (ri @ no); ri /= np.linalg.norm(ri); la = rng.uniform(.04, .075); L.append([w + ri * la * q + no * (.004 + .012 * math.sin(q * 3)) for q in np.linspace(0, 1, 6)])
        L = np.array(L); s.brauen_i = [s.naechste(p[0]) for p in L]; s.brauen = (L, haare('brauen', B(L), bm, .0050 if STIL else .0024, .2))
        s.wimpern = []
        for g, sg in (('l', 1), ('r', -1)):
            c = s.augen[0 if g == 'l' else 1][1]
            for art, nn, lg in ((2, 3 if STIL else 6, .8 if STIL else .95), (1, 0, .22)):
                for q in s.f[f'helper-{g}-eyelashes-{art}']:
                    q = [a for a, _ in q]; dd = [np.linalg.norm(v[a] - c) for a in q]; o = np.argsort(dd); a, b = q[o[0]], q[o[1]]; e, f2 = q[o[2]], q[o[3]]
                    if np.linalg.norm(v[a] - v[e]) + np.linalg.norm(v[b] - v[f2]) > np.linalg.norm(v[a] - v[f2]) + np.linalg.norm(v[b] - v[e]): e, f2 = f2, e
                    for _ in range(nn if art == 2 else nn): s.wimpern.append((a, b, e, f2, rng.random(), lg * rng.uniform(.6, 1.35), 1 if art == 2 else -1))
        s.wi = s.wimpern; s.wimp = haare('wimpern', np.zeros((len(s.wi), 6, 3)), haarfarbe((.008, .006, .005), .3), .0034 if STIL else .0015, .1)
    def naechste(s, p): return int(np.argmin(((s.v[:s.nk] - p) ** 2).sum(1)))
    def kleid_bauen(s):
        m = mat('stoff', Roughness=.85, Sheen_Weight=.35); n = N(m); co = n('TexCoord').outputs[3]; no = n('TexNoise', co, Scale=2.4, Detail=5., Roughness=.6, Distortion=1.); we = n('TexWave', co, Scale=26., Distortion=.4); we2 = n('TexWave', co, Scale=26., bands_direction='Z')
        n.v(n.misch(n.rampe(no, (.35, (0, 0, 0)), (.7, (1, 1, 1))), (.10, .155, .20), (.16, .22, .26)), n.b.inputs['Base Color']); b = n('Bump', Strength=.5, Distance=.12); n.v(no, b.inputs['Height']); b2 = n('Bump', Strength=.25, Distance=.01); n.v(n.rechne('ADD', we, we2), b2.inputs['Height']); n.v(b.outputs[0], b2.inputs['Normal']); n.v(b2.outputs[0], n.b.inputs['Normal'])
        eins = n('Value'); eins.outputs[0].default_value = .8; s.leuchtstaub(n, co, eins, 40.)
        me = [q for q in s.f['helper-tights']]; idx = sorted({a for q in me for a, _ in q}); v = s.v; nr = {a: i for i, a in enumerate(idx)}; no_ = np.zeros((len(idx), 3)); p = v[idx]
        for q in me: q = [nr[a] for a, _ in q]; x = np.cross(p[q[2]] - p[q[0]], p[q[3]] - p[q[1]]); no_[q] += x
        no_ /= np.linalg.norm(no_, axis=1, keepdims=True) + 1e-9; pp = p + no_ * .05
        def drin(c): vorn = c[2] > .3; h = np.hypot(c[0], (c[2] - .1) * .9); return c[1] > 1.5 and not (c[1] > (5.22 + .3 * abs(c[0]) if vorn else 5.38 - .0 * abs(c[0])) and abs(c[0]) < .8)
        fa = [[nr[a] for a, _ in q] for q in me]; fa = [q for q in fa if drin(pp[q].mean(0))]; o = netz('kleid', B(pp), fa, m); so = o.modifiers.new('d', 'SOLIDIFY'); so.thickness = .035; so.offset = 1; sub(o, 2); s.kleid = (Teil(o), pp)
        km = mat('kragen', Base_Color=(.62, .60, .54, 1), Roughness=.8, Subsurface_Weight=.2, Subsurface_Scale=.03); R = []       # Bubikragen: Band um den Ausschnitt, auf das Kleid gelegt
        bv = BVHTree.FromPolygons([tuple(q) for q in np.r_[pp, v[:s.nk]]], fa + [[a + len(pp) for a, _ in q] for q in s.f['body']]); na = 90; nb = 9; V = np.zeros((na, nb, 3))
        for i, a in enumerate(np.linspace(-math.pi * .985, math.pi * .985, na)):       # a = 0 hinten, ±pi vorn
            fr = (1 - math.cos(a)) / 2; ri = np.array([math.sin(a), 0, -math.cos(a)]); y0 = 5.60 - .62 * fr ** 1.6
            for j in range(nb):
                u = j / (nb - 1); x = np.array([0, y0 - .30 * u - .1 * fr * u, .12]) + ri * (.47 + .42 * u + .10 * fr * (1 - u)); h = bv.ray_cast(Vector((x[0], y0 + 2, x[2])), Vector((0, -1, 0))); y = x[1] if h[0] is None else min(max(h[0][1], x[1] - .5), y0 + .15)
                V[i, j] = [x[0], y + .045 + .05 * math.sin(u * math.pi), x[2]]
        q = [[i * nb + j, (i + 1) * nb + j, (i + 1) * nb + j + 1, i * nb + j + 1] for i in range(na - 1) for j in range(nb - 1)]; V = V.reshape(-1, 3); o = netz('kragen', B(V), q, km); so = o.modifiers.new('d', 'SOLIDIFY'); so.thickness = .03; sm = o.modifiers.new('g', 'SMOOTH'); sm.iterations = 6; sub(o, 2); s.kragen = (Teil(o), V)
        nm = mat('knopf', Base_Color=(.55, .52, .45, 1), Roughness=.25, Coat_Weight=1.); s.knoepfe = []
        for y in (4.72, 4.32, 3.92, 3.52):
            h = bv.ray_cast(Vector((0, y, 6)), Vector((0, 0, -1)))[0]; bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=.052); o = bpy.context.object; o.scale = (1, .35, 1); o.data.shade_smooth(); o.data.materials.append(nm); s.knoepfe.append((o, np.array([0, y, h[2] + .05])))
    def pinsel_bauen(s):       # liegt entlang +x, Spitze im Ursprung
        def rohr(name, prof, m):
            k = 24; V = [(x, r * math.cos(a), r * math.sin(a)) for x, r in prof for a in np.linspace(0, 2 * math.pi, k, endpoint=False)]; F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(len(prof) - 1) for j in range(k)]; return netz(name, V, F, m)
        lm = mat('leucht', Base_Color=(.4, .8, .55, 1), Roughness=.3); lm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*GLUT, 1); s.pinsellicht = lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        t = [rohr('spitze', [(0, .001), (.03, .012), (.08, .022), (.13, .028)], lm), rohr('haar', [(.12, .027), (.2, .032), (.27, .030)], mat('ph', Base_Color=(.12, .06, .03, 1), Roughness=.5)),
             rohr('huelse', [(.25, .033), (.27, .036), (.48, .038), (.5, .040), (.52, .038)], mat('messing', Base_Color=(.75, .55, .25, 1), Metallic=1., Roughness=.25)), rohr('stiel', [(.5, .036), (.7, .046), (1.2, .042), (4.5, .022)], mat('lack', Base_Color=(.16, .03, .02, 1), Roughness=.25, Coat_Weight=1.))]
        s.pinsel = bpy.data.objects.new('pinsel', None); bpy.context.scene.collection.objects.link(s.pinsel)
        for o in t: o.parent = s.pinsel
    def mund(s, x=0.):       # vorderster Punkt zwischen den Lippen bei x
        q = s.v_jetzt[s.lipi]; q = q[np.abs(q[:, 0] - x) < .07]; return s.dr(np.array([[x, q[:, 1].mean(), q[:, 2].max()]]))[0]
    def zahnspitze(s, x):       # Vorderseite des oberen Zahns bei x
        t, q, gi, wo, xm, o = min((z for z in s.zahn if z[3] == 'upper'), key=lambda z: abs(z[4] - x)); c = q + s.d_jetzt[gi].mean(0); return s.dr(np.array([[x, c[:, 1].min() * .55 + c[:, 1].max() * .45, c[:, 2].max()]]))[0]
    def stelle(s, w, kopf=(0, 0, 0), blick=(0, 0), wehen=0.):       # w: Formen; kopf: (kippen, drehen, nicken); blick: (seite, hoch) in Grad
        v = s.v.copy(); d = np.zeros_like(v)
        for k, x in w.items():
            if x: d += x * s.posen[k]
        v += d; dr = lambda p: drehe(p, *kopf); s.koerper.setze(dr(v[:s.nk]))
        for o, c, r in s.augen: o.location = B(dr(c[None]))[0]; o.rotation_euler = (math.radians(-blick[1] - kopf[2]), 0, math.radians(blick[0] + kopf[1]))
        for t, gi, mi in s.gaumen: q = v[gi]; m0 = q.mean(0); t.setze(dr((q - m0) * np.array([.93, .8, .93]) + m0 + (mi - s.v[gi].mean(0))))
        for t, q, gi, wo, x, o in s.zahn: t.setze(dr(q + d[gi].mean(0)))
        s.kleid[0].setze(dr(s.kleid[1])); s.kragen[0].setze(dr(s.kragen[1]))
        for o, q in s.knoepfe: o.location = B(q)
        k, o = s.haar; u = np.linspace(0, 1, k.shape[1])[None, :, None]; q = dr(k + np.array([1., 0, .3]) * wehen * u ** 2 * np.sin(k[:, :1, 2:3] * 3 + 1)); o.data.points.foreach_set('position', B(q).astype(np.float32).ravel()); o.data.update_tag()
        L, o = s.brauen; o.data.points.foreach_set('position', B(dr(L + d[s.brauen_i][:, None])).astype(np.float32).ravel()); o.data.update_tag()
        a, b, e, f = (np.array([x[i] for x in s.wi]) for i in range(4)); t = np.array([x[4] for x in s.wi])[:, None]; lg = np.array([x[5] for x in s.wi])[:, None]; ob = np.array([x[6] for x in s.wi])[:, None]
        w0 = v[a] * (1 - t) + v[b] * t; w1 = v[e] * (1 - t) + v[f] * t; ri = (w1 - w0) * lg * 1.25; q = np.stack([w0 + ri * z + np.array([0, 1, 0]) * ob * .035 * z ** 2 * lg for z in np.linspace(0, 1, 6)], 1)
        s.wimp.data.points.foreach_set('position', B(dr(q)).astype(np.float32).ravel()); s.wimp.data.update_tag(); s.v_jetzt = v; s.dr = dr; s.d_jetzt = d
