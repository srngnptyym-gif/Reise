# Radium Girls, zweite Fassung: gezeichneter Stil, viele Schnitte. szenen4.py <Zielordner> <Breite> <Proben> <Szene[:Sek,Sek|:alle]> …
import os, sys; os.environ['STIL'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from szenen3d import *
from szenen3d import lerp_
# Film: (Name, Beginn, Quelle). Quelle None = hier gerechnet, sonst (alte Szene, erstes Bild, Tempo)
FILM = [('a1', 0, None), ('a2', .80, None), ('a3', 2.25, None), ('a4', 3.38, None), ('b1', 4.75, None), ('b2', 6.05, None), ('b3', 7.0, ('s3', 18, 1.7)), ('b4', 8.55, ('s4', 1, 1.)), ('b5', 9.70, None), ('c1', 10.80, None), ('c2', 12.40, None), ('c3', 13.15, None),
        ('m1', 13.90, ('s6', 6, 2.)), ('m2', 14.22, None), ('m3', 14.54, ('s3', 60, 2.)), ('m4', 14.86, None), ('m5', 15.18, ('s4', 40, 1.)), ('d1', 15.55, None), ('d2', 16.50, None), ('e1', 17.90, None), ('e2', 19.45, None), ('f1', 20.80, None), ('f2', 22.80, None), ('f3', 23.75, None),
        ('g1', 25.0, ('s9', 14, 1.)), ('g2', 26.2, None), ('h1', 27.4, ('s10', 20, 1.6)), ('h2', 28.85, None), ('h3', 30.0, None), ('i1', 31.9, ('s11', 20, 1.3)), ('i2', 33.30, None), ('ende', 36.0, None)]
DAUER = {a[0]: (round(a[1] * 24), round(b[1] * 24)) for a, b in zip(FILM, FILM[1:])}
def kasten(p, g, m, bev=.03, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=p); o = bpy.context.object; o.scale = g; bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(m)
    if bev: x = o.modifiers.new('b', 'BEVEL'); x.width = bev; x.segments = 3
    if rot: o.rotation_euler = rot
    return o
def leucht(name, c, st): m = mat(name, Base_Color=(0, 0, 0, 1), Emission_Color=(*c, 1), Emission_Strength=st); return m, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def rolle(p, r, l, m, rot=(0, 0, 0)): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=l, location=p, rotation=rot, vertices=48); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); x = o.modifiers.new('b', 'BEVEL'); x.width = r * .12; x.segments = 2; return o
def kugeln(n, m, r0, r1, seed=1):
    r = np.random.default_rng(seed); L = []
    for _ in range(n): bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=r.uniform(r0, r1)); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); L.append((o, r.random(4)))
    return L
def start(b, p, hell=(.004, .005, .009), bel=.35): szene(b, b * 16 // 9, p, hell); bereit(b, p, bel=bel)
stoss = lambda t, a, k=9.: math.exp(-(t - a) * k) * math.cos((t - a) * 60) if t >= a else 0.
# ---------- Gesicht ----------
def a1(b, p):       # ein Auge geht auf
    F = gesicht(b, p); F.k.data.dof.aperture_fstop = 5.
    def f(t):
        F.licht_(0, 1, 1, 26, 0); F.l5.data.energy = 26; F.l2.data.energy = 90; z = 1 - rampe(t, .10, .26); z = max(z, .10); F.stelle(dict(zuL=z, zuR=z, slit=.12, brauen=.15), (0, -8, 0), (-6, 0), 0); c = F.dr(F.augen[0][1][None])[0]; q = B(c[None])[0]
        kam(F.k, np.array([.9 - .3 * t, -9.0, 7.0]), (q[0] - .10, q[1], q[2] - .02), 330 - 60 * t, None)
    return f
def a2(b, p):
    F = gesicht(b, p)
    def f(t):
        g = rampe(t, .05, .5); F.licht_(0, 1, .35 + .65 * g, 17, .16 * g); z = blinz(t, .95); F.stelle(dict(laecheln=.26 + .24 * rampe(t, .2, 1.1), slit=.12, brauen=.10, zuL=z, zuR=z), (4 - 4 * t, 10 - 8 * t, 1), (-8 + 6 * t, 0), .03 * math.sin(t * 3)); kam(F.k, np.array([.5 - .4 * t, -9.6, 6.5]), (0, -1, 6.22), 84 + 16 * rampe(t, 0, 1.45), 8.2)
    return f
def a3(b, p):
    F = gesicht(b, p)
    def f(t):
        k = rampe(t, .3, 1.0); F.licht_(0, 1, 1, 17, .16, .12 * k); z = blinz(t, .45); F.stelle(dict(laecheln=.45 * (1 - k), slit=.12 + .1 * k, brauen=.10 + .5 * k, zuL=z, zuR=z), (-7 + 5 * t, 26 - 8 * t, 4), (-16 + 10 * k, 3), .04 * math.sin(t * 3)); kam(F.k, np.array([-3.4 + .8 * t, -8.6, 5.9]), (.05, -1, 6.36), 128 + 14 * t, 8.0)
    return f
def a4(b, p):
    F = gesicht(b, p)
    def f(t):
        k = rampe(t, .10, .55); F.licht_(0, 1, .6, 9 * (1 - k), .1 * (1 - k), 1.35 * k * (1 + .12 * math.sin(t * 9))); F.stelle(dict(slit=.0, auf=.25 * k, brauen=.5, offen=.10 * k), (0, 2 - 2 * t, 3), (0, 0), .02 * math.sin(t * 2)); kam(F.k, np.array([.0, -9.4, 6.5]), (0, -1, 6.27), 104 + 34 * rampe(t, 0, 1.4), 8.1)
    return f
def c2(b, p):       # der Pinsel kommt, von der Seite gesehen
    F = gesicht(b, p)
    def f(t):
        F.licht_(1, 0, 0, 0); w = 1 - rampe(t, .05, .62); F.stelle(dict(offen=.10, slit=.1, zuL=.22, zuR=.22, brauen=.15), (3, 30 - 4 * t, 2), (-6, -10), 0); m = F.mund(.03) + np.array([0, 0, .02]); F.pinsel.location = B(m + np.array([-1.5, -.7, 1.4]) * w); F.pinsel.rotation_euler = (0, .50, -2.05); kam(F.k, np.array([-2.0 + .5 * t, -9.2, 6.3]), (-.05, -1.1, 6.28), 118 + 12 * t, 8.1)
    return f
def lippen(F, t, mm, x, dreh=0.):
    F.licht_(1, 0, 0, 0, .02); F.l1.data.energy = 300; F.l2.data.energy = 60; F.l4.data.energy = 60; w = kn(t, (0, .22), (.12, 0), (.5, 0), (.75, .15)); F.stelle(dict(offen=.09, slit=.2, laecheln=.12, zuL=.3, zuR=.3), (1.5 * math.sin(t * 3), dreh, 1), (0, -12), 0); m = F.mund(.02) + np.array([0, 0, .01]); F.pinsel.location = B(m + np.array([.95, -.62, .85]) * w); F.pinsel.rotation_euler = (4 * t, .50, -.92); kam(F.k, np.array([x, -8.5, 6.1]), (.02, -1.35, 6.15), mm + 40 * t, None); F.k.data.dof.aperture_fstop = 5.
def c3(b, p): F = gesicht(b, p); return lambda t: lippen(F, t, 270, -2.3)
def m2(b, p): F = gesicht(b, p); return lambda t: lippen(F, t + .05, 340, 2.4, -6)
def m4(b, p): F = gesicht(b, p); return lambda t: lippen(F, t + .05, 420, -.6, 4)
def malen(F, t, an):
    du = 1 - an; ge = rampe(t, 1.55, 2.0); F.licht_(an, du, ge, 12, 0); px = kn(t, (0, -.17), (.45, -.02), (.6, -.06), (1.1, .12), (1.4, .18)) + .01 * math.sin(t * 17); weg = rampe(t, 1.30, 1.52)
    for x in F.zahn: x[5]['glut'] = float(np.clip((px + .06 - x[4]) / .06, 0, 1)) * (1 if x[3] == 'upper' else .7); x[5].update_tag()
    g = rampe(t, 1.2, 2.0); z = max(.05, blinz(t, 1.42)); F.stelle(dict(laecheln=.40 + .22 * g, breit=.12, hoch=.36 + .06 * g, zaehne=.42, slit=.10 + .06 * g, brauen=.42 + .1 * g, zuL=z, zuR=z), (6 - 9 * rampe(t, 0, 2), 9 - 10 * rampe(t, 0, 1.4), -2 + 3 * g), (-6 + 6 * g, -5 + 5 * g), .04 * math.sin(t * 3)); m = F.zahnspitze(px) + np.array([0, 0, .015]); F.pinsel.location = B(m + np.array([2.2, -1.6, .6]) * weg); F.pinsel.rotation_euler = (0, .62 + .05 * math.sin(t * 8), -.80 + .08 * math.sin(t * 5))
def e1(b, p):
    F = gesicht(b, p)
    def f(t): malen(F, t, 1); kam(F.k, np.array([-1.2 + .5 * t, -9.4, 6.3]), (0, -1, 6.28), 100 + 10 * t, 8.1)
    return f
def e2(b, p):
    F = gesicht(b, p)
    def f(t): malen(F, t + 1.45, 1 - rampe(t, .28, .33)); kam(F.k, np.array([.3 - .2 * t, -9.5, 6.4]), (0, -1, 6.28), 104 + 44 * rampe(t, .3, 1.35), 8.1)
    return f
def f2(b, p):
    F = gesicht(b, p)
    def f(t): k = rampe(t, .05, .75); F.licht_(0, 1, .55, 8 * (1 - k), .1 * (1 - k), 1.4 * k); F.stelle(dict(slit=.1, brauen=.5, zuL=.25 * k, zuR=.25 * k), (-6 + 3 * t, -30 + 8 * t, 5), (10, -4), .03 * math.sin(t * 2)); kam(F.k, np.array([2.6 - .5 * t, -9.0, 6.1]), (0, -.95, 6.28), 118 + 20 * t, 8.1)
    return f
def b2(b, p):       # junge Frauen in einer Reihe am Arbeitstisch
    F = gesicht(b, p); F.licht_(1, 0, 0, 0); F.stelle(dict(slit=.1, zuL=.42, zuR=.42, laecheln=.2), (0, 0, 17), (0, -10), 0); r = np.random.default_rng(3); teile = [F.koerper.o, F.kleid[0].o, F.kragen[0].o, F.haar[1], F.brauen[1], F.wimp] + [a[0] for a in F.augen]; hm = [haarfarbe(c, .3) for c in ((.055, .022, .011), (.24, .12, .045), (.012, .008, .006), (.20, .05, .015), (.12, .06, .03))]; st = [mat('s%d' % i, Base_Color=(*c, 1), Roughness=.9) for i, c in enumerate(((.10, .16, .22), (.24, .10, .08), (.14, .16, .10), (.22, .17, .08), (.14, .10, .18)))]
    for o in list(bpy.context.scene.objects):
        if o.type in ('LIGHT', 'MESH', 'CURVES'): o.hide_render = True
    E = []; tm = holz((.07, .034, .016), (.17, .085, .04)); gm, _ = leucht('lampe', (1, .72, .36), 9.); sm = stahl((.12, .20, .15), .35); gl, _ = leucht('gl', GLUT, 2.4); po = mat('po', Base_Color=(.7, .68, .6, 1), Roughness=.2)
    for i in range(5):
        x, y = -1.75 + i * 1.75, i * 2.1; e = bpy.data.objects.new('e', None); bpy.context.scene.collection.objects.link(e); e.location = (x, y, 0); E.append((e, i))
        for o in teile:
            c = o.copy(); bpy.context.scene.collection.objects.link(c); c.parent = e; c.hide_render = False
            if o in (teile[1], teile[3]): c.material_slots[0].link = 'OBJECT'; c.material_slots[0].material = (hm if o is teile[3] else st)[i]
        kasten((x + .3, y - 1.75, 4.05), (5.6, 1.7, .12), tm); kasten((x + .3, y - 2.45, 1.4), (5.5, .14, 5.3), tm); dreh('rock', [(.62, 4.7), (1.05, 4.1), (1.25, 3.2), (1.6, 1.5), (2.0, -3.)], st[i]).location = (x, y, 0); q = dreh('schirm', [(.05, .42), (.16, .40), (.42, .12), (.44, .10)], sm); q.location = (x + 1.15, y - 1.9, 5.15); q = dreh('b', [(.0001, -.05), (.1, .02), (.09, .12), (.0001, .16)], gm); q.location = (x + 1.15, y - 1.9, 5.22); rolle((x + 1.35, y - 1.75, 4.7), .03, 1.3, sm); licht((x + 1.1, y - 1.95, 5.1), (x + .1, y - .9, 6.2), 34, (1, .72, .38), .5)
        q = dreh('tiegel', [(.0001, 0), (.16, 0), (.24, .26), (.22, .26)], po); q.location = (x - .55, y - 2.0, 4.11); q = dreh('f', [(.0001, .21), (.22, .21)], gl); q.location = (x - .55, y - 2.0, 4.11)
    hinten(18, (.10, .07, .05)); licht((-5, -7, 9), (0, 3, 5.5), 420, (1, .82, .6), 3); licht((6, 8, 10), (0, 4, 6), 900, (.4, .6, 1), 4)
    def f(t):
        for e, i in E: e.rotation_euler = (.015 * math.sin(t * 3 + i * 2), 0, .04 * math.sin(t * 2.2 + i))
        kam(F.k, np.array([-3.6 + 1.1 * t, -9.6 + .5 * t, 7.3]), (.75, 1.2, 5.35), 42, 8.8); F.k.data.dof.aperture_fstop = 2.2
    return f
# ---------- Orte und Dinge ----------
def b1(b, p):       # Fabrik bei Nacht, 1917 auf dem Dach
    start(b, p, (.012, .020, .042), .5); zi = mat('ziegel', Roughness=.9); n = N(zi); br = n('TexBrick', n('Mapping', n('TexCoord').outputs[3], Rotation=(math.pi / 2, 0, 0)), Scale=2.2); br.inputs['Color1'].default_value = (.17, .055, .035, 1); br.inputs['Color2'].default_value = (.10, .035, .025, 1); br.inputs['Mortar'].default_value = (.05, .04, .035, 1); n.v(br.outputs[0], n.b.inputs['Base Color'])
    kasten((0, 6, 2.6), (11, 4, 5.2), zi, .05); kasten((0, 3.95, 5.25), (11.3, .3, .25), mat('sims', Base_Color=(.2, .17, .13, 1)), .03); q = dreh('schlot', [(.75, 0), (.6, 6), (.55, 10), (.68, 10.1), (.68, 10.5), (.5, 10.5)], zi); q.location = (3.6, 8.3, 0); bo = mat('boden', Base_Color=(.03, .032, .04, 1), Roughness=.25); bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(bo)
    fw, w1 = leucht('fe', (1, .62, .24), 4.); fg, w2 = leucht('fg', GLUT, 1.4); ra = mat('ra', Base_Color=(.02, .02, .02, 1))
    for i in range(6):
        for j in range(2):
            x, z = -4.4 + i * 1.76, 1.25 + j * 2.15; m = fg if (i + 2 * j) % 4 == 1 else fw
            for a in (-.3, .3):
                for c in (-.4, 0, .4): kasten((x + a, 3.98, z + c + .1), (.54, .05, .36), m, 0)
            kasten((x, 4.0, z + .1), (1.3, .04, 1.4), ra, 0)
    lm, lw = leucht('ziffer', (1, .42, .10), 3.); q = schrift('1917', 3.0, lm, .16, .02); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (-.5, 4.3, 6.95); kasten((-.5, 4.6, 5.6), (6.4, .15, .12), ra); [kasten((x, 4.6, 6.1), (.08, .08, 1.6), ra) for x in (-3, -1.3, .4, 2.1)]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.5, location=(-11.5, 34, 25)); bpy.context.object.data.materials.append(leucht('mond', (.75, .85, 1), 1.6)[0]); ra_ = mat('rauch', Base_Color=(.16, .17, .20, 1), Roughness=1.); RA = kugeln(16, ra_, .5, .9); licht((-9, -8, 12), (0, 5, 3), 2600, (.4, .58, 1), 4); licht((0, 2.2, 7.6), (0, 6, 4), 160, (1, .6, .28), 5); ab = [rolle((x, -1.5, 1.9), .06, 3.8, ra) for x in (-3.2, 3.4)]; bokeh([(-3.2, -1.5, 3.9), (3.4, -1.5, 3.9)], (1, .7, .35), 30.); K = kamera((0, -9, 1.5), (0, 5, 4), 30, 2.)
    def f(t):
        lw.default_value = 3 * (1 if t > .16 else .15) * (.95 + .05 * math.sin(t * 40))
        for o, z in RA: q = (z[0] + t * .22) % 1; o.location = (3.6 + q * 4.0 + z[1] * .5, 8.3 + z[2], 10.6 + q * 4.2); s_ = .4 + 1.5 * q; o.scale = (s_,) * 3
        kam(K, np.array([-1.2 + .8 * t, -13.5 + 2.6 * rampe(t, 0, 1.3), 1.0 + .2 * t]), (0, 5, 5.0), 34, 16)
    return f
def b5(b, p):       # über den leuchtenden Uhren drehen
    start(b, p, bel=.3); tisch(); voll, w, _ = farbe('voll', 6.); r = np.random.default_rng(4); cs = [uhr(voll, zeit=z) for z in ((10, 9), (1, 52), (7, 24))]
    for i in range(-3, 4):
        for j in range(-3, 4): stell(cs[(i + 2 * j) % 3], i * 2.6 + (j % 2) * 1.3, j * 2.45, r.normal(0, .8))
    licht((5, 6, 6), (0, 0, 0), 90, (.35, .55, 1), 4); K = kamera((0, 0, 9), (0, 0, 0), 40, 3.)
    def f(t): a = .5 - .9 * t; h = 11 - 6.5 * rampe(t, 0, 1.1); K.location = (.2, -.3, h); K.rotation_euler = (0.03, 0, a); K.data.lens = 40; K.data.dof.focus_distance = h - .1
    return f
def c1(b, p):       # Pinselspitze, zerzaust und dann spitz
    start(b, p, bel=.35); r = np.random.default_rng(8); n_ = 900; a = r.uniform(0, 2 * math.pi, n_); rr = np.sqrt(r.random(n_)) * .19; fa = r.normal(0, 1, (n_, 2)) * .20; la = r.uniform(.72, 1.1, n_); u = np.linspace(0, 1, 9)
    m = mat('borste', Roughness=.35); n = N(m); x = n('SeparateXYZ', n('TexCoord').outputs[3]).outputs[0]; d = n.rampe(x, (.42, (1, 1, 1)), (.66, (0, 0, 0))); n.v(n.misch(d, (.20, .085, .03), (.45, .8, .55)), n.b.inputs['Base Color']); n.b.inputs['Emission Color'].default_value = (*GLUT, 1); n.v(n.rechne('MULTIPLY', d, 1.5), n.b.inputs['Emission Strength'])
    H = np.zeros((n_, 9, 3)); G = haare('borsten', H, m, .010, .4); mg = stahl((.75, .55, .25), .22); q = dreh('huelse', [(.19, 0), (.215, .03), (.225, .5), (.24, .53), (.24, .60), (.225, .63), (.23, 1.1), (.25, 1.15), (.235, 1.2)], mg); q.rotation_euler = (0, math.pi / 2, 0); q.location = (1.25, 0, 0); ho = mat('lack', Base_Color=(.32, .03, .02, 1), Roughness=.18, Coat_Weight=1.); q = dreh('stiel', [(.22, 0), (.27, .3), (.30, 1.0), (.22, 5)], ho); q.rotation_euler = (0, math.pi / 2, 0); q.location = (2.4, 0, 0)
    licht((-1, -3, 4), (.8, 0, 0), 210, (1, .76, .46), 1.); licht((2, 3, 2), (.8, 0, 0), 170, (.4, .6, 1), 1.5); licht((-1.2, -.6, -1.4), (.4, 0, 0), 10, GLUT, .6); hinten(9, (.05, .03, .02)); bokeh([(-1.8, 6, 1.2), (.4, 7, 2.2), (2.2, 6, -1.0), (-.6, 6, -1.8), (3.4, 7, 1.6)], GLUT, 5.); K = kamera((0, -6, 0), (0, 0, 0), 60, .8)
    def f(t):
        k = rampe(t, .55, 1.0); w = a + 5 * t; X = 1.27 - u[None, :] * (1.27 * (la * (1 - k) + k * (1.0 - .32 * (rr / .19))))[:, None]; ko = (1 + .25 * np.sin(u * math.pi) - u ** 1.6)[None, :] * k + (1 - k) * (1 + .15 * u)[None, :]; Y = (rr * np.cos(w))[:, None] * ko + (1 - k) * fa[:, :1] * u ** 1.7; Z = (rr * np.sin(w))[:, None] * ko + (1 - k) * fa[:, 1:] * u ** 1.7
        G.data.points.foreach_set('position', np.stack([X, Y, Z], -1).astype(np.float32).ravel()); G.data.update_tag(); kam(K, np.array([-.5 + .3 * t, -5.6 + .5 * t, .9]), (.85, 0, -.28), 62 + 10 * t); K.rotation_euler.rotate_axis('Z', .72 - .1 * t)
    return f
def d1(b, p):       # der Chef im Sessel, nur Hut und Rauch
    start(b, p, (.006, .008, .014), .45); le = mat('leder', Base_Color=(.14, .025, .018, 1), Roughness=.32, Coat_Weight=.3); hz = holz((.04, .018, .008), (.10, .046, .02)); kasten((0, 0, 1.0), (3.0, .7, 3.7), le, .32); [kasten((s_ * 1.72, -.9, .3), (.55, 2.2, 1.6), le, .22) for s_ in (-1, 1)]; kn_ = stahl((.7, .5, .22), .25)
    for i in range(4):
        for j in range(4): dreh('kn', [(.0001, .05), (.05, .03), (.06, 0)], kn_, 14).matrix_world = __import__('mathutils').Matrix.Translation((-1.05 + i * .7 + (j % 2) * .2 - .1, .36, .2 + j * .65)) @ __import__('mathutils').Matrix.Rotation(-math.pi / 2, 4, 'X')
    fi = mat('filz', Base_Color=(.018, .017, .02, 1), Roughness=.8, Sheen_Weight=.5); q = dreh('hut', [(1.12, .10), (1.15, .06), (1.05, .0), (.74, .03), (.74, .18), (.75, .5), (.62, .82), (.35, .97), (.0001, 1.0)], fi); q.location = (0, -.6, 3.15); q.rotation_euler = (-.06, .05, 0); dreh('band', [(.752, .06), (.765, .07), (.765, .24), (.752, .25)], mat('band', Base_Color=(.35, .04, .03, 1), Roughness=.6)).location = (0, -.6, 3.15); ha = mat('hau', Base_Color=(.42, .22, .14, 1), Roughness=.6); bpy.ops.mesh.primitive_uv_sphere_add(radius=.68, location=(0, -.62, 2.75)); o = bpy.context.object; o.scale = (1, 1, 1.15); o.data.shade_smooth(); o.data.materials.append(ha)
    kasten((0, -5.4, .2), (8, 3.2, .3), hz, .06); w = topf(-1.7, -5.0, .85, 5.); [c for c in bpy.data.objects if c.name.startswith(('tiegel', 'farbe'))]
    for o in bpy.data.objects:
        if o.name.startswith(('tiegel', 'farbe')): o.location.z = .36
    fe, _ = leucht('fe', (.35, .55, 1.), 1.6); [kasten((x, -13, 2.2 + j * 1.7), (1.5, .05, 1.55), fe, 0) for x in (-3.4, -1.75, 1.75, 3.4) for j in range(4)]; licht((-1.7, -5, 1.6), (0, -1, 3), 60, GLUT, .8); licht((4.5, 3.5, 6), (0, 0, 2.4), 420, (1, .66, .34), 1.5); licht((0, -9, 9), (0, 0, 3), 900, (.45, .6, 1), 3)
    zi = rolle((1.72, -1.55, 1.75), .07, .9, mat('zig', Base_Color=(.16, .07, .03, 1), Roughness=.8), (math.pi / 2 - .5, 0, .5)); gm, gw = leucht('glut', (1, .22, .03), 14.); g = rolle((1.93, -1.93, 1.96), .066, .06, gm, (math.pi / 2 - .5, 0, .5)); RA = kugeln(60, mat('rauch', Base_Color=(.5, .52, .58, 1), Roughness=1., Alpha=.045), .10, .22); K = kamera((0, 9, 3), (0, 0, 2), 50, 1.4)
    def f(t):
        gw.default_value = 10 + 8 * math.sin(t * 5)
        for o, z in RA: q = (z[0] + t * .35) % 1; o.location = (1.95 + .35 * math.sin(q * 6 + z[1] * 2) * q, -1.95 + .2 * z[2], 2.05 + q * 2.8); s_ = .25 + 1.5 * q; o.scale = (s_,) * 3
        kam(K, np.array([-1.6 + .5 * t, 10.6 - 1.6 * t, 3.6]), (.05, -.8, 1.55), 62, 10.4 - 1.6 * t)
    return f
def d2(b, p):       # Stempel knallt aufs Papier
    start(b, p, bel=.35); tisch(); pa = mat('papier', Base_Color=(.68, .60, .44, 1), Roughness=.9); kasten((0, 0, .015), (3.3, 4.4, .03), pa, 0, (0, 0, .06)); ti = mat('tinte', Base_Color=(.05, .02, .015, 1)); ro = mat('rot', Base_Color=(.62, .02, .015, 1), Roughness=.6); q = schrift('RADIUM-FARBE', .42, ti, .002, 0); q.location = (-.05, 1.45, .034); q.rotation_euler = (0, 0, .06)
    for j in range(3): kasten((-.1 + .1 * j, 1.0 - j * .24, .031), (2.3 - .3 * j, .035, .004), ti, 0, (0, 0, .06))
    S = [schrift('HARMLOS', .58, ro, .002, 0)] + [kasten(p_, g_, ro, 0) for p_, g_ in (((0, .42, 0), (2.5, .06, .004)), ((0, -.42, 0), (2.5, .06, .004)), ((-1.25, 0, 0), (.06, .9, .004)), ((1.25, 0, 0), (.06, .9, .004)))]; E = bpy.data.objects.new('e', None); bpy.context.scene.collection.objects.link(E); E.location = (0, -.55, .038); E.rotation_euler = (0, 0, .16)
    for o in S: o.parent = E
    G = bpy.data.objects.new('g', None); bpy.context.scene.collection.objects.link(G); hz = holz((.10, .035, .012), (.24, .09, .03)); me = stahl((.72, .52, .24), .25); T = [kasten((0, 0, .10), (2.75, 1.1, .2), me, .04), kasten((0, 0, .32), (2.5, .95, .26), hz, .08), dreh('griff', [(.0001, 1.9), (.20, 1.88), (.36, 1.7), (.38, 1.5), (.24, 1.2), (.16, .8), (.22, .5), (.34, .43)], hz)]
    for o in T: o.parent = G
    G.rotation_euler = (0, 0, .16); topf(2.4, 2.1, .7, 3.); licht((-3.5, 2.5, 5), (0, -.2, 0), 340, (1, .76, .46), .8); licht((4, -3, 4), (0, 0, 0), 90, (.45, .62, 1), 2); K = kamera((0, -5, 5), (0, 0, 0), 50, 1.6)
    def f(t):
        z = 3.6 * (1 - rampe(t, .22, .42) ** 2.5) if t < .42 else 0 if t < .62 else 3.8 * rampe(t, .62, .98) ** 1.4; G.location = (0 + .5 * rampe(t, .62, .98), -.55, .045 + z)
        for o in S: o.hide_render = t < .43
        s_ = .05 * stoss(t, .42); kam(K, np.array([-.6 + .3 * t, -5.0 + .5 * t, 5.2 - .5 * t + s_]), (0, -.60 + s_, .1), 46 + 5 * t)
    return f
def f1(b, p):       # Kachel: Ra 88 Radium
    start(b, p, bel=.35); G = bpy.data.objects.new('g', None); bpy.context.scene.collection.objects.link(G); pl = mat('platte', Base_Color=(.015, .03, .026, 1), Roughness=.16, Coat_Weight=1., Metallic=.4); lm, lw = leucht('l', GLUT, 4.); T = [kasten((0, 0, 0), (2.7, .32, 3.2), pl, .10)] + [kasten(p_, g_, lm, .01) for p_, g_ in (((0, -.165, 1.48), (2.5, .03, .05)), ((0, -.165, -1.48), (2.5, .03, .05)), ((-1.24, -.165, 0), (.05, .03, 2.96)), ((1.24, -.165, 0), (.05, .03, 2.96)))]
    for s_, g, x, z in (('Ra', 1.75, .0, .18), ('226', .40, -.82, 1.12), ('RADIUM', .50, 0, -1.02)): q = schrift(s_, g, lm, .03, .006); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (x, -.19, z); T.append(q)
    for o in T: o.parent = G
    fu, _ = leucht('fu', GLUT, 12.); FU = kugeln(70, fu, .008, .028); bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -2.05)); bpy.context.object.data.materials.append(mat('spiegel', Base_Color=(.01, .014, .014, 1), Roughness=.12)); licht((-4, -4, 5), (0, 0, 0), 260, (.5, .7, 1), 1.5); licht((4, 3, 3), (0, 0, 0), 320, (1, .5, .2), 1.5); L5 = licht((0, -2, -1.8), (0, 0, 0), 20, GLUT, 1.5); K = kamera((0, -8, 0), (0, 0, 0), 50, 1.2)
    def f(t):
        an = rampe(t, .35, .6) * (1 + .18 * math.sin(t * 9)); lw.default_value = .15 + 4.6 * an; L5.data.energy = 24 * an; G.rotation_euler = (.05 * math.sin(t * 1.5), 0, -1.15 * (1 - rampe(t, 0, .75)) - .16 + .10 * t); G.location = (0, 0, .30 + .05 * math.sin(t * 2.2))
        for o, z in FU: q = (z[0] + t * .25) % 1; w = z[1] * 6.28 + t * .9; R_ = 1.4 + 1.6 * z[2]; o.location = (R_ * math.cos(w), R_ * math.sin(w) * .8, -2 + 4.6 * q); s_ = math.sin(math.pi * q) * (.3 + .7 * an); o.scale = (s_,) * 3
        kam(K, np.array([.7 - .5 * t, -9.4 + 1.5 * rampe(t, 0, 2), .35]), (0, 0, -.25), 50)
    return f
def f3(b, p):       # Röntgenbild am Leuchtkasten, der Kiefer glüht
    start(b, p, (.003, .005, .009), .3); ka = karten(); bi = bpy.data.images.new('k', ka.shape[1], ka.shape[0], float_buffer=True); bi.colorspace_settings.name = 'Non-Color'; bi.pixels.foreach_set(ka.astype(np.float32).ravel()); bi.update(); m = mat('film', Base_Color=(.01, .015, .02, 1), Roughness=.2); n = N(m); uv = n('TexCoord').outputs[2]; t_ = n('TexImage', uv); t_.image = bi; kn_ = n('SeparateColor', t_.outputs[0]).outputs[2]; y = n('SeparateXYZ', uv).outputs[1]; ki = n.rampe(y, (.26, (1, 1, 1)), (.48, (0, 0, 0))); w = n('Value')
    n.v(n.misch(n.rechne('MULTIPLY', ki, w), (.55, .78, 1.), GLUT), n.b.inputs['Emission Color']); n.v(n.rechne('MULTIPLY', n.rechne('ADD', kn_, .018), n.rechne('ADD', .9, n.rechne('MULTIPLY', n.rechne('MULTIPLY', ki, w), 1.6))), n.b.inputs['Emission Strength']); bpy.ops.mesh.primitive_plane_add(size=1, rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (2.0, 2.3, 1); o.data.materials.append(m); st = stahl((.35, .36, .38), .35); wa = mat('wand', Base_Color=(.10, .13, .15, 1), Roughness=.7)
    for p_, g_ in (((0, .06, 1.28), (2.4, .22, .22)), ((0, .06, -1.28), (2.4, .22, .22)), ((-1.12, .06, 0), (.2, .22, 2.76)), ((1.12, .06, 0), (.2, .22, 2.76)), ((-.55, -.08, 1.17), (.22, .10, .26)), ((.55, -.08, 1.17), (.22, .10, .26))): kasten(p_, g_, st, .025)
    kasten((0, .5, 0), (30, .4, 30), wa, 0); L = licht((0, -1.6, -.4), (0, 0, -.5), 0, GLUT, 1.); licht((-4, -4, 4), (0, 0, 0), 120, (.45, .62, 1), 2); licht((4, -2, -1), (0, 0, 0), 60, (1, .55, .25), 1.5); K = kamera((0, -6, 0), (0, 0, 0), 60, 1.4)
    def f(t): k = rampe(t, .15, .7) * (1 + .15 * math.sin(t * 9)); w.outputs[0].default_value = min(1, k); L.data.energy = 5 * k; kam(K, np.array([-1.3 + .6 * t, -6.4 + 1.2 * rampe(t, 0, 1.3), .2 - .2 * t]), (0, 0, -.28), 58 + 6 * t)
    return f
def g2(b, p):       # Bleitür fällt zu
    start(b, p, bel=.35); bl = mat('blei', Base_Color=(.23, .24, .26, 1), Metallic=.8, Roughness=.55); n = N(bl); no = n('TexNoise', n('TexCoord').outputs[3], Scale=4., Detail=9., Roughness=.7); n.v(n.misch(n.rampe(no, (.4, (0, 0, 0)), (.7, (1, 1, 1))), (.15, .16, .18), (.36, .37, .40)), n.b.inputs['Base Color']); bu = n('Bump', Strength=.6, Distance=.06); n.v(no, bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal'])
    [kasten(p_, g_, bl, .06) for p_, g_ in (((-2.3, 0, 1.6), (1.6, 1.6, 4.6)), ((2.3, 0, 1.6), (1.6, 1.6, 4.6)), ((0, 0, 4.3), (6.2, 1.6, 1.0)), ((0, 2.6, 1.6), (6, .4, 5)))]; tisch(); topf(0, 1.0, 1.0, 9.); L = licht((0, .9, 1.7), (0, -4, .8), 260, GLUT, 1.4); T = kasten((0, -.25, 0), (3.1, .55, 3.7), bl, .06); q = schrift('BLEI', .95, mat('pr', Base_Color=(.66, .63, .54, 1), Roughness=.7), .03, .008); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.31, .25); q.parent = T; ni = stahl((.4, .4, .42), .4)
    for x in (-1.35, 1.35):
        for z in (-1.6, -.8, 0, .8, 1.6): dreh('niet', [(.0001, .09), (.07, .06), (.09, 0)], ni, 16).matrix_world = __import__('mathutils').Matrix.Translation((x, -.52, z)) @ __import__('mathutils').Matrix.Rotation(math.pi / 2, 4, 'X')
    for o in bpy.data.objects:
        if o.name.startswith('niet'): o.parent = T
    fu, _ = leucht('fu', (1, .5, .15), 14.); FU = kugeln(40, fu, .012, .03); st = kugeln(22, mat('staub', Base_Color=(.4, .38, .35, 1), Roughness=1., Alpha=.14), .2, .45, 5); licht((-4, -6, 6), (0, 0, 1.5), 700, (.6, .74, 1), 1.5); licht((5, -4, 3), (0, 0, 1.2), 200, (1, .6, .3), 1.5); K = kamera((0, -9, 2), (0, 0, 1.6), 42, 2.); A = .46
    def f(t):
        z = 4.6 * (1 - (t / A) ** 2.2) if t < A else .10 * abs(stoss(t, A, 16)); T.location.z = 1.85 + z; L.data.energy = 260 * float(np.clip(z / 3.4, .0, 1)); s_ = .10 * stoss(t, A)
        for o, r in FU: q = t - A; o.scale = (float(0 < q < .5),) * 3; w = r[0] * 6.28; o.location = (1.5 * (r[1] * 2 - 1) + math.cos(w) * 3 * q, -.6 - abs(math.sin(w)) * 3 * q, .05 + (2 + 4 * r[2]) * q - 7 * q * q) if q > 0 else (0, 9, -5)
        for o, r in st: q = max(0, t - A); o.location = ((r[0] * 2 - 1) * (1.6 + 1.6 * q), -.7 - 1.1 * q * r[1], .15 + .5 * q * r[2]) if q > 0 else (0, 9, -5); o.scale = (.3 + 1.6 * q,) * 3
        kam(K, np.array([-1.0 + .5 * t, -9.6 + .8 * t, 2.3 + s_]), (0, 0, 1.55 + s_), 42)
    return f
def h2(b, p):       # Richterhammer
    start(b, p, bel=.4); hz = holz((.10, .035, .012), (.25, .10, .035), .25); me = stahl((.78, .58, .26), .22); kasten((0, 0, -.2), (30, 14, .4), holz((.05, .024, .012), (.13, .065, .03)), .05); dreh('block', [(.0001, .32), (.95, .32), (1.02, .27), (1.05, .1), (1.15, .06), (1.15, 0)], hz); G = bpy.data.objects.new('g', None); bpy.context.scene.collection.objects.link(G); G.location = (3.6, 0, .95); q = dreh('kopf', [(.0001, -.95), (.46, -.95), (.52, -.88), (.52, -.62), (.44, -.55), (.40, -.2), (.40, .2), (.44, .55), (.52, .62), (.52, .88), (.46, .95), (.0001, .95)], hz); q.parent = G; q.location = (-3.6, 0, .36); T = [q]
    for z in (-.42, .42): q = dreh('ring', [(.425, -.05), (.445, -.04), (.445, .04), (.425, .05)], me); q.parent = G; q.location = (-3.6, 0, .36 + z)
    q = dreh('stiel', [(.10, 0), (.13, .8), (.11, 1.6), (.16, 2.8), (.19, 3.4), (.0001, 3.5)], hz); q.parent = G; q.rotation_euler = (0, math.pi / 2, 0); q.location = (-3.3, 0, .36)
    fe, _ = leucht('fe', (1, .92, .74), 2.6); [kasten((x + a, 16, 3.2 + j * 1.9), (1.3, .05, 1.75), fe, 0) for x in (-5, 0, 5) for a in (-.75, .75) for j in range(5)]; hinten(16.5, (.05, .03, .02)); licht((-4, 5, 7), (0, 0, .6), 700, (1, .88, .66), 2); licht((3, -6, 5), (0, 0, .6), 260, (.55, .68, 1), 2); st = kugeln(18, mat('staub', Base_Color=(.8, .7, .5, 1), Alpha=.12), .08, .2, 4); K = kamera((0, -7, 2), (0, 0, .7), 50, 1.3); A = .50
    def f(t):
        w = kn(t, (0, .75), (.20, .62), (A, 0)) if t < A else .10 * math.sin(min(1, (t - A) / .22) * math.pi); G.rotation_euler = (0, w, 0); s_ = .06 * stoss(t, A)
        for o, r in st: q = max(0, t - A); v = r[0] * 6.28; o.location = (math.cos(v) * (1 + 2 * q), math.sin(v) * (1 + 2 * q), .25 + .5 * q * r[1]) if q > 0 else (0, 9, -5); o.scale = (.4 + 2 * q,) * 3
        kam(K, np.array([-2.9 + .7 * t, -8.0 + .5 * t, 2.2 + s_]), (.55, 0, .75 + s_), 42 + 4 * t)
    return f
def h3(b, p):       # Münzen prasseln auf den Tisch
    start(b, p, bel=.35); tisch(); r = np.random.default_rng(6); go = stahl((.95, .66, .22), .2); si = stahl((.72, .73, .76), .18); C = []
    for m in (go, si):
        vor = set(bpy.data.objects); dreh('mu', [(.0001, .02), (.25, .02), (.27, .035), (.31, .035), (.33, .02), (.33, -.02), (.31, -.035), (.27, -.035), (.25, -.02), (.0001, -.02)], m, 40); q = schrift('1', .34, m, .012, .004); q.location = (0, 0, .024); c = bpy.data.collections.new('mz')
        for o in set(bpy.data.objects) - vor: c.objects.link(o); bpy.context.scene.collection.objects.unlink(o)
        C.append(c)
    M_ = []
    for i in range(170):
        a = r.uniform(0, 6.28); R_ = 1.9 * math.sqrt(r.random()); z = .04 + 1.15 * max(0, 1 - R_ / 1.9) * (i / 170) ** .7 + .02 * r.random(); M_.append((stell(C[int(r.random() < .3)], 0, 0), R_ * math.cos(a), R_ * math.sin(a) * .8, z, .02 + 1.35 * i / 170, r.normal(0, .26, 2), r.uniform(5, 12, 2), r.uniform(0, 6)))
    pa = mat('papier', Base_Color=(.68, .60, .44, 1), Roughness=.9); kasten((-.5, 2.3, .01), (3.6, 2.6, .02), pa, 0, (0, 0, -.12)); q = schrift('SCHULDIG', .62, mat('rot', Base_Color=(.62, .02, .015, 1), Roughness=.6), .002, 0); q.location = (-.45, 2.5, .025); q.rotation_euler = (0, 0, .05); q.hide_render = True
    licht((-3.5, 2.5, 5), (0, 0, 0), 420, (1, .78, .48), .8); licht((4, -3, 4), (0, 0, 0), 120, (.5, .65, 1), 2); licht((0, 6, 3), (0, 0, .5), 260, (1, .6, .3), 1.5); K = kamera((0, -5, 3), (0, 0, .5), 50, 1.4)
    def f(t):
        for o, x, y, z, t0, ne, dr_, a in M_:
            q = t - t0; h = max(0, 4.6 - 9 * max(0, q) ** 2 * 2); o.location = (x, y, z + h if q > 0 else 30); k = min(1, h); o.rotation_euler = (ne[0] + dr_[0] * h * .5, ne[1] + dr_[1] * h * .5, a)
        kam(K, np.array([-1.2 + .5 * t, -5.9 + .4 * t, 2.7 + .1 * t]), (0, 0, .15 + .10 * t), 48, 6.0)
    return f
def i2(b, p):       # Messgerät schlägt am Grab aus
    start(b, p, (.010, .020, .040), .5); r = np.random.default_rng(2); er = mat('erde', Base_Color=(.018, .016, .010, 1), Roughness=1.); bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(er); st = mat('stein', Roughness=.9); n = N(st); no = n('TexNoise', n('TexCoord').outputs[3], Scale=3., Detail=12., Roughness=.72); n.v(n.misch(n.rampe(no, (.35, (0, 0, 0)), (.68, (1, 1, 1))), (.10, .10, .095), (.27, .26, .24)), n.b.inputs['Base Color'])
    def stein(x, y, s_, ro): u = np.linspace(0, math.pi, 28); pr = [(1.0, 0)] + [(math.cos(a), 2.0 + .62 * math.sin(a)) for a in u] + [(-1.0, 0)]; m = len(pr); o = netz('grab', [(px, d, pz) for d in (-.16, .16) for px, pz in pr], [list(range(m)), list(range(2 * m - 1, m - 1, -1))] + [[i, m + i, m + (i + 1) % m, (i + 1) % m] for i in range(m)], st, False); o.location = (x, y, 0); o.scale = (s_,) * 3; o.rotation_euler = (0, ro * .5, ro)
    stein(-1.75, 5.2, 1.75, .05); stein(-4.2, 9, 1.2, .1); stein(4.4, 10, 1.3, -.1); L = [licht((x, 4.2, .5), (x, 4.9, 2.2), 60, (.06, 1, .40), .8) for x in (-2.4, -1.1)]; N_ = 30000; x = r.uniform(-7, 7, N_); y = -4.5 + 17 * r.random(N_) ** 1.2; h = r.uniform(.15, .5, N_); w = r.uniform(0, 6.28, N_); u = np.linspace(0, 1, 4); H = np.stack([x[:, None] + (np.cos(w) * h * .4)[:, None] * u ** 2, y[:, None] + (np.sin(w) * h * .4)[:, None] * u ** 2, h[:, None] * u], -1); haare('gras', H, mat('gras', Base_Color=(.05, .085, .022, 1), Roughness=.6), .012, .15)
    G = bpy.data.objects.new('g', None); bpy.context.scene.collection.objects.link(G); ge = mat('lackg', Base_Color=(.42, .30, .05, 1), Roughness=.38, Coat_Weight=.4); sw = mat('sw', Base_Color=(.015, .015, .016, 1), Roughness=.5); we = mat('we', Base_Color=(.80, .78, .68, 1), Roughness=.6); ro, rw = leucht('ro', (1, .03, .015), .8); T = [kasten((0, 0, 0), (2.5, .9, 1.75), ge, .12), kasten((0, -.46, .10), (2.05, .06, 1.15), sw, .05)]; mi = np.array([0, -.50, -.34])
    q = netz('skala', [(math.cos(a) * R_ * 1.0, -.495, -.34 + math.sin(a) * R_) for R_ in (.0, .92) for a in np.linspace(.30, math.pi - .30, 24)], [[i, i + 1, 24 + i + 1, 24 + i] for i in range(23)], we, False); T.append(q); q = netz('rotfeld', [(math.cos(a) * R_, -.505, -.34 + math.sin(a) * R_) for R_ in (.66, .88) for a in np.linspace(.32, 1.05, 12)], [[i, i + 1, 12 + i + 1, 12 + i] for i in range(11)], ro, False); T.append(q)
    for i in range(13): a = math.pi - .38 - i * (math.pi - .76) / 12; l = .16 if i % 3 == 0 else .09; q = kasten((math.cos(a) * (.84 - l / 2), -.512, -.34 + math.sin(a) * (.84 - l / 2)), (l, .008, .016), sw, 0, (0, -a, 0)); T.append(q)
    q = schrift('STRAHLUNG', .15, sw, .002, 0); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.512, .02); T.append(q); Z = kasten((.38, 0, 0), (.78, .012, .026), sw, 0); bpy.context.view_layer.update(); Z.data.transform(__import__('mathutils').Matrix.Translation((.38, 0, 0))); Z.location = (0, -.525, -.34); T.append(Z); q = dreh('nabe', [(.0001, .05), (.07, .04), (.08, 0)], sw, 24); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.52, -.34); T.append(q); la = dreh('lampe', [(.0001, .14), (.07, .11), (.09, 0)], ro, 24); la.location = (.85, 0, .87); T.append(la); T.append(rolle((-.75, 0, .95), .12, .16, sw)); T += [kasten((0, 0, 1.12), (1.5, .16, .13), sw, .05), kasten((-.7, 0, 1.0), (.13, .16, .3), sw, .04), kasten((.6, 0, 1.0), (.13, .16, .3), sw, .04)]
    for o in T: o.parent = G
    G.location = (.18, 0, 1.30); G.scale = (.84,) * 3; G.rotation_euler = (-.10, 0, .16); LR = licht((1.2, -.6, 2.5), (.4, -.3, 1.3), 0, (1, .05, .03), .3); licht((-4, -5, 5), (0, 0, 1.3), 330, (.62, .76, 1), 1.5); licht((5, 4, 4), (0, 0, 1.5), 300, (.10, 1, .45), 1.5); licht((-7, 12, 11), (0, 3, 1), 6000, (.42, .60, 1), 2.5); fu, _ = leucht('fu', GLUT, 12.); FU = kugeln(40, fu, .01, .022); K = kamera((0, -7, 2), (0, 0, 1.4), 50, 1.1); zz = r.normal(0, 1, 80)
    def f(t):
        k = kn(t, (0, .10), (.45, .16), (.95, .90), (1.3, .80), (1.7, .95), (2.7, .92)) + .025 * float(np.interp(t * 14, np.arange(80), zz)); a = math.pi - .42 - k * (math.pi - .84); Z.rotation_euler = (0, -a, 0); an = 1. if k > .6 and (t * 3.2) % 1 < .55 else .12; rw.default_value = .5 + 7 * an * (k > .6); LR.data.energy = 14 * an * (k > .6)
        for l in L: l.data.energy = 60 * (.6 + .4 * rampe(t, .4, 1.2))
        for o, z in FU: q = (z[0] + t * .2) % 1; o.location = (-1.4 + 2.6 * (z[1] - .5) * 1.6, 3.4 + z[2] * 1.4, .1 + 3.6 * q); s_ = math.sin(math.pi * q); o.scale = (s_,) * 3
        kam(K, np.array([-1.3 + .4 * t, -7.0 + .6 * t, 2.0]), (.0, 0, 1.12), 44 + 3 * t, 6.6 - .6 * t)
    return f
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); N0, N1 = DAUER[n]; L = range(N1 - N0) if w in ('', 'alle') else [int(float(x) * 24) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png')]
        if not L: continue
        f = globals()[n](b, p); bpy.context.scene.cycles.samples = p
        for i in L: t0 = time.time(); f(i / 24); bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
