# Mauerfall mit Erzähler: das Gittertor, Regen, Nebel, Wachturm. Lädt die Bausteine der ersten Fassung (034_mauerfall) mit dem Schnittplan dieses Films, ohne dort etwas zu ändern.
import os, sys, types, math
P35 = os.path.dirname(os.path.abspath(__file__)); _v = os.path.abspath(P35 + '/../034_mauerfall')
for _n in ('bau34', 'szenen34'): _m = types.ModuleType(_n); _m.__file__ = P35 + f'/{_n}.py'; sys.modules[_n] = _m; exec(compile(open(f'{_v}/{_n}.py').read(), f'{_v}/{_n}.py', 'exec'), _m.__dict__)
import bau34, szenen34 as Z34; from bau34 import *; from szenen34 import sicht, dreht, hell_, AB, bau as bau_, REST, hoerergriff
TY = bau34.TY; BL_ = dict(j_=0)
S_WEG = {}       # Filmzeiten, zu denen die vier Schrauben herausfliegen (setzt szenen35)
def druckkurve(T, stoesse=()):       # wie stark die Menge drückt (dm), über den ganzen Film
    b = float(kv(T, (0, .35), (4.4, .45), (15, .35), (22, .65), (27, .85), (30, .95), (34, 1.15), (36.5, 1.5), (43, 1.6), (47, 1.7))); a = .10 + .09 * b; return b + a * math.sin(T * 6.4) + .5 * a * math.sin(T * 10.3 + 1) + sum(.55 * math.exp(-(T - s) * 5) * math.cos((T - s) * 19) for s in stoesse if T >= s)
class Tor:       # zwei Flügel aus Gitterstäben, mitten drin Riegel und Platte mit vier Schrauben. Wölbt sich zu uns, gleitet beim Öffnen zur Seite
    Y, W, H, R = 5.8, 8.0, 25.0, .40
    def __init__(s, riegel=True):
        st_, rs = lack('torstahl', (.17, .20, .23), .4), []; P, F, M, k = [], [], [], 0; s.T = []
        def rohr_(A, r, m, n=10):
            nonlocal k
            A = np.array(A, float); t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); x = np.cross(t, [0, 1, 0]); x /= np.linalg.norm(x, axis=1, keepdims=True); y = np.cross(t, x); w = np.linspace(0, 2 * math.pi, n, False); O = r * (x[:, None] * np.cos(w)[None, :, None] + y[:, None] * np.sin(w)[None, :, None]); s.T.append((np.repeat(A, n, 0), O.reshape(-1, 3))); q = len(A)
            for i in range(q - 1): F.extend([[k + i * n + j, k + i * n + (j + 1) % n, k + (i + 1) * n + (j + 1) % n, k + (i + 1) * n + j] for j in range(n)]); M.extend([m(i) if callable(m) else m] * n)
            F.append([k + j for j in range(n)][::-1]); F.append([k + (q - 1) * n + j for j in range(n)]); M.extend([m(0) if callable(m) else m, m(q - 2) if callable(m) else m]); k += q * n
        s.X = []
        for v in (-1, 1):
            for i in range(5): x = v * (.95 + 1.70 * i); s.X.append(x); rohr_([(x, 0, z) for z in np.linspace(.5, s.H, 16)], .16, 0)
            for z in (1.2, s.H - .6): rohr_([(v * x, 0, z) for x in np.linspace(.12, s.W, 14)], .24, 0)
            rohr_([(v * x, 0, 13.35) for x in np.linspace(.10, s.W, 41)], s.R, lambda i: 1 + (i // 11) % 2, 16)
        s.B, s.O = np.concatenate([a for a, _ in s.T]), np.concatenate([b for _, b in s.T]); s.o = netz('tor', s.B + s.O, F, st_, True); s.o.data.materials.append(lack('torrot', (.80, .012, .008), .35, .10)); s.o.data.materials.append(lack('torweiss', (.86, .85, .82), .35, .03)); s.o.data.polygons.foreach_set('material_index', M); s.b = s.s = 0.
        be = glatt('torbeton', (.34, .36, .37), .85, .12); [quader((v * 9.1, s.Y - .9, 13.6), (1.9, 1.6, 27.2), be, .2) for v in (-1, 1)]; s.seite = []
        for v in (-1, 1): [s.seite.append(rohr([(v * x, s.Y, .5), (v * x, s.Y, 24)], .14, st_, 8)) for x in np.arange(10.8, 25, 1.7)]; rohr([(v * 10, s.Y, 23.4), (v * 25, s.Y, 23.4)], .2, st_, 8); rohr([(v * 10, s.Y, 1.2), (v * 25, s.Y, 1.2)], .2, st_, 8)
        u = np.linspace(-24, 24, 1500); rohr(np.c_[u, s.Y + .75 * np.cos(u * 5.2), 26.1 + .75 * np.sin(u * 5.2)], .045, metall((.62, .66, .70), .35, name='stachel'), 4)
        if riegel:
            me, du, ro = metall((.50, .52, .55), .38, name='platte'), metall((.30, .31, .33), .35, name='schraube'), lack('riegelrot', (.80, .012, .008), .3, .14); s.pl = leer('platte', quader((0, 0, 0), (4.0, .22, 3.3), me, .08), *[dreh_loch((x, -.13, z)) for x in (-1.5, 1.5) for z in (-1.15, 1.15)]); s.ri = leer('riegel', rohr([(-3.0, 0, 0), (2.9, 0, 0)], .30, ro, 16), rohr([(1.1, 0, 0), (1.1, -.55, .25), (1.1, -.75, .7), (1.1, -.75, 2.2)], .21, ro, 14)); [quader((x, -.45, 0), (.55, .75, .95), me, .06).__setattr__('parent', s.pl) for x in (-.75, .55)]
            s.g = .5; s.pl.scale = s.ri.scale = (.5,) * 3; s.S = [leer('schraube', sechskant(du), rohr([(0, 0, 0), (0, 1.3, 0)], .17, du, 10)) for _ in range(4)]; [setattr(e, 'scale', (.5,) * 3) for e in s.S]; s.SP = [(1.5, 1.15), (-1.5, -1.15), (-1.5, 1.15), (1.5, -1.15)]
        s.ja = riegel; s.setze()
    def wolb(s, x, z): return s.b * np.maximum(1 - np.abs(x) / s.W, 0) ** .75 * (.50 + .50 * np.sin(np.pi * np.clip(z / 27, 0, 1)))
    def p(s, x, z=13.35): return np.array([x + math.copysign(s.s, x), s.Y - s.wolb(x, z), z])
    def setze(s, b=0., auf=0., zug=0., T=0., weg=(99,) * 4, locker=()):       # zug: Riegel herausgezogen (dm), T: Filmzeit für die Schrauben
        s.b, s.s = b, auf; V = s.B.copy(); V[:, 1] = s.Y - s.wolb(s.B[:, 0], s.B[:, 2]); V[:, 0] += np.sign(s.B[:, 0]) * auf; s.o.data.vertices.foreach_set('co', (V + s.O).astype(np.float32).ravel()); s.o.data.update()
        if not s.ja: return
        m = np.array([auf, s.Y - s.wolb(0., 15.3) - .30, 15.3]); s.m = m; s.pl.location = tuple(m); s.ri.location = tuple(m + [zug, -.225, 0])
        for i, (e, (x, z), t0) in enumerate(zip(s.S, s.SP, weg)):
            q = T - t0; lo = .20 * float(weich(np.clip((T - t0 + .9) / .9, 0, 1))); e.location = tuple(m + [x * .5, -.08 - lo, z * .5]); e.rotation_euler = (0, 5.2 * lo / .2, 0); [setattr(c, 'hide_render', q > 1.1) for c in e.children]
            if q > 0: e.location = tuple(m + [x * .5 - .8 * q * np.sign(x), -.3 - 7.0 * q, z * .5 + 4.5 * q - 22 * q * q]); e.rotation_euler = (9 * q, 7 + 11 * q, 6 * q)
def sechskant(m): o = dreh('kopf', [(.0001, -.42), (.46, -.42), (.52, -.34), (.52, 0), (.0001, 0)], m, 6, (0, 0, 0)); o.rotation_euler = (-math.pi / 2, 0, 0); o.data.shade_flat(); return o
def dreh_loch(p): o = dreh('loch', [(.0001, 0), (.26, 0), (.26, .02), (.0001, .02)], lack('lochschwarz', (.01, .01, .012), .6), 20, (0, 0, 0)); o.location = p; o.rotation_euler = (math.pi / 2, 0, 0); return o
def menschen_tor(tor, D, T0, X=(-5.9, -2.15, 2.15, 5.9), jacken=('j_gelb', 'j_blau', 'j_tuerkis', 'j_lila'), stoesse=(), durch=(1,), los=99., y=8.4, tempo=1.):       # erste Reihe hinter dem Gitter, Hände an den Stäben; durch: wer einen Arm zu uns durchstreckt
    L = []
    for i, (x, a) in enumerate(zip(X, jacken)):
        xs = sorted(tor.X, key=lambda q: abs(q - x))[:2]; xs = (max(xs), min(xs))
        def h(t, x=x, i=i, xs=xs):
            T = T0 + t * tempo; b = druckkurve(T, stoesse); alt = tor.b; tor.b = b; w = float(tor.wolb(np.array(x), 15.)); u = z_(t, los + .04 * i, los + .30 + .04 * i); k = math.sin(T * 5.6 + i * 1.9); P = steht(t, x + .10 * k, -(y + .5 * (i % 2) - w * .95 + .10 * k), 3 * math.sin(i * 2.), .12, tuple(mische((5 + 5 * k, 9 * math.sin(T * 2.2 + i), 5 * k), (-10, 5 * k, 0), u)), (9 + 3 * k) * (1 - u), 0, 0, i); beine(P, (1.1, .9), (-1.1, -1.3))
            for j, (q, v) in enumerate((('L', 1), ('R', -1))):
                if i in durch and q == ('L' if x < 0 else 'R') and u <= 0: arm(P, q, (x * .68 + v * .1, 14.7 + .35 * math.sin(T * 4 + i), -(tor.Y - w - .75 + .22 * k)), (-.1 * x, .15 + .15 * k, 1), (0, -1, .15), (v * .6, -.5, -.9), OFFEN, None, 8.); continue
                g = st(tor.p(xs[j], 14.6 + 1.1 * j + .5 * (i % 2))); am_stab(P, q, g, (0, 1, 0), (-.15 * v, 0, 1), (v * 1.0, -.55, -1.))
                if u > 0: z0 = np.array(P['arm' + q]['ziel']); P['arm' + q] = dict(ziel=tuple(mische(z0, (v * 2.6, 18.2 + .4 * math.sin(t * 9 + i), .9), u)), pol=(v, -.4, -.2), finger=(.1 * v, 1, .1), flaeche=(-.2 * v, 0, 1)); P['faust' + q] = OFFEN
            tor.b = alt; return reicht(P)
        L.append(Buerger(a, h, D))
    return L
class Zulauf:       # Menge hinter dem Tor. ab(y) = Zeit, zu der eine Reihe ankommt (sonst steht sie schon da)
    def __init__(s, M, y0=13.2, y1=120., saat=0, dicht=1., arten=None, frei_=None):
        r = np.random.default_rng(saat); K = list(dict.fromkeys(a for a, _ in M.N)); arten = arten or tuple(dict.fromkeys(h for _, h in M.N)); y = y0; j = i = 0; s.L = []
        while y < y1:
            b = 14 + .10 * y
            for x in np.arange(-b, b, 4.3 / dicht) + (j % 2) * 2.1:
                i += 1; a = K[(i * 3 + j) % len(K)]
                if frei_ and y < frei_[1] + 3.2 and abs(x - frei_[0] * max(y, 8) / frei_[1]) < 2.3: continue
                o = M.stelle(a, arten[int(r.integers(len(arten)))], x + r.uniform(-.6, .6), y + r.uniform(-.7, .7), r.uniform(-14, 14) + x * 1.1, r.uniform(.95, 1.05)); s.L.append((o, o.location.copy(), o.rotation_euler.z, r.uniform(0, 6.3), r.uniform(.8, 1.25), r.uniform(-.25, .25)))
            y += 4.9 / dicht + .035 * y; j += 1
    def setze(s, t, g=1., ab=None, spring=0.):
        for o, l, d, ph, f, v in s.L:
            q = 1. if ab is None else float(np.clip((t - ab(l.y) - v) / .9, 0, 1)); o.hide_render = q <= 0; e = (1 - q) ** 1.6 * 26; s_ = math.sin(t * 5.2 * f + ph); hu = .35 * abs(math.sin(t * 11 + ph)) * (q < 1); yy = l.y + e; o.location = (l.x + .35 * g * math.sin(t * 2.3 * f + ph * 2), yy - .30 * g * (math.sin(t * 3.1 + l.y * .12) + .4 * s_), boden(yy) + .10 * g * abs(s_) + hu + spring * abs(math.sin(t * 7. * f + ph))); o.rotation_euler = (math.radians(1.6 * g * s_ + 3 * g), math.radians(1.8 * g * math.sin(t * 4.1 * f + ph)), d)
# ---- Wetter und Licht
class Regen:
    def __init__(s, n=520, x=(-3.4, 15), y=(1.2, 42), z=(0, 34), saat=0, dreh_=0.):
        r = np.random.default_rng(saat); s.P = np.stack([r.uniform(*q, n) for q in (x, y, z)], 1); s.z = z; s.v = r.uniform(85, 110, n); l = r.uniform(.7, 1.7, n); w = .004 + .0011 * np.abs(s.P[:, 1]); s.D = np.stack([np.stack([v * w + .05 * k * l, 0 * w, k * l], 1) for k, v in ((0, -1), (0, 1), (1, 1), (1, -1))], 1); m = mat('regen', Base_Color=(.6, .7, .85, 1), Roughness=.3, Emission_Color=(.62, .74, 1., 1), Emission_Strength=.55, Alpha=.38); s.o = netz('regen', (s.P[:, None] + s.D).reshape(-1, 3), [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(n)], m, False); s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = False
    def setze(s, t): q = s.P.copy(); h = s.z[1] - s.z[0]; q[:, 2] = s.z[0] + (q[:, 2] - s.v * t) % h; q[:, 0] += -.05 * (q[:, 2] - s.z[1]); s.o.data.vertices.foreach_set('co', (q[:, None] + s.D).astype(np.float32).ravel()); s.o.data.update()
def nebel(Y=(19, 40, 75), a=.07, farbe=(.16, .20, .36)):
    for i, y in enumerate(Y):
        m = mat(f'nebel{i}', Base_Color=(0, 0, 0, 1), Roughness=1., Specular_IOR_Level=0., Emission_Color=(*farbe, 1), Emission_Strength=.9); n = N(m); z = n('SeparateXYZ', n('NewGeometry').outputs[0]).outputs[2]; f = n.rampe(n.rechne('DIVIDE', z, 46.), (.0, (1, 1, 1)), (1., (0, 0, 0)), art='LINEAR'); no = n('TexNoise', n('NewGeometry').outputs[0], Scale=.05, Detail=3., Roughness=.5); n.v(n.rechne('MULTIPLY', n.rechne('MULTIPLY', f, n.rechne('ADD', .35, no)), a + .05 * i), n.b.inputs['Alpha']); o = netz('nebel', [(-130, y, -1), (130, y, -1), (130, y, 46), (-130, y, 46)], [(0, 1, 2, 3)], m, False); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
class Turm:       # Wachturm mit Suchscheinwerfer
    def __init__(s, x=-10.5, y=50., h=46., watt=110000):
        be, gl = glatt('turmbeton', (.30, .32, .34), .9, .15), licht_stoff('turmfenster', (1, .78, .42), 2.2)[0]; B_ = Bau(); B_.lage(x, y, 0); B_.box('b', (0, 0, h / 2), (4.2, 4.2, h)); B_.box('b', (0, 0, h + .6), (9.4, 9.4, 1.2)); B_.box('g', (0, 0, h + 3.8), (8.4, 8.4, 4.2)); [B_.box('b', (u, n, h + 3.8), (.6, .6, 5.4)) for u in (-4.3, 0, 4.3) for n in (-4.3, 4.3)]; [B_.box('b', (u, 0, h + 3.8), (.5, .6, 5.4)) for u in (-4.3, 4.3)]; B_.box('b', (0, 0, h + 7.0), (10.4, 10.4, 1.3)); B_.fertig(dict(b=be, g=gl), .1)
        s.p0 = np.array([x + 1.5, y - 5.2, h + 8.6]); s.l = spot(s.p0, (0, 8, 14), watt, (.80, .90, 1.), 13, .5, .35); m = mat('strahl', Base_Color=(0, 0, 0, 1), Roughness=1., Specular_IOR_Level=0., Emission_Color=(.66, .80, 1., 1), Emission_Strength=.8, Alpha=.075); s.k = dreh('strahl', [(.5, 0), (4.6, 42)], m, 40, tuple(s.p0)); s.k.visible_shadow = s.k.visible_diffuse = s.k.visible_glossy = False; s.k.rotation_mode = 'QUATERNION'; o = dreh('linse', [(.0001, 0), (1.3, 0), (1.3, .5), (.0001, .5)], licht_stoff('linse', (.85, .93, 1.), 16.)[0], 28, tuple(s.p0)); s.li = o; o.rotation_mode = 'QUATERNION'
    def setze(s, t): z = np.array([9.5 * math.sin(t * .85 - .6), 9 + 4 * math.sin(t * .6), 13.]); ziel_auf(s.l, tuple(z)); q = Vector(z - s.p0).to_track_quat('Z', 'Y'); s.k.rotation_quaternion = q; s.li.rotation_quaternion = q
def nass():       # nasser Asphalt
    m = bpy.data.materials.get('asphalt')
    if m: b = m.node_tree.nodes['Principled BSDF'].inputs['Roughness']; [m.node_tree.links.remove(l) for l in list(b.links)]; b.default_value = .20
class Wetter:       # alles zusammen: Regen, Nebel, Turm, Warnlampe
    def __init__(s, sz, turm=True, lampe=True, regen=True, **w):
        s.T0 = AB[sz]; nass(); nebel(); s.r = Regen(**w) if regen else None; s.t = Turm() if turm else None; s.l = Lampe(9.1, 4.0, 27.3, 1.15, 30000) if lampe else None
    def setze(s, t, an=None):
        if s.r: s.r.setze(t)
        if s.t: s.t.setze(s.T0 + t)
        if s.l: s.l.setze(s.T0 + t, (s.T0 + t > S_WEG.get(0, 99)) if an is None else an)
# ---- Fernseher mit der Nachricht
def fernseher(x, y, z, dreh_=90., gr=1.):       # Vorderseite zeigt nach -y (vor der Drehung)
    ho, sc, du = lack('tvholz', (.26, .11, .035), .35), licht_stoff('tvbild', (.30, .48, .80), 1.25), glatt('tvdunkel', (.012, .016, .035), .9); T = [quader((0, 0, 1.75), (4.6, 2.6, 3.5), ho, .16), quader((-.45, -1.32, 1.85), (3.3, .12, 2.6), lack('tvrand', (.05, .05, .06), .4), .10), quader((-.45, -1.37, 1.85), (3.0, .10, 2.3), sc[0], .10)]
    for zz in (2.7, 2.0): o = dreh('tvknopf', [(.0001, 0), (.26, 0), (.24, .16), (.0001, .18)], metall((.72, .70, .64), .3, name='tvk'), 20, (0, 0, 0)); o.location = (1.75, -1.30, zz); o.rotation_euler = (math.pi / 2, 0, 0); T.append(o)
    T += [quader((1.75, -1.32, 1.0 + .16 * i), (.7, .06, .07), lack('tvrand', (.05, .05, .06), .4), .0) for i in range(4)]; yv = -1.45; kf = dreh('tvkopf', [(.0001, -.36), (.20, -.30), (.30, -.05), (.28, .18), (.16, .33), (.0001, .36)], du, 24, (-.45, yv, 2.22)); kf.scale = (1, .12, 1); T.append(kf); T.append(quader((-.45, yv, 1.72), (1.15, .05, .5), du, .02)); T.append(quader((-.45, yv - .03, 1.42), (2.5, .05, .22), glatt('tvpult', (.10, .07, .12), .9), .02)); T += [rohr([(-.45 + q, yv - .05, 1.2), (-.45 + q * .6, yv - .05, 1.62)], .03, du, 6) for q in (-.45, .0, .45)]
    o = schrift3('GRENZE OFFEN', .52, licht_stoff('tvschrift', (1, .92, .60), 2.2)[0], .01); o.location = (-.45, yv - .07, 1.0); o.rotation_euler = (math.pi / 2, 0, 0); T.append(o); T += [rohr([(0, .3, 3.5), (q, .5, 5.2)], .035, metall((.7, .7, .7), .3, name='antenne'), 6) for q in (-1.3, 1.1)]; e = leer('fernseher', *T, ort=(x, y, z)); e.rotation_euler = (0, 0, math.radians(dreh_)); e.scale = (gr,) * 3; return e, sc[1], kf
