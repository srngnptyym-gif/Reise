# Radium Girls in 3D: alle Szenen. szenen3d.py <Zielordner> <Breite> <Proben> <Szene[:Bild,Bild|:alle]> …     24 Bilder je Sekunde
import sys; sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/drei_d')
from frau_szene import *
FPS = 24; TTF = os.environ['SCHRIFT']
ZEIT = dict(s1=(0, 2.25), s2=(2.25, 4.75), s3=(4.75, 8.5), s4=(8.5, 10.75), s5=(10.75, 15.5), s6=(15.5, 17.85), s7=(17.85, 20.75), s8=(20.75, 25.0), s9=(25.0, 27.4), s10=(27.4, 31.9), s11=(31.9, 36.0))
wackel = lambda t, a=.012: np.array([a * math.sin(t * 1.7 + 1), a * math.sin(t * 1.1), a * math.sin(t * 2.3 + 2)])
def bereit(b, p, look='AgX - Medium High Contrast', bel=0.): s = bpy.context.scene; s.render.fps = FPS; s.view_settings.look = look; s.view_settings.exposure = bel; s.cycles.seed = 3; return s
def kam(k, pos, auf, mm, fokus=None): k.location = tuple(pos); ziel_auf(k, tuple(auf)); k.data.lens = mm; k.data.dof.focus_distance = fokus or (Vector(tuple(auf)) - k.location).length
# ---------- Gesicht ----------
def gesicht(b, p):
    F = baue(b, p); bereit(b, p, bel=.25); F.k.data.dof.aperture_fstop = 1.6
    def licht_(an, du, ge, staub=9., lippe=0., knochen=0., zahn=1.):
        F.l1.data.energy = 330 * an; F.l2.data.energy = 40 * an + 65 * du; F.l3.data.energy = 230 * an + 330 * du; F.l3.data.color = (1, .72, .45) if an > .5 else (.30, .52, 1); F.l4.data.energy = 130 * an + 420 * du; F.l5.data.energy = (4 + 11 * ge) * du
        F.R['birnen'].default_value = 20 * an + .6 * du; F.R['fenster'].default_value = .5; F.R['glaeser'].default_value = .3 * an + 2.6 * du
        F.zahnlicht.outputs[0].default_value = (.22 * an + 1.7 * du) * zahn; F.pinsellicht.default_value = 1.4 * an + 3 * du
        for w in F.werte: w.outputs[0].default_value = staub * ge * du
        F.lipw.outputs[0].default_value = lippe; F.know.outputs[0].default_value = knochen
    F.licht_ = licht_; F.pinsel.location = (0, 0, -60); return F
blinz = lambda t, *a: max(math.exp(-((t - x) / .06) ** 2) for x in a) * .96
def s1(b, p):
    F = gesicht(b, p)
    def f(t):
        ge = .55 + .45 * rampe(t, 0, 1.3); F.licht_(0, 1, ge, 15, .16 * ge); z = blinz(t, .98)
        F.stelle(dict(laecheln=.30 + .12 * rampe(t, .3, 1.8), slit=.30, brauen=.04, zuL=z, zuR=z), (2.5 - 1.5 * t, 4 - 3 * t, 1 + .6 * math.sin(t * 2)), (-3 + 2.5 * t, 0), .02 * math.sin(t * 2)); kam(F.k, np.array([.1, -9.6 + .25 * t, 6.62]) + wackel(t), (0, -1, 6.22), 96 + 5 * t, 8.2)
    return f
def s2(b, p):
    F = gesicht(b, p)
    def f(t):
        F.licht_(0, 1, 1, 15, .16, .10 + .5 * rampe(t, .9, 2.3)); z = blinz(t, .55, 1.75); k = rampe(t, .3, 1.8)
        F.stelle(dict(laecheln=.42 * (1 - k) + .08, slit=.30, brauen=.04 + .22 * k, zuL=z + .12 * k, zuR=z + .12 * k), (1 - 4 * k, -10 + 5 * k, 2 + 4 * k), (8 - 6 * k, -5 * k), .02 * math.sin(t * 2)); kam(F.k, np.array([-1.7 + .5 * t, -9.2, 6.75]) + wackel(t), (.02, -1, 6.32), 150 + 8 * t, 7.95)
    return f
def s5(b, p):       # Pinsel an den Lippen, ganz nah. Zwei Einstellungen
    F = gesicht(b, p)
    def f(t):
        F.licht_(1, 0, 0, 0, .01 + .02 * rampe(t, 1.6, 4.5)); F.l1.data.energy = 260; F.l2.data.energy = 45; F.l4.data.energy = 60
        if t < 3.0: weg = kn(t, (0, 1), (1.05, .10), (1.25, 0), (2.25, 0), (2.9, .5)); dreh = 2.2 * rampe(t, 1.25, 2.3); K = ((-2.5 + .15 * t, -8.6, 6.15), (.03, -1.35, 6.13), 300 + 8 * t)
        else: u = (t - 3.0) % .62; weg = kn(u, (0, .42), (.17, 0), (.36, 0), (.6, .5)); dreh = 1.3 * u; K = ((2.6, -8.4, 6.05), (.0, -1.4, 6.13), 370 + 10 * (t - 3))
        zu_ = 1 - rampe(weg, .02, .25); F.stelle(dict(offen=.035 * (1 - zu_) + .05, zuL=.36, zuR=.36, hoch=0, zaehne=.03, slit=.3, laecheln=.22), (1.5 * math.sin(t * .9), 0, 1 + 1.4 * (1 - zu_)), (0, -14), 0)
        m = F.mund(.03) + np.array([0, 0, .01]); F.pinsel.location = B(m + np.array([.95, -.62, .85]) * weg); F.pinsel.rotation_euler = (dreh, .50, -.92); kam(F.k, np.array(K[0]) + wackel(t, .006), K[1], K[2]); F.k.data.dof.aperture_fstop = 5.
    return f
def s7(b, p):       # sie malt die Zähne an, dann geht das Licht aus
    F = gesicht(b, p)
    def f(t):
        an = 1 - rampe(t, 1.95, 2.0); du = 1 - an; ge = rampe(t, 2.0, 2.5); F.licht_(an, du, ge, 10, 0); px = kn(t, (0, -.20), (.5, -.04), (.62, -.08), (1.15, .13), (1.5, .22)) + .01 * math.sin(t * 17); weg = rampe(t, 1.45, 1.9)
        for x in F.zahn: x[5]['glut'] = float(np.clip((px + .06 - x[4]) / .06, 0, 1)) * float(np.interp(abs(x[4]), [.24, .36], [1, .4])) * (1 if x[3] == 'upper' else .7); x[5].update_tag()
        g = rampe(t, 1.3, 2.1); z = max(.16, blinz(t, 1.62)); w = dict(laecheln=.34 + .12 * g, breit=.10, hoch=.34 + .04 * g, zaehne=.42, slit=.24 + .10 * g, brauen=.05 + .05 * g, zuL=z, zuR=z); F.stelle(w, (3 - 5 * rampe(t, 0, 2), 5 - 6 * rampe(t, 0, 1.6), -2 + 3 * g), (-4 + 4 * g, -5 + 5 * g), .02 * math.sin(t * 2))
        m = F.zahnspitze(px) + np.array([0, 0, .015]); F.pinsel.location = B(m + np.array([2.2, -1.6, .6]) * weg); F.pinsel.rotation_euler = (0, .62 + .05 * math.sin(t * 8), -.80 + .08 * math.sin(t * 5)); kam(F.k, np.array([-.5 + .2 * t, -9.5, 6.55]) + wackel(t), (0, -1, 6.32), 116 + 5 * t, 8.1)
    return f
def s8(b, p):       # das Radium sitzt in den Knochen: der Schädel glüht durch die Haut
    F = gesicht(b, p)
    def f(t):
        k = rampe(t, .5, 3.0); puls = 1 + .10 * math.sin(t * 5.2) * k; F.licht_(0, 1, .55, 7 * (1 - .8 * k), .15 * (1 - k), 1.35 * k * puls); F.l5.data.energy = 3; z = blinz(t, .7, 2.9)
        F.stelle(dict(slit=.28, brauen=.22, laecheln=.10, zuL=z + .06, zuR=z + .06), (-1 + 1.2 * t, 3 - 1.6 * t, 1 + 1.0 * t), (-3 + 1.6 * t, 0), .02 * math.sin(t * 2)); kam(F.k, np.array([.25 - .1 * t, -9.6, 6.62]) + wackel(t), (0, -1, 6.28 - .02 * t), 112 + 7 * t, 8.2)
    return f
# ---------- Dinge ----------
def dreh(name, prof, m, k=72): V = [(r * math.cos(a), r * math.sin(a), z) for r, z in prof for a in np.linspace(0, 2 * math.pi, k, endpoint=False)]; F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(len(prof) - 1) for j in range(k)]; return netz(name, V, F, m)
def holz(c1=(.055, .026, .012), c2=(.15, .075, .035), rau=.38):
    m = mat('holz', Roughness=rau, Coat_Weight=.25, Coat_Roughness=.2); n = N(m); co = n('TexCoord').outputs[3]; q = n('Mapping', co, Scale=(.55, 5., 1.)); a = n('TexNoise', q, Scale=1.6, Detail=9., Roughness=.62, Distortion=1.4); f = n('TexNoise', n('Mapping', co, Scale=(1.5, 60., 1.)), Scale=2., Detail=4.)
    n.v(n.misch(n.rampe(f, (.4, (0, 0, 0)), (.75, (.5, .5, .5))), n.misch(n.rampe(a, (.32, (0, 0, 0)), (.68, (1, 1, 1))), c1, c2), (.02, .01, .005)), n.b.inputs['Base Color']); bu = n('Bump', Strength=.35, Distance=.03); n.v(f, bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal']); n.v(n.rampe(a, (.3, (rau,) * 3), (.7, (rau + .2,) * 3)), n.b.inputs['Roughness']); return m
def tisch(gr=60): bpy.ops.mesh.primitive_plane_add(size=gr); o = bpy.context.object; o.data.materials.append(holz()); return o
def stahl(c=(.55, .54, .52), rau=.22, met=1.): m = mat('stahl', Base_Color=(*c, 1), Metallic=met, Roughness=rau); n = N(m); a = n('TexNoise', n('TexCoord').outputs[3], Scale=5., Detail=3., Roughness=.5); n.v(n.rampe(a, (.35, (rau * .92,) * 3), (.7, (min(1, rau * 1.15),) * 3)), n.b.inputs['Roughness']); return m
class Leer: pass
def pinsel(): x = Leer(); Frau.pinsel_bauen(x); return x
def farbe(name, st, teil=0):       # Leuchtfarbe, körnig. teil: Wert 'k' deckt sie von links nach rechts auf
    m = mat(name, Roughness=.75, Emission_Color=(*GLUT, 1)); n = N(m); co = n('TexCoord').outputs[3]; no = n('TexNoise', co, Scale=38., Detail=6., Roughness=.7); w = n('Value'); w.outputs[0].default_value = st; ko = n.rampe(no, (.3, (.45,) * 3), (.65, (1, 1, 1))); c = n.misch(ko, (.42, .55, .34), (.72, .85, .55)); e = n.rechne('MULTIPLY', ko, w); k = None
    if teil: k = n('Value'); x = n('SeparateXYZ', co).outputs[0]; d = n.rampe(n.rechne('ADD', n.rechne('MULTIPLY', n.rechne('SUBTRACT', k, x), 9.), n.rechne('MULTIPLY', n.rechne('SUBTRACT', no, .5), .9)), (.0, (0, 0, 0)), (.25, (1, 1, 1))); c = n.misch(d, (.045, .043, .04), c); e = n.rechne('MULTIPLY', e, d)
    n.v(c, n.b.inputs['Base Color']); n.v(e, n.b.inputs['Emission Strength']); bu = n('Bump', Strength=.6, Distance=.012); n.v(no, bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal']); return m, w, k
def schrift(s, gr, m, dick=.012, ab=.006): c = bpy.data.curves.new('z', 'FONT'); c.body = s; c.size = gr; c.align_x, c.align_y = 'CENTER', 'CENTER'; c.extrude = dick; c.bevel_depth = ab; c.bevel_resolution = 2; c.font = bpy.data.fonts.load(TTF, check_existing=True); c.materials.append(m); o = bpy.data.objects.new('z', c); bpy.context.scene.collection.objects.link(o); return o
def uhr(voll, mal=None, leer=None, zeit=(10, 9), je=None):       # Uhr mit Radius 1, liegt flach, Zifferblatt bei z = 0,1. Gibt die Sammlung zurück
    vor = set(bpy.data.objects); st = stahl((.62, .58, .50)); go = stahl((.75, .56, .28), .3); bl = mat('blatt', Base_Color=(.012, .012, .013, 1), Roughness=.42, Coat_Weight=.4, Coat_Roughness=.15); n = N(bl); bu = n('Bump', Strength=.12, Distance=.01); n.v(n('TexNoise', n('TexCoord').outputs[3], Scale=60., Detail=3.), bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal'])
    dreh('blatt', [(0.0001, .10), (.5, .10), (1.0, .10)], bl); dreh('ring', [(.98, .06), (.985, .15), (1.02, .20), (1.08, .215), (1.15, .18), (1.18, .08), (1.16, -.05), (1.05, -.09), (.4, -.1)], st); dreh('innen', [(.93, .101), (.935, .112), (.945, .112), (.95, .101)], go)
    for i in range(60):
        a = i * math.pi / 30
        if i % 5: o = netz('strich', [(x, y, z) for z in (.1, .108) for x, y in ((-.004, .87), (.004, .87), (.004, .915), (-.004, .915))], [(4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)], go, False)
        else: o = dreh('punkt', [(.0001, .116), (.013, .114), (.018, .1)], voll if (mal is None or i // 5 in (0, 10, 11, 1)) else leer, 14); o.location = (math.sin(a) * .89, math.cos(a) * .89, 0); continue
        o.rotation_euler = (0, 0, -a)
    for i in range(1, 13):
        a = i * math.pi / 6; m = voll if mal is None or i in (10, 11, 12, 1) else mal if i == 2 else leer
        if i == 6: continue
        m = (je or {}).get(i, m)       # je: eigene Farbe für einzelne Ziffern
        o = schrift(str(i), .35, m, .004 if m is leer else .012); o.location = (math.sin(a) * .69, math.cos(a) * .69, .105)
    kl = dreh('klein', [(.20, .101), (.205, .108), (.215, .108), (.22, .101)], go); kl.location = (0, -.60, 0)
    def zeiger(a, l, b, z):
        p = lambda q, l0, l1: [(-q, l0), (q, l0), (q * 1.0, l1 * .8), (0, l1), (-q * 1.0, l1 * .8)]
        for q, m, l0, l1, h in ((b, go, -.12, l, 0), (b * .55, voll, .14, l * .93, .009)): P_ = p(q, l0, l1); o = netz('zeiger', [(x, y, z + h + d) for d in (0, .010) for x, y in P_], [(5, 6, 7, 8, 9), *[(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)]], m, False); o.rotation_euler = (0, 0, -a)
    zeiger((zeit[0] + zeit[1] / 60) * math.pi / 6, .50, .042, .125); zeiger(zeit[1] * math.pi / 30, .80, .032, .145); dreh('nabe', [(.0001, .19), (.03, .185), (.05, .165), (.05, .1)], go, 24); s_ = zeiger; o = netz('sek', [(x, y, .118) for x, y in ((-.005, -.05), (.005, -.05), (.002, .16), (-.002, .16))], [(0, 1, 2, 3)], go, False); o.location = (0, -.60, 0); o.rotation_euler = (0, 0, 1.1)
    for x in (-.45, .45):
        for y in (-1, 1): bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y * 1.2, .02)); o = bpy.context.object; o.scale = (.13, .42, .14); o.data.materials.append(st); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .03; bv.segments = 3
    bpy.ops.mesh.primitive_cylinder_add(radius=.11, depth=.16, location=(1.27, 0, .06), rotation=(0, math.pi / 2, 0)); bpy.context.object.data.materials.append(st)
    c = bpy.data.collections.new('uhr')
    for o in set(bpy.data.objects) - vor: c.objects.link(o); bpy.context.scene.collection.objects.unlink(o)
    return c
def stell(c, x, y, r=0, z=0, s=1): o = bpy.data.objects.new('i', None); o.instance_type = 'COLLECTION'; o.instance_collection = c; o.location = (x, y, z + .1); o.rotation_euler = (0, 0, r); o.scale = (s,) * 3; bpy.context.scene.collection.objects.link(o); return o
def topf(x, y, s=1, st=3.):       # Porzellantiegel mit Leuchtfarbe
    po = mat('porzellan', Base_Color=(.72, .70, .64, 1), Roughness=.16, Subsurface_Weight=.25, Subsurface_Scale=.06, Coat_Weight=.6); a = dreh('tiegel', [(.0001, 0), (.42, 0), (.46, .04), (.62, .40), (.72, .78), (.745, .82), (.735, .85), (.70, .83), (.66, .72), (.56, .5)], po); fm, w, _ = farbe('nass', st); fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .12
    b = dreh('farbe', [(.0001, .655), (.2, .652), (.45, .655), (.60, .662), (.655, .69)], fm)
    for o in (a, b): o.location = (x, y, 0); o.scale = (s,) * 3
    return w
def s3(b, p):
    szene(b, b * 16 // 9, p); bereit(b, p, bel=.3); tisch(); voll, w1, _ = farbe('voll', .5); mal, w2, k = farbe('mal', .5, 1); leer = mat('leer', Base_Color=(.05, .047, .042, 1), Roughness=.6); stell(uhr(voll, mal, leer), 0, 0, .10); c2 = uhr(voll, zeit=(4, 38)); stell(c2, -2.9, 2.5, -.6); stell(c2, .4, 3.9, .5); stell(c2, 3.2, 4.2, 1.9); topf(2.75, 1.75, .85, 1.6)
    licht((-3.2, 2.6, 4.6), (0, 0, 0), 330, (1, .74, .45), .8); licht((4, -3, 5), (0, 0, 0), 60, (.55, .7, 1), 3); licht((1, 7, 3), (0, 1, 0), 120, (1, .6, .3), 1.5); P_ = pinsel(); P_.pinsellicht.default_value = 1.6; K = kamera((1, -4, 3), (0, 0, 0), 60, .22)
    def f(t):
        u = rampe(t, .1, 3.5) ; k.outputs[0].default_value = -.12 + .26 * u; x = -.10 + .22 * u; y = .11 * math.sin(t * 7.5); a = 2 * math.pi / 6; c, s_ = math.cos(.10), math.sin(.10); lx, ly = math.sin(a) * .69 + x, math.cos(a) * .69 + y; P_.pinsel.location = (lx * c - ly * s_, lx * s_ + ly * c, .235 + .012 * math.sin(t * 15)); P_.pinsel.rotation_euler = (.2 * math.sin(t * 3), -.62 + .03 * math.sin(t * 7.5), -.42 + .04 * math.sin(t * 6))
        kam(K, np.array([.95 - .16 * t, -3.9 + .22 * t, 3.05 - .12 * t]) + wackel(t, .008), (.22, .10, .1), 64 + 3 * t, None)
    return f
def s4(b, p):
    szene(b, b * 16 // 9, p); bereit(b, p, bel=.2); tisch(); voll, w, _ = farbe('voll', .4); r = np.random.default_rng(4); cs = [uhr(voll, zeit=z) for z in ((10, 9), (1, 52), (7, 24))]
    for i in range(-3, 4):
        for j in range(-2, 8): stell(cs[(i + 2 * j) % 3], i * 2.75 + r.normal(0, .1) + (j % 2) * 1.3, j * 2.9 + r.normal(0, .1), r.normal(0, .5))
    l = licht((-4, 3, 7), (0, 3, 0), 700, (1, .74, .45), 1.5); l2 = licht((6, 12, 5), (0, 3, 0), 60, (.35, .55, 1), 4); K = kamera((0, -5, 4), (0, 2, 0), 40, .18)
    def f(t): an = 1 - rampe(t, .30, .36); l.data.energy = 700 * an; l2.data.energy = 60 + 40 * (1 - an); w.outputs[0].default_value = .4 * an + (1 - an) * (1.2 + 6.5 * rampe(t, .34, 1.2)); kam(K, np.array([-.5 + .45 * t, -4.6 + .5 * t, 3.4 + .35 * t]) + wackel(t, .01), (.1 + .15 * t, .9 + .5 * t, 0), 44, 5.7 + .1 * t)
    return f
def s6(b, p):
    szene(b, b * 16 // 9, p); bereit(b, p, bel=.3); tisch(); w = topf(0, 0, 1.25, 2.4); P_ = pinsel(); P_.pinsel.scale = (1.5,) * 3; pa = mat('papier', Base_Color=(.62, .54, .38, 1), Roughness=.9); n = N(pa); no = n('TexNoise', n('TexCoord').outputs[3], Scale=3., Detail=8.); n.v(n.misch(n.rampe(no, (.4, (0, 0, 0)), (.75, (1, 1, 1))), (.64, .56, .40), (.42, .32, .19)), n.b.inputs['Base Color'])
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-.05, -1.45, .42)); o = bpy.context.object; o.scale = (2.3, .03, .82); o.rotation_euler = (-.30, 0, .04); o.data.materials.append(pa); ti = mat('tinte', Base_Color=(.05, .015, .01, 1), Roughness=.6)
    for s_, g, z in (('RADIUM-FARBE', .36, .15), ('völlig harmlos', .27, -.19)): q = schrift(s_, g, ti, .003, 0); q.parent = o; q.scale = (1 / 2.3, 1 / .82, 1 / .03); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.62, z / .82)
    st = stahl((.6, .45, .22), .3); dreh('dose', [(.0001, 0), (.55, 0), (.57, .03), (.57, 1.0), (.55, 1.03), (.0001, 1.03)], st).location = (1.9, 1.9, 0); topf(-2.1, 2.3, .8, 1.5); licht((-3, 1.5, 4.8), (0, 0, .5), 330, (1, .74, .45), .8); licht((3, -5, 4), (0, 0, .5), 90, (.7, .8, 1), 3); licht((2, 6, 3), (0, 0, .5), 160, (1, .55, .25), 1.5); licht((0, 8, 6), (0, 14, 4), 500, (1, .6, .3), 2); hinten(15, (.16, .09, .05)); bokeh([(-2.6, 9, 3.4), (-.9, 12, 4.3), (1.2, 10, 3.1), (2.9, 12, 4.6), (4.2, 9, 2.7), (-4.6, 12, 3.0)]); K = kamera((0, -5, 3), (0, 0, .5), 60, .25)
    def f(t): a = t * 4.2; P_.pinsel.location = (.22 * math.cos(a) + .05, .20 * math.sin(a), .80 + .02 * math.sin(a * 2)); P_.pinsel.rotation_euler = (0, -.98 + .05 * math.sin(a), -.35 + .06 * math.cos(a)); w.outputs[0].default_value = 2.4 + .5 * math.sin(t * 3); kam(K, np.array([.5 - .22 * t, -6.1 + .3 * t, 3.0 - .1 * t]) + wackel(t, .01), (0, -.5, -.02), 56 + 2 * t, 5.35 - .28 * t)
    return f
def s9(b, p):
    szene(b, b * 16 // 9, p); bereit(b, p, bel=.25); tisch(); bl = mat('blei', Base_Color=(.23, .24, .26, 1), Metallic=.85, Roughness=.55); n = N(bl); co = n('TexCoord').outputs[3]; no = n('TexNoise', co, Scale=5., Detail=9., Roughness=.7); n.v(n.rampe(no, (.35, (.36,) * 3), (.7, (.72,) * 3)), n.b.inputs['Roughness']); n.v(n.misch(n.rampe(no, (.4, (0, 0, 0)), (.7, (1, 1, 1))), (.17, .18, .20), (.33, .34, .36)), n.b.inputs['Base Color']); bu = n('Bump', Strength=.5, Distance=.05); n.v(no, bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal'])
    for x, y, z, sx, sy, sz in ((-1.35, .2, .8, .8, 2.2, 1.6), (1.35, .2, .8, .8, 2.2, 1.6), (0, 1.5, .8, 1.9, .5, 1.6), (0, .25, 1.98, 3.6, 2.3, .72), (-1.0, -1.55, .28, 1.5, .55, .56)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(bl); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .05; bv.segments = 3
    q = schrift('BLEI', .5, mat('praeg', Base_Color=(.62, .60, .52, 1), Roughness=.7), .01, .004); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.915, 1.98); w = topf(0, .35, .85, 7.); fm, w2, _ = farbe('probe', 9.); G = bpy.data.objects.new('zange', None); bpy.context.scene.collection.objects.link(G); st = stahl((.5, .5, .5), .25)
    gl = dreh('probe', [(.0001, -.17), (.07, -.16), (.085, -.12), (.085, .12), (.06, .16), (.0001, .17)], fm, 32); gl.parent = G
    for s_ in (1, -1):
        for (a, c), ra in ((((0, .095 * s_, 0), (.5, .15 * s_, 0)), .024), (((.5, .15 * s_, 0), (4.6, .16 * s_, 0)), .034)): v = Vector(c) - Vector(a); bpy.ops.mesh.primitive_cylinder_add(radius=ra, depth=v.length, location=(Vector(a) + Vector(c)) / 2); o = bpy.context.object; o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o.data.shade_smooth(); o.data.materials.append(st); o.parent = G
    licht((-4, -2, 6), (0, 0, 1), 260, (.62, .74, 1), 1.4); licht((4, -4, 3), (0, 0, 1), 60, (1, .7, .45), 2.); licht((0, 7, 5), (0, 0, 2), 150, (.4, .6, 1), 2); hinten(14, (.10, .12, .15)); licht((-2, 9, 7), (-1, 14, 5), 700, (.45, .62, 1), 2); bokeh([(-3.4, 12, 5.2), (-1.2, 12, 5.6), (1.0, 12, 5.2), (3.2, 12, 5.6)], (.6, .78, 1), 14.); K = kamera((0, -7, 2), (0, 0, 1), 58, .3)
    def f(t): u = rampe(t, .1, 1.9); G.location = (lerp_(1.0, .12, u), lerp_(-2.3, -.75, u), lerp_(1.45, .98, u) + .012 * math.sin(t * 9)); G.rotation_euler = (.1, -.20 + .06 * u, -.62 - .1 * u); w.outputs[0].default_value = 7 + 1.2 * math.sin(t * 6); kam(K, np.array([-.9 + .3 * t, -7.4 + .35 * t, 2.35]) + wackel(t, .012), (.05, -.2, 1.18), 58, 6.4 - .3 * t)
    return f
def bokeh(L, farbe_=(1, .62, .28), st=26.):
    m = mat('birne', Base_Color=(0, 0, 0, 1), Emission_Color=(*farbe_, 1), Emission_Strength=st)
    for p in L: bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=.13, location=p); bpy.context.object.data.materials.append(m)
def hinten(y, c): bpy.ops.mesh.primitive_plane_add(size=50, location=(0, y, 8), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(mat('hinten', Base_Color=(*c, 1), Roughness=.8))
lerp_ = lambda a, b, u: a + (b - a) * u
def s10(b, p):       # fünf Frauen von hinten vor dem Gerichtsfenster
    F = gesicht(b, p); bereit(b, p, bel=.35); ob = [F.koerper.o, F.kleid[0].o, F.kragen[0].o, F.haar[1]]; F.stelle({}, (0, 0, 0), (0, 0), 0)
    for o in list(bpy.context.scene.objects):
        if o.type in ('LIGHT', 'MESH', 'CURVES') and o not in ob and not o.parent: o.hide_render = True
    ro = mat('rock', Base_Color=(.035, .038, .05, 1), Roughness=.95); hb = holz((.05, .024, .012), (.13, .065, .03))
    for x, y in ((-3.55, .3), (.05, 0), (3.6, .4), (-1.85, -4.4), (1.95, -4.6)): dreh('rock', [(.62, 4.7), (1.05, 4.1), (1.25, 3.2), (1.6, 1.5), (2.0, -3.)], ro).location = (x, y, 0)
    for y, z in ((2.6, 3.55), (-1.9, 3.75)): bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y, z - 2.5)); o = bpy.context.object; o.scale = (26, .3, 5); o.data.materials.append(hb); bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y, z + .08)); o = bpy.context.object; o.scale = (26, .6, .2); o.data.materials.append(hb); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .05; bv.segments = 3
    hm = [haarfarbe(c, .3) for c in ((.055, .022, .011), (.20, .10, .04), (.012, .008, .006), (.16, .045, .015), (.10, .05, .025))]; st = [mat('s%d' % i, Base_Color=(*c, 1), Roughness=.9, Sheen_Weight=.4) for i, c in enumerate(((.05, .07, .10), (.12, .06, .05), (.07, .07, .06), (.05, .08, .06), (.10, .08, .05)))]; E = []
    for i, (x, y, z, r) in enumerate(((-3.55, .3, 0, -.05), (.05, 0, .15, .03), (3.6, .4, -.1, .06), (-1.85, -4.4, .35, .02), (1.95, -4.6, .5, -.05))):
        e = bpy.data.objects.new('e', None); bpy.context.scene.collection.objects.link(e); e.location = (x, y, z); e.rotation_euler = (0, 0, r); E.append((e, r, z, i))
        for o in ob:
            c = o.copy(); bpy.context.scene.collection.objects.link(c); c.parent = e
            if o in (ob[1], ob[3]): c.material_slots[0].link = 'OBJECT'; c.material_slots[0].material = (hm if o is ob[3] else st)[i]
    for o in ob: o.hide_render = True
    wm = mat('wand2', Base_Color=(.055, .035, .022, 1), Roughness=.7); bpy.ops.mesh.primitive_plane_add(size=60, location=(0, -24, 10), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(wm); fm = bpy.data.materials.new('f'); fm.use_nodes = True; fm.node_tree.nodes.clear(); e = fm.node_tree.nodes.new('ShaderNodeEmission'); a = fm.node_tree.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value = (.95, .90, .74, 1); e.inputs[1].default_value = 3.2; fm.node_tree.links.new(e.outputs[0], a.inputs[0])
    for x in (-4.3, 0, 4.3):
        for k in range(2):
            for j in range(8): bpy.ops.mesh.primitive_plane_add(size=1, location=(x + (k - .5) * 1.5, -23.8, 7.2 + j * 1.9), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (1.38, 1.75, 1); o.data.materials.append(fm)
    hz = holz((.03, .014, .007), (.09, .042, .02))
    for x, y, z, sx, sy, sz in ((0, -19, 3.2, 9, 2, 5.4), (0, -20.5, 6.4, 3.0, .6, 2.6), (0, -17.8, 5.95, 9.6, 1.2, .3)): bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (sx, sy, sz); o.data.materials.append(hz)
    licht((0, -20, 13), (0, 0, 6), 5200, (1, .92, .74), 7); licht((-9, -6, 11), (0, 0, 6), 900, (1, .88, .66), 3); licht((6, 13, 9), (0, 0, 6), 260, (.45, .6, 1), 5); licht((-7, 9, 8), (0, 2.6, 2.5), 1500, (1, .70, .42), 2.5); K = F.k; K.data.dof.aperture_fstop = 1.2
    def f(t):
        for e, r, z, i in E: e.location.z = z + .02 * math.sin(t * 1.6 + i * 1.3); e.rotation_euler = (.012 * math.sin(t * 1.1 + i), 0, r + .05 * math.sin(t * .7 + i * 2.1))
        kam(K, np.array([1.5 - .45 * t, 17.5 - .75 * t, 7.6 - .05 * t]) + wackel(t, .02), (0, -2, 5.15), 46, 17.2 - .75 * t)
    return f
def s11(b, p):       # Grab bei Nacht, grüner Schein aus dem Gras
    szene(b, b * 16 // 9, p, (.008, .016, .032)); bereit(b, p, bel=.6); r = np.random.default_rng(2); er = mat('erde', Base_Color=(.018, .016, .010, 1), Roughness=1.); G_ = 60; X, Y = np.meshgrid(np.linspace(-14, 14, G_), np.linspace(-9, 24, G_)); hoe = lambda x, y: .10 * np.sin(x * .9 + 1) * np.cos(y * .7) + .22 * np.exp(-((x / 1.3) ** 2 + ((y + 1.5) / 2.0) ** 2)); netz('boden', np.stack([X, Y, hoe(X, Y)], -1).reshape(-1, 3), [[i * G_ + j, i * G_ + j + 1, (i + 1) * G_ + j + 1, (i + 1) * G_ + j] for i in range(G_ - 1) for j in range(G_ - 1)], er)
    st = mat('stein', Roughness=.9); n = N(st); co = n('TexCoord').outputs[3]; no = n('TexNoise', co, Scale=3., Detail=12., Roughness=.72); fl = n('TexNoise', co, Scale=1.1, Detail=5.); n.v(n.misch(n.rampe(fl, (.5, (0, 0, 0)), (.68, (.8,) * 3)), n.misch(n.rampe(no, (.35, (0, 0, 0)), (.68, (1, 1, 1))), (.10, .10, .095), (.27, .26, .24)), (.06, .085, .035)), n.b.inputs['Base Color']); bu = n('Bump', Strength=.7, Distance=.05); n.v(no, bu.inputs['Height']); n.v(bu.outputs[0], n.b.inputs['Normal'])
    def stein(x, y, s, ro=0, ne=0): u = np.linspace(0, math.pi, 28); pr = [(1.0, 0)] + [(math.cos(a), 2.0 + .62 * math.sin(a)) for a in u] + [(-1.0, 0)]; m = len(pr); o = netz('grab', [(px, d, pz) for d in (-.16, .16) for px, pz in pr], [list(range(m)), list(range(2 * m - 1, m - 1, -1))] + [[i, m + i, m + (i + 1) % m, (i + 1) % m] for i in range(m)], st, False); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .035; bv.segments = 3; o.location = (x, y, -.05); o.scale = (s,) * 3; o.rotation_euler = (ne, ro * .5, ro); return o
    S = stein(0, 0, 1.0, .03, -.03)
    for x, y, s, ro in ((-3.4, 5, .9, .1), (3.1, 6.5, 1.1, -.12), (-1.6, 10, 1., .05), (5.5, 11, 1, .1), (-6, 12, 1.1, -.1), (1.8, 14, 1, 0)): stein(x, y, s, ro)
    ti = mat('gravur', Base_Color=(.004, .004, .004, 1), Roughness=1.)
    for s_, g, z in (('RADIUM GIRL', .27, 1.95), ('1902 – 1927', .30, 1.55)): q = schrift(s_, g, ti, .004, 0); q.parent = S; q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.163, z)
    N_ = 34000; x = r.uniform(-7, 7, N_); y = -6 + 20 * r.random(N_) ** 1.5; frei = ~((np.abs(x) < 1.0) & (np.abs(y) < .2)); x, y = x[frei], y[frei]; N_ = len(x); h = r.uniform(.12, .42, N_) * (1 - .35 * np.exp(-((x / 1.2) ** 2 + ((y + 1.6) / 1.8) ** 2))); w = r.uniform(0, 2 * math.pi, N_); bi = r.uniform(.05, .5, N_) * h; u = np.linspace(0, 1, 5); H_ = np.zeros((N_, 5, 3)); z0 = hoe(x, y) - .02
    H_[:, :, 0] = x[:, None] + (np.cos(w) * bi)[:, None] * u ** 2; H_[:, :, 1] = y[:, None] + (np.sin(w) * bi)[:, None] * u ** 2; H_[:, :, 2] = z0[:, None] + h[:, None] * u * (1 - .15 * u); gm = mat('gras', Base_Color=(.05, .085, .022, 1), Roughness=.6); gr = haare('gras', H_, gm, .011, .15)
    L = [licht((x_, y_, .55), (x_, y_ + .3, 1.9), 0, (.06, 1, .40), .7) for x_, y_ in ((-.35, -1.0), (.4, -1.9), (0, -.45))]
    for l in L: l.visible_camera = False
    licht((-7, 9, 11), (0, 0, 1), 9000, (.42, .60, 1), 2.5); licht((-6, -7, 6), (0, 0, 1.2), 420, (.35, .5, .9), 4); fm, fw, _ = farbe('funke', 14.); FU = []
    for i in range(46): bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=r.uniform(.005, .012)); o = bpy.context.object; o.data.materials.append(fm); FU.append((o, r.uniform(-1.6, 1.6), r.uniform(-2.8, .0) - .25, r.random(), r.uniform(.12, .3), r.uniform(0, 6)))
    K = kamera((0, -7, 1.4), (0, 0, 1.2), 48, .35)
    def f(t):
        g = .35 + .65 * rampe(t, .2, 2.2); g *= 1 + .06 * math.sin(t * 7)
        for l, e in zip(L, (26, 22, 14)): l.data.energy = e * g
        for o, x_, y_, p_, v, ph in FU: q = (p_ + t * v) % 1; o.location = (x_ + .08 * math.sin(t * 1.7 + ph), y_, .1 + 2.3 * q); s_ = math.sin(math.pi * q); o.scale = (s_,) * 3
        q = H_.copy(); q[:, :, 0] += (.035 * np.sin(t * 1.8 + x * .8 + y * .5))[:, None] * u ** 2; gr.data.points.foreach_set('position', q.astype(np.float32).ravel()); gr.data.update_tag(); kam(K, np.array([.75 - .18 * t, -7.6 + .42 * t, 1.25 + .03 * t]) + wackel(t, .012), (0, 0, 1.28), 50, 7.3 - .42 * t)
    return f
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); von, bis = ZEIT[n]; N0, N1 = round(von * FPS), round(bis * FPS); L = range(N1 - N0) if w in ('', 'alle') else [int(float(x) * FPS) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png')]
        if not L: continue
        t0 = time.time(); f = globals()[n](b, p); print(n, 'gebaut', round(time.time() - t0, 1), flush=True)
        for i in L: t0 = time.time(); f(i / FPS); bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
