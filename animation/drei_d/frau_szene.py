# Szene zu Beispiel 1. Aufruf: frau_szene.py <Ordner> <Breite> <Proben> <Bildnummern: 0,5,9 oder 0-158/2>   24 Bilder je Sekunde, 6,6 s
from frau import *
FPS, T = 24, 6.6
def rampe(t, a, b): return float(glatt((t - a) / (b - a)))
def kn(t, *p): x, y = zip(*p); i = np.searchsorted(x, t); return y[0] if i == 0 else y[-1] if i == len(x) else y[i - 1] + (y[i] - y[i - 1]) * float(glatt((t - x[i - 1]) / (x[i] - x[i - 1])))
KLICK = 2.6
def raum():
    L = {}; w = mat('wand', Base_Color=(.05, .06, .055, 1), Roughness=.9); bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 26, 8), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(w)
    def leucht(name, farbe, st): m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value = (*farbe, 1); e.inputs[1].default_value = st; t.links.new(e.outputs[0], o.inputs[0]); return m, e.inputs[1]
    fm, L['fenster'] = leucht('fenster', (.10, .20, .42), .5)
    for i in range(3):
        for j in range(4): bpy.ops.mesh.primitive_plane_add(size=1.45, location=(-4.6 + i * 1.6, 25, 7.6 + j * 1.6), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(fm)
    lm, L['birnen'] = leucht('birne', (1, .55, .2), 22.)
    for x, y, z in ((3.4, 15, 9.8), (5.2, 21, 10.2), (1.9, 24, 9.4), (-1.2, 23, 10.9)): bpy.ops.mesh.primitive_uv_sphere_add(radius=.28, location=(x, y, z)); bpy.context.object.data.materials.append(lm)
    gm, L['glaeser'] = leucht('glas', GLUT, 0.); r = np.random.default_rng(3)
    for i in range(26): bpy.ops.mesh.primitive_uv_sphere_add(radius=r.uniform(.07, .2), location=(r.uniform(-4.5, 5), r.uniform(12, 23), r.choice([4.4, 5.6, 6.9]) + r.uniform(-.1, .1))); bpy.context.object.data.materials.append(gm)
    return L
def baue(breite, proben):
    s = szene(breite, breite * 16 // 9, proben); s.render.fps = FPS; F = Frau(); R = raum()
    F.l1 = licht((-3.4, -6.4, 9.2), (0, -.9, 6.7), 300, (1, .80, .56), 1.6); F.l2 = licht((5.5, -4, 7.5), (0, -.8, 6.8), 45, (.45, .62, 1), 3); F.l3 = licht((3.2, 5, 9.2), (0, -.4, 7), 260, (1, .72, .45), 1.6); F.l4 = licht((-4.2, 4.5, 8.6), (0, -.4, 7), 120, (.35, .55, 1), 2.4)
    F.l5 = licht((.25, -3.6, 4.9), (0, -1.2, 6.7), 0, (.10, 1, .52), 1.1); F.k = kamera((0, -9.5, 6.75), (0, -1, 6.4), 88, 2.0); F.R = R; F.s = s; return F
def bild(F, t, datei):
    an = 1 - rampe(t, KLICK, KLICK + .07) + (.0 if t < KLICK else .10 * math.exp(-(t - KLICK) * 14)); du = 1 - an; ge = rampe(t, KLICK + .1, KLICK + 2.0)
    F.l1.data.energy = 300 * an; F.l2.data.energy = 45 * an + 5 * du; F.l3.data.energy = 260 * an + 110 * du; F.l3.data.color = (1, .72, .45) if t < KLICK + .04 else (.28, .55, 1); F.l4.data.energy = 120 * an + 150 * du; F.l5.data.energy = (5 + 13 * ge) * du; F.R['birnen'].default_value = 22 * an; F.R['fenster'].default_value = .5; F.R['glaeser'].default_value = .4 * an + (1.2 + 2.2 * ge) * du
    F.zahnlicht.outputs[0].default_value = 1.1 * an + (1.5 + .9 * ge) * du; F.pinsellicht.default_value = 2.0 * an + 3 * du
    for w in F.werte: w.outputs[0].default_value = 0.3 * an + 15 * ge * du
    # Pinsel: geht über die Zähne, zieht dann weg
    px = kn(t, (0, -.17), (.45, -.06), (.55, -.09), (1.0, .06), (1.1, .03), (1.65, .20)) + .012 * math.sin(t * 17); weg = rampe(t, 1.72, 2.35)
    for x in F.zahn: x[5]['glut'] = float(np.clip((px + (.06 if t > 0 else .06) - x[4]) / .06, 0, 1)) * (1. if x[3] == 'upper' else .8 * rampe(t, .3, 1.7)) * float(np.interp(abs(x[4]), [.24, .36], [1, .42])); x[5].update_tag()
    bl = lambda a: math.exp(-((t - a) / .055) ** 2); blinz = max(bl(1.35), bl(3.25), bl(5.1)); gr = rampe(t, 1.7, 2.4); fr = rampe(t, 3.3, 5.2)
    w = dict(laecheln=.42 + .16 * gr + .12 * fr, breit=.34 + .06 * fr, hoch=.52 + .06 * gr + .05 * fr, zaehne=.62 - .1 * gr, slit=.20 + .16 * fr - .1 * rampe(t, KLICK, KLICK + .2) * (1 - rampe(t, 3.0, 3.6)), brauen=.25 * gr + .22 * rampe(t, KLICK, KLICK + .3), zuL=blinz * .95, zuR=blinz * .95)
    kopf = (kn(t, (0, 3), (1.7, -1), (2.5, -2.5), (4.4, 2.5), (T, 6)), kn(t, (0, 5), (1.6, -5), (2.5, 0), (4.5, 3), (T, -2)) + .5 * math.sin(t * 2.3), kn(t, (0, 0), (1.5, -3), (2.5, 0), (5, 4), (T, 6)) + .5 * math.sin(t * 3.1))
    F.stelle(w, kopf, (-kopf[1] * .9, -kopf[2] * .0 + kn(t, (0, -4), (1.7, -4), (2.1, 0))), .03 * math.sin(t * 1.9))
    m = F.dr(np.array([[px, 6.355, 1.60]]))[0]; aus = np.array([1.9, -1.5, .5]) * weg; F.pinsel.location = B(m + aus); F.pinsel.rotation_euler = (0, .62 + .06 * math.sin(t * 8), -.80 + .1 * math.sin(t * 5))
    z = kn(t, (0, 0), (KLICK, .22), (T, 1)); F.k.data.lens = 88 + 30 * z; F.k.location = (.10 * math.sin(t * .7) - .15 + .3 * z, -9.5, 6.62 - .1 * z); ziel_auf(F.k, (0, -1, 6.10 - .10 * z)); F.k.data.dof.focus_distance = 8.15
    F.s.render.filepath = datei; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    o, b, p, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; F = baue(b, p); os.makedirs(o, exist_ok=True)
    if '-' in n: a, e = n.split('-'); L = range(int(a), int(e.split('/')[0]) + 1, int(e.split('/')[1]) if '/' in e else 1)
    else: L = [int(x) for x in n.split(',')]
    for i in L:
        d = f'{o}/{i:04d}.png'
        if os.path.exists(d) and '-' in n: continue
        t0 = time.time(); F.s.cycles.seed = i; bild(F, i / FPS, d); print('BILD', i, round(time.time() - t0, 1), flush=True)
