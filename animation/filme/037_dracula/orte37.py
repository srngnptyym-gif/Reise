# Pferde, Mengen, Zeltinneres, Kartentisch, Tor, Pfahlwald, Halle
from bau37 import *
# ---- Menschen einfrieren (mit Kopfteilen und Umhang)
def frieren(P, name, t=0., dazu=()):       # alle Teile einer Figur in ein Netz; dazu = weitere Dinge (Objekte mit Weltlage)
    P.zeit(t)
    for o in P.obj:
        for q in list(o.modifiers):
            if q.type == 'SUBSURF' or (q.type == 'SOLIDIFY' and not o.name.startswith(('kragen', 'umhang', 'kopfteil'))): o.modifiers.remove(q)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, LI, LS, MI, MA, k = [], [], [], [], [], 0
    for o in (*P.obj, *dazu):
        if o.hide_render or o.type != 'MESH': continue
        e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); M = np.array(o.matrix_world); v = (v @ M[:3, :3].T + M[:3, 3]).astype(np.float32); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); ls = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', ls); mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi)
        V.append(v); LI.append(li + k); k += len(v); LS.append(ls); MI.append(np.clip(mi, 0, max(len(o.data.materials) - 1, 0)) + len(MA)); MA += list(o.data.materials) or [None]; e.to_mesh_clear()
    V, LI, LS, MI = map(np.concatenate, (V, LI, LS, MI)); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(LI)); me.loops.foreach_set('vertex_index', LI); me.polygons.add(len(LS)); me.polygons.foreach_set('loop_start', np.r_[0, np.cumsum(LS)[:-1]].astype(np.int32)); [me.materials.append(m) for m in MA]; me.polygons.foreach_set('material_index', MI.astype(np.int32)); me.update(calc_edges=True); me.shade_smooth(); return me
def weg_damit(P, dazu=()):
    for o in (*P.obj, *dazu): d = o.data; bpy.data.objects.remove(o, do_unlink=True); d is not None and d.users == 0 and isinstance(d, bpy.types.Mesh) and bpy.data.meshes.remove(d)
SPEERARM = {'1': (.5, .6, .5), '2': .95, '3': .95, '4': 1.0, '5': 1.05}
def mit_speer(P, t, x=-2.75, h=12.2, z=1.5): w = P['wurzel']; R = rot((0, 1, 0), w[3]); return am_stab(P, 'R', R @ np.array([x, h, z]) + np.array([w[0], 0, w[2]]), (0, 1, 0), R @ np.array([.3, 0, 1]), R @ np.array([-1, -.5, -.3]))
def hebt(P, q='R', hoch=18.0, aus=2.4, vor=1.6, faust=FAUST):       # Faust (mit Fackel) hoch
    w = P['wurzel']; R = rot((0, 1, 0), w[3]); v = 1 if q == 'L' else -1; return am_stab(P, q, np.array([w[0], 0, w[2]]) + R @ np.array([v * aus, hoch, vor]), R @ ein((.05 * v, 1, .18)), R @ np.array([-.2 * v, 0, 1]), R @ np.array([v, -.4, -.2]))
HALT37 = dict(steht=lambda t: steht(t, kopf=(-2, 8, 0)), steht2=lambda t: steht(t, kopf=(2, -16, 0), ph=2), speer=lambda t: mit_speer(steht(t, kopf=(-3, -6, 0)), t), redet=lambda t: frei(steht(t, kopf=(0, 18, 0)), 'L', 1., (2.9, 12.6, 3.0), (.3, .5, .8), (.1, .6, -.6), OFFEN), fackel=lambda t: hebt(steht(t, kopf=(-4, 10, 0))))
class Volk:       # eingefrorene Soldaten
    def __init__(s, arten=KAFTAN[:5], halt=('steht', 'speer', 'redet'), bau=soldat):
        s.N = {}; s.A = arten; s.H = halt; h_ = glatt('speerholz', (.24, .11, .04), .6)
        for i, a in enumerate(arten):
            for h in halt:
                P = bau(a, HALT37[h], 0); D = []
                if h == 'speer': P.zeit(0); g = handlage(P, 'R')[0]; e = speer(20.); D = list(e.children); e.location = (g[0], -g[2], .1)
                if h == 'fackel': P.zeit(0); e = leer('fa', *fackelstab()); D = list(e.children); in_hand(e, P, 'R')
                s.N[a, h] = frieren(P, f'v_{a}_{h}', 0, D); weg_damit(P, D)
    def stelle(s, a, h, x, y, dreh_=0., gr=1., z=None): return obj('mann37', s.N[a, h], (x, y, float(hoehe37(x, y)) if z is None else z), dreh_, gr)
class Rennt37:       # Laufschleife
    N_ = 10
    def __init__(s, arten=KAFTAN[:4], bau=soldat, fackel=(0, 2)):
        s.N = {}; s.A = arten; s.F = [i in fackel for i in range(len(arten))]
        for i, a in enumerate(arten):
            def h(t, i=i):
                P = laufarme(rennt(t, 0, 0, 0, 0., 0, 8, (-4, 0, 0)), t)
                return hebt(P, 'R', 17.4 + .3 * math.sin(t * 20), 2.2, 2.2) if s.F[i] else P
            P = bau(a, h, .56); e = None
            if s.F[i]: e = leer('fa', *fackelstab())
            for j in range(s.N_):
                t = j * .56 / s.N_; P.zeit(t); D = []
                if e: in_hand(e, P, 'R'); D = list(e.children)
                s.N[a, j] = frieren(P, f'r_{a}_{j}', t, D)
            weg_damit(P, D)
    def neu(s, a): return obj('renner', s.N[a, 0])
    def setze(s, o, a, t, x, y, dreh_=0., ph=0., z=None): o.data = s.N[a, int(((t / .56 + ph) % 1) * s.N_) % s.N_]; o.location = (x, y, float(hoehe37(x, y)) if z is None else z); o.rotation_euler = (0, 0, math.radians(dreh_))
# ---- Pferd aus Formeln: Schnauze nach -y, z hoch, Rücken bei z = 15
def pferdform(ph, gal=1.):       # ph: 0..1 im Galopp; gal 0 = steht
    s_ = lambda a: math.sin(2 * math.pi * (ph + a)); ko = .9 * s_(.15) * gal; he = .55 * s_(.40) * gal; B_ = []
    for x, y, z0, off, lu, ll in ((1.25, -4.9, 11.0, .00, 5.0, 5.4), (-1.25, -4.9, 11.0, .10, 5.0, 5.4), (1.45, 5.0, 11.2, .52, 5.4, 5.3), (-1.45, 5.0, 11.2, .62, 5.4, 5.3)):
        a = math.radians(-44 * s_(off) * gal + (-6 if y < 0 else 8) * (1 - gal)); knie = max(0., math.cos(2 * math.pi * (ph + off))) * gal; b = a + math.radians((95 * knie + 6) * (1 if y < 0 else -.15) + (0 if y < 0 else -38 * knie - 14)); z0 += (-ko * .5 if y < 0 else ko * .5); K = np.array([x, y + math.sin(a) * lu, z0 - math.cos(a) * lu]); F_h = K + np.array([0, math.sin(b) * ll, -math.cos(b) * ll]); B_.append((np.array([x, y, z0]), K, F_h, y < 0))
    def f(P):
        S = P; d = kapsel(P, (0, 4.6, 11.9 + ko), (0, -4.2, 12.1 - ko), 2.75, 2.65, (1, 1, 1)); d = wv(d, ell37(P, (0, 5.4, 12.3 + ko), (2.35, 2.9, 2.75)), .9); d = wv(d, ell37(P, (0, -4.9, 11.7 - ko), (2.1, 2.5, 2.9)), .9); d = wv(d, kapsel(P, (0, -5.6, 13.2 - ko), (0, -9.2, 18.0 - ko + he), 2.0, 1.15, (1.25, 1, 1)), 1.0); d = wv(d, kapsel(P, (0, -9.0, 18.4 - ko + he), (0, -13.0, 14.6 - ko + he * .6), 1.12, .66, (1.25, 1, 1)), .45); d = wv(d, ell37(P, (0, -9.7, 16.9 - ko + he), (.85, 1.25, 1.35)), .4); d = wv(d, ell37(P, (0, -12.9, 14.6 - ko + he * .6), (.72, .85, .80)), .3); d = wv(d, kapsel(np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1), (.62, -10.0, 18.2 - ko + he), (.55, -10.7, 17.7 - ko + he), .30, .24), .15)
        for q in (-1, 1): d = np.minimum(d, kapsel(P, (q * .55, -8.7, 19.1 - ko + he), (q * .82, -8.6, 20.9 - ko + he), .42, .08)); 
        for h, k_, fu, vorn in B_: d = wv(d, kapsel(P, h, k_, 1.35 if vorn else 1.75, .74), .6); d = wv(d, kapsel(P, k_, fu, .70, .46), .25); d = wv(d, kapsel(P, fu + [0, .05, .1], fu + [0, -.45, -.6], .50, .66), .2)
        return d
    return f, ko, he
def ell37(P, c, r): r = np.array(r, float); q = (P - np.array(c)) / r; return (np.linalg.norm(q, axis=-1) - 1) * r.min()
def pferdnetz(ph, farbe='braun', gal=1., h=.36, name='pferd'):
    c = f"{os.environ.get('LAGER', '/tmp')}/pferd37b_{ph:.3f}_{gal}_{h}.npz"
    f, ko, he = pferdform(ph, gal)
    if os.path.exists(c): z = np.load(c); v, t = z['v'], z['f']
    else:
        v, t = netz_aus(f, (-3.9, -15., -1.), (3.9, 13.5, 22.5), h); a, b, d = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; t = t if (a * np.cross(b, d)).sum() > 0 else t[:, ::-1]; os.makedirs(os.path.dirname(c), exist_ok=True); tmp = c + f'.{os.getpid()}.npz'; np.savez(tmp, v=v, f=t); os.replace(tmp, c)
    F_P = dict(braun=(.17, .070, .028), rappe=(.030, .027, .034), schimmel=(.62, .58, .52), fuchs=(.34, .13, .040)); m = glattstoff('fell_' + farbe, F_P[farbe], .55, .2); mm = glattstoff('maehne_' + farbe, (.014, .010, .009) if farbe != 'schimmel' else (.45, .42, .38), .7, .2); o = netz(name, v, t.tolist(), m, True); T = [o]; w = 2 * math.pi * ph
    V, F = [], []; n = 20       # Mähne
    for i in range(n): u = i / (n - 1); y, z = -5.2 - 3.9 * u, 15.2 - ko + 4.5 * u + he * u + (.25 if u > .9 else 0); fl = .5 * math.sin(w + u * 5) * gal; V += [(0, y + .3, z + .55), (.55 + .2 * fl, y + 1.1 + .5 * gal, z - .2 + .3 * fl), (.75 + .4 * fl, y + 2.0 + 1.1 * gal, z - 1.3 + .7 * fl), (-.35, y + .6, z + .1)]
    F = [[i * 4 + a, i * 4 + b, (i + 1) * 4 + b, (i + 1) * 4 + a] for i in range(n - 1) for a, b in ((0, 1), (1, 2), (3, 0))]; q = netz('maehne', V, F, mm, True); x = q.modifiers.new('d', 'SOLIDIFY'); x.thickness = .22; T.append(q)
    L = np.linspace(0, 1, 16); P = np.stack([.5 * L * np.sin(w + L * 3) * gal, 7.9 + (5.5 * gal + 1.2) * L ** .8, 13.6 + ko - (2.2 + 5. * (1 - gal)) * L ** 1.3 + .8 * gal * np.sin(w + L * 4) * L], 1); rr = .32 + .62 * np.sin(np.pi * np.minimum(1, .1 + L * .8)) ** 1.2; rr[-1] = .05; tx = np.gradient(P, axis=0); tx /= np.linalg.norm(tx, axis=1, keepdims=True); a1 = np.cross(tx, [0, 0, 1.]); a1 /= np.linalg.norm(a1, axis=1, keepdims=True) + 1e-9; a2 = np.cross(tx, a1); A = np.linspace(0, 2 * math.pi, 10, False); V = (P[:, None] + rr[:, None, None] * (a1[:, None] * np.cos(A)[None, :, None] * .8 + a2[:, None] * np.sin(A)[None, :, None])).reshape(-1, 3); T.append(netz('schweif', V, [[i * 10 + j, i * 10 + (j + 1) % 10, (i + 1) * 10 + (j + 1) % 10, (i + 1) * 10 + j] for i in range(15) for j in range(10)], mm, True))
    au = glatt('pferdeauge', (.005, .004, .004), .12, 0, 1, .8); hz = ko; [T.append(dreh('pauge', [(.0001, -.20), (.17, -.12), (.22, 0), (.17, .12), (.0001, .20)], au, 12, (v_ * .98, -10.45, 17.95 - ko + he))) for v_ in (-1, 1)]
    sa = glattstoff('sattel', (.10, .045, .02), .6, .1); gz = metall((.95, .62, .18), .35, name='trense'); ni = 16 * 0; [T.append(rohr([(1.12 * r_ * math.sin(a), y_ + .9 * math.cos(a) * r_ * .7, z_ + .9 * math.cos(a) * r_ * .75) for a in np.linspace(0, 2 * math.pi, 21)], .10, gz if i_ else sa, 6)) for i_, (y_, z_, r_) in enumerate(((-12.15, 15.55 - ko + he * .7, .88), (-9.35, 17.7 - ko + he, 1.42)))]; V, F = [], []       # Zaumzeug, Satteldecke
    for i, y in enumerate(np.linspace(-2.6, 2.6, 8)):
        for j, a in enumerate(np.linspace(-1.75, 1.75, 15)): V.append((3.0 * math.sin(a) * .98, y, 12.1 + 2.98 * math.cos(a) - .15))
    T.append(netz('decke', V, [[i * 15 + j, i * 15 + j + 1, (i + 1) * 15 + j + 1, (i + 1) * 15 + j] for i in range(7) for j in range(14)], sa, True)); T.append(rohr([(0, -12.1, 15.9 - ko + he * .6), (.95, -11.0, 16.5 - ko + he), (1.3, -8.2, 15.6 - ko + he), (1.0, -3.6, 15.9), (0, -2.6, 16.1)], .09, sa, 6)); return T, ko
SITZ = 5.35       # so viel höher sitzt der Reiter als er steht
def reitet(t, ph=0., x=0., z=0., dreh=0., vor=14., kopf=(-8, 0, 0), T_=.5, gal=1.):       # Haltung im Sattel (Bühnenachsen), Becken über dem Pferderücken
    c = 2 * math.pi * (t / T_ + ph); hub = .45 * math.sin(c + .8) * gal; P = rumpf(t, vor + 4 * math.sin(c) * gal, 0, 0, kopf); P['ort'] = (x, 0, z, dreh); P['wurzel'] = (x, SITZ + hub, z, dreh); R = rot((0, 1, 0), dreh); o = np.array([x, 0, z])
    for q, v in (('L', 1), ('R', -1)): P['bein' + q] = dict(ziel=(v * 3.15, 7.4 - SITZ - hub * .6, 1.5), pol=(v * .9, .2, 1.), fuss=(8, v * 14, 0)); arm(P, q, o + R @ np.array([v * .55, 16.0 + hub * .5, 3.6]), R @ ein((-.35 * v, -.1, .95)), R @ ein((-.5 * v, -.7, .1)), R @ np.array([v, -.6, -.3]), FAUST, (40, 10), 0.)
    P.update(spreizL=0., spreizR=0.); return P
class Reiterei:       # Reiter mit Fackel in acht Galoppstellungen, oft hingestellt
    N_ = 8
    def __init__(s, arten=('w_braun', 'w_grau', 'w_moos'), pferde=('braun', 'rappe', 'fuchs'), fackel=(0, 1, 2), T_=.5, bau=None):
        s.N, s.K = {}, {}; s.A = arten; s.T = T_
        for i, (a, f) in enumerate(zip(arten, pferde)):
            def h(t): P = reitet(t, 0, T_=T_); return hebt_(P, t)
            def hebt_(P, t): w = P['wurzel']; return am_stab(P, 'R', np.array([-2.3, 17.6 + w[1], 2.0]), ein((-.05, 1, .15)), (.2, 0, 1), (-1, -.4, -.2)) if i in fackel else P
            P = (bau or (lambda a, h, D: Kerl(a, h, D, lambda k: kappe(k, glattstoff('helm_' + a, (.20, .21, .24), .4, .1)), glattstoff('reitmantel_' + a, tuple(c * .55 for c in FARBE[a]), .85, .2), saum_=9.5)))(a, h, T_)
            if P.um: P.um.w = lambda t: (0, 1.5, -8.); P.um.auf = lambda t: 112.; P.um.hang = lambda t: .25
            e = leer('fa', *fackelstab()) if i in fackel else None
            for j in range(s.N_):
                t = j * T_ / s.N_; Q, _ = pferdnetz(j / s.N_, f, h=.36); D = list(Q); P.zeit(t)
                if e: in_hand(e, P, 'R'); D += list(e.children); bpy.context.view_layer.update(); s.K[i, j] = np.array(e.matrix_world @ Vector((0, 0, 3.3)))
                s.N[i, j] = frieren(P, f'reiter_{i}_{j}', t, D); [bpy.data.objects.remove(o) for o in Q]
            weg_damit(P, list(e.children) if e else ())
    def neu(s, i): o = obj('reiter', s.N[i, 0]); o['i'] = i; return o
    def setze(s, o, t, x, y, z=0., dreh_=0., ph=0.): i = o['i']; j = int(((t / s.T + ph) % 1) * s.N_) % s.N_; o.data = s.N[i, j]; o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(dreh_)); bpy.context.view_layer.update() if False else None; w = math.radians(dreh_); p = s.K.get((i, j)); return None if p is None else np.array([x + p[0] * math.cos(w) - p[1] * math.sin(w), y + p[0] * math.sin(w) + p[1] * math.cos(w), z + p[2]])
class Funken:       # viele kleine Flammen als Objektkopien (ohne eigenes Licht)
    def __init__(s, n, gr=1., st=9.): f = Flamme(1., 0., st); s.M = [o.data for o in f.T[:1]]; [setattr(o, 'hide_render', True) for o in f.T]; s.O = [obj('funke', s.M[0], (0, 0, -99), 0, gr) for _ in range(n)]; s.g = gr; [setattr(o, 'visible_shadow', False) for o in s.O]
    def setze(s, i, p, t): o = s.O[i]; o.location = tuple(p); f = 1 + .22 * math.sin(t * 19 + i * 1.7) + .10 * math.sin(t * 31 + i); o.scale = (s.g, s.g, s.g * f); o.rotation_euler = (.2 * math.sin(t * 13 + i), .2 * math.sin(t * 15 + i * 2), i * .7)
# ---- das Zelt von innen: runde Wand, Stützen, Teppiche, Bett, Truhe, Kissen. Wand hinten hat einen Schlitz (Szene schneidet ihn auf)
ZI = dict(r=38., h=27., y=10.)       # Radius, Wandhöhe, Mitte
def zeltraum(nacht=True, schlitz_x=0., teppich=True, c1='nacht', c2='tuerkis', moebel=True, oeffnung=True):       # schlitz bei x = schlitz_x in der hinteren Wand
    r, hw, yc = ZI['r'], ZI['h'], ZI['y']; n = 20; je = 6; k = n * je; c = lambda q: tuple(x * (.9 if nacht else 1.) for x in ZF[q]); m1, m2, mg = (zeltstoff('innen1', c(c1) if c1 != 'nacht' else (.07, .20, .46), 0 if nacht else .34, 26.), zeltstoff('innen2', c(c2) if c2 != 'tuerkis' else (.08, .42, .48), 0 if nacht else .34, 26.), glatt('innengold', (.72, .44, .09), .5, .1)); A = np.linspace(0, 2 * math.pi, k, False); N_ = Netz(); R = {}
    hinten = math.pi / 2 - schlitz_x / r; br = 4.9 / r; aus = [j for j in range(k) if oeffnung and abs((A[j] + math.pi / k - hinten + math.pi) % (2 * math.pi) - math.pi) < br]; w1, w2 = A[min(aus)] if aus else 0, A[max(aus)] + 2 * math.pi / k if aus else 0
    def mantel(prof, art):
        V = [(rr * (1 + .006 * math.cos(n * a)) * math.cos(a), yc + rr * (1 + .006 * math.cos(n * a)) * math.sin(a), z) for rr, z in prof for a in A]; F = {0: [], 1: []}
        for i in range(len(prof) - 1):
            for j in range(k):
                if j in aus and prof[i + 1][1] <= 21.5: continue
                F[(j // je + art) % 2].append([i * k + j, (i + 1) * k + j, (i + 1) * k + (j + 1) % k, i * k + (j + 1) % k])
        N_.dazu(V, F[0], m1); N_.dazu(V, F[1], m2)
    mantel([(r, 0), (r, 10), (r, 21.5), (r, hw)], 0); mantel([(r, hw), (r * .72, hw + 7), (r * .40, hw + 15), (r * .08, hw + 25)], 1)
    for z, h in ((hw - .4, 1.3), (2.0, .5)): 
        V = [(rr * math.cos(a), yc + rr * math.sin(a), z + q) for rr, q in ((r - .15, 0), (r - .22, h)) for a in A]; N_.dazu(V, [[j, k + j, k + (j + 1) % k, (j + 1) % k] for j in range(k) if not (z < 5 and j in aus)], mg)
    [N_.kasten(np.array([(r - .2) * math.cos(w), yc + (r - .2) * math.sin(w), 10.6]), np.array([.7, .5, 21.2]), mg) for w in ((w1 - .045, w2 + .045) if aus else ())]; (aus and N_.kasten(np.array([(r - .2) * math.cos(hinten), yc + (r - .2) * math.sin(hinten), 21.5]), np.array([13.2, .5, .7]), mg)); N_.fertig('zeltraum'); R['schlitz'] = (w1, w2, hinten)
    ho = glatt('stuetze', (.30, .14, .05), .5, .2, .5)
    for a in (35, 145, 215, 325): x, y = (r - 8.5) * math.cos(math.radians(a)), yc + (r - 8.5) * math.sin(math.radians(a)); dreh('stuetze', [(.0001, 0), (.95, 0), (.95, .8), (.55, 1.1), (.50, 34), (.0001, 34)], ho, 20, (x, y, 0)); dreh('ringe', [(.58, 17), (.80, 17.3), (.80, 18.3), (.58, 18.6)], mg, 20, (x, y, 0))
    netz('zeltboden', [(-50, -50, 0), (50, -50, 0), (50, 50, 0), (-50, 50, 0)], [(0, 1, 2, 3)], glatt('zeltboden', (.15, .085, .045), .95, .2, .3))
    if teppich:
        for (x, y, b, l, w, c_) in ((0, 1, 20, 30, 4, (.05, .19, .24)), (-15, 14, 13, 17, 24, (.30, .17, .05)), (15, 13, 13, 17, -20, (.10, .20, .11))):
            e = leer('teppich', quader((0, 0, .10), (b, l, .18), glattstoff('tp%d' % int(x), c_, .95, .3), .05), quader((0, 0, .14), (b - 1.6, l - 1.6, .16), glattstoff('tpr', (.66, .45, .14), .95, .3), .03), quader((0, 0, .17), (b - 2.3, l - 2.3, .15), glattstoff('tpi%d' % int(x), tuple(v * 1.5 for v in c_), .95, .3), .03), *[quader((0, j * (l - 6) / 4, .20), (b * .30, b * .30, .14), glattstoff('tpr', (.66, .45, .14), .95, .3), .02) for j in (-1.5, 0, 1.5)]); e.location = (x, y, 0); e.rotation_euler = (0, 0, math.radians(w))
    if moebel:
        tr = glatt('truhe', (.24, .10, .035), .5, .2, .5); e = leer('truhe', quader((0, 0, 2.2), (7.5, 4.2, 4.4), tr, .15), quader((0, 0, 4.7), (7.9, 4.6, .8), tr, .25), quader((0, -2.2, 3.9), (1.3, .3, 1.5), mg, .08), *[quader((v * 2.9, 0, 2.3), (.5, 4.4, 4.7), mg, .05) for v in (-1, 1)]); e.location = (19., 17., 0); e.rotation_euler = (0, 0, math.radians(-38)); R['truhe'] = e
        for i, (x, y, c_) in enumerate(((-20, 13, (.05, .30, .34)), (-18.5, 9.0, (.62, .36, .07)), (-20.8, 17, (.24, .10, .30)))): o = dreh('polster', [(.0001, .1), (2.2, .2), (2.7, .9), (2.3, 1.7), (.0001, 2.0)], glattstoff('polster%d' % i, c_, .9, .3), 28, (x, y, .2))
        dreh('krugz', [(.0001, 0), (1.0, 0), (1.55, 1.5), (1.35, 2.7), (.55, 3.6), (.50, 4.4), (.75, 4.8), (.0001, 4.7)], mg, 28, (16.2, 15.2, 5.1))
    return R
def schlitzklappen(R, m=None):       # zwei Stoffhälften in der Öffnung; gibt setze(u, tief): u = wie weit offen, z = bis wohin geschnitten (von oben)
    w1, w2, wm = R['schlitz']; r, yc = ZI['r'], ZI['y']; m = m or zeltstoff('innen1', (.07, .20, .46)); n, p = 34, 14; O = []
    for q in (0, 1): V = np.zeros((n * p, 3)) + np.arange(n * p)[:, None] * .001; O.append(netz('klappe', V, [[i * p + j, (i + 1) * p + j, (i + 1) * p + j + 1, i * p + j + 1] for i in range(n - 1) for j in range(p - 1)], m, True))
    for o in O: x = o.modifiers.new('d', 'SOLIDIFY'); x.thickness = .09
    def setze(offen, unten=0., oben=19.5, t=0.):       # offen 0..1; geschnitten ist zwischen oben und unten
        for q, o in enumerate(O):
            V = []; a0 = w1 if q == 0 else w2
            for i in range(n):
                z = 21.6 * i / (n - 1); s_ = np.clip((z - unten) / max(oben - unten, .01), 0, 1); w = (math.sin(math.pi * s_) ** .6 if unten > .3 else (1 - s_ ** 2.2) ** .5) * offen * (unten < z < oben)
                for j in range(p): u = j / (p - 1); am = wm + .012 * math.sin(z * .9) * (1 - w) * 0; a = a0 + (-.035 if q == 0 else .035) * (1 - u) + (am - a0) * u * (1 - .86 * w); nach = (1.6 * math.sin(u * math.pi * .9) + 1.1 * u) * w * (1 + .1 * math.sin(t * 6 + z)); rr = r - .14 + .9 * nach; V.append((rr * math.cos(a), yc + rr * math.sin(a), z))
            o.data.vertices.foreach_set('co', np.array(V, np.float32).ravel()); o.data.update()
    return setze
BETT = dict(x=0., y=-4.5, h=3.6, b=10.5, l=19.)       # Kopfende links? nein: Kopf bei -x; Bett steht quer vor der Kamera
def bett37(x=0., y=0., dreh_=0.):       # niedriges breites Bett mit Kissen; Kopf bei -x
    ho = glatt('bettholz', (.26, .11, .04), .5, .2, .5); mg = glatt('innengold', (.72, .44, .09), .5, .1); la = glattstoff('laken', (.74, .70, .60), .95, .3); e = leer('bett', quader((0, 0, 1.3), (21, 10.8, 1.6), ho, .2), quader((-10.6, 0, 4.0), (1.0, 11.4, 8.0), ho, .3), quader((-10.0, 0, 6.6), (.5, 9.4, .6), mg, .1), quader((0, 0, 2.7), (20, 10.0, 1.6), la, .6), *[quader((v * 9.6, w * 4.9, .5), (1.0, 1.0, 1.2), ho, .2) for v in (-1, 1) for w in (-1, 1)]); e.location = (x, y, 0); e.rotation_euler = (0, 0, math.radians(dreh_))
    for w in (-1, 1): o = dreh('kissenb', [(.0001, -.9), (1.6, -.8), (2.1, 0), (1.6, .8), (.0001, .9)], glattstoff('kissenweiss', (.80, .76, .64), .95, .3), 24, (0, 0, 0)); o.scale = (1.0, 1.05, .75); o.parent = e; o.location = (-7.4, w * 2.3, 4.0)
    return e
class Decke37:       # Bettdecke als Höhenfläche: auf(t) = wie weit sich jemand darunter aufgerichtet hat (0 liegt, 1 sitzt)
    def __init__(s, x=0., y=0., m=None, dreh_=0.): s.nx, s.ny = 120, 84; s.x, s.y = x, y; s.w = math.radians(dreh_); s.o = netz('decke37', np.zeros((s.nx * s.ny, 3)) + np.arange(s.nx * s.ny)[:, None] * .001, [[i * s.ny + j, (i + 1) * s.ny + j, (i + 1) * s.ny + j + 1, i * s.ny + j + 1] for i in range(s.nx - 1) for j in range(s.ny - 1)], m or glattstoff('decke37', (.14, .30, .36), .95, .4), True); q = s.o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .18; q.offset = 1
    def setze(s, u, kante=None, hoch=8.0, t=0.):       # u 0..1 aufgerichtet; kante: wo die Decke oben aufhört (x), None = über den Kopf gezogen
        X = np.linspace(-7.5 if kante is None else kante, 9.8, s.nx); Y = np.linspace(-6.6, 6.6, s.ny); GX, GY = np.meshgrid(X, Y, indexing='ij'); koerp = 1.9 * np.exp(-(GY / 2.3) ** 4) * (1 / (1 + np.exp(-(GX + 7.) * 2)) if kante is None else 1); bein = 1.25 * np.exp(-(GY / 2.1) ** 4); liegt = np.where(GX < 0, koerp, bein + (koerp - bein) * np.exp(-(GX / 2.5) ** 2)); rx = -4.2; kn = .25 * np.sin(t * 5); sitz = hoch * (.70 * np.exp(-(np.abs(GX - rx) / (1.75 + .5 * (GX > rx))) ** 3.2 - (np.abs(GY) / 2.55) ** 4) + .34 * np.exp(-(np.abs(GX - rx - .25) / 1.12) ** 3 - (np.abs(GY - kn) / 1.08) ** 3)) + 1.0 * np.exp(-((GX - rx) / 3.6) ** 2 - (GY / 3.6) ** 2); Z = liegt * (1 - .5 * u) + np.maximum(sitz * u, bein * u * (GX > rx)); Z = np.maximum(Z, liegt * (1 - u)); fa = .10 * np.sin(GX * 2.1 + GY * 1.1) + .08 * np.sin(GX * 1.1 - GY * 2.7 + 1) + .10 * np.sin(GY * 3.3 + GX * .6) * (Z > 1.5); ueber = np.clip(np.abs(GY) - 5.0, 0, 9); Z = 3.62 + Z + fa - 1.9 * ueber ** 1.15; Z = np.maximum(Z, .5); ca, sa = math.cos(s.w), math.sin(s.w); V = np.stack([s.x + GX * ca - GY * sa, s.y + GX * sa + GY * ca, Z], -1).reshape(-1, 3); s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update()
class Gestalt:       # jemand sitzt ganz unter der Decke: Kopf und Schultern zeichnen sich ab. setze(w): 0 liegt, 1 sitzt aufrecht
    PR = ((0, .02, .02), (.12, .60, .60), (.45, 1.02, 1.02), (1.05, 1.26, 1.26), (1.7, 1.24, 1.26), (2.2, 1.18, 1.18), (2.6, 1.50, 1.24), (3.05, 2.20, 1.42), (3.6, 2.72, 1.60), (4.4, 2.95, 1.80), (5.6, 3.10, 2.05), (7.0, 3.45, 2.55), (8.6, 4.3, 3.6))
    def __init__(s, x, y, z=3.7, m=None, dreh_=0.):       # Hüfte bei (x, y, z), legt sich nach +x (Kopfkissen)
        P = np.array(s.PR); s.h = np.linspace(0, 8.6, 60); s.a = np.linspace(0, 2 * math.pi, 96, False); s.ry, s.rx = (PchipInterpolator(P[:, 0], P[:, i])(s.h) for i in (1, 2)); s.p = np.array([x, y, z]); s.o = netz('gestalt', np.zeros((60 * 96, 3)) + np.arange(60 * 96)[:, None] * .001, [[i * 96 + j, i * 96 + (j + 1) % 96, (i + 1) * 96 + (j + 1) % 96, (i + 1) * 96 + j] for i in range(59) for j in range(96)], m or glattstoff('decke37', (.14, .30, .36), .95, .4), True)
    def setze(s, w=1., t=0., zitter=0., duck=0., dreh_=0.):
        H, A = np.meshgrid(s.h, s.a, indexing='ij'); f = np.clip((H - 2.2) / 3, 0, 1); r = 1 + f * (.055 * np.sin(A * 7 + H * .5) + .035 * np.sin(A * 12 - H * .8 + 1)) + .012 * np.sin(A * 5 + H * 3); d = math.radians(dreh_); r = r * (1 - (1 - w) * .62 * np.clip((H - 2.4) / 2, 0, 1)); ca, sa = np.cos(A), np.sin(A); X, Y = s.rx[:, None] * ca * r, s.ry[:, None] * sa * r; X, Y = X * math.cos(d) - Y * math.sin(d), X * math.sin(d) + Y * math.cos(d); Z = (8.6 - H) * (1 - .10 * duck); X = X - .9 * duck * np.clip(Z / 8.6, 0, 1) ** 1.5 * -1 + zitter * .06 * np.sin(t * 47) * (Z / 8.6); b_ = (1 - w) * math.radians(83); V = np.stack([s.p[0] + X * math.cos(b_) + Z * math.sin(b_), s.p[1] + Y + zitter * .05 * np.sin(t * 53) * (Z / 8.6), s.p[2] - X * math.sin(b_) + Z * math.cos(b_)], -1); s.o.data.vertices.foreach_set('co', V.reshape(-1, 3).astype(np.float32).ravel()); s.o.data.update()
# ---- Schleifen: eine Bewegung in n eingefrorenen Stellungen
class Schleife:
    def __init__(s, arten, h, T_, bau=None, n=10, ding=None): 
        s.N, s.T, s.n, s.A = {}, T_, n, arten
        for i, a in enumerate(arten):
            P = (bau or soldat)(a, lambda t, i=i: h(t, i), T_); e = ding(i) if ding else None
            for j in range(n):
                t = j * T_ / n; P.zeit(t); D = []
                if e: g = handlage(P)[0]; e.location = (g[0], -g[2], .1 + .4 * abs(math.sin(2 * math.pi * j / n))); D = list(e.children)
                s.N[a, j] = frieren(P, f's_{a}_{j}', t, D)
            weg_damit(P, D)
    def neu(s, a): return obj('geher', s.N[a, 0])
    def setze(s, o, a, t, x, y, dreh_=0., ph=0., z=None): o.data = s.N[a, int(((t / s.T + ph) % 1) * s.n) % s.n]; o.location = (x, y, float(hoehe37(x, y)) if z is None else z); o.rotation_euler = (0, 0, math.radians(dreh_))
# ---- Kartentisch: Land mit Hügeln, goldene Stadt am Meer, kleine dunkle Burg mit rotem Dach
TI = dict(z=9.2, b=27., t=19.)
def kartentisch():
    z = TI['z']; ho = glatt('ktisch', (.24, .10, .035), .5, .2, .5); mg = glatt('innengold', (.72, .44, .09), .5, .1); quader((0, 0, z - 1.0), (TI['b'] + 1.6, TI['t'] + 1.6, 1.0), ho, .2); [quader((v * 11, w * 7, (z - 1.5) / 2), (1.4, 1.4, z - 1.5), ho, .2) for v in (-1, 1) for w in (-1, 1)]; [quader(c, g, mg, .1) for c, g in (((0, -TI['t'] / 2 - .4, z - .2), (TI['b'] + 1.6, .8, 1.2)), ((0, TI['t'] / 2 + .4, z - .2), (TI['b'] + 1.6, .8, 1.2)), ((-TI['b'] / 2 - .4, 0, z - .2), (.8, TI['t'], 1.2)), ((TI['b'] / 2 + .4, 0, z - .2), (.8, TI['t'], 1.2)))]
    g = 110; X, Y = np.meshgrid(np.linspace(-TI['b'] / 2, TI['b'] / 2, g), np.linspace(-TI['t'] / 2, TI['t'] / 2, 80)); k = land37(X, Y); Z = np.where(k > 0, .25 + .5 * np.clip(k, 0, 1) + berg37(X, Y), -.15); m = mat('landkarte', Roughness=.9); n = N(m); zz = n('SeparateXYZ', n('TexCoord').outputs[3]).outputs[2]; q = n.rampe(n.rechne('SUBTRACT', zz, z - .3), (.0, (.035, .22, .36)), (.20, (.035, .22, .36)), (.30, (.66, .56, .32)), (.50, (.24, .36, .10)), (.95, (.38, .30, .15)), art='LINEAR'); n.v(q, n.b.inputs['Base Color']); netz('land', np.stack([X, Y, Z + z - .3], -1).reshape(-1, 3), [[j * g + i, j * g + i + 1, (j + 1) * g + i + 1, (j + 1) * g + i] for j in range(79) for i in range(g - 1)], m, True)
land37 = lambda X, Y: np.minimum(1.2, .9 * (-(X - 10.2 + 1.2 * np.sin(Y * .7) + .09 * (Y - 2) ** 2 * (Y > 2)) * .5)); berg37 = lambda X, Y: 1.9 * np.exp(-((X + 8) ** 2 / 14 + (Y - 5.5) ** 2 / 2.4)) * (1 + .4 * np.sin(X * 2.2)) + .7 * np.exp(-((X + 11.5) ** 2 / 2 + (Y + 1) ** 2 / 20))
STADT, BURG = np.array([4.4, 4.6]), np.array([-6.6, -2.6])
def kleinstadt(p, gold=True, z=None):       # Konstantinopel als goldenes Modell: Mauerring, Türme, große Kuppel
    z = TI['z'] + .55 if z is None else z; m = metall((.95, .62, .18), .32, name='stadtgold'); T = []; 
    for a in np.linspace(0, 2 * math.pi, 10, False): x, y = 2.5 * math.cos(a), 1.9 * math.sin(a); T.append(dreh('turm', [(.0001, 0), (.36, 0), (.36, 1.3), (.44, 1.35), (.44, 1.6), (.0001, 1.6)], m, 12, (x, y, 0))); b = a + 2 * math.pi / 10; x2, y2 = 2.5 * math.cos(b), 1.9 * math.sin(b); o = quader((0, 0, .5), (math.hypot(x2 - x, y2 - y), .22, 1.0), m, .03); o.location = ((x + x2) / 2, (y + y2) / 2, .5); o.rotation_euler = (0, 0, math.atan2(y2 - y, x2 - x)); T.append(o)
    T += [quader((0, .1, .8), (1.7, 1.4, 1.6), m, .06), dreh('kuppel', [(.80, 1.6), (.76, 1.95), (.55, 2.3), (.25, 2.48), (.0001, 2.52)], m, 24, (0, .1, 0)), quader((-1.3, -.3, .5), (.7, .7, 1.0), m, .05), quader((1.3, -.2, .45), (.7, .8, .9), m, .05)]; e = leer('stadt', *T); e.location = (*p, z); return e
def kleinburg(p, z=None):       # Draculas Burg: dunkel, spitze rote Dächer
    z = TI['z'] + .55 if z is None else z; s_ = glatt('burgstein', (.13, .12, .15), .8, .15, .8); r = lack('burgrot', ROTM, .45, .12); T = [quader((0, 0, .8), (2.2, 1.6, 1.6), s_, .05)]
    for x, y, h, b in ((-1.2, -.8, 2.6, .45), (1.2, -.8, 2.2, .42), (-1.1, .9, 2.0, .40), (1.1, .9, 3.2, .50)): T += [dreh('bt', [(.0001, 0), (b, 0), (b, h), (.0001, h)], s_, 16, (x, y, 0)), dreh('bd', [(b * 1.25, h - .02), (b * .6, h + .7), (.0001, h + 1.6)], r, 16, (x, y, 0))]
    e = leer('burg', *T); e.location = (*p, z); return e
def figurstein(gr=1., koenig=False, farbe=(.90, .58, .16), name='stein'):       # Spielfigur: Soldat oder Sultan (mit Turban)
    m = metall(farbe, .30, name='steingold') if koenig else glatt('steinbein' + str(farbe)[:5], farbe, .45, .06); pr = [(.0001, 0), (.62, 0), (.66, .12), (.60, .30), (.40, .42), (.30, .62), (.24, 1.25), (.36, 1.42), (.24, 1.55), (.0001, 1.56)] if not koenig else [(.0001, 0), (.80, 0), (.86, .15), (.78, .38), (.52, .55), (.40, .85), (.32, 2.1), (.52, 2.35), (.34, 2.55), (.0001, 2.56)]; T = [dreh(name, pr, m, 28, (0, 0, 0)), dreh('kugel', [(.0001, 1.5), (.24, 1.55), (.34, 1.82), (.24, 2.08), (.0001, 2.14)] if not koenig else [(.0001, 2.5), (.30, 2.55), (.42, 2.85), (.34, 3.05), (.62, 3.10), (.74, 3.35), (.62, 3.62), (.30, 3.80), (.10, 4.0), (.0001, 4.15)], m, 28, (0, 0, 0))]; e = leer(name, *T); e.scale = (gr,) * 3; return e
# ---- Stadttor: Mauer, zwei runde Türme mit Spitzdach, offene Flügel
def stadttor(Z, y=46.):
    M = dict(mauer=glatt('tmauer', (.50, .42, .32), .9, .16, .12), mauer2=glatt('tmauer2', (.38, .31, .24), .9, .16, .2), dach=glatt('tdach', (.10, .17, .22), .8, .2, .4), dach2=glatt('tdach2', (.13, .21, .27), .8, .2, .4), putz=glatt('tputz', (.74, .60, .38), .9, .10, .15), fach=glatt('fachwerk', FACH, .75, .3), dunkel=glatt('dunkel33', (.035, .030, .035), .8), holz=glatt('tholz', (.20, .085, .03), .6, .25, .4)); B_ = Bau(); B_.lage(0, y, 0); w, h = 9., 21.
    for q in (-1, 1):
        B_.box('mauer', (q * (w + 55), -4, 16), (110, 8, 32)); [B_.box('mauer2', (q * (w + 3 + i * 6.), -1.0, 33.4), (3.4, 2.2, 3.6)) for i in range(18)]; B_.box('mauer2', (q * (w + 55), .25, 30.8), (110, 1.0, 1.0)); B_.box('mauer2', (q * (w + .2), .3, h / 2), (1.8, 1.4, h))
    B_.box('mauer', (0, -4, (h + 40) / 2), (2 * w + 2, 8, 40 - h)); [B_.box('mauer2', (x, -1, 41.4), (3.2, 2.2, 3.4)) for x in (-8, -2.7, 2.7, 8)]; B_.box('mauer2', (0, .35, h + .4), (2 * w + 3, 1.5, 1.7)); O = B_.fertig(M, .14)
    for q in (-1, 1): x = q * 19.; dreh('rundturm', [(9.4, 0), (8.6, 3), (8.3, 44), (9.3, 46), (9.3, 50), (.0001, 50)], M['mauer'], 40, (x, y + 1, 0)); dreh('turmdach', [(10.6, 49.5), (7.5, 57), (4, 66), (.0001, 78)], M['dach'], 40, (x, y + 1, 0)); [quader((x + 8.45 * math.sin(a), y + 1 - 8.45 * math.cos(a), z), (1.3 if abs(a) < .3 else .8, .8, 4.2), M['dunkel'], .1) for a, z in ((0, 20), (0, 36))]
    F = []
    for q in (-1, 1):       # Torflügel, Drehpunkt außen
        T = [quader((-q * (w - .2) / 2, 0, h / 2), (w - .3, .9, h - .3), M['holz'], .1)] + [quader((-q * (w - .2) / 2, -.55, z), (w - 1.0, .35, 1.3), M['fach'], .08) for z in (3.5, 10.5, 17.5)] + [quader((-q * (.8 + 2.4 * i), -.5, h / 2), (.3, .25, h - 1.), M['fach'], .03) for i in range(4)]; e = leer('torfluegel', *T); e.location = (q * w, y - 1.2, 0); F.append((e, q))
    return F, M
def gassehinten(M, y=60.):       # leere Häuserzeile hinter dem Tor
    B_ = Bau(); K = dict(HAUS); M2 = hausstoffe({k: tuple(x * .9 for x in c) for k, c in K.items()})
    for i, (x, grad, yy, c, l) in enumerate(((-26, 62, y + 34, 'creme', 'gruen'), (26, -62, y + 38, 'petrol', 'braun'), (-16, 30, y + 84, 'ocker', 'blau'), (20, -24, y + 96, 'lachs', 'petrol'))): haus(B_, x, yy, grad, 32, c, l + '_l', 1, giebel=True, saat=i + 2, licht=0.)
    B_.fertig(M2)
# ---- Wald aus Pfählen: nur leere, spitze Stämme im Nebel
def pfahlwald(n=900, saat=4, gasse=7., y0=14., y1=420., frei=()):
    r = np.random.default_rng(saat); mo = [glatt('pfahl%d' % i, c, .85, .25, .5) for i, c in enumerate(((.20, .125, .075), (.26, .165, .10), (.15, .10, .07)))]; L = []
    for i in range(6): h = 34 + 5 * i % 17; kn = r.uniform(-.5, .5, 2); o = dreh('pfahl', [(.95, -1), (.85, h * .3), (.72, h * .75), (.62, h - 3.2), (.0001, h + .6)], mo[i % 3], 14, (0, 0, 0)); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); u = np.clip(v[:, 2] / h, 0, 1); v[:, 0] += kn[0] * np.sin(u * 3); v[:, 1] += kn[1] * np.sin(u * 3); o.data.vertices.foreach_set('co', v.ravel()); L.append(o.data); bpy.data.objects.remove(o)
    k = v = 0; P = []
    while k < n and v < 40 * n:
        v += 1
        y = y0 + (y1 - y0) * r.random() ** 1.5; x = r.uniform(-1, 1) * (24 + y * .62)
        if abs(x) < gasse + .02 * y or any((x - a) ** 2 + (y - b) ** 2 < c * c for a, b, c in frei) or (k < 250 and any((x - a) ** 2 + (y - b) ** 2 < 16 for a, b in P)): continue
        P.append((x, y)); o = obj('pfahl', L[k % 6], (x, y, 0), r.uniform(0, 360), r.uniform(.80, 1.18)); o.rotation_euler = (math.radians(r.uniform(-4, 4)), math.radians(r.uniform(-4, 4)), r.uniform(0, 6.3)); k += 1
    return P
# ---- Draculas Halle: helle Wand mit Bögen, Fenster rechts, Thron auf Stufen
def halle(wand_y=22., fenster_=True, c=(.72, .46, .17), rund=True, seiten=True, so=(.045, .17, .20)):
    M = dict(wand=glatt('hwand37', c, .9, .07, .10), sockel=glatt('hsockel', so, .7, .1, .3), strich=glatt('hstrich', (.84, .74, .52), .8, .05), pfeiler=glatt('hpfeiler', (.56, .44, .28), .85, .12, .2), holz=glatt('hholz', (.22, .09, .03), .6, .25, .4), glas=licht_stoff('hfenster', (.70, .84, 1.), 1.6)[0], dunkel=glatt('dunkel33', (.035, .030, .035), .8)); B_ = Bau(); B_.lage(0, wand_y, 0); B_.box('wand', (0, -1, 24), (150, 2, 48)); B_.box('sockel', (0, .15, 3.6), (150, .6, 7.2)); B_.box('strich', (0, .2, 7.5), (150, .6, .5))
    if seiten:
        for q in (-1, 1): B_.lage(q * 42, wand_y - 40, 90 * -q); B_.box('wand', (0, -1, 24), (90, 2, 48)); B_.box('sockel', (0, .15, 3.6), (90, .6, 7.2)); [B_.box('glas', (u, .1, 24), (7, .4, 18)) for u in (-26, 0, 26)] if fenster_ else None
    B_.lage(0, 0, 0); [B_.box('holz', (0, -y, 46.5), (150, 2.2, 2.6)) for y in np.arange(wand_y - 76, wand_y, 13.)]; B_.fertig(M, .12); netz('hboden', [(-90, -90, 0), (90, -90, 0), (90, wand_y, 0), (-90, wand_y, 0)], [(0, 1, 2, 3)], fliesen((.56, .46, .30), (.10, .17, .19), 5.)); return M
def thron(x=0., y=0., dreh_=0., stufen=True):
    ho = glatt('thronholz', (.10, .045, .022), .45, .2, .5); mg = metall((.95, .62, .18), .35, name='throngold'); s_ = glatt('stufe', (.44, .36, .26), .85, .12, .3); T = [quader((0, .4, 4.6), (6.6, 5.6, .9), ho, .15), quader((0, 3.1, 11.5), (6.6, .9, 15.5), ho, .15), quader((0, 2.6, 11.5), (4.6, .3, 11), glattstoff('thronpolster', (.05, .19, .22), .9, .3), .2)]
    for q in (-1, 1): T += [quader((q * 3.1, .6, 2.6), (.9, .9, 5.2), ho, .1), quader((q * 3.1, -2.0, 4.6), (.9, .9, 9.2), ho, .1), quader((q * 3.1, .5, 8.7), (1.1, 6.0, .7), ho, .15), dreh('tk', [(.0001, 0), (.5, .1), (.62, .6), (.45, 1.1), (.0001, 1.3)], mg, 18, (q * 3.1, -2.3, 9.0)), dreh('spitz', [(.62, 0), (.5, .6), (.28, 1.6), (.0001, 3.4)], mg, 18, (q * 3.0, 3.1, 19.2))]
    T += [dreh('spitz', [(.75, 0), (.6, .8), (.35, 2.2), (.0001, 4.4)], mg, 18, (0, 3.1, 19.2))]
    if stufen: T += [quader((0, 0, -.55), (14, 12, 1.1), s_, .1), quader((0, -1, -1.65), (19, 17, 1.1), s_, .1)]
    e = leer('thron', *T); e.location = (x, y, 2.2 if stufen else 0); e.rotation_euler = (0, 0, math.radians(dreh_)); return e
