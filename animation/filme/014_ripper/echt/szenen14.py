# Jack the Ripper, der ganze Film: alle Szenen außer der ersten (die steht in szene.py). szenen14.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle|:halb]   (umgebung.sh vorher laden)
# halb20 = ab Bild 20 nur jedes zweite Bild rechnen, die anderen macht zwischen.py aus der Bewegung (für ruhige Szenen)
import polizist; from polizist import haltungen_p, griffstelle, STAB_L
import wer; PLAN_P = (wer.T_BREMS, wer.Z_ENDE, wer.PLAN); wer.T_BREMS, wer.Z_ENDE = 1.55, 11.5; wer.PLAN = wer.fussplan(); PLAN_M = (wer.T_BREMS, wer.Z_ENDE, wer.PLAN)
from szene import *
def z01(t, a, b): return float(kv(t, (a, 0), (b, 1)))
def nur_in(licht_, obj, alle):       # obj werfen nur in licht_ Schatten und sind sonst unsichtbar
    bc = bpy.data.collections.new('blocker'); licht_.light_linking.blocker_collection = bc
    for o in obj: o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; bc.objects.link(o)
    for li in alle:
        c = bpy.data.collections.new('ohne'); li.light_linking.blocker_collection = c; [c.objects.link(o) for o in obj]
        for co_ in c.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
def ohne_licht(licht_, obj):
    rc = bpy.data.collections.new('ohnemann'); licht_.light_linking.receiver_collection = rc; [rc.objects.link(o) for o in obj]
    for co_ in rc.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
class SchattenHut(Schatten):       # Schatten, der mit der echten Bewegung den Hut zieht und sich verbeugt
    def __init__(s, P, HB): super().__init__(P); s.P = P; s.HB = HB
    def bild(s, i, ort=(0, 0, 0), gr=1., dreh=0.):
        i = int(np.clip(i, 0, len(s.P) - 1)); k = s.k; M = k.pose(s.P[i]); wz = np.array([0, 0, s.P[i]['wurzel'][2]]); R = rot((0, 1, 0), dreh); st = lambda q: B((q - wz) @ R.T * gr + ort)
        for o, p, W in s.T: o.data.vertices.foreach_set('co', st(k.beuge(M, p, W)).astype(np.float32).ravel()); o.data.update()
        A = s.HB[i]
        for o, p, b in s.hut: o.data.vertices.foreach_set('co', st(np.asarray(p) @ A[:, :3].T + A[:, 3]).astype(np.float32).ravel()); o.data.update()
def ripper_bahn():       # Haltungen und Hutbahn des Manns im Zylinder ab Filmbeginn
    k = Koerper(MANN_); P = haltungen(k); n0 = int(round(VOR * FPS)); return P[n0:], hutbahn(k, np.stack([k.pose(x) for x in P]))[n0:]
# ---- 2: London 1888. Fünf Laternen gehen aus, eine nach der anderen (für die fünf Frauen, kein Opfer im Bild)
AUS = (2.55, 2.90, 3.25, 3.60, 3.95)       # wann jede Laterne ausgeht (Sekunden in der Szene)
def lampen(b, p):
    s = bereit(b, p, bel=1.0); gassenort(); L = [laterne((x, y, 0), 17.) for x, y in ((8.0, -3.5), (-9.6, 7), (8.0, 17), (-9.6, 27), (7.6, 37))]; k = kamera((0, -30, 9), (0, 0, 9), 30, 2.8); mond = licht((3, 40, 50), (0, 0, 6), 16000, (.40, .58, 1), 5); vorn = licht((-4, -34, 26), (0, 0, 8), 2600, (.40, .55, 1), 8)
    ne = [nebel((x, y, z), (g, h), c, 0, sk, name=f'l{i}') for i, (x, y, z, g, h, c, sk) in enumerate([(0, 44, 18, 80, 50, (.62, .66, .80), .07), (0, 21, 11, 60, 30, (.80, .66, .52), .10), (0, 11, 8, 50, 22, (.62, .62, .74), .12), (0, -9, 3., 44, 12, (.50, .60, .78), .15)])]
    def f(t):
        an = [1 - weich((t - a) / .22) for a in AUS]; g = sum(an) / 5
        for (w, l), a, y in zip(L, an, (1., 1., 1., 1.2, 1.4)): f_ = a * (1 + .03 * math.sin(t * 9 + y * 40)); w.default_value = 55 * f_ + .02; l.energy = 9500 * y * f_
        for (st_, ve, o), g_, a in zip(ne, (1.0, .55, .34, .22), (1.2, -1.5, 1.8, -2.0)): st_.default_value = g_ * (.20 + .80 * g); ve[0].default_value = a * t * .5
        u = t / 4.8; kam(k, np.array([-.6 + .8 * u, -33 + 5.5 * u, 6.2 + .8 * u]) + wackel(t, .05), (.2 - .2 * u, 10, 13.2), 25, hoch=.02)
    return f
# ---- 3: Der Polizist leuchtet die Gasse ab. Hinter ihm zieht ein Schatten höflich den Hut
def helm(k, m, sil):       # Londoner Polizeihelm: hohe Glocke, schmale Krempe, Stern vorn, Knopf oben
    y0 = k.v[:k.nk, 1].max(); v = k.v[:k.nk]; s = (v[:, 1] > y0 - .75) & (v[:, 1] < y0 - .55); bx, bz = np.abs(v[s, 0]).max() + .09, (v[s, 2].max() - v[s, 2].min()) / 2 + .09; mz = (v[s, 2].max() + v[s, 2].min()) / 2; r = (bx + bz) / 2; R = []; n = 72; w = eul((3, 0, 0)); bau = lambda q, z, a: np.array([q * math.cos(a) * bx / r, z - .10 * abs(math.sin(a)) ** 3 * (q > r * 1.07), q * math.sin(a) * bz / r])
    for prof, mm in (([(r * .98, -.05), (r * 1.0, .0), (r * 1.18, -.12), (r * 1.34, -.24), (r * 1.36, -.20), (r * 1.20, -.02), (r * 1.06, .10), (r * 1.05, .5), (r * 1.01, .95), (r * .90, 1.40), (r * .70, 1.78), (r * .42, 2.02), (r * .16, 2.12), (.001, 2.13)], m), ([(r * 1.07, .12), (r * 1.075, .14), (r * 1.07, .34), (r * 1.055, .36)], m), ([(.001, 2.08), (.15, 2.10), (.17, 2.18), (.10, 2.26), (.13, 2.34), (.09, 2.44), (.001, 2.47)], sil)):
        P = np.array([bau(q, z, a) for q, z in prof for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]) @ w.T + [0, y0 - .72, mz]; F = [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(len(prof) - 1) for j in range(n)]; o = netz('helm', B(P), F, mm); sub(o, 1); R.append((o, P, 'head'))
    P = [np.array([0, .74, 0.])]; N_ = 16
    for i in range(N_): a = 2 * math.pi * i / N_; q = .36 if i % 2 == 0 else .235; P.append(np.array([q * math.sin(a), .74 + q * 1.12 * math.cos(a), 0.]))
    V = []
    for d in (.05, .0):
        for q in P: rr = r * np.interp(q[1], (.1, .5, .95, 1.40), (1.06, 1.05, 1.01, .90)); x = q[0]; V.append(np.array([x, q[1], math.sqrt(max(rr * rr - (x * r / bx) ** 2, .01)) * bz / r + .02 + d + (.05 if q is P[0] else 0)]))
    V = np.array(V) @ w.T + [0, y0 - .72, mz]; F = [(0, 1 + i, 1 + (i + 1) % N_) for i in range(N_)] + [(1 + i, 18 + i, 18 + (i + 1) % N_, 1 + (i + 1) % N_) for i in range(N_)]; o = netz('stern', B(V), F, sil, False); R.append((o, V, 'head')); return R
class Polizist:
    def __init__(s):
        s.M, E = pickle.load(open(f'{LAGER}/polizist.pkl', 'rb')); k = s.k = Koerper(MANN_); a, r = oberteil(k), rockteil(k); n1 = k.kopf('neck01')[1]; y0 = k.kopf('root')[1]; h = lambda v: n1 + (v - 5.39); sil = metall((.62, .62, .60), .28, name='silber'); s.sil = sil
        ma, _ = gewebe('blau', (.008, .017, .052), (.014, .028, .080), faden=110, rau=.88, sheen=.32, dreck=.2); he, _ = gewebe('helmstoff', (.008, .012, .026), (.014, .020, .040), faden=150, rau=.80, sheen=.35, dreck=.1); ho_, _ = gewebe('hose', (.012, .014, .022), (.020, .023, .034), faden=130, rau=.9, sheen=.15, dreck=.3); hm, _ = schattenhaut(k); le = mat('leder', Base_Color=(.012, .009, .008, 1), Roughness=.25, Coat_Weight=.5)
        dz = [(*kragen_rund(k, a, .34, .40), ma, 0, .05, 2), (*auflegen(a, [(0, -.07, -.02, h(5.05)), (1, -.07, -.02, y0 + .7)], .09, 4, 40), he, 0, .02, 1), (*band(a, y0 + 1.15, .40, .10), le, 0, .05, 1)]
        for j in range(7): y_ = 4.75 - j * .60; P, F = auflegen(a, [(0, -.02, .20, h(y_) + .11), (1, -.02, .20, h(y_) - .11)], .13, 9, 9); c = P.mean(0); d = P - c; l = np.maximum(np.abs(d[:, 0]), np.abs(d[:, 1])); rr = np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6); P[:, 0] = c[0] + d[:, 0] * l / rr; P[:, 1] = c[1] + d[:, 1] * l / rr; P[:, 2] += .05 * (1 - (l / .11) ** 4); dz.append((P, F, sil, 0, .03, 1))
        P, F = auflegen(a, [(0, -.24, .24, y0 + 1.15 + .23), (1, -.24, .24, y0 + 1.15 - .23)], .20, 8, 8); dz.append((P, F, sil, 0, .04, 0))       # Koppelschloss
        s.hose = hose(k); haar_ = unter_hut(k, anlegen(k, bob(k, n=1300, pony=False, kurz=True, farbe=(.030, .018, .011)), .10), ZYLINDER, .10); s.D = Darsteller(k, s.M, [(a, E[0], ma, .05), (r, E[1], ma, .05)], dz, [('haut', hand_kopf(k, n1 - .1), hm)], haar_, helm(k, he, sil) + schuhe(k, le), (0, 0, 0), 0.)
        fest_machen(s.D, dz, range(3, 11))
        for o_, p_, W_ in s.D.ha: o_.data.attributes['dunkel'].data.foreach_set('value', np.where((np.abs(p_[:, 0]) < 2.4) & (p_[:, 1] > 8), 1., 0.).astype(np.float32))
        o = netz('hose', B(s.hose.p), s.hose.F, ho_); merke(o, B(s.hose.p)); sub(o, 1); s.ho = o
        # Blendlaterne: Achse z = nach oben, y- = nach vorn
        e = bpy.data.objects.new('blend', None); bpy.context.scene.collection.objects.link(e); bl = metall((.030, .030, .032), .38, .85, 'blech'); me = metall((.55, .40, .18), .3, name='messing'); s.gm, s.gw = licht_stoff('linse', (1, .82, .50), 16.); v = .92; T = [dreh('korb', [(.0001, -.62), (.50, -.62), (.52, -.55), (.45, -.50), (.45, .42), (.50, .46), (.50, .52), (.34, .74), (.30, .74), (.30, .86), (.38, .88), (.36, .98), (.20, 1.12), (.0001, 1.14)], bl, 40, (0, -v, 0)), rohr([(0, 0, -.52), (0, 0, .52)], .132, bl, 16), rohr([(0, 0, .46), (0, -v + .30, .46)], .05, bl), rohr([(0, 0, -.46), (0, -v + .30, -.46)], .05, bl)]
        for pr, m_ in (([(.40, .42), (.40, .60), (.36, .62), (.34, .60), (.34, .42)], me), ([(.0001, .585), (.20, .56), (.34, .50)], s.gm)): o = dreh('linse', pr, m_, 36, (0, 0, 0)); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -v, -.05); T.append(o)
        for o in T: o.parent = e
        s.e, s.T, s.v = e, T, v; s.obj = s.D.obj + [s.ho] + T
    def bild(s, i):
        i = int(round(i)); s.D.bild(i); starr_setzen(s.D); M = s.D.mi; s.ho.data.vertices.foreach_set('co', B(s.k.beuge(M, s.hose.p, s.hose.W)).astype(np.float32).ravel()); s.ho.data.update(); m, d, v = griffstelle(s.k, M); m, d, v = [B(np.array([q]))[0] for q in (m, d, v)]; Y = -v; X = np.cross(Y, d); s.e.matrix_world = Matrix([[*(X[j], Y[j], d[j]), m[j]] for j in range(3)] + [[0, 0, 0, 1]]); s.linse = m + v * (s.v + .75) - d * .05; s.nach = v; return M
def breiter(sch, f, dy=0.):       # die Wand wird schräg gesehen: Schattenfigur entlang der Wand strecken, damit der Zylinder erkennbar bleibt
    L = []
    for o in sch.obj: V = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', V); L.append((o, V.reshape(-1, 3)))
    y = np.concatenate([V[:, 1] for _, V in L]); c = (y.min() + y.max()) / 2
    for o, V in L: V[:, 1] = c + (V[:, 1] - c) * f + dy; o.data.vertices.foreach_set('co', V.ravel()); o.data.update()
def wache(b, p):
    s = bereit(b, p, bel=1.0); gassenort(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'CURVE' and max(q.co[2] for q in o.data.splines[0].points) > 40]; w, l = laterne((-9.4, 22, 0), 18.5); w.default_value = 60; l.energy = 14000; po = Polizist(); P, HB = ripper_bahn(); sch = SchattenHut(P, HB); k = kamera((0, -30, 9), (0, 0, 9), 40, 3.2)
    mond = licht((3, 26, 44), (0, -8, 9), 9000, (.42, .60, 1), 4); kante = licht((-8.5, 0, 20), (0, -14, 11), 1500, (.45, .62, 1), 3); vorn = licht((-11, -31, 19), (0, -12, 11), 3400, (1, .84, .66), 4); wand = spot((-23, -2.0, 9.0), (WR, -5.5, 15.5), 150000, (1, .60, .32), 46, .16, .9); strahl = spot((0, 0, 0), (0, -1, 0), 60000, (1, .84, .55), 26, .10, .55)
    nur_in(wand, sch.obj, (mond, kante, vorn, strahl, bpy.data.objects['gas'])); ohne_licht(wand, po.obj); bl = bpy.data.collections.new('ohnel'); c0 = strahl.light_linking.blocker_collection; [c0.objects.link(o) for o in po.T]
    for co_ in c0.collection_objects: co_.light_linking.link_state = 'EXCLUDE'
    ne = [nebel((x, y, z), (g, h), c, 0, sk, name=f'w{i}') for i, (x, y, z, g, h, c, sk) in enumerate(NEBEL_[:3])]; ke, kv_, ko = nebel((0, 0, 0), (7, 22), (1, .84, .55), .12, .2, rand=.5, name='kegel', form='strahl')
    def f(t):
        i = t * FPS; po.bild(i); z = po.D.mi[po.k.nr['root']][2, 3]; j = float(kv(t, (.9, 2.35), (3.45, 4.15))); sch.bild(j * FPS, (0, 0, 4.0), .97, 78); breiter(sch, 1.9, -1.); strahl.location = tuple(po.linse); ziel_auf(strahl, tuple(po.linse + po.nach * 10)); ge = po.linse + po.nach * 11; ko.location = tuple(ge); a = math.atan2(po.nach[0], -po.nach[1]); ko.hide_render = True
        wand.data.energy = 150000 * float(kv(t, (.55, 0), (1.25, 1)))
        for (st_, ve, o), g_, a_ in zip(ne, (1.25, .75, .42), (1.2, -1.5, 1.8)): st_.default_value = g_; ve[0].default_value = 3 + a_ * t * .5
        zf = -float(po.D.mi[po.k.nr['head']] [2, 3]); u = t / 3.65; hy = float(B(po.k.starr(po.D.mi, 'head', po.k.kopf('head'))[None] if False else np.array([po.k.starr(po.D.mi, 'head', po.k.kopf('head'))]))[0][1]); kam(k, np.array([-6.0 + 1.6 * u, hy - 18.2 + 1.6 * u, 8.6 + .8 * u]) + wackel(t, .05), (2.7 - .5 * u, hy + 3, 13.4 - .2 * u), 26, hoch=.05)
    return f
# ---- 9: Die Gasse ist leer. Nur der Schatten steht noch da, zieht den Hut, verbeugt sich und verschwindet
def leer(b, p):
    s = bereit(b, p, bel=1.0); gassenort(); w, l = laterne((-8.6, 17, 0), 18.5); w.default_value = 60; l.energy = 14000; P, HB = ripper_bahn(); sch = SchattenHut(P, HB); k = kamera((0, -30, 9), (0, 0, 9), 40, 2.4)
    mond = licht((3, 26, 44), (0, -8, 9), 9000, (.42, .60, 1), 4); vorn = licht((-9, -27, 17), (0, -11, 11), 900, (1, .80, .60), 4); wand = spot(WLICHT, (WR, -14.0, 17), 260000, (1, .60, .32), 52, .16, 1.); nur_in(wand, sch.obj, (mond, vorn, bpy.data.objects['gas'])); ne = [nebel((x, y, z), (g, h), c, 0, sk, name=f'e{i}') for i, (x, y, z, g, h, c, sk) in enumerate(NEBEL_[:3])]
    def f(t):
        j = float(kv(t, (0, 2.42), (1.95, 2.70), (2.65, 3.25), (3.40, 3.95), (4.0, 4.06), (4.8, 4.50))); sch.bild(j * FPS, (0, 0, 11.5), 1.10, float(kv(t, (0, 62), (2.4, 62), (3.4, 70)))); u = t / 4.8; wand.data.energy = 260000
        for (st_, ve, o), g_, a_ in zip(ne, (1.25, .75, .42), (1.2, -1.5, 1.8)): st_.default_value = g_; ve[0].default_value = 6 + a_ * t * .5
        kam(k, np.array([-11.5 + 2.2 * u, -29.0 + 2.6 * u, 8.2]) + wackel(t, .04), (6.3 + .5 * u, -13.1, 12.6 + .8 * u), 23.5 + 2 * u, hoch=.06)
    return f
DAU = dict(lampen=4.8, wache=3.52, leer=4.82)
if __name__ == '__main__':
    from szenen_tisch import *; DAU.update(DAU_T)
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    import orte_echt; ZZ0 = orte_echt.zz.bit_generator.state       # Zufall je Szene gleich, sonst legt jeder Rechenhelfer Pflaster und Ziegel anders und der Boden flackert
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle') or w.startswith('halb'); ab_ = int(w[4:] or 0) if w.startswith('halb') else 10 ** 6; n_ = math.ceil(DAU[n] * FPS - 1e-6); L = [i for i in range(n_ + (ab_ < 10 ** 6)) if i <= ab_ or (i - ab_) % 2 == 0] if alle else [int(round(float(x) * FPS)) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png')]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        orte_echt.zz.bit_generator.state = ZZ0; f = globals()[n](b, p)
        for i in L:
            if alle:
                try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            t0 = time.time(); bpy.context.scene.cycles.seed = i + 1; f(i / FPS); bpy.context.scene.render.filepath = f'{o}/{i:04d}.t.png'; bpy.ops.render.render(write_still=True); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
