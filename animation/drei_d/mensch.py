# Menschen in echtem 3D (Blender als Python-Paket). Körper, Gesichtsformen und Skelett: MakeHuman, freigegeben unter CC0. Haut, Augen, Haare, Kleidung sind selbst gebaut.
# Maße in Dezimetern. MakeHuman: y hoch, Gesicht nach +z. Blender: z hoch, Gesicht nach -y.
import bpy, json, os, math, numpy as np
from mathutils import Vector, Matrix
MH = os.environ.get('MAKEHUMAN', '/home/user/makehumancommunity/makehuman/makehuman/data')
B = lambda a: np.stack([a[..., 0], -a[..., 2], a[..., 1]], -1)          # MakeHuman -> Blender

def basis():
    v, uv, f, g = [], [], {}, None
    for l in open(MH + '/3dobjs/base.obj'):
        if l.startswith('v '): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '): uv.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '): g = l.split()[1]
        elif l.startswith('f '): f.setdefault(g, []).append([tuple(int(q) - 1 for q in p.split('/')[:2]) for p in l.split()[1:]])
    return np.array(v), np.array(uv), f
_z = {}
def ziel(name):
    if name not in _z:
        d = np.zeros((19158, 3))
        for l in open(f'{MH}/targets/{name}.target'):
            if l[0] != '#' and l.strip(): i, x, y, z = l.split(); d[int(i)] = float(x), float(y), float(z)
        _z[name] = d
    return _z[name]

def mat(name, **w):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    for k, x in w.items(): b.inputs[k.replace('_', ' ')].default_value = x
    return m
def weite_px(n): return n.rechne('MULTIPLY', n('CameraData').outputs[2], n('Attribute', attribute_type='VIEW_LAYER', attribute_name='pixel').outputs[2])       # Größe eines Bildpunkts an dieser Stelle; kam() setzt scene['pixel']
def fern(n, laenge, ab=3.5, voll=9.): return n.rechne('MULTIPLY', n.rechne('SUBTRACT', n.rechne('DIVIDE', laenge, weite_px(n)), ab), 1 / (voll - ab), clamp=True)       # 1 = Muster gut zu sehen, 0 = zu fein für dieses Bild
class N:       # kurze Schreibweise für Knoten
    def __init__(s, m): s.m = m; s.t = m.node_tree; s.b = s.t.nodes.get('Principled BSDF')
    def __call__(s, typ, *ein, **w):
        n = s.t.nodes.new('ShaderNode' + typ)
        for k, x in w.items():
            if hasattr(n, k): setattr(n, k, x)
            else: n.inputs[k.replace('_', ' ')].default_value = x
        for i, e in enumerate(ein):
            if e is not None: s.v(e, n.inputs[i])
        return n
    def v(s, a, b):
        if isinstance(a, (int, float)): b.default_value = a; return
        if isinstance(a, tuple): b.default_value = a if len(a) != 3 or b.type == 'VECTOR' else (*a, 1); return
        s.t.links.new(a.outputs[0] if hasattr(a, 'outputs') else a, b)
    def rechne(s, op, *e, clamp=False): n = s('Math', *e, operation=op); n.use_clamp = clamp; return n
    def rampe(s, x, *st, art='EASE'):
        n = s('ValToRGB', x); r = n.color_ramp; r.interpolation = art
        while len(r.elements) < len(st): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, st): e.position = p; e.color = (*c, 1) if len(c) == 3 else c
        return n
    def misch(s, f, a, b, art='MIX'):
        n = s.t.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = art; n.clamp_factor = True
        s.v(f, n.inputs[0]); s.v(a, n.inputs[6]); s.v(b, n.inputs[7]); return n.outputs[2]
def netz(name, v, f, m=None, glatt=True, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], [tuple(int(i) for i in q) for q in f]); me.update()
    o = bpy.data.objects.new(name, me); (col or bpy.context.scene.collection).objects.link(o)
    if glatt: me.shade_smooth()
    if m: me.materials.append(m)
    return o
def sub(o, r=1, v=1): x = o.modifiers.new('sub', 'SUBSURF'); x.levels = v; x.render_levels = r; return x

class Mensch:
    def __init__(s, grund, posen):       # grund: {ziel: Stärke}, posen: {Name: {ziel: Stärke}} werden zu Schiebern (Formen)
        v, uv, s.f = basis(); s.uv = uv
        for k, w in grund.items(): v = v + w * ziel(k)
        s.v = v; s.posen = {n: sum(w * ziel(k) for k, w in p.items()) for n, p in posen.items()}
    def teil(s, name, gruppe, m, wahl=None):       # Teil des Körpers als eigenes Netz, mit allen Formen
        f = s.f[gruppe]; q = [[a for a, _ in p] for p in f]; t = [[b for _, b in p] for p in f]
        if wahl: k = [i for i, p in enumerate(q) if wahl(s.v[p].mean(0))]; q = [q[i] for i in k]; t = [t[i] for i in k]
        idx = sorted({i for p in q for i in p}); neu = {a: b for b, a in enumerate(idx)}
        o = netz(name, B(s.v[idx]), [[neu[i] for i in p] for p in q], m); o['idx'] = idx
        u = o.data.uv_layers.new(); u.data.foreach_set('uv', np.concatenate([s.uv[p] for p in t]).ravel())
        s.formen(o, lambda d: d[idx]); return o
    def formen(s, o, wie):
        for n, d in s.posen.items():
            e = wie(d)
            if np.abs(e).max() < 1e-5: continue
            if not o.data.shape_keys: o.shape_key_add(name='Basis')
            k = o.shape_key_add(name=n); k.value = 0; b = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', b); k.data.foreach_set('co', (b.reshape(-1, 3) + B(e)).ravel())
    def gruppe_v(s, g): return sorted({a for p in s.f[g] for a, _ in p})

def setze(objs, form, wert, bild=None):
    for o in objs:
        sk = o.data.shape_keys if hasattr(o.data, 'shape_keys') else None
        if sk and form in sk.key_blocks:
            k = sk.key_blocks[form]; k.value = wert
            if bild is not None: k.keyframe_insert('value', frame=bild)

def auge(c, r, m, name):       # Augapfel mit gewölbter Hornhaut, Blick nach -y
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=48, radius=1); o = bpy.context.object; o.name = name
    a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', a); a = a.reshape(-1, 3); a = np.stack([a[:, 0], -a[:, 2], a[:, 1]], -1)
    w = np.arccos(np.clip(-a[:, 1], -1, 1)); a = a * (1 + .07 * np.clip(1 - (w / .56) ** 2, 0, 1) ** 1.2)[:, None]
    o.data.vertices.foreach_set('co', a.ravel()); o.data.shade_smooth(); o.scale = (r,) * 3; o.location = c; o.data.materials.append(m); return o
def augenhaut(iris=(.10, .20, .26), iris2=(.32, .42, .40), ring=.47, pup=.17):
    m = mat('auge', Roughness=.06, IOR=1.38, Coat_Weight=1., Coat_Roughness=.0); n = N(m); co = n('TexCoord').outputs[3]
    s = n('SeparateXYZ', n('VectorMath', co, operation='NORMALIZE')); w = n.rechne('ARCCOSINE', n.rechne('MULTIPLY', s.outputs[1], -1.))
    win = n.rechne('ARCTAN2', s.outputs[0], s.outputs[2]); cx = n('CombineXYZ', n.rechne('MULTIPLY', win, 5.), n.rechne('MULTIPLY', w, 1.6), 0.)
    fas = n('TexNoise', cx, Scale=5., Detail=5., Roughness=.65); fas2 = n('TexNoise', cx, Scale=1.6, Detail=2.)
    ir = n.misch(n.rampe(fas, (.36, (0, 0, 0)), (.66, (1, 1, 1))), iris, iris2)
    ir = n.misch(n.rampe(n.rechne('DIVIDE', w, ring), (pup / ring, (1, 1, 1)), (.62, (0, 0, 0))), ir, tuple(x * 1.5 + .03 for x in (iris2[0] * 1.2, iris2[1] * .9, iris2[2] * .5)))
    ir = n.misch(n.rampe(n.rechne('DIVIDE', w, ring), (.76, (0, 0, 0)), (1., (1, 1, 1))), ir, (.012, .018, .025))
    ir = n.misch(n.rampe(w, (pup - .012, (1, 1, 1)), (pup + .012, (0, 0, 0))), ir, (.001, .001, .001))
    ader = n('TexNoise', co, Scale=7., Detail=8., Distortion=1.2); weiss = n.misch(n.rampe(ader, (.62, (0, 0, 0)), (.75, (.35, .35, .35))), (.72, .66, .62), (.6, .2, .16))
    n.v(n.misch(n.rampe(w, (ring - .02, (0, 0, 0)), (ring + .035, (1, 1, 1))), ir, weiss), n.b.inputs['Base Color']); return m

def haare(name, straenge, m, dicke=.006, spitze=.25, col=None):       # straenge: (n, p, 3) in Blender-Koordinaten
    n, p, _ = straenge.shape; c = bpy.data.hair_curves.new(name); c.add_curves([p] * n)
    c.points.foreach_set('position', straenge.astype(np.float32).ravel())
    r = c.attributes.new('radius', 'FLOAT', 'POINT'); u = np.linspace(0, 1, p); r.data.foreach_set('value', np.tile(dicke * (1 - (1 - spitze) * u ** 2), n).astype(np.float32))
    c.materials.append(m); o = bpy.data.objects.new(name, c); (col or bpy.context.scene.collection).objects.link(o); return o
def haarfarbe(farbe=(.035, .016, .008), rau=.3):
    m = bpy.data.materials.new('haar'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); a = t.nodes.new('ShaderNodeOutputMaterial'); h = t.nodes.new('ShaderNodeBsdfHairPrincipled')
    h.parametrization = 'COLOR'; h.inputs['Color'].default_value = (*farbe, 1); h.inputs['Roughness'].default_value = rau; h.inputs['Radial Roughness'].default_value = .35
    h.inputs['Random Roughness'].default_value = .2; t.links.new(h.outputs[0], a.inputs[0]); return m
def szene(b=540, h=960, proben=48, hell=(0, 0, 0)):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles'); s = bpy.context.scene
    s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = proben; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = 8; s.cycles_curves.shape = 'RIBBONS'; c.use_light_tree = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 0; c.caustics_reflective = c.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y = b, h; s.render.fps = 30; s.view_settings.view_transform = 'AgX'; s.render.use_persistent_data = True
    w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*hell, 1); s.world = w; return s
def ziel_auf(o, p): o.rotation_euler = (Vector(p) - o.location).to_track_quat('-Z', 'Y').to_euler()
def licht(p, auf, watt, farbe=(1, 1, 1), gr=2, name='L'):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = watt; l.color = farbe; l.size = gr; o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o); o.location = p; ziel_auf(o, auf); return o
def kamera(p, auf, mm=85, blende=None):
    c = bpy.data.cameras.new('K'); c.lens = mm; c.sensor_width = 24; c.sensor_fit = 'HORIZONTAL'; o = bpy.data.objects.new('K', c); s = bpy.context.scene; s.collection.objects.link(o); s.camera = o; o.location = p; ziel_auf(o, auf)
    if blende: c.dof.use_dof = True; c.dof.focus_distance = (Vector(auf) - o.location).length; c.dof.aperture_fstop = blende
    return o
