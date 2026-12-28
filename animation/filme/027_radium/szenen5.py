# Kartenflüge für Radium Girls. szenen5.py <Ordner> <Breite> <Proben> <k1|k2>[:Sek,…|:alle]   schreibt auch <Ordner>/<Szene>/punkt.json (Lage von New Jersey im Bild)
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from szenen4 import *
from bpy_extras.object_utils import world_to_camera_view as wcv
from mathutils import Matrix
from PIL import Image; Image.MAX_IMAGE_PIXELS = None
KD = '/home/user/karte'; LAENGE = dict(k1=38, k2=40); NJ = (-74.42, 40.35)
ort = lambda lo, la, r=100.: np.stack([r * np.cos(np.radians(la)) * np.cos(np.radians(lo)), r * np.cos(np.radians(la)) * np.sin(np.radians(lo)), r * np.sin(np.radians(la))], -1)
def achsen(lo, la): a, b = math.radians(lo), math.radians(la); return Vector((-math.sin(a), math.cos(a), 0)), Vector((-math.sin(b) * math.cos(a), -math.sin(b) * math.sin(a), math.cos(b))), Vector((math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b)))
def flicken(name, box, r, m, nx=160, ny=100):
    lo, la = np.meshgrid(np.linspace(box[0], box[1], nx), np.linspace(box[2], box[3], ny)); o = netz(name, ort(lo, la, r).reshape(-1, 3), [[i * nx + j, i * nx + j + 1, (i + 1) * nx + j + 1, (i + 1) * nx + j] for i in range(ny - 1) for j in range(nx - 1)], m); u = o.data.uv_layers.new(); uv = np.stack(np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny)), -1).reshape(-1, 2); idx = np.zeros(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', idx); u.data.foreach_set('uv', uv[idx].astype(np.float32).ravel()); return o
def bildknoten(n, p, farbe=True): t = n('TexImage', n('TexCoord').outputs[2]); t.image = bpy.data.images.load(p); t.extension = 'EXTEND'; t.image.colorspace_settings.name = 'sRGB' if farbe else 'Non-Color'; return t.outputs[0]
def welt(b, p):
    start(b, p, (.0, .0, .0), .25); s = bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[0].default_value = (.30, .36, .46, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = .55; s.view_settings.look = 'AgX - Medium High Contrast'
    for o in ('visible_camera',): setattr(s.world.cycles_visibility, 'camera', False)
    v = Leer(); gm = mat('welt', Roughness=.85, Specular_IOR_Level=.15); n = N(gm); n.v(n.misch(.0, bildknoten(n, f'{KD}/tg/package/example/img/earth-blue-marble.jpg'), (0, 0, 0)), n.b.inputs['Base Color']); flicken('kugel', (-180, 180, -89.9, 89.9), 100., gm, 360, 180)
    if not os.path.exists(f'{KD}/ost_flagge.png'):
        a = np.asarray(Image.open(f'{KD}/ost.png').convert('RGB'), np.float32) / 255; h = len(a); la = np.linspace(45.5, 22, h); st = (np.floor((49.4 - la) / (49.4 - 24.5) * 13) % 2 == 0); g = a.mean(2, keepdims=True); f = np.where(st[:, None, None], np.array([.70, .06, .09]), np.array([.86, .87, .88])); Image.fromarray((np.clip(f * (.62 + 1.6 * g), 0, 1) * 255).astype(np.uint8)).save(f'{KD}/ost_flagge.png')
    v.fl, v.nj = [], []
    for nm, box, r in (('ost', (-98, -56, 22, 45.5), 100.015), ('nj', (-76.4, -72.6, 38.8, 41.9), 100.03)):
        m = mat(nm, Roughness=.85, Specular_IOR_Level=.15); n = N(m); uv = n('SeparateXYZ', n('TexCoord').outputs[2]); rnd = 1.; al = None
        for i in (0, 1):
            for d in (uv.outputs[i], n.rechne('SUBTRACT', 1., uv.outputs[i])): q = n.rampe(d, (.0, (0, 0, 0)), (.07, (1, 1, 1))); al = q if al is None else n.rechne('MULTIPLY', al, q)
        ma = n('SeparateColor', bildknoten(n, f'{KD}/{nm}_maske.png', False)); w1, w2 = n('Value'), n('Value'); v.fl.append(w1); v.nj.append(w2); c = bildknoten(n, f'{KD}/{nm}.png')
        if nm == 'ost': c = n.misch(n.rechne('MULTIPLY', ma.outputs[0], w1), c, bildknoten(n, f'{KD}/ost_flagge.png'))
        c = n.misch(n.rechne('MULTIPLY', n.rechne('MULTIPLY', ma.outputs[1], w2), .30), c, (.10, .95, .50)); n.v(c, n.b.inputs['Base Color']); n.v(al, n.b.inputs['Alpha']); n.b.inputs['Emission Color'].default_value = (*GLUT, 1); n.v(n.rechne('MULTIPLY', n.rechne('MULTIPLY', ma.outputs[2], w2), 2.2), n.b.inputs['Emission Strength']); flicken(nm, box, r, m)
    am = bpy.data.materials.new('luft'); am.use_nodes = True; t = am.node_tree; t.nodes.clear(); lw = t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; rp = t.nodes.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].position = .10; e[0].color = (0, 0, 0, 1); e[1].position = .55; e[1].color = (1, 1, 1, 1); em = t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (.10, .38, 1, 1); em.inputs[1].default_value = 1.5; tr = t.nodes.new('ShaderNodeBsdfTransparent'); mi = t.nodes.new('ShaderNodeMixShader'); au = t.nodes.new('ShaderNodeOutputMaterial'); iv = t.nodes.new('ShaderNodeInvert'); t.links.new(lw.outputs[1], iv.inputs[1]); t.links.new(iv.outputs[0], rp.inputs[0]); t.links.new(rp.outputs[0], mi.inputs[0]); t.links.new(tr.outputs[0], mi.inputs[1]); t.links.new(em.outputs[0], mi.inputs[2]); t.links.new(mi.outputs[0], au.inputs[0])
    lo, la = np.meshgrid(np.linspace(-180, 180, 200), np.linspace(-89.9, 89.9, 100)); lh = netz('luft', ort(lo, la, 102.6).reshape(-1, 3), [[i * 200 + j, (i + 1) * 200 + j, (i + 1) * 200 + j + 1, i * 200 + j + 1] for i in range(99) for j in range(199)], am); lh.visible_shadow = False
    l = bpy.data.lights.new('sonne', 'SUN'); l.energy = 3.4; l.angle = .03; l.color = (1, .95, .88); so = bpy.data.objects.new('sonne', l); s.collection.objects.link(so); E, Nn, U = achsen(*NJ); so.rotation_euler = (E * .75 - Nn * .55 - U * .85).to_track_quat('-Z', 'Y').to_euler(); v.K = kamera((300, 0, 0), (0, 0, 0), 50, 1e4); v.K.data.dof.use_dof = False; v.K.data.clip_start = .01; v.K.data.clip_end = 2000; v.s = s; return v
def blick(K, lo, la, h, nei, dreh=0.): E, Nn, U = achsen(lo, la); a, w = math.radians(nei), math.radians(dreh); Nd = Nn * math.cos(w) + E * math.sin(w); T = U * 100; P_ = T + U * h * math.cos(a) - Nd * h * math.sin(a); v = (T - P_).normalized(); hoch = (Nd * math.cos(a) + U * math.sin(a)).normalized(); r = v.cross(hoch).normalized(); hoch = r.cross(v); K.matrix_world = Matrix(((r.x, hoch.x, -v.x, P_.x), (r.y, hoch.y, -v.y, P_.y), (r.z, hoch.z, -v.z, P_.z), (0, 0, 0, 1)))
def werk(v, g):       # kleines Fabrikmodell, steht auf New Jersey
    G = bpy.data.objects.new('werk', None); bpy.context.scene.collection.objects.link(G); zi = mat('zi', Base_Color=(.30, .085, .05, 1), Roughness=.9); da = mat('da', Base_Color=(.10, .10, .11, 1), Roughness=.7); fe, _ = leucht('fe', (1, .72, .34), 3.); fg, _ = leucht('fg', GLUT, 3.); T = [kasten((0, 0, .45), (2.2, 1.0, .9), zi, .03), kasten((0, 0, .93), (2.3, 1.1, .08), da, .02), rolle((.75, .25, 1.1), .13, 1.9, zi)] + [kasten((-.85 + i * .34, -.505, .28 + j * .36), (.2, .02, .22), fg if (i + j) % 3 == 1 else fe, 0) for i in range(6) for j in range(2)] + kugelnetz(mat('ra', Base_Color=(.75, .76, .8, 1), Roughness=1., Alpha=.55))
    for o in T: o.parent = G
    E, Nn, U = achsen(*NJ); G.matrix_world = Matrix(((E.x, Nn.x, U.x, 0), (E.y, Nn.y, U.y, 0), (E.z, Nn.z, U.z, 0), (0, 0, 0, 1))); G.location = U * 100.03; G.scale = (g,) * 3; return G
def kugelnetz(m): return [o for i in range(5) for o in [_kugel((.75 + i * .16, .25 + i * .05, 2.15 + i * .22), .14 + i * .045, m)]]
def _kugel(p, r, m): bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=r, location=p); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); return o
def punkt(v): q = wcv(v.s, v.K, Vector(tuple(ort(*NJ)))); return [q.x, 1 - q.y]
def k1(b, p):       # aus dem All nach New Jersey
    v = welt(b, p); G = werk(v, .28)
    def f(t):
        u = 1 - (1 - min(1, t / 1.45)) ** 2.4; blick(v.K, lerp_(-92, NJ[0], min(1, u * 1.1)), lerp_(28, NJ[1] - .15, min(1, u * 1.1)), 260 * (4.6 / 260) ** u * (1 - .04 * t), lerp_(4, 46, u ** 2), lerp_(-16, 10, u))
        fl = rampe(t, .05, .35) * (1 - rampe(t, .75, 1.05)); nj = rampe(t, .70, 1.0)
        for w in v.fl: w.outputs[0].default_value = .85 * fl
        for w in v.nj: w.outputs[0].default_value = nj
        q = rampe(t, 1.0, 1.3); q = q * (1 + .25 * math.sin(q * math.pi)); G.scale = (max(1e-4, .28 * q),) * 3; return punkt(v)
    return f
def k2(b, p):       # vom Grab zurück ins All, New Jersey leuchtet weiter
    v = welt(b, p); r = np.random.default_rng(3); fu, fw = leucht('fu', GLUT, 9.); E, Nn, U = achsen(*NJ); L = [_kugel(tuple(ort(NJ[0] + r.normal(0, .16), NJ[1] + r.normal(.15, .28), 100.05)), .022, fu) for _ in range(26)]
    def f(t):
        u = rampe(t, 0, 1.75) ** 1.3; blick(v.K, lerp_(NJ[0], -86, u ** 2), lerp_(NJ[1], 30, u ** 2), 3.6 * (330 / 3.6) ** u, lerp_(44, 2, u), lerp_(8, -10, u)); g = 1 + .25 * math.sin(t * 8)
        for w in v.nj: w.outputs[0].default_value = 1.1 * g
        fw.default_value = 9 * g
        for o in L: o.scale = ((.8 + .5 * g) * (1 + 14 * u),) * 3
        return punkt(v)
    return f
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); L = range(LAENGE[n]) if w in ('', 'alle') else [int(float(x) * 24) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); f = globals()[n](b, p); PU = {}
        for i in L:
            t0 = time.time(); PU[i] = f(i / 24)
            if os.path.exists(f'{o}/{i:04d}.png'): continue
            bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
        json.dump(PU, open(f'{o}/punkt.json', 'w'))
