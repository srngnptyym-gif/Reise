# Der Reporter am Schreibtisch: Federweg, Haltung, Stoff. reporter.py rechnet die Jacke nach $LAGER/reporter.pkl ; reporter.py spricht = der Mann im Zylinder redet mit den Händen -> $LAGER/spricht.pkl ; reporter.py mess = Hände und Körper gegen Tisch
import wer; from wer import *; from papier import schrift_wege
import json; X_ = np.array(json.load(open(HE + '/feder.json'))); T_OBEN = 7.60; T_KANTE = 1.70; BLATT = T_OBEN + .022; RUNTER = -4.1; ZUR = -.45       # Tisch: Oberseite und Kante zum Bauch; Sitz
_f = lambda x: (lambda el, az, ro: (lambda f: (f, rot(f, math.degrees(ro)) @ ein(np.cross(np.cross(f, [0, -1, 0]), f))))(np.array([math.cos(el) * math.sin(az), math.sin(el), math.cos(el) * math.cos(az)])))(*x[:3])
FF, FP = _f(X_); FW = X_[3:6]; F_FAUST = {'1': tuple(X_[8:11]), '2': tuple(X_[11:14]), '3': tuple(X_[14:17]), '4': (X_[17], X_[18], X_[18] * .8), '5': (X_[17] + X_[19], X_[18], X_[18] * .8)}; F_DAUMEN = (X_[6], X_[7])
class Bahn:       # Federweg über das Blatt (Schreiber-Sicht: rechts = -x, oben = +z), mit Absetzen zwischen den Strichen
    def __init__(s, text, breite, mitte, t0, t1, ab=.10):
        s.S = [np.stack([mitte[0] - q[:, 0], np.full(len(q), BLATT), mitte[1] + q[:, 1]], 1) for q in schrift_wege(text, breite)]; L = [np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))] for q in s.S]; ab = min(ab, .35 * (t1 - t0) / max(1, len(L) - 1)); v = (sum(l[-1] for l in L)) / (t1 - t0 - ab * (len(L) - 1)); t = t0; s.L, s.Z = L, []
        for l in L: s.Z.append((t, t + l[-1] / v)); t += l[-1] / v + ab
        s.ende = s.Z[-1][1]
    def an(s, i, u): l = s.L[i] / s.L[i][-1]; return np.array([np.interp(u, l, s.S[i][:, j]) for j in range(3)])
    def anteil(s, i, t): a, b = s.Z[i]; return float(np.clip((t - a) / (b - a), 0, 1))
    def spitze(s, t):
        if t <= s.Z[0][0]: d = s.Z[0][0] - t; return s.an(0, 0) + [0, min(.25, d * .6), 0]
        for i, (a, b) in enumerate(s.Z):
            if t <= b and t >= a: return s.an(i, (t - a) / (b - a))
            if i + 1 < len(s.Z) and b < t < s.Z[i + 1][0]: u = float(weich((t - b) / (s.Z[i + 1][0] - b))); return s.an(i, 1) * (1 - u) + s.an(i + 1, 0) * u + [0, .07 * math.sin(math.pi * u), 0]
        return s.an(len(s.Z) - 1, 1) + [0, min(.25, (t - s.ende) * .6), 0]
    def ruhig(s, t, h=.16): return sum(s.spitze(t + d) for d in np.linspace(-h, h, 9)) / 9       # Weg des Handgelenks: weicher als die Spitze
def schreibarm(b, t, runter=RUNTER, zur=ZUR):       # Handgelenk geht weich mit, die Finger machen den Rest
    sp, ru = b.spitze(t), b.ruhig(t); z = sp * .55 + ru * .45; z[1] = max(BLATT, sp[1] * .8 + BLATT * .2); return dict(ziel=z + FW - [0, runter, zur], pol=(-1, -.12, -.35), finger=FF, flaeche=FP), sp
BLATT_M = (-.30, 4.45); UNTER = Bahn('Jack the Ripper', 1.15, BLATT_M, .15, 3.75)
HOCH_AB = 4.15       # ab hier hebt er die Feder und lehnt sich zurück
def h_reporter(t):       # schreibt, blickt kurz auf, lehnt sich zurück, die Feder in der Hand
    a, _ = schreibarm(UNTER, min(t, HOCH_AB)); q = float(kv(t, (HOCH_AB, 0), (5.05, 1))); s = 1 - q; z = np.array([-2.35, 11.9 + sw(t, 2.9, .05), 3.6]) - [0, RUNTER, ZUR]; zi = np.asarray(a['ziel']) * s + z * q + np.array([-.35, .2, .1]) * math.sin(math.pi * q); f = ein(FF * s + np.array([.38, .72, .58]) * q); p = ein(FP * s + np.array([.80, -.28, -.30]) * q); p = ein(p - f * (p @ f))
    k = kv(t, (0, (19, -4, 0)), (1.9, (20, 3, 1)), (3.9, (19, 2, 0)), (4.7, (3, -2, 0)), (5.6, (0, 8, 3)), (6.6, (2, 14, 6)), (8.2, (1, 12, 5)))
    return dict(wurzel=(0, RUNTER, ZUR, 0), spine05=(4 - 3 * q, 0, 0), spine04=(7 + sw(t, 2.7, .4) - 8 * q, -2 * s, 0), spine02=(8 + sw(t, 2.7, .6) - 9 * q, -3 * s + k[1] * .25, 0), neck01=(k[0] * .5, k[1] * .4, k[2] * .4), head=(k[0] * .5, k[1] * .6, k[2] * .6), armR=dict(ziel=zi, pol=(-1, -.12 - .75 * q, -.35 - .15 * q), finger=f, flaeche=p), faustR=F_FAUST, daumenR=F_DAUMEN, spreizR=0., armL=dict(ziel=np.array([2.05, T_OBEN + .56, 4.05]) - [0, RUNTER, ZUR], pol=(1, -.12, -.35), finger=(-.62, -.06, .78), flaeche=(-.03, -1, -.06)), faustL={'1': .20, '2': -.02, '3': -.03, '4': 0., '5': .04}, daumenL=(-35, 0), spreizL=3.)
R_DAUER = 8.0; REP = lambda: lebendig(h_reporter, R_DAUER, exakt=('armR', 'faustR', 'armL', 'faustL'))
# ---- Der Mann im Zylinder spricht: hört hin, winkt ab, zeigt „geschnappt“ (Hände wie gefesselt), lacht
def h_spricht(t):
    u = lambda *p: kv(t, *p); la = float(u((3.05, 0), (3.25, 1), (3.75, 1), (4.05, 0))); ru = la * math.sin(2 * math.pi * 4.6 * t); fe = float(u((1.95, 0), (2.35, 1), (3.05, 1), (3.35, 0))); ruck = .16 * math.exp(-((t - 2.72) / .07) ** 2) - .12 * math.exp(-((t - 2.90) / .07) ** 2)
    zr = u((0, (-2.3, 10.4, 2.6)), (.55, (-2.30, 13.0, 3.5)), (1.05, (-2.25, 13.15, 3.5)), (1.45, (-3.35, 12.1, 3.7)), (1.80, (-3.15, 11.7, 3.7)), (2.35, (-.93, 11.6, 4.4)), (3.02, (-.93, 11.65, 4.4)), (3.45, (-2.7, 11.6, 4.0)), (4.2, (-3.0, 11.9, 3.7)), (5.4, (-2.75, 10.9, 3.3)))
    fr = u((0, (.2, .2, .95)), (.55, (.12, .97, .22)), (1.05, (.10, .97, .22)), (1.45, (-.50, .42, .75)), (1.80, (-.42, .30, .85)), (2.35, (.05, .05, 1)), (3.02, (.05, .05, 1)), (3.45, (-.35, .30, .88)), (4.2, (-.45, .35, .82)), (5.4, (-.30, .15, .94))); pr = u((0, (.6, -.75, 0)), (.55, (.25, -.20, .95)), (1.05, (.25, -.20, .95)), (1.45, (.10, .88, -.42)), (1.80, (.05, .92, -.35)), (2.35, (.30, -.95, 0)), (3.02, (.30, -.95, 0)), (3.45, (.35, .85, -.25)), (4.2, (.10, .92, -.35)), (5.4, (.30, .85, -.2)))
    zl = u((0, (2.72, 9.5, 1.0)), (1.05, (2.72, 9.6, 1.1)), (1.55, (2.95, 10.6, 3.0)), (1.85, (2.7, 10.8, 3.6)), (2.35, (.93, 11.6, 4.4)), (3.02, (.93, 11.65, 4.4)), (3.45, (2.65, 11.3, 3.9)), (4.2, (2.95, 11.4, 3.6)), (5.4, (2.75, 10.4, 3.0))); fl = u((0, (.0, -.93, .35)), (1.05, (.0, -.90, .40)), (1.55, (.35, .1, .93)), (2.35, (-.05, .05, 1)), (3.02, (-.05, .05, 1)), (3.45, (.35, .28, .88)), (4.2, (.45, .32, .82)), (5.4, (.30, .10, .94))); pl = u((0, (-.95, 0, -.1)), (1.05, (-.95, .1, -.1)), (1.55, (-.35, .85, -.2)), (1.9, (-.5, .3, -.1)), (2.35, (-.30, -.95, 0)), (3.02, (-.30, -.95, 0)), (3.45, (-.35, .85, -.25)), (4.2, (-.10, .92, -.35)), (5.4, (-.30, .85, -.2)))
    zr = zr + [0, ruck * fe + .05 * ru, 0]; zl = zl + [0, ruck * fe + .05 * ru, 0]; zf = float(u((.15, 0), (.55, 1), (1.05, 1), (1.35, 0))); fr_, fl_ = [ein(v) for v in (fr, fl)]
    k = u((0, (4, 6, 0)), (.55, (2, -10, -7)), (1.05, (3, -12, -9)), (1.5, (0, 8, 5)), (2.1, (7, 2, 0)), (2.7, (10, 0, 0)), (3.05, (4, 3, 2)), (3.35, (-11, 5, 4)), (3.75, (-9, 3, 3)), (4.3, (3, 8, 8)), (5.4, (5, 5, 5)))
    ZU = {'1': (.0, .15, .30), **{q: (.45 + .05 * j, .55 + .03 * j, .40) for j, q in enumerate('2345')}}       # locker gekrümmte Hände wie in Handschellen, gemessen: 13 mm Luft Daumen zu Fingern, 24 mm zur anderen Hand
    def faust(s_): zu = lambda q, j: .10 + .04 * j + (.95 * zf if s_ < 0 and q != '2' else 0); return {'1': tuple(.35 * (1 - fe) + np.array(ZU['1']) * fe), **{q: tuple(zu(q, j) * (1 - fe) + np.array(ZU[q]) * fe) for j, q in enumerate('2345')}}
    return dict(wurzel=(.10 * math.sin(t * .9), -.05, 0, -4 + sw(t, 5.1, 1.2)), spine05=(1, 0, 0), spine04=(2 + sw(t, 2.7, .5) - 3 * la + 1.0 * ru, k[1] * .15, 0), spine02=(2 + sw(t, 2.7, .7) - 4 * la + 1.6 * ru, k[1] * .25, k[2] * .2), neck01=(k[0] * .4 + .8 * ru, k[1] * .4, k[2] * .4), head=(k[0] * .6 + 1.2 * ru, k[1] * .6, k[2] * .6), **{'clavicle.L': (0, 0, 4 * la + 2.2 * ru), 'clavicle.R': (0, 0, -4 * la - 2.2 * ru)}, armR=dict(ziel=zr, pol=(-1, -.9, -.4), finger=fr_, flaeche=ein(pr)), armL=dict(ziel=zl, pol=(1, -.9, -.4), finger=fl_, flaeche=ein(pl)), faustR=faust(-1), faustL=faust(1), daumenR=(-25 * (1 - fe) + 18 * fe, 0), daumenL=(-25 * (1 - fe) + 18 * fe, 0), spreizL=5. * (1 - fe), spreizR=5. * (1 - fe) * (1 - zf), beinL=dict(ziel=(1.02, .69, -.10), pol=(.1, 0, 1), fuss=(0, 12, 0)), beinR=dict(ziel=(-1.02, .69, .30), pol=(-.1, 0, 1), fuss=(0, -12, 0)))
SP_DAUER = 5.4; SPR = lambda: lebendig(h_spricht, SP_DAUER)
if __name__ == '__main__':
    k = Koerper(MANN_); was = sys.argv[1] if len(sys.argv) > 1 else 'reporter'
    if was == 'mess':
        P = REP(); HR, HL = Hand(k, 'R'), Hand(k, 'L'); v, W = k.v[:k.nk], k.W[:k.nk]; ar = np.asarray(W[:, [i for b, i in k.nr.items() if b.startswith('lowerarm')]].sum(1)).ravel() > .5; ru_ = np.abs(v[:, 0]) < 1.8; r_ = {}
        for i in range(0, len(P), 6):
            M = k.pose(P[i]); V = k.beuge(M, v, W); ti = lambda q: float((q[(q[:, 2] > T_KANTE)][:, 1].min(initial=99) - T_OBEN) * 100); r_[round(i / FPS, 2)] = (round(ti(HR.punkte(P[i], M)), 1), round(ti(HL.punkte(P[i], M)), 1), round(ti(V[ar]), 1), round(float(V[ru_ & (V[:, 1] > 6.9) & (V[:, 1] < 7.7) & (V[:, 2] < 3)][:, 2].max(initial=-9) - T_KANTE) * 100, 1))
        print('Zeit: (rechte Hand, linke Hand, Unterarme über Tisch in mm; Bauch vor Kante in mm, negativ = frei)'); print(r_); print('linke Hand Teile', HL.tiefe(M=k.pose(P[30]), D=[('ebene', np.array([0, T_OBEN, 0.]), (0, 1, 0))]))
        P = SPR(); H = [Hand(k, q) for q in 'RL']; e = []
        ob = np.where(ru_ & (v[:, 1] > 9) & (v[:, 1] < 15))[0]
        for i in range(0, len(P), 3):
            M = k.pose(P[i]); a, b = H[0].punkte(P[i], M), H[1].punkte(P[i], M); V = k.beuge(M, v[ob], W[ob]); d = lambda p, q: float(np.sqrt(((p[::4, None] - q[None, ::4]) ** 2).sum(2)).min() * 100); e.append((round(i / FPS, 2), round(d(a, b)), round(d(a, V)), round(d(b, V))))
        print('spricht: (Zeit, Hand-Hand, rechts-Rumpf, links-Rumpf in mm)', e); sys.exit()
    if was == 'schau':
        from PIL import Image; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 4; s.cycles.use_denoising = False; s.render.resolution_x, s.render.resolution_y = 170, 230; s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True; s.world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .37, .4, 1); v0, W = k.v[:k.nk], k.W[:k.nk]; o = netz('k', B(v0), [[a for a, _ in q] for q in k.f['body']]); so = bpy.data.lights.new('s', 'SUN'); so.energy = 3; so_ = bpy.data.objects.new('s', so); s.collection.objects.link(so_); so_.rotation_euler = (.8, .2, .4); ca = bpy.data.cameras.new('c'); ca.type = 'ORTHO'; ca.ortho_scale = 11; c = bpy.data.objects.new('c', ca); s.collection.objects.link(c); s.camera = c; ti = quader((0, -T_KANTE - 3.5, T_OBEN - .1), (12, 7, .2), None if False else bpy.data.materials.new('t')); L = []
        for n, P in (('rep', REP()), ('spr', SPR())):
            ti.hide_render = n == 'spr'
            for i in np.linspace(0, len(P) - 1, 9).astype(int): o.data.vertices.foreach_set('co', B(k.beuge(k.pose(P[i]), v0, W)).ravel()); o.data.update(); m = Vector((0, -1, 10 if n == 'rep' else 13)); c.location = m + Vector((10, -36, 12)); c.rotation_euler = (m - c.location).to_track_quat('-Z', 'Y').to_euler(); s.render.filepath = f"{os.environ['B3D']}/durch/rs_t.png"; bpy.ops.render.render(write_still=True); L.append(Image.open(s.render.filepath).convert('RGB'))
        g = Image.new('RGB', (170 * 9, 460)); [g.paste(b, (170 * (j % 9), 230 * (j // 9))) for j, b in enumerate(L)]; g.save(f"{os.environ['B3D']}/durch/rs.jpg", quality=88); sys.exit()
    if was == 'reporter': M, E = simuliere(k, [anzug(k)], REP(), f'{LAGER}/reporter_tmp', vor=30, ruhe=10, sprich=True, hindernis=[tischkasten(T_KANTE, T_OBEN - .6, T_OBEN)])
    else: M, E = simuliere(k, [oberteil(k), rockteil(k)], SPR(), f'{LAGER}/spricht_tmp', vor=30, ruhe=10, sprich=True, reibung=REIB_)
    pickle.dump((M, [e.astype(np.float32) for e in E]), open(f'{LAGER}/{was}.pkl', 'wb')); print(was, 'fertig', flush=True)
