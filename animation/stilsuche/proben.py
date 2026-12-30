# Stilsuche 28.12.2026: gleiche Szene in vier Stilen. proben.py <Ziel.png> <Breite> <Proben> <schatten|uhrkopf|statue|staub>
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../filme/027_radium'); os.environ['STIL'] = '1'
from szenen4 import *
WARM = (1, .62, .28)
def tausche(o, m):
    o.data.materials.clear(); o.data.materials.append(m)
    for s_ in o.material_slots: s_.link = 'DATA'; s_.material = m
def weg(*L):
    for o in L: o.hide_render = True
def buehne(b, p, dinge=True):       # Tisch, Uhr, Farbtopf, Lampen: in allen Stilen gleich
    F = gesicht(b, p); F.licht_(1, 0, 0, 0); F.stelle(dict(slit=.0, laecheln=.0), (0, -7, 5), (0, -2), 0); z = 4.05
    kasten((0, -2.6, z - .1), (9, 3.4, .2), holz((.05, .024, .011), (.15, .075, .035)), .04); voll, w, _ = farbe('voll', 2.6); q = Leer()
    if dinge: q = stell(uhr(voll), 0, 0, 0); 
    q.location = (-.74, -3.1, z + .60); q.rotation_euler = (math.pi / 2 - .42, 0, .30); q.scale = (.52,) * 3
    vor = set(bpy.data.objects); dinge and topf(1.02, -3.0, .42, 4.)
    for o in set(bpy.data.objects) - vor: o.location.z = z
    F.k.data.dof.aperture_fstop = 2.4; kam(F.k, (.45, -10.6, 6.5), (.02, -1., 5.86), 66, 8.6); F.R['birnen'].default_value = 26
    for l in (F.l1, F.l2, F.l3, F.l4, F.l5): l.data.energy = 0
    licht((-.5, -3.6, 4.6), (0, -.6, 6.4), 7 * dinge, GLUT, .7); F.uhrlicht = licht((-2.6, -5.2, 8.6), (-.3, -2.9, 4.6), 70, (1, .76, .48), .5); return F
def schatten(F):       # Menschen sind schwarze Schatten mit Lichtkante, nur die Augen glühen
    m = mat('schatten', Base_Color=(.0025, .0025, .003, 1), Roughness=.38, Specular_IOR_Level=.35, Sheen_Weight=.0); [tausche(o, m) for o in (F.koerper.o, F.kleid[0].o, F.kragen[0].o)]; tausche(F.haar[1], haarfarbe((.004, .004, .005), .35)); weg(F.brauen[1], F.wimp); e, _ = leucht('blick', (.10, 1, .50), 5.); F.stelle(dict(slit=.0, zuL=.42, zuR=.42), (0, -7, 6), (0, -2), 0); [tausche(a[0], e) for a in F.augen]
    licht((2.7, 1.5, 7.6), (0, -.6, 6.3), 900, WARM, 1.2); licht((-2.9, 1.6, 7.6), (0, -.6, 6.2), 800, (.30, .55, 1), 1.2); licht((0, 3., 10.5), (0, 0, 7.4), 420, (.7, .8, 1), 1.)
def stein(co_attr=None):
    m = mat('marmor' + str(co_attr), Roughness=.42, Subsurface_Weight=.25, Subsurface_Scale=.05, Specular_IOR_Level=.45); n = N(m); co = n('Attribute', attribute_name=co_attr).outputs[1] if co_attr else n('TexCoord').outputs[3]
    ve = n('TexNoise', co, Scale=1.5, Detail=9., Roughness=.62, Distortion=2.2); gr = n('TexNoise', co, Scale=26., Detail=5.); f = n.misch(n.rampe(ve, (.40, (0, 0, 0)), (.50, (1, 1, 1))), (.33, .32, .31), (.74, .71, .66)); f = n.misch(n.rampe(gr, (.45, (0, 0, 0)), (.8, (.55,) * 3)), f, (.42, .38, .33))
    wo = n('TexNoise', co, Scale=3.4, Detail=5., Roughness=.6); ver = n('VectorMath', co, n('VectorMath', n('VectorMath', wo.outputs[1], (.5, .5, .5), operation='SUBTRACT'), (.30, .30, .30), operation='MULTIPLY'), operation='ADD'); vo = n('TexVoronoi', ver, Scale=1.25, feature='DISTANCE_TO_EDGE'); ma = n.rampe(n('TexNoise', co, Scale=1.05, Detail=2.), (.50, (0, 0, 0)), (.60, (1, 1, 1)))
    ri = n.rechne('MULTIPLY', n.rampe(vo, (.003, (1, 1, 1)), (.013, (0, 0, 0))), ma); ho = n.rechne('MULTIPLY', n.rampe(vo, (.008, (1, 1, 1)), (.050, (0, 0, 0))), ma)
    n.v(n.misch(ho, f, (.20, .13, .07)), n.b.inputs['Base Color']); n.b.inputs['Emission Color'].default_value = (1, .36, .05, 1); n.v(n.rechne('ADD', n.rechne('MULTIPLY', ri, 9.), n.rechne('MULTIPLY', ho, .16)), n.b.inputs['Emission Strength'])
    b1 = n('Bump', Strength=.25, Distance=.02); n.v(gr, b1.inputs['Height']); b2 = n('Bump', Strength=.9, Distance=.05, invert=True); n.v(ho, b2.inputs['Height']); n.v(b1.outputs[0], b2.inputs['Normal']); n.v(b2.outputs[0], n.b.inputs['Normal']); return m
def statue(F):       # Menschen aus altem Marmor, Risse glühen
    g = stein(); tausche(F.koerper.o, stein('ruhe')); [tausche(o, g) for o in (F.kleid[0].o, F.kragen[0].o)]; [tausche(a[0], mat('steinauge', Base_Color=(.62, .59, .55, 1), Roughness=.5)) for a in F.augen]; hs = mat('steinhaar', Base_Color=(.60, .57, .52, 1), Roughness=.6); tausche(F.haar[1], hs); tausche(F.brauen[1], hs); weg(F.wimp)
    F.haar[1].data.attributes['radius'].data.foreach_set('value', np.full(len(F.haar[1].data.points), .0085, np.float32))
    licht((-3.6, -5.5, 9.4), (0, -.6, 6.5), 330, (1, .84, .64), 1.); licht((3.4, 2.8, 8.6), (0, -.2, 6.6), 420, (.35, .55, 1), 1.2); licht((4, -5, 6), (0, -.6, 6.3), 22, (.6, .7, 1), 3)
def uhrkopf(F, kopf='uhr'):       # Statt eines Gesichts trägt jede Figur eine Uhr
    st = mat('anzug', Base_Color=(.022, .026, .034, 1), Roughness=.85, Sheen_Weight=.6, Sheen_Roughness=.4); tausche(F.kleid[0].o, st); F.koerper.o.hide_render = True; weg(F.haar[1], F.brauen[1], F.wimp, F.pinsel, *[a[0] for a in F.augen], *[z[0].o for z in F.zahn], *[g[0].o for g in F.gaumen])
    kw = mat('krawatte', Base_Color=(.20, .012, .015, 1), Roughness=.45, Sheen_Weight=.4); F.bv = BVHTree.FromPolygons([tuple(q) for q in B(F.kleid[1])], [list(q.vertices) for q in F.kleid[0].o.data.polygons])
    def auf(pts, m, d, dick):       # Stoffstück auf die Brust gelegt
        nx, ny = 10, 24; V = []
        for j in range(ny):
            v_ = j / (ny - 1); xs = [np.interp(v_, [a[0] for a in pts], [a[i] for a in pts]) for i in (1, 2)]; zz = np.interp(v_, [a[0] for a in pts], [a[3] for a in pts])
            for i in range(nx): x = xs[0] + (xs[1] - xs[0]) * i / (nx - 1); h = F.bv.ray_cast(Vector((x, -6, zz)), Vector((0, 1, 0)))[0]; V.append((x, (h.y if h else V[-nx][1] if len(V) >= nx else -.55) - d, zz))
        o = netz('auf', V, [[j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i] for j in range(ny - 1) for i in range(nx - 1)], m); q = o.modifiers.new('g', 'SMOOTH'); q.iterations = 8; q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = dick; sub(o, 2); return o
    he = mat('hemd', Base_Color=(.60, .57, .50, 1), Roughness=.8); auf([(0, -.42, .42, 5.25), (1, -.05, .05, 4.0)], he, .03, .02); auf([(0, -.09, .09, 5.12), (.10, -.12, .12, 5.0), (.13, -.075, .075, 4.96), (1, -.15, .15, 3.9)], kw, .075, .05); rv = mat('revers', Base_Color=(.035, .040, .052, 1), Roughness=.6, Sheen_Weight=.5); [auf([(0, s_ * .40, s_ * .58, 5.30), (.35, s_ * .30, s_ * .86, 4.86), (.42, s_ * .27, s_ * .66, 4.78), (1, s_ * .02, s_ * .12, 3.9)], rv, .06, .04) for s_ in (-1, 1)]; [weg(k[0]) for k in F.knoepfe]
    me = stahl((.75, .56, .28), .25); dreh('hals', [(.0001, 5.1), (.44, 5.12), (.46, 5.25), (.34, 5.36), (.33, 5.62), (.42, 5.68), (.42, 5.78), (.25, 5.84), (.0001, 5.85)], me).location = (0, .12, 0); 
    F.vorkopf = set(bpy.data.objects); F.kopfart = kopf
    if kopf != 'uhr': F.R['glaeser'].default_value = 0.; return KOEPFE[kopf](F, me)
    voll, w, _ = farbe('voll2', 3.4); c = F.kopfuhr = uhr(voll, zeit=(11, 57)); q = stell(c, 0, 0); q.location = (.0, -.30, 6.78); q.rotation_euler = (math.pi / 2 - .06, math.radians(5), -.12); q.scale = (.88,) * 3
    ko = dreh('gehaeuse', [(1.0, -.05), (1.0, .55), (.86, .74), (.4, .80), (.0001, .82)], me); ko.scale = (.93, .93, .93); ko.location = (0, -.24, 6.78); ko.rotation_euler = (-math.pi / 2 - .06, 0, -.12); gl = mat('glas', Base_Color=(1, 1, 1, 1), Roughness=.02, Transmission_Weight=1., IOR=1.45)
    fi = mat('filz', Base_Color=(.016, .016, .02, 1), Roughness=.85, Sheen_Weight=.7); h = dreh('hut', [(1.42, .08), (1.46, .04), (1.36, -.03), (.86, .02), (.87, .20), (.88, .5), (.80, .80), (.55, .95), (.2, .90), (.0001, .88)], fi); sub(h, 2); h.location = (.02, .02, 7.50); h.rotation_euler = (-.10, .09, 0); h.scale = (1, .92, 1); bd = dreh('band', [(.872, .04), (.89, .05), (.89, .22), (.872, .23)], mat('band', Base_Color=(.22, .02, .02, 1), Roughness=.5)); bd.location = h.location; bd.rotation_euler = h.rotation_euler; bd.scale = h.scale
    licht((2.9, 2.6, 8.6), (0, -.2, 6.4), 520, WARM, .9); licht((-3.0, 2.8, 8.2), (0, -.2, 6.2), 420, (.30, .55, 1), .9); licht((-3.8, -6, 8), (0, -.6, 6.4), 110, (1, .82, .6), 1.4)
def staub(F, farbe_=(.25, 1., .62)):       # Menschen sind Geister aus leuchtendem Staub
    r = np.random.default_rng(5); dg = bpy.context.evaluated_depsgraph_get(); Q = []
    for o, n, xg in ((F.koerper.o, 17000, .8), (F.kleid[0].o, 15000, 9), (F.kragen[0].o, 2200, 9)):
        e = o.evaluated_get(dg).to_mesh(); e.calc_loop_triangles(); v = np.empty(len(e.vertices) * 3); e.vertices.foreach_get('co', v); v = v.reshape(-1, 3); t = np.empty(len(e.loop_triangles) * 3, np.int32); e.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3); c = v[t].mean(1)
        t = t[(c[:, 2] > 3.6) & ((c[:, 2] > 5.25) if o is F.koerper.o else True)]; a, b_, d = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; no = np.cross(b_ - a, d - a); fl = np.linalg.norm(no, axis=1); w = r.choice(len(t), n, p=fl / fl.sum()); u = r.random((n, 2)); u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u); P_ = a[w] + (b_ - a)[w] * u[:, :1] + (d - a)[w] * u[:, 1:]; bv = BVHTree.FromPolygons([tuple(x) for x in v], [tuple(x) for x in t]) if o is F.koerper.o else None; no = -no if False else no
        if bv: ok = np.array([bv.ray_cast(Vector((x[0], x[1] - .02, x[2])), Vector((0, -1, 0)))[0] is None for x in P_]); P_, w = P_[ok], w[ok]; n = len(P_)
        P_ = P_ + no[w] / fl[w][:, None] * r.exponential(.012, (n, 1)); Q.append(P_); o.to_mesh_clear() if False else None
    hp = np.empty(len(F.haar[1].data.points) * 3, np.float32); F.haar[1].data.points.foreach_get('position', hp); hp = hp.reshape(-1, 3); hp = hp[r.choice(len(hp), 15000)]; Q.append(hp + r.normal(0, .012, hp.shape)); P_ = np.concatenate(Q); k = P_[:, 0] > r.uniform(.0, 2.2, len(P_)) + .15; w = (P_[:, 0] - .15).clip(0)[:, None] * r.random((len(P_), 1)) ** 2; P_ = P_ + k[:, None] * w * (np.array([1.6, .5, 1.1]) + r.normal(0, .35, P_.shape)); st = np.stack([P_, P_ + r.normal(0, .006, P_.shape)], 1); rr = .0040 * r.lognormal(0, .45, len(P_))
    m, _ = leucht('funke', farbe_, 3.2); o = haare('staub', st, m); o.data.attributes['radius'].data.foreach_set('value', np.repeat(rr, 2).astype(np.float32)); weg(F.haar[1], F.pinsel, *[k_[0] for k_ in F.knoepfe], F.koerper.o, F.kleid[0].o, F.kragen[0].o, F.brauen[1], F.wimp, *[z[0].o for z in F.zahn], *[g[0].o for g in F.gaumen]); e, _ = leucht('blick', (.35, 1, .68), 5.); [(tausche(a[0], e), setattr(a[0], 'scale', (.085, .085, .04))) for a in F.augen]; bpy.context.scene.cycles.use_denoising = True
    licht((2.9, 2.6, 8.6), (0, -.2, 5), 120, WARM, .9); licht((-3.0, 2.8, 8.2), (0, -.2, 5), 160, (.30, .55, 1), .9)
def bullauge(F, me):       # Titanic: Bullauge, dahinter steht schräg das Wasser
    lo, dr_ = (0, -.42, 6.78), (math.pi / 2 - .05, 0, -.14); A = lambda o, z=0.: (setattr(o, 'location', lo), setattr(o, 'rotation_euler', dr_), setattr(o, 'scale', (.90,) * 3))
    A(dreh('ring', [(.80, .02), (.80, .16), (.86, .20), (1.10, .20), (1.17, .14), (1.17, -.05), (1.02, -.10), (1.0, -.55), (.80, -.72), (.0001, -.76)], me)); A(dreh('innen', [(.795, .17), (.76, .15), (.75, .06), (.79, .02)], stahl((.55, .38, .18), .35)))
    m = mat('wasser', Roughness=.05, Specular_IOR_Level=.8); n = N(m); F.kipp = n('Value'); F.kipp.outputs[0].default_value = .34; co = n('TexCoord').outputs[3]; x = n('SeparateXYZ', co); we = n('TexNoise', co, Scale=2.6, Detail=3.); h = n.rechne('ADD', n.rechne('ADD', x.outputs[1], n.rechne('MULTIPLY', x.outputs[0], F.kipp)), n.rechne('MULTIPLY', n.rechne('SUBTRACT', we, .5), .22)); la = n.rechne('MULTIPLY_ADD', h, .5, .5)
    n.v(n.rampe(la, (.0, (.001, .010, .035)), (.40, (.004, .10, .20)), (.545, (.05, .55, .72)), (.56, (.75, 1., 1.)), (.575, (.006, .012, .030)), (1., (.02, .035, .075)), art='LINEAR'), n.b.inputs['Emission Color']); n.b.inputs['Base Color'].default_value = (.01, .02, .03, 1); n.b.inputs['Emission Strength'].default_value = 2.2; A(dreh('glas', [(.0001, .07), (.4, .065), (.78, .05)], m))
    M = Matrix.Translation(lo) @ __import__('mathutils').Euler(dr_).to_matrix().to_4x4() @ Matrix.Scale(.9, 4)
    for i in range(8): a = (i + .5) * math.pi / 4; dreh('bolzen', [(.0001, .07), (.05, .06), (.07, .0)], me, 6).matrix_world = M @ Matrix.Translation((math.cos(a) * .985, math.sin(a) * .985, .20))
    ws = mat('muetze', Base_Color=(.62, .60, .55, 1), Roughness=.8); sw = mat('muetzenband', Base_Color=(.012, .013, .02, 1), Roughness=.55); la_ = mat('schirm', Base_Color=(.006, .006, .007, 1), Roughness=.12, Coat_Weight=1.); go = stahl((.8, .6, .26), .3); H_ = [dreh('kappe', [(.84, .22), (1.22, .52), (1.24, .60), (1.05, .72), (.5, .78), (.0001, .78)], ws), dreh('band', [(.84, -.06), (.86, -.04), (.86, .24), (.84, .25)], sw), dreh('litze', [(.862, .0), (.88, .01), (.88, .04), (.862, .05)], go)]
    V = [(rr * math.sin(a), -rr * math.cos(a) * 1.02, -.05 - .30 * u ** 1.3) for u in np.linspace(0, 1, 8) for a in np.linspace(-1.12, 1.12, 40) for rr in [.84 + .46 * u * math.cos(a * .72)]]; sc = netz('schirm', V, [[i * 40 + j, i * 40 + j + 1, (i + 1) * 40 + j + 1, (i + 1) * 40 + j] for i in range(7) for j in range(39)], la_); so = sc.modifiers.new('d', 'SOLIDIFY'); so.thickness = .04; H_ += [sc, dreh('emblem', [(.0001, .05), (.10, .04), (.14, .0)], go, 24)]
    for o in H_: o.location = (.0, .02, 7.52); o.rotation_euler = (-.10, .05, -.12); o.scale = (1, .95, 1)
    H_[-1].location = (.10, -.86, 7.72); H_[-1].rotation_euler = (math.pi / 2, 0, -.12); lichter(F, (.12, .55, 1))
def rahmen(F, me):       # Mona Lisa: leerer Goldrahmen, man sieht hindurch
    e = bpy.data.objects.new('rahmen', None); bpy.context.scene.collection.objects.link(e); go = stahl((.86, .58, .20), .28); go2 = stahl((.55, .34, .10), .45); L = []
    for b_, h_, d, t_, m in ((1.02, 1.30, .26, .24, go), (.86, 1.14, .12, .32, go2), (.76, 1.04, .07, .22, go)):
        for s_ in (-1, 1): L += [kasten((s_ * (b_ - d / 2), 0, 0), (d, t_, 2 * h_), m, .05), kasten((0, 0, s_ * (h_ - d / 2)), (2 * b_, t_, d), m, .05)]
    r = np.random.default_rng(2)
    for x, z in [(s_ * .90, z_) for s_ in (-1, 1) for z_ in np.linspace(-1.05, 1.05, 13)] + [(x_, s_ * 1.18) for s_ in (-1, 1) for x_ in np.linspace(-.75, .75, 9)]: bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=.062, location=(x, -.13, z)); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(go); L.append(o)
    for x in (-1, 1):
        for z in (-1, 1): o = dreh('ecke', [(.0001, .14), (.07, .13), (.11, .08), (.19, .09), (.24, .0)], go, 8); o.location = (x * .90, -.10, z * 1.18); o.rotation_euler = (math.pi / 2, 0, .2); L.append(o)
    for o in L: o.parent = e
    e.location = (0, -.10, 6.92); e.rotation_euler = (-.05, .045, -.16); e.scale = (.86,) * 3
    fi = mat('melone', Base_Color=(.014, .013, .015, 1), Roughness=.8, Sheen_Weight=.6); H_ = [dreh('melone', [(1.12, .16), (1.17, .12), (1.10, .02), (.80, .0), (.80, .25), (.76, .55), (.55, .82), (.28, .93), (.0001, .95)], fi), dreh('band', [(.802, .02), (.815, .03), (.815, .17), (.802, .18)], mat('band', Base_Color=(.05, .045, .04, 1), Roughness=.4))]
    sub(H_[0], 2)
    for o in H_: o.location = (.03, .0, 7.98); o.rotation_euler = (-.09, .08, 0); o.scale = (.92, .88, .92)
    lichter(F, (1, .70, .30)); licht((-1.6, -6.5, 8.2), (0, -.2, 6.9), 160, (1, .80, .5), .6)
def lichter(F, c): licht((2.9, 2.6, 8.6), (0, -.2, 6.4), 520, WARM, .9); licht((-3.0, 2.8, 8.2), (0, -.2, 6.2), 420, (.30, .55, 1), .9); licht((-3.8, -6, 8), (0, -.6, 6.4), 120, (1, .82, .6), 1.4); licht((.4, -4.4, 5.2), (0, -.6, 6.0), 16, c, .8)
def gelenk(F):       # alles, was zum Kopf gehört, dreht sich um den Hals
    g = bpy.data.objects.new('gelenk', None); bpy.context.scene.collection.objects.link(g); g.location = (0, .1, 5.8); bpy.context.view_layer.update(); hals = [o for o in bpy.context.scene.collection.all_objects if o.name.startswith('hals')]
    for o in list(bpy.context.scene.collection.all_objects):
        if o in F.vorkopf or o in hals or o is g or o.type == 'LIGHT' or o.parent: continue
        o.parent = g; o.matrix_parent_inverse = g.matrix_world.inverted()
    return g
KOEPFE = dict(bullauge=bullauge, rahmen=rahmen)
if __name__ == '__main__':
    aus, b, p, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; t0 = time.time(); F = buehne(b, p, n not in KOEPFE); uhrkopf(F, n) if n in KOEPFE else globals()[n](F); (n in KOEPFE) and kam(F.k, (.45, -10.6, 6.7), (.02, -1., 6.25), 66, 8.6); F.s.render.filepath = aus; bpy.ops.render.render(write_still=True); print('BILD', n, round(time.time() - t0, 1), flush=True)
