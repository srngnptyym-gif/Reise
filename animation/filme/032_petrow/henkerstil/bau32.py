# Atomalarm 1983 im Henker-Stil: Figuren, Dinge und Orte. Benutzt die schlichten Puppen und Bausteine vom Henker (Teil 2), ohne dort etwas zu ändern.
import os, sys, types, json; P32 = os.path.dirname(os.path.abspath(__file__)); _p = os.path.abspath(P32 + '/../../029_henker/teil2')
_m = types.ModuleType('schlicht'); _m.__file__ = _p + '/schlicht.py'; sys.modules['schlicht'] = _m; exec(compile(open(_m.__file__).read().replace("T2 + '/ton/plan.json'", repr(P32 + '/ton/plan.json')), _m.__file__, 'exec'), _m.__dict__)
from orte2 import *; import time; import szenen29 as S1
ROT = (.74, .014, .007); BC = P32 + '/../../../baukasten3d/schrift/BarlowCondensed-ExtraBold.ttf'
# ---- Figuren
_K = FI.Kragen; HEMD = (.62, .58, .42)
def _kragen(k, a, m, innen=.62, aussen=1.62, *r, **w):       # schmaler Hemdkragen statt Schalkragen
    if aussen != 1.02: return _K(k, a, m, innen, aussen, *r, **w)
    u = any(x in m.name for x in ('petrow', 'chef')); return _K(k, a, glattstoff('kragen32', HEMD) if u else m, .56, .74 if u else .86, hoch=.72)
FI.Kragen = _kragen
FARBE.update(uniform=(.085, .165, .048), hemd=(.50, .47, .30), hemdblau=(.16, .32, .46), chefgrau=(.10, .125, .20)); F_.update(uniform=((.085, .165, .048),) * 2, hemd=((.50, .47, .30),) * 2, hemdblau=((.16, .32, .46),) * 2, chefgrau=((.10, .125, .20),) * 2)
ART.update(petrow=dict(k='mann', stoff='uniform', rock=(8.0, .06), hut=None, kragen=0, guertel=1), tech1=dict(k='mann', stoff='hemd', rock=(8.2, .06), hut=None, kragen=0, guertel=1), tech2=dict(k='mann', stoff='hemdblau', rock=(8.2, .06), hut=None, kragen=0, guertel=1), chef=dict(k='chef', stoff='chefgrau', rock=(7.6, .06), hut=None, kragen=0, guertel=1))
HAAR.update(petrow=(.10, .045, .018), tech1=(.30, .15, .05), tech2=(.045, .028, .016), chef=(.30, .28, .26))
def leer(name, *teile, ort=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e)
    for o in teile: o.parent = e
    e.location = ort; return e
def zeige(e, an): [setattr(o, 'hide_render', not an) for o in (e, *e.children_recursive)]
def muetze(k, stoff, band_, schirm, borte=None, kipp=(-4, 0, 3), gr=1.):       # Schirmmütze: Band, weiter Teller, vorn hochgezogen, Lackschirm
    tief, luft = .80, .17; n = 96
    P = [(1.0, -.02), (1.0, .50), (1.06, .58), (1.24, .74), (1.40, .92), (1.42, 1.0), (1.36, 1.07), (1.05, 1.10), (.6, 1.08), (.001, 1.07)]; V, F = ringe(P, n); a = np.arctan2(V[:, 0], V[:, 2]); h = np.clip((V[:, 1] - .5) / .5, 0, 1); V[:, 1] += h * (.30 * np.cos(a) ** 3 * (np.cos(a) > 0) * np.minimum(1, np.hypot(V[:, 0], V[:, 2]))) * gr; V[:, [0, 2]] *= 1 + (gr - 1) * h[:, None] * .6; R = [(auf_kopf(k, V, tief, kipp, luft), F, stoff)]
    V, F = ringe([(1.0, .0), (1.035, .01), (1.035, .47), (1.0, .48)], n); R.append((auf_kopf(k, V, tief, kipp, luft), F, band_))
    A = np.linspace(-1.12, 1.12, 40); V = []; q = 7
    for i, w in enumerate(np.linspace(0, 1, q)):
        for x in A: c = math.cos(x / 1.12 * math.pi / 2); r = 1.03 + .60 * w * max(c, 0) ** .55; V.append((r * math.sin(x) * (1 - .10 * w), .06 - .34 * w ** 1.3 * max(c, 0) ** .5, r * math.cos(x)))
    F = [[i * 40 + j, i * 40 + j + 1, (i + 1) * 40 + j + 1, (i + 1) * 40 + j] for i in range(q - 1) for j in range(39)]; R.append((auf_kopf(k, np.array(V), tief, kipp, luft), F, schirm))
    if borte: V, F = ringe([(1.045, .015), (1.085, .03), (1.085, .10), (1.045, .115)], n); R.append((auf_kopf(k, V, tief, kipp, luft), F, borte)); s_ = [(.18 * math.sin(a) * r_, .28 + .20 * math.cos(a) * r_, 1.045 + .07 * (1 - r_)) for r_ in (1., .6, .01) for a in np.linspace(0, 2 * math.pi, 20, False)]; R.append((auf_kopf(k, np.array(s_), tief, kipp, luft), [[i * 20 + j, i * 20 + (j + 1) % 20, (i + 1) * 20 + (j + 1) % 20, (i + 1) * 20 + j] for i in range(2) for j in range(20)], borte))
    return R
class Mann(Puppe):       # Puppe in Uniform oder Diensthemd
    def __init__(s, art, h, dauer=0., hoch=0., hut=True):
        super().__init__(art, h, dauer, hoch); k, t = s.k, s.t[0]; bv = BVHTree.FromPolygons([tuple(p) for p in t.p], [tuple(int(i) for i in q) for q in t.F]); y0 = k.kopf('neck01')[1]; c = FARBE[ART[art]['stoff']]; gr = float(k.v[:k.nk, 1].max()) / 17.48
        for o in s.obj:
            if o.name.startswith('hose'): o.data.materials[0] = glattstoff('hose_' + art, tuple(x * .72 for x in c) if art in ('petrow', 'chef') else (.05, .075, .11))
        import bmesh; o = s.obj[0]; c_ = k.kopf('neck01'); q = t.p; r_ = np.hypot(q[:, 0], q[:, 2] - c_[2] - .1); weg = ((r_ < .80 * gr) & (q[:, 1] > y0 - .9 * gr)) | ((r_ < 1.02 * gr) & (q[:, 1] > y0 - .12 * gr)); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if all(weg[v.index] for v in f.verts)], context='FACES_ONLY'); n0 = len(o.data.vertices); bm.to_mesh(o.data); bm.free(); assert len(o.data.vertices) == n0       # Jacke unter dem Hemdkragen weglassen, damit nichts durchsticht
        def vorn(x, y, ab): q = bv.ray_cast(Vector((x, y, 8)), Vector((0, 0, -1)))[0]; return np.array([x, y, (q[2] if q else 1.) + ab])
        def haft(name, V, F, m, dick=.03): V = np.array(V); o = netz(name, B(V), F, m); merke(o, B(V)); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = dick; q.offset = 1; s.obj.append(o); s.L.append(('haft', o, Haftung(V, t.p, t.F))); o.location = (0, 0, hoch); return o
        gi = lambda n, m: [[i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j] for i in range(n - 1) for j in range(m - 1)]
        gold = metall((.95, .62, .18), .3, name='gold32')
        if art in ('petrow', 'chef'):       # Hemd und Schlips im Ausschnitt, Knöpfe, Schulterstücke
            n, m = 12, 9; ya, yb = y0 - .22 * gr, y0 - 2.45 * gr; haft('hemdv', [vorn(w * (.78 * (1 - i / (n - 1)) + .03) * gr, ya + (yb - ya) * i / (n - 1), .075) for i in range(n) for w in np.linspace(-1, 1, m)], gi(n, m), glattstoff('hemd32', (.62, .58, .42)))
            haft('schlips', [vorn(w * (.17 if i < 2 else .13 + .09 * i / 11 if i < 11 else .02) * gr, ya - .10 + (yb + .42 - ya) * i / 11, .135) for i in range(12) for w in np.linspace(-1, 1, 5)], gi(12, 5), glattstoff('schlips32', (.035, .045, .03) if art == 'petrow' else (.02, .02, .03)))
            for j in range(2): y = yb - (.55 + .95 * j) * gr; R = [(r * math.cos(a), r * math.sin(a), z) for r, z in ((.15, .06), (.13, .12), (.01, .14)) for a in np.linspace(0, 2 * math.pi, 16, False)]; haft('knopf', [vorn(0, y, 0) + np.array(q) * [1, 1, 1] for q in R], [[i * 16 + q, i * 16 + (q + 1) % 16, (i + 1) * 16 + (q + 1) % 16, (i + 1) * 16 + q] for i in range(2) for q in range(16)], gold, .005)
            def oben(x, z, ab): q = bv.ray_cast(Vector((x, y0 + 4, z)), Vector((0, -1, 0)))[0]; return np.array([x, (q[1] if q else y0) + ab, z])
            zc = k.kopf('neck01')[2] + .05
            for v in (-1, 1):
                for na, br, ab, m_ in (('stueck', .34, .10, gold), ('stueck2', .25, .14, glattstoff('st_blau', (.02, .10, .36) if art == 'petrow' else (.08, .08, .12)))): haft(na, [oben(v * (.98 + .92 * i / 9) * gr, zc + w * br * gr, ab) for i in range(10) for w in np.linspace(-1, 1, 5)], gi(10, 5), m_)
        if art in ('petrow', 'chef') and hut:
            T = muetze(k, glattstoff('muetze_' + art, c, .75), glattstoff('mband_' + art, (.015, .12, .52) if art == 'petrow' else (.02, .02, .03), .6), mat('schirm', Base_Color=(.012, .012, .014, 1), Roughness=.18, Coat_Weight=.6), gold, gr=1. if art == 'petrow' else 1.12)
            for V, F, m_ in T: o = netz('hut', B(V), F, m_, True); merke(o, B(V)); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .03; q.offset = 0; s.obj.append(o); s.L.append(('starr', o, (V, 'head'))); o.location = (0, 0, hoch)
# ---- Lage eines Dings aus der Hand: x, y, z des Griffs (z = zur Daumenseite)
def handlage(f, q='R'): k, M = f.k, f.mi; w = M[k.nr['wrist.' + q]]; R = w[:, :3]; o = R @ k.kopf('wrist.' + q) + w[:, 3]; fi, p = R @ k.hand[q][0], R @ k.hand[q][1]; v = np.cross(fi, p) * (1 if q == 'R' else -1); d = ein(.469 * fi + .883 * v); g = o + .90 * fi + .40 * p; x = ein(np.cross(d, p)); return g, x, ein(np.cross(d, x)), d
def in_hand(e, f, q='R', dreh_=0., hoch=0.):       # setzt ein Ding (Griffmitte = Ursprung, z = Daumenseite) in die Faust, dreh_ um die Griffachse
    G, X, Y, Z = [B(np.array([a]))[0] for a in handlage(f, q)]; e.matrix_world = Matrix.Translation((0, 0, hoch)) @ Matrix([[X[j], Y[j], Z[j], G[j]] for j in range(3)] + [[0, 0, 0, 1]]) @ Matrix.Rotation(math.radians(dreh_), 4, 'Z')
# ---- Dinge
def lack(name, c, rau=.22, st=.0): m = mat(name, Base_Color=(*c, 1), Roughness=rau, Coat_Weight=.7, Coat_Roughness=.08); m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*c, 1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = st; return m
def hoerer(m=None, gr=1.):       # roter Hörer: Griff entlang z, Muscheln zeigen nach +x
    m = m or lack('hoererrot', ROT, st=.12); L = 1.15 * gr; P = [(.10 * gr * (1 - math.cos(u * 1.4)) * 0 + .16 * gr * (u * u), 0, u * L) for u in np.linspace(-1, 1, 24)]; T = [rohr(P, .15 * gr, m, 16)]
    for v in (-1, 1): o = dreh('muschel', [(.0001, -.26), (.34, -.26), (.42, -.18), (.45, 0), (.45, .20), (.40, .27), (.32, .29), (.0001, .25)], m, 32, (0, 0, 0)); o.scale = (gr,) * 3; o.rotation_euler = (0, math.pi / 2, 0); o.location = (.20 * gr, 0, v * L * 1.05); T.append(o)
    return leer('hoerer', *T)
def spirale(P0, P1, haeng=1.6, n=26, r=.13, dick=.04, m=None):       # Schnur mit Windungen zwischen zwei Punkten
    P0, P1 = np.array(P0, float), np.array(P1, float); T = np.linspace(0, 1, n * 12); C = P0[None] * (1 - T[:, None]) + P1[None] * T[:, None]; C[:, 2] -= haeng * 4 * T * (1 - T); t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); x = np.cross(t, [.1, 1, .1]); x /= np.linalg.norm(x, axis=1, keepdims=True); y = np.cross(t, x); a = T * n * 2 * math.pi; e = np.clip(np.minimum(T, 1 - T) * 20, 0, 1)[:, None]; return C + r * e * (x * np.cos(a)[:, None] + y * np.sin(a)[:, None])
class Schnur:
    def __init__(s, m, dick=.045, n=26): s.n = n; s.o = rohr(np.zeros((n * 12, 3)) + np.arange(n * 12)[:, None] * .01, dick, m, 8)
    def setze(s, a, b, haeng=1.6): P = spirale(a, b, haeng, s.n); s.o.data.splines[0].points.foreach_set('co', np.c_[P, np.ones(len(P))].ravel()); s.o.data.update_tag()
def telefon(x, y, z, gr=1., dreh_=0., mit=True, m=None):       # rotes Tischtelefon, Ursprung unten Mitte; gibt (Telefon, Hörer auf der Gabel, Gabelhöhe)
    m = m or lack('telefonrot', ROT, st=.10); du = lack('telefondunkel', (.02, .02, .022)); hell = glatt('scheibe_', (.75, .72, .64), .4, .05); V = [(-1.35, -1.25, 0), (1.35, -1.25, 0), (1.35, 1.15, 0), (-1.35, 1.15, 0), (-1.30, -1.20, .35), (1.30, -1.20, .35), (1.0, .55, 1.45), (-1.0, .55, 1.45), (1.05, 1.05, 1.45), (-1.05, 1.05, 1.45)]; o = netz('gehaeuse', V, [(0, 3, 2, 1), (0, 1, 5, 4), (4, 5, 6, 7), (7, 6, 8, 9), (9, 8, 2, 3), (1, 2, 8, 6, 5), (0, 4, 7, 9, 3)], m, False); q = o.modifiers.new('r', 'BEVEL'); q.width = .14; q.segments = 4; q.limit_method = 'ANGLE'; T = [o]
    n_ = ein(np.array([0, -1.10, 1.75])); w = math.atan2(1.10, 1.75); so = dreh('waehl', [(.0001, .0), (.78, .0), (.78, .06), (.70, .09), (.0001, .09)], hell, 40, (0, 0, 0)); T.append(so); c = np.array([0, -.36, .88]); so.location = c + n_ * .02; so.rotation_euler = (w, 0, 0); R = np.array(Matrix.Rotation(w, 3, 'X'))
    for i in range(10): a = math.radians(-50 + i * 29); p = c + n_ * .115 + R @ np.array([.55 * math.cos(a), .55 * math.sin(a), 0]); l = dreh('loch', [(.0001, 0), (.105, 0), (.105, .015), (.0001, .015)], du, 16, (0, 0, 0)); l.location = p; l.rotation_euler = (w, 0, 0); T.append(l)
    k_ = dreh('knopf', [(.0001, 0), (.30, 0), (.28, .05), (.0001, .06)], m, 24, (0, 0, 0)); k_.location = c + n_ * .10; k_.rotation_euler = (w, 0, 0); T.append(k_)
    for v in (-1, 1): [T.append(quader((v * .78, yy, 1.62), (.26, .16, .44), m, .06)) for yy in (.48, 1.12)]
    e = leer('telefon', *T, ort=(x, y, z)); e.scale = (gr,) * 3; e.rotation_euler = (0, 0, math.radians(dreh_)); h = hoerer(m) if mit else None
    if h: h.parent = e; h.rotation_euler = (0, math.pi / 2, 0); h.location = (0, .80, 1.98)       # Muscheln nach unten
    return e, h, m
def mikrofon(gr=1.):       # Handmikrofon, Griff entlang z
    d = lack('mikgriff', (.03, .035, .05), .35); s = metall((.72, .74, .78), .35, name='mikkorb'); return leer('mikro', dreh('mg', [(.0001, -1.0), (.13, -1.0), (.17, -.9), (.20, .55), (.26, .72), (.0001, .74)], d, 28), dreh('mr', [(.26, .70), (.34, .74), (.34, .86), (.26, .90)], s, 28), dreh('mk', [(.0001, .80), (.28, .84), (.40, 1.02), (.44, 1.24), (.38, 1.48), (.22, 1.64), (.0001, 1.70)], s, 28))
def teeglas(x, y, z, voll=.8, gr=1.):
    g = klarglas('teeglas_'); me = metall((.90, .62, .24), .28, name='halter'); te = mat('tee', Base_Color=(.42, .12, .012, 1), Roughness=.08, Emission_Color=(.55, .16, .015, 1), Emission_Strength=.35); T = [dreh('glas', [(.46, .1), (.50, .9), (.52, 1.65)], g, 32), dreh('tee', [(.0001, .12), (.42, .12), (.46, .12 + 1.35 * voll), (.0001, .12 + 1.35 * voll)], te, 32), dreh('halter', [(.0001, 0), (.56, 0), (.56, .12), (.50, .14), (.50, .62), (.55, .64), (.55, .72), (.49, .72)], me, 32), rohr([(.53 + .38 * math.sin(a), 0, .42 + .34 * -math.cos(a)) for a in np.linspace(0, math.pi, 14)], .06, me, 8)]; e = leer('teeglas', *T, ort=(x, y, z)); e.scale = (gr,) * 3; return e
def schrift3(text, gr, m, dick=.012): return goldtext(text, gr, m, dick, BC)
def blattpapier(name='papier32', c=(.88, .84, .72)): return glatt(name, c, .9, .04, 1.)
TINTE = (.035, .045, .10)
def formular(titel, zeilen, b=5.2, h=7.2, m=None, linien=0, kopf=.92, farbe=TINTE):       # Blatt mit Schrift, Mitte = Ursprung, liegt flach (y = oben)
    ti = glatt('ftinte', farbe, .9); li = glatt('flinie', (.30, .32, .38), .9); T = [quader((0, 0, 0), (b, h, .05), m or blattpapier(), .01)]; o = schrift3(titel, kopf, ti); o.location = (0, h / 2 - .85, .04); T.append(o); T.append(quader((0, h / 2 - 1.42, .035), (b - .7, .06, .012), ti, 0.))
    for s, y, g, x in zeilen: o = schrift3(s, g, ti); o.data.align_x = 'LEFT' if x < 0 else 'CENTER'; o.location = (x if x < 0 else 0, y, .04); T.append(o)
    for i in range(linien): T.append(quader((0, h / 2 - 2.35 - i * .82, .035), (b - .9, .035, .012), li, 0.))
    return leer('formular', *T)
def protokoll(gr=1.): e = formular('PROTOKOLL', [('NAME:', 1.55, .46, -2.1), ('UHRZEIT:', .73, .46, -2.1), ('VORFALL:', -.09, .46, -2.1)], linien=7); e.scale = (gr,) * 3; return e
def rakete(gr=1., m=None):       # kleine schlichte Rakete, Spitze nach +z, Mitte = Ursprung
    w = glatt('rakete', (.82, .82, .80), .35, .04) if m is None else m; r = lack('raketenrot', ROT, st=.15) if m is None else m; T = [dreh('rumpf', [(.0001, -2.2), (.30, -2.2), (.40, -1.9), (.42, 1.0), (.36, 1.5)], w, 28), dreh('spitze', [(.365, 1.45), (.30, 1.85), (.16, 2.3), (.0001, 2.6)], r, 28), dreh('ring', [(.42, -.4), (.44, -.38), (.44, -.05), (.42, -.03)], r, 28)]
    for i in range(4): a = i * math.pi / 2 + .4; o = netz('fluegel', [(.38, -.03, -1.0), (.38, -.03, -2.1), (.95, -.03, -2.5), (.95, -.03, -1.9), (.38, .03, -1.0), (.38, .03, -2.1), (.95, .03, -2.5), (.95, .03, -1.9)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (3, 2, 6, 7), (2, 1, 5, 6), (1, 0, 4, 5)], r, False); o.rotation_euler = (0, 0, a); T.append(o)
    e = leer('rakete', *T); e.scale = (gr,) * 3; return e
def stempelding(gr=1.): ho = lack('stempelholz', (.36, .13, .035), .3); return leer('stempel', dreh('griff', [(.0001, 2.9), (.45, 2.8), (.62, 2.4), (.50, 1.9), (.26, 1.5), (.30, .9), (.9, .72), (.0001, .70)], ho, 32), quader((0, 0, .45), (3.6, 1.5, .55), ho, .08), quader((0, 0, .10), (3.5, 1.4, .2), glatt('gummi', ROT, .7), .03))
class Lampe:       # rote Drehlampe: Sockel, rote Glocke, innen dreht sich ein Lichtkegel. an(1/0), dreht mit t
    def __init__(s, x, y, z, gr=1., watt=26000, runter=False):
        so = metall((.55, .56, .58), .35, name='lsockel'); s.gm, s.st = licht_stoff('lglocke', (1., .035, .012), 3.); s.gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.45, .01, .008, 1); s.e = leer('lampe', dreh('so', [(.0001, 0), (1.0, 0), (1.0, .35), (.85, .45), (.0001, .45)], so, 32), dreh('gl', [(.78, .45), (.80, 1.0), (.80, 1.3), (.77, 1.52), (.70, 1.72), (.58, 1.90), (.42, 2.03), (.22, 2.12), (.0001, 2.15)], s.gm, 32), ort=(x, y, z)); s.e.scale = (gr,) * 3; s.kern, s.ks = licht_stoff('lkern', (1., .45, .25), 20.); s.p = np.array([x, y, z + (-1.2 if runter else 1.2) * gr]); s.w = watt
        if runter: s.e.rotation_euler = (math.pi, 0, 0)
        s.l = [spot(s.p, s.p + [0, -1, 0], watt, (1, .05, .02), 62, .5, .9) for _ in range(2)]; s.pu = punkt(s.p + [0, -1.6 * gr, 0], watt * .02, (1, .06, .03), .6); [setattr(o.data, 'use_shadow', True) for o in s.l]
    def setze(s, t, an=1.):
        a = t * 2 * math.pi * .95; hell = .5 + .5 * math.cos(a)
        for i, l in enumerate(s.l): d = np.array([math.sin(a + i * math.pi), -math.cos(a + i * math.pi) * .75, -.35]); ziel_auf(l, tuple(s.p + d * 10)); l.data.energy = s.w * an
        s.st.default_value = .05 + an * (.45 + .95 * hell); s.pu.data.energy = s.w * .02 * an * (.5 + hell)

# ---- Weltkarte aus Flächen
LAND = json.load(open(P32 + '/land.json'))
class Karte:       # hängt an der Wand (Fläche bei y), Mitte cx, cz, Breite B; p(Länge, Breite) = Punkt davor
    def __init__(s, cx, y, cz, br=34.):
        s.c, s.b, s.h = np.array([cx, y, cz]), br, br * .5375; quader((cx, y, cz), (br + 1.4, .5, s.h + 1.4), lack('kartenrahmen', (.30, .12, .035), .4), .12); quader((cx, y - .20, cz), (br, .3, s.h), glatt('meer', (.80, .77, .60), .8, .04), .02); F = [glatt('land' + str(i), c, .7, .10, .3) for i, c in enumerate(((.62, .30, .045), (.13, .33, .15), (.06, .26, .40), (.55, .42, .08)))]; gi = glatt('gitter', (.62, .62, .50), .9)
        for i in range(1, 9): quader((cx + (i / 9 - .5) * br, y - .36, cz), (.05, .02, s.h), gi, 0.)
        for i in range(1, 5): quader((cx, y - .36, cz + (i / 5 - .5) * s.h), (br, .02, .05), gi, 0.)
        for p in LAND:
            q = np.array(p, float).reshape(-1, 2); X = np.array([s.p(a, b, 0.) for a, b in q]); c = bpy.data.curves.new('land', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = .14; c.bevel_depth = .03; l = c.splines.new('POLY'); l.points.add(len(q) - 1); l.points.foreach_set('co', np.c_[X[:, 0], X[:, 2], np.zeros(len(q)), np.ones(len(q))].ravel()); l.use_cyclic_u = True; o = bpy.data.objects.new('land', c); bpy.context.scene.collection.objects.link(o); o.location = (0, y - .42, 0); o.rotation_euler = (math.pi / 2, 0, 0); m = q.mean(0); c.materials.append(F[0 if m[0] < -30 else 1 if m[1] > 30 and m[0] > 20 else 3 if m[1] < 34 and m[0] < 60 else 2])
    def p(s, lo, la, vor=.75): return s.c + np.array([((lo + 170) / 350 - .5) * s.b, -vor, ((la + 12) / 96 - .5) * s.h])
MOSKAU = (38, 55.7); START_ = ((-105, 44), (-112, 38), (-98, 48), (-88, 41), (-120, 46)); BOGEN = (3.0, 1.2, 4.6, -.4, 6.0)
class Bahnen:       # rote Flugbahnen auf der Karte, vorn eine kleine Rakete
    def __init__(s, k, n=5, gr=.55, dick=.13, vor=1.0, ziel=MOSKAU):
        s.L = []; m, s.st = licht_stoff('bahn', (1., .06, .025), 2.6)
        for i in range(n): a, b = k.p(*START_[i], vor), k.p(*ziel, vor); u = np.linspace(0, 1, 70)[:, None]; P = a * (1 - u) + b * u; P[:, 2] += BOGEN[i] * k.b / 34 * np.sin(u[:, 0] * math.pi); P[:, 1] -= .10 * i; o = rohr(P, dick, m, 8); o.data.bevel_factor_mapping_end = 'SPLINE'; r = rakete(gr); s.L.append((o, r, P))
    def setze(s, i, u):
        o, r, P = s.L[i]; u = float(np.clip(u, 0, 1)); zeige(o, u > .01); zeige(r, u > .01); o.data.bevel_factor_end = max(u, .001); x = u * 69; j = min(int(x), 68); p = P[j] + (P[j + 1] - P[j]) * (x - j); d = P[min(j + 1, 69)] - P[max(j, 0)]; r.location = p + np.array([0, -.25, 0]); r.rotation_mode = 'QUATERNION'; r.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y')
# ---- der Kontrollraum: türkise Wand, Holz unten, bunte Schränke, warme Lampen
BUNT = dict(orange=(.72, .26, .035), gelb=(.82, .52, .08), creme=(.74, .66, .46), blau=(.055, .21, .40), gruen=(.10, .32, .17))
def knopfreihe(B_, x, n, z, br, zahl, saat): r = np.random.default_rng(saat); [B_.box(('k_weiss', 'k_gelb', 'k_gruen', 'k_dunkel')[r.integers(4)], (x + (i / (zahl - 1) - .5) * br, n, z), (.42, .18, .42)) for i in range(zahl)]
def zentrale(tief=11., hoch=33., karte_x=0., karte_z=20.5, karte_b=34., schrank=((-19, 'orange', 9.), (-9, 'gelb', 8.), (9.5, 'creme', 8.), (19, 'blau', 9.)), uhr=None, start=None, holz_=9.5, lampen=((-7, 2), (7, 2)), wand=(.055, .30, .30), haupt=(-10, -19, 25), auf=(0, -1, 10), watt=62000, fuell=2600, kante=9000, amb=.80, warm=(1, .84, .62)):
    B_ = Bau(); breit = 34.; M = dict(wand=glatt('wand32', wand, .9, .10, .16), tafel=glatt('tafel32', (.27, .115, .040), .5, .18, .4), leiste=glatt('leiste32', (.16, .062, .022), .5, .18), decke=glatt('decke32', (.66, .58, .42), .9, .05), front=glatt('pfront', (.045, .060, .070), .5, .1), k_weiss=licht_stoff('kw', (1, .93, .78), 1.6)[0], k_gelb=licht_stoff('kg', (1, .62, .12), 1.6)[0], k_gruen=licht_stoff('kgr', (.25, 1., .45), 1.2)[0], k_dunkel=glatt('kd', (.10, .12, .12), .4), schirm_=licht_stoff('bildschirm', (.30, .95, .75), .9)[0]); M.update({'p_' + k: glatt('p32_' + k, c, .45, .08, .3, .4) for k, c in BUNT.items()})
    B_.lage(0, tief, 0); B_.box('wand', (0, -.5, hoch / 2), (2 * breit, 1, hoch)); [B_.box('tafel', (u, .15, holz_ / 2), (4.7, .5, holz_)) for u in np.arange(-breit + 2.5, breit, 5.)]; B_.box('leiste', (0, .3, holz_ + .3), (2 * breit, 1.0, .8)); B_.box('decke', (0, 30, hoch + .5), (2 * breit, 64, 1)); [B_.box('leiste', (u, 30, hoch - .9), (1.8, 62, 2.0)) for u in np.arange(-breit + 6, breit, 11.)]; [B_.box('leiste', (u, .1, (hoch + holz_) / 2), (.5, .5, hoch - holz_)) for u in (-26, 26)]
    for i, (x, c, h) in enumerate(schrank): B_.box('p_' + c, (x, 2.2, h / 2), (8.6, 4.4, h)); B_.box('front', (x, 4.45, h * .68), (7.4, .25, h * .42)); knopfreihe(B_, x, 4.65, h * .56, 6.2, 7, i); knopfreihe(B_, x, 4.65, h * .70, 6.2, 7, i + 9); B_.box('schirm_', (x - 1.9, 4.65, h * .82), (2.6, .12, 1.1)); B_.box('leiste', (x, 4.5, .4), (8.7, .3, .8))
    for q in (-1, 1): B_.lage(q * breit, tief - 30, 90 * -q); B_.box('wand', (0, -.5, hoch / 2), (64, 1, hoch)); B_.box('tafel', (0, .1, holz_ / 2), (64, .5, holz_))
    B_.fertig(M, .12); netz('boden', [(-breit, -60, 0), (breit, -60, 0), (breit, tief, 0), (-breit, tief, 0)], [(0, 1, 2, 3)], fliesen((.62, .52, .34), (.060, .20, .19))); R = {}
    if karte_x is not None: R['karte'] = Karte(karte_x, tief - .4, karte_z, karte_b)
    if uhr: R['uhr'] = uhr32(uhr[0], tief - .3, uhr[1], uhr[2])
    if start: m, st_ = licht_stoff('startlicht', (1., .05, .02), 0.); x, z, g = start; quader((x, tief - .5, z), (g * 2.6, .9, g * 1.25), glatt('startkasten', (.05, .055, .06), .5), .15); o = schrift3('START', g, m, .06); o.location = (x, tief - 1.05, z); o.rotation_euler = (math.pi / 2, 0, 0); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.20, .02, .015, 1); R['start'] = st_
    for x, y in lampen: la = lack('lampenschirm', (.80, .45, .06), .35); dreh('schirm32', [(.25, 2.0), (.55, 1.9), (2.0, .25), (2.1, 0), (1.95, .05), (.5, 1.7)], la, 40, (x, y, hoch - 6)); rohr([(x, y, hoch - 4), (x, y, hoch)], .07, la, 8); dreh('birne', [(.0001, -.5), (.4, -.4), (.55, 0), (.4, .5), (.0001, .7)], licht_stoff('birne', (1, .80, .48), 9.)[0], 20, (x, y, hoch - 5.6))
    himmelsbild(amb=(1., .94, .84), ambst=amb * .62); R['haupt'] = spot(haupt, auf, watt, warm, 66, .8, .8); R['wl'] = spot((-14, -8, hoch - 3), (2, tief, 19), watt * .55, (1, .90, .72), 80, 1., 1.); R['kante'] = licht((13, 6, 24), (0, 0, 13), kante, (1, .80, .52), 3); R['fuell'] = licht((10, -24, 14), (0, 0, 10), fuell, (.80, .90, 1.), 9); R['E'] = {k: R[k].data.energy for k in ('haupt', 'wl', 'kante', 'fuell')}; return R
def hell(R, a): [setattr(R[k].data, 'energy', v * a) for k, v in R['E'].items()]
def uhr32(x, y, z, r):       # Wanduhr; gibt die Zeiger (Stunde, Minute, Sekunde) zurück
    dreh_m = lambda n, P, m: (lambda o: (setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)), setattr(o, 'location', (x, y, z)), o)[2])(dreh(n, P, m, 64, (0, 0, 0))); dreh_m('uhrrand', [(r * .94, .2), (r, .75), (r * 1.10, .75), (r * 1.14, 0), (.0001, 0)], lack('uhrrand', (.72, .26, .035), .3)); dreh_m('blatt', [(.0001, .32), (r * .95, .32)], glatt('zifferblatt', (.88, .85, .74), .7, .03)); d = lack('zeiger', (.02, .02, .03), .4); Z_ = []
    for i in range(12): a = i * math.pi / 6; o = quader((0, 0, 0), (.14 * r / 2 if i % 3 else .22 * r / 2, .06, .30 * r / 2), d, .01); o.location = (x + r * .80 * math.sin(a), y - .36, z + r * .80 * math.cos(a)); o.rotation_euler = (0, a, 0)
    for l, b, t, m in ((.50, .10, .42, d), (.74, .07, .47, d), (.80, .025, .52, lack('sek', ROT, st=.3))): e = leer('zeiger', quader((0, 0, l * r / 2 - .08 * r), (b * r, .05, l * r), m, .02), ort=(x, y - t, z)); Z_.append(e)
    return Z_
def zeiger(Z_, h, m, s): [setattr(e, 'rotation_euler', (0, a, 0)) for e, a in zip(Z_, (math.radians(30 * h + m / 2), math.radians(6 * m), math.radians(6 * s)))]
# ---- draußen: Wiese, Tannen, Bunker mit Tor, Sonne
def wolke3(x, y, z, gr=1., saat=0, m=None, n=11):       # Haufenwolke aus Kugeln, zu einer Form verschmolzen
    r = np.random.default_rng(saat); mb = bpy.data.metaballs.new('wolke'); mb.resolution = mb.render_resolution = .42; mb.threshold = .35
    for i in range(n): u = (i / (n - 1) - .5) * 2; e = mb.elements.new(); R_ = (1.9 * (1 - .55 * abs(u) ** 1.6) + r.uniform(-.2, .35)); e.co = (u * 4.6 + r.uniform(-.3, .3), r.uniform(-.8, .8), .50 * R_ + (r.uniform(0, 1.1) * (1 - abs(u)))); e.radius = R_ * 1.25
    o = bpy.data.objects.new('wolke%d_%d' % (saat, int(x * 7)), mb); bpy.context.scene.collection.objects.link(o); mb.materials.append(m or wolkenstoff()); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.shade_smooth(); o = bpy.data.objects.new('wolke', me); bpy.context.scene.collection.objects.link(o); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[:, 2] = np.where(v[:, 2] < 0, v[:, 2] * .35, v[:, 2]); me.vertices.foreach_set('co', v.ravel()); o.location = (x, y, z); o.scale = (gr,) * 3; return o
_ws = {}
def wolkenstoff(st=.18): return mat('wolke32', Base_Color=(.93, .93, .95, 1), Roughness=1., Specular_IOR_Level=0., Emission_Color=(1., .90, .82, 1), Emission_Strength=st, Subsurface_Weight=.3, Subsurface_Scale=.6)
def sonnenball(x, y, z, r, st=7., farbe=(1., .72, .22)):
    m, s_ = licht_stoff('sonnenball', farbe, st); o = dreh('ball', [(.0001, -1), *[(math.cos(a), math.sin(a)) for a in np.linspace(-1.5, 1.5, 24)], (.0001, 1)], m, 64, (x, y, z)); o.scale = (r,) * 3; o.visible_shadow = False; o.visible_diffuse = False; return o
def tanne(x, y, h, m, st): dreh('stamm', [(.5, -3), (.4, h * .3)], st, 12, (x, y, 0)); [dreh('zweig', [(h * .26 * (1 - .24 * i), h * (.14 + .19 * i)), (h * .10 * (1 - .22 * i), h * (.33 + .20 * i)), (.0001, h * (.44 + .187 * i))], m, 22, (x, y, 0)) for i in range(4)]
def gelaende(b, p, bel=-.25, ecken=True, amb=.80, morgen=False, turm=True, baeume=True, tor_farbe=(.80, .50, .06)):       # Bunker mit der Front bei y = 14
    s, k = grund(b, p, bel); g = 70; X, Y = np.meshgrid(np.linspace(-150, 150, g), np.linspace(-90, 210, g)); Z = 13.5 * np.exp(-(X / 34) ** 4 - ((Y - 42) / 26) ** 4) + 1.0 * np.sin(X * .07 + 1) * np.cos(Y * .06) * np.clip((np.hypot(X, Y) - 24) / 30, 0, 1); netz('wiese', np.stack([X, Y, Z], -1).reshape(-1, 3), [[j * g + i, j * g + i + 1, (j + 1) * g + i + 1, (j + 1) * g + i] for j in range(g - 1) for i in range(g - 1)], glatt('wiese32', (.13, .27, .050), .95, .25, .10))
    M = dict(beton=glatt('beton32', (.60, .57, .50), .9, .10, .18), beton2=glatt('beton33', (.47, .45, .41), .9, .10, .2), tor=lack('tor32', tor_farbe, .4), strebe=lack('strebe', tuple(x * .55 for x in tor_farbe), .4), dunkel=glatt('dunkel32', (.03, .035, .04), .7), weg=glatt('weg32', (.62, .52, .38), .95, .10, .2)); B_ = Bau(); B_.lage(0, 14, 0); B_.box('beton', (0, -9, 9), (50, 18, 18)); B_.box('beton2', (0, -8.6, 18.6), (53, 19.4, 1.8)); [B_.box('beton2', (q * 9.2, .9, 7.8), (2.6, 2.2, 15.6)) for q in (-1, 1)]; B_.box('beton2', (0, .9, 15.4), (21, 2.4, 2.2)); B_.box('weg', (0, 40, .05), (15, 80, .3))
    for q in (-1, 1): B_.box('tor', (q * 3.95, .3, 7.1), (7.7, .7, 14.2)); [B_.box('strebe', (q * 3.95, .8, z), (6.8, .35, .8)) for z in (2.0, 7.1, 12.2)]; B_.box('dunkel', (q * .9, .95, 7.6), (.35, .5, 2.2))
    for q in (-1, 1) if ecken else (1,): B_.box('beton2', (q * 24, 1.4, 8), (3.2, 3.2, 16))
    B_.fertig(M, .18)
    if baeume: m, m2, st = glatt('tanne1', (.030, .16, .085), .9, .2), glatt('tanne2', (.045, .22, .10), .9, .2), glatt('stamm32', (.20, .09, .035), .9); [tanne(x, y, h, m if i % 2 else m2, st) for i, (x, y, h) in enumerate(((-36, 8, 27), (-45, 22, 34), (-31, 30, 38), (35, 6, 26), (43, 20, 35), (31, 32, 37), (-58, 12, 32), (56, 14, 31), (-66, 40, 40), (66, 44, 42)))]
    if turm: w = glatt('schuessel', (.86, .86, .84), .5, .03); t = dreh('schuessel', [(.0001, 0), (3, .35), (6, 1.5), (8, 3.0), (8.2, 3.0), (6.1, 1.2), (3, .05), (.0001, -.3)], w, 48, (0, 0, 0)); e = leer('antenne', t, rohr([(0, 0, 0), (0, 0, 6.5)], .16, M['dunkel']), dreh('kopf', [(.0001, 6), (.6, 6.2), (.6, 7), (.0001, 7.2)], lack('akopf', (.72, .26, .035)), 20), ort=(19, 27, 28)); e.rotation_euler = (math.radians(-48), 0, math.radians(20)); quader((19, 27, 22), (1.4, 1.4, 11), M['beton2'], .1)
    himmelsbild((.055, .25, .66), (.55, .78, .95) if not morgen else (1., .70, .42), (1, .97, .92), 1.12, (.66, .80, 1.), amb, .50); so = sonne((-24, -30, 30) if not morgen else (-30, -26, 20), 4.0, (1, .84, .60), 1.6); return s, k, so
class Schattenmann:       # Erkennungszeichen, klein im Hintergrund: Hut mit rotem Band, hoher Kragen, zwei Augen
    def __init__(s, x, y, z, gr=1., dreh_=0.):
        d = glatt('sm', (.012, .012, .018), .9); r = lack('smband', (.75, .02, .03), .5, .2); a = licht_stoff('smauge', (1, .93, .78), 3.)[0]; q = licht_stoff('smiris', (1., .55, .03), 2.4)[0]; pu = schwarz(); T = [dreh('kopf', [(.0001, -1.7), (.6, -1.5), (1.05, -.8), (1.2, 0), (1.1, .9), (.0001, 1.2)], pu, 32), dreh('krempe', [(.0001, .62), (2.25, .55), (2.4, .66), (2.2, .74), (1.1, .80), (1.06, 1.7), (.8, 2.0), (.0001, 1.85)], d, 40), dreh('band', [(1.12, .78), (1.13, 1.18), (1.05, 1.2)], r, 40), dreh('mantel', [(.9, -1.5), (1.7, -1.15), (2.2, -2.2), (2.6, -6), (2.8, -9)], d, 32)]; s.A = []
        for v in (-1, 1): e = leer('auge', dreh('w', [(.0001, -.12), (.40, -.06), (.42, 0), (.40, .06), (.0001, .12)], a, 28), dreh('i', [(.0001, .10), (.24, .10), (.24, .15), (.0001, .16)], q, 24), dreh('p', [(.0001, .15), (.13, .15), (.13, .19), (.0001, .19)], pu, 20), ort=(v * .50, -1.12, .02)); e.rotation_euler = (math.pi / 2, 0, 0); T.append(e); s.A.append(e)
        s.e = leer('schattenmann', *T, ort=(x, y, z)); s.e.scale = (gr,) * 3; s.e.rotation_euler = (0, 0, math.radians(dreh_))
    def zu(s, u): [setattr(e, 'scale', (1, max(.04, 1 - u), 1)) for e in s.A]
# ---- der Schattenmann als ganze Figur: langer schwarzer Mantel, Hut mit rotem Band, leuchtende Augen (Erkennungszeichen, zwischen den Leuten versteckt)
FARBE.update(rostrot=(.40, .16, .05), petrolhemd=(.03, .22, .23), sand=(.46, .34, .17)); F_.update({k: (FARBE[k],) * 2 for k in ('rostrot', 'petrolhemd', 'sand')})
ART.update(tech3=dict(k='mann', stoff='rostrot', rock=(8.2, .06), hut=None, kragen=0, guertel=1), tech4=dict(k='mann', stoff='petrolhemd', rock=(8.2, .06), hut=None, kragen=0, guertel=1), tech5=dict(k='mann', stoff='sand', rock=(8.2, .06), hut='kappe', kragen=0, guertel=1), schatten=dict(k='mann', stoff='henker', rock=(1.6, .20), hut=None, kragen=1, guertel=0)); HAAR.update(tech3=(.02, .014, .01), tech4=(.22, .10, .03))
class SchattenFigur(Puppe):
    def __init__(s, h, dauer=0., gr=1.):
        super().__init__('schatten', h, dauer); k = s.k; hm, rot_, gold = glattstoff('sm_hut', (.012, .012, .017), .7), lack('sm_band', (.78, .02, .025), .5, .25), lack('sm_gold', (1., .55, .06), .4, .5); T = []
        V, F = ringe([(1.0, -.02), (1.35, -.04), (2.0, .02), (2.06, .06), (2.0, .10), (1.35, .06), (1.08, .10), (1.04, .75), (.96, 1.22), (.62, 1.34), (.001, 1.22)], 84, .10, 4); T.append((V, F, hm)); V, F = ringe([(1.10, .10), (1.12, .12), (1.09, .46), (1.06, .48)], 72); T.append((V, F, rot_)); V, F = ringe([(2.03, .03), (2.12, .06), (2.03, .09)], 84, .10, 4); T.append((V, F, gold))
        for V, F, m in T: V = auf_kopf(k, V, .72, (-4, 0, 5), .10); o = netz('sm_hut', B(V), F, m, True); merke(o, B(V)); s.obj.append(o); s.L.append(('starr', o, (V, 'head')))
        v = k.v[:k.nk]; y0 = v[:, 1].max(); ya = y0 - 1.22; s.aug = []; we, ir, pu = licht_stoff('sm_auge', (1., .95, .84), 3.2)[0], licht_stoff('sm_iris', (1., .50, .02), 2.4)[0], schwarz()
        for x in (-.40, .40):
            z = v[(np.abs(v[:, 0] - x) < .15) & (np.abs(v[:, 1] - ya) < .2), 2].max() + .06
            for r, d, m in ((.36, 0, we), (.21, .04, ir), (.11, .07, pu)): A = np.linspace(0, 2 * math.pi, 28, False); V = np.array([(x + r * math.sin(a), ya + r * math.cos(a), z + d - .10 * abs(x + r * math.sin(a)) ** 2) for a in A]); o = netz('sm_auge', B(V), [list(range(28))[::-1]], m, False); merke(o, B(V)); s.obj.append(o); e = [V.copy(), 'head']; s.L.append(('starr', o, tuple(e))); s.aug.append((len(s.L) - 1, V))
        s.ya = ya
    def zu(s, u):       # blinzeln
        for i, V in s.aug: W = V.copy(); W[:, 1] = s.ya + (V[:, 1] - s.ya) * max(.06, 1 - u); s.L[i] = ('starr', s.L[i][1], (W, 'head'))
