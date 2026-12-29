# Der Polizist: gleicher Körperbau, langer dunkelblauer Mantel, Helm, Blendlaterne in der linken Hand. polizist.py rechnet den Stoff nach $LAGER/polizist.pkl; polizist.py schau = schnelle Vorschau
import wer; from wer import *
P_DAUER = 3.75; wer.T_BREMS = 2.71; wer.Z_ENDE = 11.5 + 2 * L_S       # geht zwei Schritte länger als der Mann im Zylinder
def _plan():
    P = {'L': [], 'R': []}
    for k in range(-5, 6): P['L' if k % 2 == 0 else 'R'].append([k * S_, k * S_ + 1.2 * S_, V_ * k * S_ + .6 * L_S])
    P['R'][-1][2] = wer.Z_ENDE + .30; P['R'][-1][1] = 99; P['L'][-1][1] = 4 * S_ + 1.25 * S_; P['L'].append([6 * S_ + .06, 99, wer.Z_ENDE - .45]); return P
wer.PLAN = _plan()
def suchen(t): return kv(t, (-.8, (6, 0)), (.35, (18, 3)), (1.05, (-16, 2)), (1.75, (14, 1)), (2.35, (4, 0)), (2.85, (-34, -7)), (3.75, (-36, -8)))       # wohin er leuchtet: (drehen, nicken); plus = nach links von ihm aus
STAB_L = 1.0       # so lang ist der Griff
def h_polizist(t):
    ph = (t / (2 * S_)) % 1; H = HALT(t); g = 1 - H; wi = -math.cos(2 * math.pi * ph + .35) * g; bo = .10 * math.cos(4 * math.pi * ph) * g; d, n = suchen(t); q = math.radians(d * .55)
    P = dict(wurzel=(.12 * wi, (-.26 + bo) * g - .05 * H, huebe(t), 3.0 * wi), spine05=(1, 0, 0), spine04=(2 + sw(t, 2.7, .5), -2.5 * wi + d * .16, 1.4 * wi), spine02=(3 + sw(t, 2.7, .8), -4.5 * wi + d * .20, -1.5 * wi), neck01=(2 + n * .3, 1.5 * wi + d * .24, 0), head=(2 + n * .7, 1.5 * wi + d * .40, 0))
    s = wi; P['armR'] = dict(ziel=np.array([-2.72, 9.35 + .22 * abs(s) + .1 * H, .55 + 1.05 * s]), pol=(-.6, -.1, -1), finger=np.array([.05, -.95, .22 + .16 * s]), flaeche=np.array([.93, .02, -.12 + .1 * s])); P['faustR'] = {'1': .30, '2': .24, '3': .32, '4': .38, '5': .42}; P['spreizR'] = 2.5
    R = rot((0, 1, 0), d * .62); nk = rot((1, 0, 0), n * 1.2); z = R @ np.array([1.30, 11.55 + .06 * math.sin(4 * math.pi * ph) * g, 3.75]); P['armL'] = dict(ziel=z, pol=(1, -.9, -.5), finger=R @ nk @ np.array([0, .469, .883]), flaeche=R @ nk @ np.array([-1., 0, 0])); P['faustL'] = {'1': (0., 0., 1.29), '2': (.33, .33, 1.23), '3': .69, '4': .72, '5': .69}; P['daumenL'] = (75, 15); P['spreizL'] = 0.; return P
def haltungen_p(): P = lebendig(lambda t: h_polizist(t - VOR), VOR + P_DAUER, exakt=('faustL',)); return [fuesse(p, i / FPS - VOR) for i, p in enumerate(P)]
def griffstelle(k, M):       # Griff der Laterne je Bild: (Mitte, Achse nach oben, nach vorn)
    w = M[k.nr['wrist.L']]; R = w[:, :3]; o = R @ k.kopf('wrist.L') + w[:, 3]; f, p = R @ k.hand['L'][0], R @ k.hand['L'][1]; qx = np.cross(p, f); d = ein(.469 * f + .883 * qx) if False else None
    d = ein(.469 * f + .883 * np.cross(p, f)); v = ein(np.cross(d, p)); v = v if v @ f > 0 else -v; return o + .90 * f + .40 * p, d, v
if __name__ == '__main__':
    k = Koerper(MANN_); P = haltungen_p()
    if len(sys.argv) > 1:
        from PIL import Image; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 4; s.cycles.use_denoising = False; s.render.resolution_x, s.render.resolution_y = 170, 250; s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True; s.world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .37, .4, 1); f_ = [[a for a, _ in q] for q in k.f['body']]; v0, W = k.v[:k.nk], k.W[:k.nk]; o = netz('k', B(v0), f_); st = netz('st', [(0, 0, 0)] * 8, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (0, 3, 7, 4), (1, 2, 6, 5)], None, False); so = bpy.data.lights.new('s', 'SUN'); so.energy = 3; so_ = bpy.data.objects.new('s', so); s.collection.objects.link(so_); so_.rotation_euler = (.8, .2, .6); ca = bpy.data.cameras.new('c'); ca.type = 'ORTHO'; c = bpy.data.objects.new('c', ca); s.collection.objects.link(c); s.camera = c; L = []
        for i in range(int(VOR * FPS), len(P), 11):
            M = k.pose(P[i]); o.data.vertices.foreach_set('co', B(k.beuge(M, v0, W)).ravel()); o.data.update(); m, d, v = griffstelle(k, M); x = np.cross(d, v); K = [m + d * (a * STAB_L / 2) + v * .85 * 0 + x * (b * .07) + v * (e * .07) for a in (-1, 1) for b, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; st.data.vertices.foreach_set('co', B(np.array(K)).ravel()); st.data.update(); z0 = P[i]['wurzel'][2]
            for nah in (0, 1): m_ = Vector(B(m[None])[0]) if nah else Vector((0, -z0, 10.5)); ca.ortho_scale = 5 if nah else 25; c.location = m_ + Vector((-30, -26, 10) if nah else (12, -38, 0)); c.rotation_euler = (m_ - c.location).to_track_quat('-Z', 'Y').to_euler(); s.render.filepath = f"{os.environ['B3D']}/durch/pol.png"; bpy.ops.render.render(write_still=True); L.append(Image.open(s.render.filepath).convert('RGB'))
        g = Image.new('RGB', (170 * (len(L) // 2), 500)); [g.paste(b, (170 * (j // 2), 250 * (j % 2))) for j, b in enumerate(L)]; g.save(f"{os.environ['B3D']}/durch/pol.jpg", quality=88); from greifen import Hand; H = Hand(k, 'L'); M = k.pose(P[40]); m, d, v = griffstelle(k, M); print('Griff in der Hand mm', H.tiefe(M=M, D=[('stab', m - d * .5, m + d * .5, .07)])); sys.exit()
    M, E = simuliere(k, [oberteil(k), rockteil(k)], P, f'{LAGER}/polizist_tmp', vor=30, ruhe=8, sprich=True, reibung=REIB_); n = int(round(VOR * FPS)); pickle.dump((M[n:], [e[n:].astype(np.float32) for e in E]), open(f'{LAGER}/polizist.pkl', 'wb')); print('polizist fertig', flush=True)
