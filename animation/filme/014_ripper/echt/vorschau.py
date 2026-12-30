# Schnelle Vorschau der Bewegung ohne Stoff und Messung, ob Hand, Hut und Körper ineinander stecken. vorschau.py <vorn|seite|mess> [Schritt]
from wer import *; import griff_hut as G, time
from PIL import Image, ImageDraw
k = Koerper(MANN_); P = haltungen(k); M = np.stack([k.pose(p) for p in P]); H = hutbahn(k, M); n0 = int(round(VOR * FPS)); T = np.arange(len(P)) / FPS - VOR; f_ = np.array([[a for a, _ in q] for q in k.f['body']]); v0, W = k.v[:k.nk], k.W[:k.nk]
if sys.argv[1] == 'mess':
    ha = np.unique(np.concatenate([G.H.idx if hasattr(G.H, 'idx') else np.where(W[:, [i for b, i in k.nr.items() if b.endswith('.R') and b.startswith(('finger', 'wrist', 'metacarpal'))]].sum(1) > .5)[0]])); br = np.where((v0[:, 1] > 9) & (v0[:, 1] < 16.2) & (np.abs(v0[:, 0]) < 2.2))[0]; ko = np.where((v0[:, 1] > 15.2) & (np.abs(v0[:, 0]) < 1))[0]; r_ = {}
    for i in range(n0, len(P)):
        A = H[i]; zur = lambda p: (p - A[:, 3]) @ A[:, :3]; V = k.beuge(M[i], v0, W); d = lambda s: round(-100 * float(G.hut(zur(V[s])).min()), 1); r_[round(T[i], 2)] = (d(ha), d(br), d(ko) if T[i] > HUT_AB + .25 else None)
    print('Zeit: tiefste Stelle im Hut in mm (Hand, Rumpf, Kopf)'); print({t: r for t, r in r_.items() if t > 2.2}); lu = max(r[0] for r in r_.values()); print('Hand höchstens', lu, 'Rumpf höchstens', max(r[1] for r in r_.values()))
    w = np.array([m[k.nr['wrist.R']] @ np.append(k.kopf('wrist.R'), 1) for m in M]); g = np.linalg.norm(np.diff(w, axis=0), axis=1) * FPS / 10; print('Handtempo m/s höchstens', g.max().round(2), 'bei', T[g.argmax()].round(2))
    el = [math.degrees(math.acos(np.clip(ein(m[k.nr['wrist.R']] @ np.append(k.kopf('wrist.R'), 1) - m[k.nr['lowerarm01.R']] @ np.append(k.kopf('lowerarm01.R'), 1)) @ (m[k.nr['wrist.R']][:, :3] @ k.hand['R'][0]), -1, 1))) for m in M]; print('Knick im Handgelenk', {round(T[i], 2): round(el[i]) for i in range(n0 + 36, len(P), 4)})
    fu = np.stack([m[k.nr['foot.L']] @ np.append(k.kopf('foot.L'), 1) for m in M]); print('Fuß links z', fu[n0::6, 2].round(2).tolist()); sys.exit()
st = int(sys.argv[2]) if len(sys.argv) > 2 else 5; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 4; s.cycles.use_denoising = False; s.render.resolution_x, s.render.resolution_y = 170, 250; s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True; s.world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .37, .4, 1); s.render.image_settings.file_format = 'PNG'
o = netz('k', B(v0), f_); Z = zylinder(k, None, None); so = bpy.data.lights.new('s', 'SUN'); so.energy = 3; so_ = bpy.data.objects.new('s', so); s.collection.objects.link(so_); so_.rotation_euler = (.8, .2, .6); ca = bpy.data.cameras.new('c'); ca.type = 'ORTHO'; ca.ortho_scale = 25; c = bpy.data.objects.new('c', ca); s.collection.objects.link(c); s.camera = c; L = []; aus = f"{os.environ['B3D']}/durch/vor_{sys.argv[1]}"
for i in range(n0, len(P), st):
    o.data.vertices.foreach_set('co', B(k.beuge(M[i], v0, W)).ravel()); o.data.update()
    for z, p, _ in Z: z.data.vertices.foreach_set('co', B(np.asarray(p) @ H[i][:, :3].T + H[i][:, 3]).ravel()); z.data.update()
    z0 = P[i]['wurzel'][2]; m = Vector((0, -z0, 10.5)); c.location = m + (Vector((0, -40, 0)) if sys.argv[1] == 'vorn' else Vector((-40, 0, 0))); c.rotation_euler = (math.pi / 2, 0, 0 if sys.argv[1] == 'vorn' else -math.pi / 2); s.render.filepath = f'{aus}_{i}.png'; bpy.ops.render.render(write_still=True); b = Image.open(s.render.filepath).convert('RGB'); ImageDraw.Draw(b).text((4, 4), f'{T[i]:.2f}', fill=(0, 0, 0)); L.append(b)
S = 9; g = Image.new('RGB', (170 * S, 250 * ((len(L) + S - 1) // S))); [g.paste(b, (170 * (j % S), 250 * (j // S))) for j, b in enumerate(L)]; g.save(aus + '.jpg', quality=88)
