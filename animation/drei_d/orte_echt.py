# Echte Orte: Ziegel, nasses Pflaster, Laterne, Fenster, Dielen, Nebel. Alles selbst gebaut, Maße in Dezimetern, Blender-Achsen (z hoch).
from garderobe import *
zz = np.random.default_rng(5)
def netz_np(name, V, F, m, glatt=True, zufall=None):       # großes Netz schnell anlegen
    V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, F.shape[1], dtype=np.int32)); me.update(calc_edges=True)
    if glatt: me.shade_smooth()
    if zufall is not None: me.attributes.new('zufall', 'FLOAT', 'POINT').data.foreach_set('value', np.asarray(zufall, np.float32))
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); return o
def klotz(rund=.12, n=3):       # Würfel mit runden Kanten, Kantenlänge 1, als (Punkte, Vierecke)
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; b = o.modifiers.new('b', 'BEVEL'); b.width = rund; b.segments = n; bpy.context.view_layer.update(); e = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = np.array([v.co[:] for v in e.vertices]); F = []
    for p in e.polygons: q = list(p.vertices); F += [q if len(q) == 4 else [*q, q[-1]]] if len(q) <= 4 else [[q[0], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]] for i in range(1, len(q) - 1, 2)]
    bpy.data.objects.remove(o); bpy.data.meshes.remove(e); return V, np.array(F)
def viele(name, form, orte, gr, m, wackel=.02, dreh=0., flach=True):       # viele gleiche Klötze, jeder etwas anders; die runden Kanten sind überall gleich breit, auch an langen Brettern
    V, F = form; n = len(orte); k = len(V); gr = np.broadcast_to(gr, (n, 3)); so = np.sort(gr, 1); kante = np.sqrt(so[:, 0] * so[:, 1]); a = zz.normal(0, 1, (n, 3)) * dreh; P = np.sign(V)[None] * (gr[:, None] / 2 - (.5 - np.abs(V))[None] * kante[:, None, None]); ca, sa = np.cos(a[:, 2]), np.sin(a[:, 2]); P = np.stack([P[..., 0] * ca[:, None] - P[..., 1] * sa[:, None], P[..., 0] * sa[:, None] + P[..., 1] * ca[:, None], P[..., 2] + P[..., 0] * a[:, :1] + P[..., 1] * a[:, 1:2]], -1)
    P = P + np.asarray(orte)[:, None] + zz.normal(0, 1, (n, k, 3)) * wackel; o = netz_np(name, P.reshape(-1, 3), (F[None] + np.arange(n)[:, None, None] * k).reshape(-1, 4), m, True, np.repeat(zz.random(n), k))
    if flach: gross = (np.sort(np.ptp(V[F], axis=1), 1)[:, 1] > .5) & (np.ptp(V[F], axis=1).min(1) < 1e-4); o.data.polygons.foreach_set('use_smooth', np.tile(~gross, n)); o.data.update()       # Flächen bleiben eben, nur die Kante ist rund
    return o
def ziegelstoff(c=((.045, .018, .013), (.13, .045, .03), (.20, .085, .055)), nass=.0):
    m = mat('ziegel', Roughness=.85, Specular_IOR_Level=.3); n = N(m); co = n('NewGeometry').outputs[0]; z = n('Attribute', attribute_name='zufall').outputs[2]; f = n.rampe(z, (0., c[0]), (.5, c[1]), (1., c[2]), art='LINEAR'); g = n('TexNoise', co, Scale=1.1, Detail=8., Roughness=.7); h = n('TexNoise', co, Scale=7., Detail=8., Roughness=.72); r = n('TexNoise', co, Scale=.12, Detail=5.)
    f = n.misch(n.rampe(h, (.42, (0, 0, 0)), (.75, (.8, .8, .8))), f, tuple(x * .35 for x in c[1])); f = n.misch(n.rampe(g, (.55, (0, 0, 0)), (.80, (.5, .5, .5))), f, (.20, .17, .14)); f = n.misch(n.rampe(r, (.42, (0, 0, 0)), (.65, (.75, .75, .75))), f, (.012, .010, .010)); n.v(f, n.b.inputs['Base Color'])
    b = n('Bump', Strength=.55, Distance=.05); n.v(h, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); n.v(n.rampe(r, (.38, (.9 - .3 * nass,) * 3), (.66, (.55 - .3 * nass,) * 3)), n.b.inputs['Roughness']); return m
def putz(c=(.10, .095, .088), rau=.95):
    m = mat('putz', Roughness=rau, Specular_IOR_Level=.2); n = N(m); co = n('NewGeometry').outputs[0]; a = n('TexNoise', co, Scale=.35, Detail=8., Roughness=.65); h = n('TexNoise', co, Scale=6., Detail=9., Roughness=.75); n.v(n.misch(n.rampe(a, (.30, (0, 0, 0)), (.75, (1, 1, 1))), c, tuple(x * .72 for x in c)), n.b.inputs['Base Color']); b = n('Bump', Strength=.25, Distance=.03); n.v(h, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); return m
def mauer(x0, x1, y, h, m=None, loch=None):       # Ziegelwand (Läuferverband) in der Ebene y, Blick auf -y. loch = (x0, x1, z0, z1)
    m = m or ziegelstoff(); O = []
    for j in range(int(h / .78)):
        for i in range(int((x1 - x0) / 2.5) + 2):
            x = x0 + i * 2.5 + (j % 2) * 1.25; z = .39 + j * .78
            if loch and any(l[0] < x < l[1] and l[2] < z < l[3] for l in loch): continue
            O.append((x, y + zz.normal(0, .035), z))
    viele('mauer', klotz(.1, 2), np.array(O), (2.38, 1.1, .68), m, .012, .004); R_ = [(x0, x1, 0, h)]
    for l in loch or (): R_ = [(x0, l[0], 0, h), (l[1], x1, 0, h), (l[0], l[1], 0, l[2]), (l[0], l[1], l[3], h)]       # Mörtel überall, nur nicht vor dem Fenster
    V = [p for a, b, c, e in R_ for p in ((a, y - .40, c), (b, y - .40, c), (b, y - .40, e), (a, y - .40, e))]; return netz('fuge', V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(R_))], putz((.075, .07, .065)))
def pflaster(x0, x1, y0, y1, nass=1.):       # Kopfsteine, dazwischen steht Wasser
    m = mat('stein', Roughness=.35, Specular_IOR_Level=.5); n = N(m); co = n('NewGeometry').outputs[0]; z = n('Attribute', attribute_name='zufall').outputs[2]; h = n('TexNoise', co, Scale=5., Detail=9., Roughness=.7); g = n('TexNoise', co, Scale=.14, Detail=4.)
    f = n.rampe(z, (0., (.030, .031, .036)), (.5, (.060, .058, .058)), (1., (.095, .088, .080)), art='LINEAR'); f = n.misch(n.rampe(h, (.4, (0, 0, 0)), (.75, (.7, .7, .7))), f, (.018, .018, .020)); n.v(f, n.b.inputs['Base Color']); n.v(n.rampe(n.rechne('ADD', n.rechne('MULTIPLY', g, .7), n.rechne('MULTIPLY', h, .3)), (.40, (.12,) * 3), (.62, (.42,) * 3)), n.b.inputs['Roughness']); b = n('Bump', Strength=.30, Distance=.05); n.v(h, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal'])
    n.b.inputs['Coat Weight'].default_value = .6 * nass; n.b.inputs['Coat Roughness'].default_value = .08; O, Gr = [], []; y = y0; j = 0
    while y < y1:
        x = x0 + (j % 2) * .6
        while x < x1: b_ = zz.uniform(.95, 1.45); O.append((x + b_ / 2, y + zz.normal(0, .04), -.42 + zz.normal(0, .05) - .10 * math.sin(x * .16 + 1) * math.sin(y * .11))); Gr.append((b_ * .93, .98, .95)); x += b_
        y += 1.03; j += 1
    viele('pflaster', klotz(.30, 3), np.array(O), np.array(Gr), m, .012, .035, False)
    w = mat('wasser', Base_Color=(.010, .011, .012, 1), Roughness=.04, Specular_IOR_Level=.6); nn = N(w); r = nn('TexNoise', nn('NewGeometry').outputs[0], Scale=1.3, Detail=3.); b = nn('Bump', Strength=.05, Distance=.05); nn.v(r, b.inputs['Height']); nn.v(b.outputs[0], nn.b.inputs['Normal']); netz('wasser', [(x0, y0, -.075), (x1, y0, -.075), (x1, y1, -.075), (x0, y1, -.075)], [(0, 1, 2, 3)], w)
def quader(p, g, m, r=.03): bpy.ops.mesh.primitive_cube_add(size=1, location=p); o = bpy.context.object; o.scale = g; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m); b = o.modifiers.new('b', 'BEVEL'); b.width = r; b.segments = 2; o.data.shade_smooth(); q = o.modifiers.new('n', 'WEIGHTED_NORMAL'); return o
def rohr(P, r, m, k=12):       # Rohr entlang von Punkten
    c = bpy.data.curves.new('r', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = k // 4; s_ = c.splines.new('POLY'); s_.points.add(len(P) - 1); s_.points.foreach_set('co', np.c_[np.asarray(P, float), np.ones(len(P))].ravel()); o = bpy.data.objects.new('r', c); c.materials.append(m); bpy.context.scene.collection.objects.link(o); return o
def dreh(name, prof, m, k=64, ort=(0, 0, 0)): V = [(r * math.cos(a), r * math.sin(a), z) for r, z in prof for a in np.linspace(0, 2 * math.pi, k, endpoint=False)]; F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(len(prof) - 1) for j in range(k)]; o = netz(name, V, F, m); o.location = ort; return o
def holz(c1=(.055, .026, .012), c2=(.15, .075, .035), rau=.42, lack=.2, achse=0, name='holz'):       # Maserung: große Farbflecken, Jahresringe als feine Linien, Poren. Feines blendet in der Ferne aus
    m = mat(name, Roughness=rau, Coat_Weight=lack, Coat_Roughness=.22); n = N(m); g = n('NewGeometry').outputs[0]; z = n('ObjectInfo').outputs[5]; zu = n('Attribute', attribute_name='zufall').outputs[2]; z = n.rechne('ADD', z, zu); ve = n('VectorMath', g, n('CombineXYZ', n.rechne('MULTIPLY', z, 40.), n.rechne('MULTIPLY', z, 23.), n.rechne('MULTIPLY', z, 11.)), operation='ADD')
    sc = [2.6, 2.6, 2.6]; sc[achse] = .30; sf = [44., 44., 44.]; sf[achse] = 2.6; a = n('TexNoise', n('Mapping', ve, Scale=tuple(sc)), Scale=.8, Detail=3., Roughness=.5, Distortion=.35); f = n('TexNoise', n('Mapping', ve, Scale=tuple(sf)), Scale=1., Detail=2.); d = n('TexNoise', ve, Scale=.35, Detail=5., Roughness=.6)
    ri = n.rechne('ABSOLUTE', n.rechne('SINE', n.rechne('ADD', n.rechne('MULTIPLY', a, 46.), n.rechne('MULTIPLY', f, 1.6)))); nah, na2 = fern(n, .06), fern(n, .024); li = n.rechne('MULTIPLY', n.rampe(ri, (.0, (1, 1, 1)), (.55, (0, 0, 0))), n.rechne('ADD', n.rechne('MULTIPLY', nah, .50), .08)); po = n.rechne('MULTIPLY', n.rampe(f, (.52, (0, 0, 0)), (.74, (1, 1, 1))), n.rechne('ADD', n.rechne('MULTIPLY', na2, .50), .06))
    q = n.misch(n.rampe(a, (.25, (.28, .28, .28)), (.75, (1, 1, 1))), c1, c2); q = n.misch(li, q, tuple(x * .55 for x in c1)); q = n.misch(po, q, tuple(x * .32 for x in c1)); q = n.misch(n.rampe(d, (.50, (0, 0, 0)), (.85, (.42, .42, .42))), q, tuple(x * .5 for x in c1)); n.v(q, n.b.inputs['Base Color'])
    b = n('Bump', Distance=.012); n.v(n.rechne('MULTIPLY', na2, .30), b.inputs['Strength']); n.v(n.rechne('SUBTRACT', 1., po), b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); n.v(n.rampe(d, (.3, (rau * .9,) * 3), (.7, (min(1, rau * 1.25),) * 3)), n.b.inputs['Roughness']); return m
def metall(c=(.55, .54, .52), rau=.25, met=1., name='metall'): m = mat(name, Base_Color=(*c, 1), Metallic=met, Roughness=rau); n = N(m); a = n('TexNoise', n('NewGeometry').outputs[0], Scale=1.6, Detail=3., Roughness=.5); n.v(n.rampe(a, (.35, (rau * .92,) * 3), (.7, (min(1, rau * 1.15),) * 3)), n.b.inputs['Roughness']); return m
def klarglas(name='klarglas', mitte=(.95, 1, .97), rand=(.30, .62, .48), rau=.03):       # dünnes Glas ohne Verzerrung: durchsichtig, am Rand grünlich, spiegelt
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); n = N.__new__(N); n.m, n.t, n.b = m, t, None; lw = n('LayerWeight', Blend=.30); tr = n('BsdfTransparent'); n.v(n.misch(n.rampe(lw.outputs[1], (.55, (0, 0, 0)), (1., (1, 1, 1))), mitte, rand), tr.inputs[0]); gl = n('BsdfGlossy'); gl.inputs['Roughness'].default_value = rau; gl.inputs[0].default_value = (1, 1, 1, 1)
    l2 = n('LayerWeight', Blend=.5); fr = n.rechne('ADD', n.rechne('MULTIPLY', n.rechne('POWER', l2.outputs[1], 4.), .55), .035); mi = n('MixShader'); t.links.new(fr.outputs[0], mi.inputs[0]); t.links.new(tr.outputs[0], mi.inputs[1]); t.links.new(gl.outputs[0], mi.inputs[2]); t.links.new(mi.outputs[0], n('OutputMaterial').inputs[0]); return m
def licht_stoff(name, c, st): m = mat(name, Base_Color=(0, 0, 0, 1), Emission_Color=(*c, 1), Emission_Strength=st); return m, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def nebel(p, gr, farbe=(.5, .65, .9), st=.05, sk=.12, dreh_=(math.pi / 2, 0, 0), rand=.5, name='nebel', form='wolke'):       # Nebelschleier oder Lichtstrahl als durchsichtige Fläche; gibt (Stärke, Versatz)
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); n = N.__new__(N); n.m, n.t, n.b = m, t, None; co = n('TexCoord').outputs[0]; x = n('SeparateXYZ', co); v = n('CombineXYZ', 0., 0., 0.); w = n('Value'); w.outputs[0].default_value = st
    ra = lambda s_, a: n.rampe(n.rechne('SUBTRACT', .5, n.rechne('ABSOLUTE', n.rechne('SUBTRACT', s_, .5))), (0., (0, 0, 0)), (a, (1, 1, 1))); k = n.rechne('MULTIPLY', ra(x.outputs[0], rand), ra(x.outputs[1], rand))
    if form == 'wolke': no = n('TexNoise', n('VectorMath', n('Mapping', n('NewGeometry').outputs[0], Scale=(1, 1, 1.9)), v, operation='ADD'), Scale=sk, Detail=6., Roughness=.58); k = n.rechne('MULTIPLY', k, n.rampe(no, (.38, (0, 0, 0)), (.72, (1, 1, 1))))
    else: k = n.rechne('MULTIPLY', k, n.rampe(x.outputs[1], (.0, (.0,) * 3), (1., (1, 1, 1))))
    e = n('Emission', farbe, n.rechne('MULTIPLY', k, w)); tr = n('BsdfTransparent'); ad = n('AddShader'); t.links.new(e.outputs[0], ad.inputs[0]); t.links.new(tr.outputs[0], ad.inputs[1]); o_ = n('OutputMaterial'); t.links.new(ad.outputs[0], o_.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1, location=p, rotation=dreh_); o = bpy.context.object; o.scale = (*gr, 1); o.data.materials.append(m); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return w.outputs[0], v.inputs, o
def laterne(p, hoehe=30.):       # Gaslaterne; gibt (Glut, Licht)
    e = metall((.03, .034, .036), .45, .8, 'gusseisen'); x, y, _ = p; dreh('mast', [(1.5, 0), (1.5, .5), (1.2, .9), (.95, 2.2), (1.05, 2.5), (.75, 3.0), (.55, 5), (.62, 5.3), (.45, 5.6), (.36, hoehe - 2), (.5, hoehe - 1.8), (.32, hoehe - 1.4), (.30, hoehe)], e, 24, (x, y, 0)); z = hoehe
    dreh('fuss', [(.3, z), (.9, z + .1), (.95, z + .35), (.1, z + .4)], e, 6, (x, y, 0)); dreh('dach', [(1.75, z + 3.9), (1.8, z + 4.05), (1.2, z + 4.7), (.5, z + 5.2), (.45, z + 5.6), (.12, z + 5.7), (.1, z + 6.2), (.0001, z + 6.3)], e, 6, (x, y, 0))
    for i in range(6): a = i * math.pi / 3; rohr([(x + .88 * math.cos(a), y + .88 * math.sin(a), z + .3), (x + 1.62 * math.cos(a), y + 1.62 * math.sin(a), z + 4.)], .06, e)
    gl = mat('scheibe', Base_Color=(1, 1, 1, 1), Roughness=.12, Transmission_Weight=1., IOR=1.1); g = dreh('glas', [(.82, z + .35), (1.52, z + 3.95)], gl, 6, (x, y, 0)); g.visible_shadow = False; m, w = licht_stoff('gluehstrumpf', (1, .62, .26), 60.); dreh('strumpf', [(.0001, z + 1.2), (.24, z + 1.3), (.28, z + 1.9), (.16, z + 2.5), (.0001, z + 2.6)], m, 16, (x, y, 0)); l = bpy.data.lights.new('gas', 'POINT'); l.energy = 9000; l.color = (1, .66, .34); l.shadow_soft_size = .4; o = bpy.data.objects.new('gas', l); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z + 1.9); return w, l
def fenster(x0, x1, z0, z1, y, nx, nz, m, d=.35, tiefe=.5):       # Sprossenfenster
    for i in range(nx + 1): x = x0 + (x1 - x0) * i / nx; quader((x, y, (z0 + z1) / 2), (d * (1.6 if i in (0, nx) else .7), tiefe, z1 - z0 + d), m)
    for j in range(nz + 1): z = z0 + (z1 - z0) * j / nz; quader(((x0 + x1) / 2, y, z), (x1 - x0 + d, tiefe, d * (1.6 if j in (0, nz) else .7)), m)
def dielen(x0, x1, y0, y1, breite=1.8, m=None):       # Holzboden aus einzelnen Brettern
    m = m or holz((.05, .028, .016), (.12, .068, .038), .5, .1, 1, 'diele'); n = N(m); O, Gr = [], []; x = x0
    while x < x1:
        y = y0 - zz.uniform(0, 20)
        while y < y1: l = zz.uniform(18, 32); O.append((x + breite / 2, y + l / 2, -.2 + zz.normal(0, .012))); Gr.append((breite - .05, l - .05, .4)); y += l
        x += breite
    return viele('dielen', klotz(.03, 1), np.array(O), np.array(Gr), m, .004)
def himmel(st, datei='night', dreh_=0.):       # Umgebungslicht aus den mitgelieferten Himmelsbildern (nur für Spiegelungen und Aufhellung)
    import glob; w = bpy.context.scene.world; t = w.node_tree; e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(glob.glob(bpy.utils.resource_path('LOCAL') + '/datafiles/studiolights/world/' + datei + '.exr')[0]); bg = t.nodes['Background']; t.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = st; lp = t.nodes.new('ShaderNodeLightPath'); mi = t.nodes.new('ShaderNodeMath'); mi.operation = 'MULTIPLY'; mi.inputs[1].default_value = st; ab = t.nodes.new('ShaderNodeMath'); ab.operation = 'SUBTRACT'; ab.inputs[0].default_value = 1.; t.links.new(lp.outputs[0], ab.inputs[1]); t.links.new(ab.outputs[0], mi.inputs[0]); t.links.new(mi.outputs[0], bg.inputs[1]); return mi.inputs[1]
