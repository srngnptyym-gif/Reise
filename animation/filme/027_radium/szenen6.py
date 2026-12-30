# Radium Girls im neuen Hausstil (Dingköpfe + Schattenmenschen). szenen6.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle] …   Umgebung TEIL=i/n teilt eine Szene auf
import os, sys; H6 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H6 + '/../../stilsuche'); sys.path.insert(0, H6)
import szenen4 as S4; from proben import *; import proben as PR
alt_gesicht = S4.gesicht
FILM = [('a1', 0, None), ('a2', .80, None), ('a3', 2.25, None), ('a4', 3.38, None), ('b1', 4.75, None), ('b2', 6.05, None), ('b3', 7.0, ('s3', 18, 1.7)), ('b4', 8.55, ('s4', 1, 1.)), ('b5', 9.70, None), ('c1', 10.80, None), ('c2', 12.40, None), ('c3', 13.15, None),
        ('m1', 13.90, ('s6', 6, 2.)), ('m2', 14.22, None), ('m3', 14.54, ('s3', 60, 2.)), ('m4', 14.86, None), ('m5', 15.18, ('s4', 40, 1.)), ('d1', 15.55, None), ('d2', 16.50, None), ('e1', 17.90, None), ('e2', 19.45, None), ('f1', 20.80, None), ('f2', 22.80, None), ('f3', 23.75, None),
        ('g1', 25.0, None), ('g2', 26.2, None), ('h1', 27.4, None), ('h2', 28.85, None), ('h3', 30.0, None), ('d3', 30.95, None), ('i1', 31.9, ('s11', 20, 1.3)), ('i2', 33.30, None), ('z1', 35.05, None), ('ende', 36.0, None)]
DAUER = {a[0]: (round(a[1] * 24), round(b[1] * 24)) for a, b in zip(FILM, FILM[1:])}
def frei(m, *namen):       # Verbindungen lösen
    b = m.node_tree.nodes['Principled BSDF']
    for n in namen:
        for l in list(b.inputs[n].links): m.node_tree.links.remove(l)
    return b
def schatten6(b, p):       # wie gesicht(), aber der Mensch ist ein schwarzer Schatten; Lippen, Zähne, Staub und Knochen können glühen
    F = alt_gesicht(b, p); k = frei(F.haut, 'Base Color', 'Roughness', 'Normal'); k.inputs['Base Color'].default_value = (.0025, .0025, .003, 1); k.inputs['Roughness'].default_value = .36; k.inputs['Subsurface Weight'].default_value = 0; k.inputs['Specular IOR Level'].default_value = .35
    q = frei(F.kleid[0].o.data.materials[0], 'Base Color', 'Normal'); q.inputs['Base Color'].default_value = (.003, .003, .004, 1); q.inputs['Roughness'].default_value = .5; q.inputs['Sheen Weight'].default_value = .0; tausche(F.kragen[0].o, mat('kr', Base_Color=(.006, .006, .008, 1), Roughness=.5)); tausche(F.haar[1], haarfarbe((.004, .004, .005), .35)); weg(F.brauen[1], F.wimp, *[k_[0] for k_ in F.knoepfe])
    e = mat('blick', Base_Color=(0, 0, 0, 1), Emission_Color=(.10, 1, .50, 1)); n = N(e); F.blick = n('Value'); F.blick.outputs[0].default_value = 5.; n.v(n.rechne('MULTIPLY', n('Attribute', attribute_name='an', attribute_type='INSTANCER').outputs[2], F.blick), n.b.inputs['Emission Strength'])
    for a in F.augen: a[0]['an'] = 1.
    [tausche(a[0], e) for a in F.augen]
    F.r1 = licht((2.7, 1.5, 7.6), (0, -.6, 6.3), 0, WARM, 1.2); F.r2 = licht((-2.9, 1.6, 7.6), (0, -.6, 6.2), 0, (.30, .55, 1), 1.2); F.r3 = licht((0, 3., 10.5), (0, 0, 7.4), 0, (.7, .8, 1), 1.)
    def licht_(an, du, ge, staub=9., lippe=0., knochen=0., zahn=1.):
        for l in (F.l1, F.l2, F.l3, F.l4): l.data.energy = 0
        F.r1.data.energy = 900 * an + 420 * du; F.r1.data.color = WARM if an > .5 else (.10, .85, .60); F.r2.data.energy = 800 * an + 700 * du; F.r3.data.energy = 420 * an + 330 * du; F.l5.data.energy = (3 + 8 * ge) * du; F.l1.data.energy = 26 * an
        F.R['birnen'].default_value = 20 * an + .6 * du; F.R['fenster'].default_value = .6; F.R['glaeser'].default_value = .3 * an + 2.6 * du; F.zahnlicht.outputs[0].default_value = (.5 * an + 2.2 * du) * zahn; F.pinsellicht.default_value = 2.2 * an + 3.4 * du
        for w in F.werte: w.outputs[0].default_value = staub * ge * du
        F.lipw.outputs[0].default_value = lippe * 3; F.know.outputs[0].default_value = knochen
    F.licht_ = licht_; F.pinsel.location = (0, 0, -60); return F
S4.gesicht = schatten6
def reihe(F, orte):       # viele Schatten: eine Sammlung, oft aufgestellt (spart Speicher). E[i]['an'] = Augen an
    c = bpy.data.collections.new('mensch'); E = []
    for o in [F.koerper.o, F.kleid[0].o, F.kragen[0].o, F.haar[1]] + [a[0] for a in F.augen]: c.objects.link(o)
    for x, y, z, dr_ in orte: e = bpy.data.objects.new('e', None); e.instance_type = 'COLLECTION'; e.instance_collection = c; bpy.context.scene.collection.objects.link(e); e.location = (x, y, z); e.rotation_euler = (0, 0, dr_); e['an'] = 1.; E.append(e)
    return E
def a1(b, p):       # zwei Augen gehen im Schwarzen auf
    F = schatten6(b, p)
    def f(t):
        z = 1 - rampe(t, .0, .16); F.licht_(0, .55, .2, 6, 0); F.blick.outputs[0].default_value = 5 + 5 * math.exp(-max(0, t - .12) * 7); F.stelle(dict(zuL=z * .96, zuR=z * .96, slit=.05), (0, 0, 4), (0, 0), 0); kam(F.k, (.0, -9.4, 6.86), (0, -1, 6.84), 150 - 34 * rampe(t, .0, .8), 8.2); F.k.data.dof.aperture_fstop = 4.
    return f
def a2(b, p):
    F = schatten6(b, p)
    def f(t):
        g = rampe(t, .0, .45); F.licht_(0, 1, .35 + .65 * g, 20, .10 * g); z = blinz(t, .95); F.stelle(dict(laecheln=.2 * rampe(t, .2, 1.1), slit=.02, zuL=z, zuR=z), (4 - 4 * t, 10 - 8 * t, 3), (0, 0), .03 * math.sin(t * 3)); kam(F.k, np.array([.5 - .4 * t, -9.6, 6.5]), (0, -1, 6.22), 116 - 34 * rampe(t, 0, 1.2), 8.2)
    return f
def a3(b, p, ruf=None):       # hinter ihr gehen Dutzende Augen auf
    F = schatten6(b, p); r = np.random.default_rng(11); O = [((i - n / 2 + .5) * 2.35 + r.uniform(-.4, .4), y + r.uniform(-.5, .5), y * .20 + r.uniform(-.15, .15), r.uniform(-.2, .2)) for y, n in ((3.6, 4), (7, 5), (10.5, 6), (14.5, 7), (19, 8), (24, 9)) for i in range(n)]; [setattr(o, 'hide_render', True) for o in bpy.context.scene.objects if o.type == 'MESH' and o.location.y > 11 and o.parent is None]; E = reihe(F, O); z = np.array([(y - 3) / 24 * .55 + r.uniform(0, .25) for _, y, _, _ in O]); aus_ = np.array([r.uniform(.15, .80) for _ in O])
    licht((0, 36, 22), (0, 12, 9), 9000, (.16, .42, .62), 14); licht((-10, 10, 17), (0, 10, 8), 2600, (.2, .5, 1), 4); licht((10, 11, 16), (0, 10, 8), 1800, (.1, .8, .5), 4)
    def f(t):
        F.licht_(0, 1, .8, 14, .10); F.stelle(dict(slit=.0, laecheln=.1), (0, 0, 4), (0, 0), 0)
        for e, x, y in zip(E, z, aus_): e['an'] = rampe(t, x + .05, x + .13) if ruf is None else 1 - rampe(t, y, y + .05); e.update_tag()
        t = t if ruf is None else .55 - .5 * t; kam(F.k, (.3 - .3 * t, -9.6 - 1.2 * t, 7.6 + .5 * t), (0, 0, 7.0 + .15 * t), 50 - 11 * t, 10.5); F.k.data.dof.aperture_fstop = 7.
    return f
def z1(b, p): return a3(b, p, 1.)       # letztes Bild: alle Augen gehen aus, nur ihre bleiben an (führt zurück an den Anfang)
def a4(b, p):       # der Schädel glüht durch das Schwarz
    F = schatten6(b, p)
    def f(t):
        k = rampe(t, .06, .30); F.licht_(0, 1, .6, 9 * (1 - k), .3 * (1 - k), 1.5 * k * (1 + .12 * math.sin(t * 9))); F.blick.outputs[0].default_value = 5 * (1 - .8 * k); F.stelle(dict(slit=.0, offen=.10 * k), (0, 2 - 2 * t, 3), (0, 0), .02 * math.sin(t * 2)); kam(F.k, np.array([.0, -9.4, 6.5]), (0, -1, 6.27), 96 + 44 * rampe(t, 0, 1.4), 8.1)
    return f
def b2(b, p):
    g = S4.b2(b, p)
    for m in bpy.data.materials:
        if m.name in ('s0', 's1', 's2', 's3', 's4'): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.004, .004, .005, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .5
        if m.name.startswith('haar'): [setattr(n.inputs['Color'], 'default_value', (.005, .005, .006, 1)) for n in m.node_tree.nodes if n.type == 'BSDF_HAIR_PRINCIPLED']
    licht((-6, 9, 11), (0, 4, 6), 1500, (.3, .55, 1), 3); return g
def c2(b, p):
    F = schatten6(b, p); S4.gesicht = lambda b, p: F; g = S4.c2(b, p); S4.gesicht = schatten6
    def f(t): g(t); F.blick.outputs[0].default_value = 3.; F.l5.data.energy = 7 * rampe(t, .1, .6); F.lipw.outputs[0].default_value = .4 * rampe(t, .5, .72)
    return f
def nah(mm, x, dr_, t0):
    def s(b, p):
        F = schatten6(b, p)
        def f(t): S4.lippen(F, t + t0, mm, x, dr_); w = kn(t + t0, (0, 0), (.12, 1), (.5, 1), (.75, .9)); F.l1.data.energy = 60; F.l2.data.energy = 30; F.l4.data.energy = 90; F.blick.outputs[0].default_value = 2.; F.lipw.outputs[0].default_value = .08 + .42 * w; F.l5.data.energy = 5 * w
        return f
    return s
c3, m2, m4 = nah(300, -2.3, 0., 0.), nah(320, 2.4, -6, .05), nah(390, -.6, 4, .05)
def e1(b, p):
    F = schatten6(b, p)
    def f(t): S4.malen(F, t, 1); F.stelle_ = 0; F.blick.outputs[0].default_value = 4.; F.l5.data.energy = 6; kam(F.k, np.array([-1.2 + .5 * t, -9.4, 6.3]), (0, -1, 6.28), 100 + 10 * t, 8.1)
    return f
def e2(b, p):       # Licht aus, nur das Grinsen bleibt
    F = schatten6(b, p)
    def f(t):
        an = 1 - rampe(t, .28, .33); S4.malen(F, t + 1.45, an); [setattr(l.data, 'energy', l.data.energy * (an + .25 * (1 - an))) for l in (F.r1, F.r2, F.r3)]; F.zahnlicht.outputs[0].default_value = .5 * an + 4.2 * (1 - an); F.blick.outputs[0].default_value = 4 + 2 * (1 - an); kam(F.k, np.array([.3 - .2 * t, -9.5, 6.4]), (0, -1, 6.28), 104 + 44 * rampe(t, .3, 1.35), 8.1)
    return f
def f2(b, p):
    F = schatten6(b, p); S4.gesicht = lambda b, p: F; g = S4.f2(b, p); S4.gesicht = schatten6
    def f(t): g(t); F.blick.outputs[0].default_value = 2.; F.know.outputs[0].default_value *= .75
    return f
def h1(b, p):       # fünf todkranke Frauen vor Gericht: fünf Schatten, die Knochen glühen
    F = schatten6(b, p); O = [(-1.62, 1.0, 0, .10), (1.62, 1.0, 0, -.10), (-2.95, 2.4, .12, .16), (2.95, 2.4, .12, -.16)]; E = reihe(F, O); hz = holz((.045, .020, .009), (.12, .058, .026)); kasten((0, -2.2, 3.2), (14, .5, 2.4), hz, .05); kasten((0, -2.3, 4.45), (14.4, .9, .16), hz, .05); [setattr(o, 'hide_render', True) for o in bpy.context.scene.objects if o.type == 'MESH' and o.parent is None and o.location.y > 11]
    fe, _ = leucht('hf', (.55, .72, 1), 1.5); [kasten((x + dx, 16, 9 + j * 2.4), (1.25, .1, 2.2), fe, 0) for x in (-5.2, 0, 5.2) for dx in (-.68, .68) for j in range(-2, 3)]; licht((0, 15, 13), (0, 1, 7), 5200, (.45, .62, 1), 9)
    def f(t):
        k = .2 + .62 * rampe(t, .1, .8) * (1 + .1 * math.sin(t * 8)); F.licht_(0, 1, .5, 3, 0, k); F.r1.data.energy = 160; F.r1.data.color = (.5, .65, 1); F.blick.outputs[0].default_value = 1.6; F.stelle(dict(slit=.05), (0, 0, 2), (0, 0), .02 * math.sin(t * 2)); [setattr(e, 'rotation_euler', (.01 * math.sin(t * 2 + i), 0, O[i][3])) for i, e in enumerate(E)]; kam(F.k, (-.9 + .9 * t, -10.4 + 1.2 * t, 6.2), (0, 0, 6.35), 34, 9.6); F.k.data.dof.aperture_fstop = 5.
    return f
def chef(b, p):       # der Chef: Uhr statt Gesicht, Zigarre im Aschenbecher
    F = buehne(b, p, False); uhrkopf(F, 'uhr'); F.R['glaeser'].default_value = 0.; F.g = gelenk(F); F.ze = sorted((x for x in F.kopfuhr.objects if x.name.startswith('zeiger')), key=lambda x: x.name); le = mat('leder', Base_Color=(.13, .020, .014, 1), Roughness=.32, Coat_Weight=.3); kasten((0, 1.5, 5.0), (3.5, .8, 5.4), le, .42); kn_ = stahl((.7, .5, .22), .25)
    for i in range(5):
        for j in range(5): bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=.055, location=(-1.4 + i * .7, 1.08, 4.3 + j * .72)); bpy.context.object.data.materials.append(kn_)
    a = dreh('asche', [(.0001, .05), (.34, .05), (.44, .16), (.48, .17), (.50, .10), (.46, 0)], mat('glas_', Base_Color=(.05, .06, .06, 1), Roughness=.08, Coat_Weight=1.)); a.location = (1.12, -3.0, 4.05); rolle((1.30, -3.18, 4.27), .065, .85, mat('zig', Base_Color=(.16, .07, .03, 1), Roughness=.8), (math.pi / 2 - .12, 0, .9)); gm, F.gw = leucht('glut', (1, .22, .03), 14.); rolle((.96, -3.42, 4.32), .062, .05, gm, (math.pi / 2 - .12, 0, .9)); F.RA = S4.kugeln(46, mat('rauch', Base_Color=(.5, .52, .58, 1), Roughness=1., Alpha=.05), .10, .20)
    gd = stahl((.85, .62, .24), .25); [setattr(dreh('m', [(.0001, .05), (.17, .05), (.19, .04), (.19, 0), (.0001, 0)], gd, 24), 'location', (-1.18 + .42 * s_ + .01 * math.sin(k * 5), -3.15 + .01 * math.cos(k * 3), 4.05 + .052 * k)) for s_, n in ((0, 11), (1, 6)) for k in range(n)]
    def rauch(t):
        F.gw.default_value = 10 + 8 * math.sin(t * 5)
        for o, z in F.RA: q = (z[0] + t * .35) % 1; o.location = (.96 + .35 * math.sin(q * 6 + z[1] * 2) * q, -3.42 + .2 * z[2], 4.35 + q * 3.4); o.scale = (.2 + 1.4 * q,) * 3
    F.rauch = rauch; F.zeig = lambda h, m: [setattr(q, 'rotation_euler', (0, 0, -x)) for q, x in zip(F.ze, (h, h, m, m))]; return F
def d1(b, p):
    F = chef(b, p)
    def f(t): F.rauch(t); m = -.18 + .105 * math.floor(t * 8) / 2; F.zeig(-.02 + m / 12, m); F.g.rotation_euler = (.12 - .10 * rampe(t, .1, .7), .10 * rampe(t, .1, .6), .12 - .16 * rampe(t, .1, .8)); kam(F.k, (-1.7 + .7 * t, -10.2 + 1.3 * t, 5.0), (.05, -1, 6.05), 58 + 5 * t, None); F.k.data.dof.focus_distance = 9. - 1.2 * t
    return f
def d3(b, p):       # die Firma muss zahlen: die Zeiger rasen rückwärts, der Hut fällt
    F = chef(b, p); hu = [o for o in bpy.data.objects if o.name.startswith(('hut', 'band')) and o.parent is F.g]; H0 = [(o, o.location.copy(), o.rotation_euler.copy()) for o in hu]
    def f(t):
        F.rauch(t + 2); m = -26 * t ** 1.7; F.zeig(m / 12, m); s_ = stoss(t, .05, 6.); F.g.rotation_euler = (.34 * rampe(t, .1, .75), .03 * s_ - .10 * rampe(t, .2, .8), -.05); u = max(0, t - .28)
        for o, l, q in H0: o.location = l + Vector((2.3 * u, -.25 * u, 1.0 * u - 5.2 * u * u)); o.rotation_euler = (q.x + .5 * u, q.y + 3.0 * u, q.z)
        kam(F.k, (1.2 - .5 * t, -8.6, 7.4 - .4 * t), (.0, -1., 6.2), 60, None); F.k.data.dof.focus_distance = 7.6; F.k.data.dof.aperture_fstop = 3.
    return f
def bleikopf(F, me):       # Chemiker: der Kopf ist ein Bleihelm mit kleinem Fenster
    bl = stahl((.17, .18, .20), .5, .85); n = N(bl); no = n('TexNoise', n('TexCoord').outputs[3], Scale=5., Detail=8.); bu = n('Bump', Strength=.5, Distance=.06); n.v(no, bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal']); lo = Vector((0, -.02, 6.72)); kasten(lo, (1.75, 1.55, 1.85), bl, .30).modifiers[0].segments = 6; kasten(lo + Vector((0, 0, -.90)), (1.35, 1.25, .25), bl, .08); A = lambda o, z=0.: (setattr(o, 'location', lo + Vector((0, -.74, .10))), setattr(o, 'rotation_euler', (math.pi / 2, 0, 0)))
    A(dreh('ring', [(.44, .02), (.46, .12), (.60, .13), (.66, .08), (.66, -.05)], stahl((.42, .43, .46), .35))); g = mat('schau', Base_Color=(.004, .010, .008, 1), Roughness=.04, Coat_Weight=1., Emission_Color=(*GLUT, 1), Emission_Strength=.05); A(dreh('scheibe', [(.0001, .06), (.3, .055), (.45, .03)], g))
    for x in (-1, 1):
        for z in (-1, 1): o = dreh('niete', [(.0001, .05), (.05, .035), (.07, 0)], stahl((.4, .4, .42), .4), 14); o.location = lo + Vector((x * .66, -.77, z * .70)); o.rotation_euler = (math.pi / 2, 0, 0)
    tausche(F.kleid[0].o, mat('kittel', Base_Color=(.50, .50, .47, 1), Roughness=.85)); [tausche(o, mat('kittel2', Base_Color=(.42, .42, .40, 1), Roughness=.85)) for o in bpy.data.objects if o.name.startswith('auf') and o.data.materials[0].name.startswith('revers')]; lichter(F, GLUT)
KOEPFE['blei'] = bleikopf
def g1(b, p):       # der Chemiker schützt sich
    F = buehne(b, p, False); uhrkopf(F, 'blei'); F.g = gelenk(F); F.R['glaeser'].default_value = 2.4; vor = set(bpy.data.objects); w = topf(-.30, -3.05, .62, 6.); [setattr(o.location, 'z', 4.05) for o in set(bpy.data.objects) - vor]; bl = stahl((.17, .18, .20), .5, .85); [kasten((x, -3.4, 4.45), (.9, .35, .8), bl, .05) for x in (-1.55, 1.25)]; licht((-.3, -3.2, 5.0), (0, -.8, 6.6), 26, GLUT, .6)
    def f(t): F.g.rotation_euler = (.16 * rampe(t, .1, .8), .08 - .12 * rampe(t, .1, .9), .22 - .24 * rampe(t, .1, .8)); kam(F.k, (1.6 - .8 * t, -10.4 + 1. * t, 5.5), (0, -1, 6.0), 60 + 5 * t, None); F.k.data.dof.focus_distance = 9. - 1. * t
    return f
for n_ in ('b1', 'b5', 'c1', 'd2', 'f1', 'f3', 'g2', 'h2', 'h3', 'i2'): globals()[n_] = getattr(S4, n_)
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); te, vo = map(int, os.environ.get('TEIL', '0/1').split('/'))
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); N0, N1 = DAUER[n]; L = list(range(N1 - N0))[te::vo] if w in ('', 'alle') else [int(float(x) * 24) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png')]
        if not L: continue
        f = globals()[n](b, p); bpy.context.scene.cycles.samples = p
        for i in L: t0 = time.time(); f(i / 24); z = f'{o}/{i:04d}'; bpy.context.scene.render.filepath = f'{z}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{z}.t.png', f'{z}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
