# Die wichtigen Gegenstände: Richtschwert, Vogelkäfig mit Vogel, Balken mit Seilen, Brot auf dem Block, Buch, Kerze, Verband
from buehne import *
# ---- Richtschwert: breit, stumpfe Spitze (echte Richtschwerter haben keine), gerade Parierstange. Ursprung = Mitte der rechten Hand, z = zur Klinge, x = Schneide, y = Fläche
KL_AB, KL_L, KNAUF = .62, 8.1, -1.95; ZWEITE = -1.02       # Klingenansatz, Klingenlänge, Knaufmitte, Platz der linken Hand (alles vom Griff aus)
def schwert(blank=1.):
    e = bpy.data.objects.new('schwert', None); bpy.context.scene.collection.objects.link(e); st = metall((.72 * blank, .74 * blank, .78 * blank), .34, .75, name='klinge'); me = metall((.30, .27, .22), .34, name='parier'); le = leder('griffleder', (.030, .012, .008), (.060, .022, .014), .5); n = 40; V, F = [], []; m = 10
    for u in np.linspace(0, 1, n):
        z = KL_AB + KL_L * u; b = .31 * (1 - .12 * u) * (1 if u < .955 else math.sqrt(max(1 - ((u - .955) / .045) ** 2, .0)) * .999 + .001); h = .035; hk = .020 * float(weich((.62 - u) / .05))       # Hohlkehle bis gut zur Mitte
        for x, y in ((-1, 0), (-.72, .85), (-.24, 1), (0, 1 - hk / h), (.24, 1), (.72, .85), (1, 0)): V.append((b * x, h * y, z))
        for x, y in ((.72, -.85), (.24, -1), (0, -1 + hk / h), (-.24, -1), (-.72, -.85)): V.append((b * x, h * y, z))
    m = 12; F = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(n - 1) for j in range(m)]; T = [netz('klinge', V, F, st, False)]
    T.append(quader((0, 0, KL_AB - .06), (2.7, .20, .22), me, .06)); T += [dreh('pk', [(.0001, -.17), (.13, -.12), (.17, 0), (.13, .12), (.0001, .17)], me, 20, (x, 0, KL_AB - .06)) for x in (-1.35, 1.35)]
    r = STOCK_R; pr = [(r * (.94 + .06 * math.sin(i * math.pi)), KNAUF + .2 + (KL_AB - .16 - KNAUF - .2) * i / 60) for i in range(61)]; T.append(dreh('griff', pr, le, 20)); T.append(dreh('knauf', [(.0001, KNAUF - .33), (.16, KNAUF - .31), (.30, KNAUF - .18), (.34, KNAUF), (.28, KNAUF + .18), (.13, KNAUF + .27)], me, 28))
    for o in T: o.parent = e
    return e, T
def schwertlage(f, umgekehrt=False):       # Lage aus der rechten Hand der Figur. umgekehrt: Klinge zeigt nach unten, der Daumen zum Knauf
    k, M = f.k, f.mi; w = M[k.nr['wrist.R']]; R = w[:, :3]; o = R @ k.kopf('wrist.R') + w[:, 3]; fi, p = R @ k.hand['R'][0], R @ k.hand['R'][1]; d = ein(.469 * fi + .883 * np.cross(fi, p)); g = o + .90 * fi + .40 * p; v = ein(np.cross(p, d)); z = -d if umgekehrt else d; y = ein(np.cross(z, v)); return g, v, y, z
def schwert_setzen(e, f, umgekehrt=False):
    g, x, y, z = schwertlage(f, umgekehrt); G, X, Y, Z = B(np.array([g]))[0], B(np.array([x]))[0], B(np.array([y]))[0], B(np.array([z]))[0]; e.matrix_world = Matrix([[X[j], Y[j], Z[j], G[j]] for j in range(3)] + [[0, 0, 0, 1]]); return G, Z
# ---- Seil: drei gedrehte Litzen entlang einer Mittellinie
class Seil:
    def __init__(s, n=90, r=.15, farbe=((.20, .13, .065), (.34, .235, .125))):
        s.n, s.r = n, r; m = mat('seil', Roughness=.9, Sheen_Weight=.3); q = N(m); no = q('TexNoise', q('NewGeometry').outputs[0], Scale=9., Detail=4.); q.v(q.misch(q.rampe(no, (.35, (0, 0, 0)), (.7, (1, 1, 1))), *farbe), q.b.inputs['Base Color']); s.m = 9; F = [[l * n * 9 + i * 9 + j, l * n * 9 + i * 9 + (j + 1) % 9, l * n * 9 + (i + 1) * 9 + (j + 1) % 9, l * n * 9 + (i + 1) * 9 + j] for l in range(3) for i in range(n - 1) for j in range(9)]; F += [[l * n * 9 + (n - 1) * 9 + j for j in range(9)] for l in range(3)]; s.o = netz('seil', np.zeros((3 * n * 9, 3)), F, m)
    def setze(s, P):       # P: (n, 3) in Blender-Achsen
        P = np.asarray(P, float); u = np.linspace(0, len(P) - 1, s.n); P = np.stack([np.interp(u, range(len(P)), P[:, j]) for j in range(3)], 1); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; x = np.cross(T, [.12, .98, .15]); x /= np.linalg.norm(x, axis=1, keepdims=True); y = np.cross(T, x); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; W = np.linspace(0, 2 * math.pi, 9, False); V = []
        for l in range(3): a = L * 7.5 + l * 2.094; c = P + .55 * s.r * (x * np.cos(a)[:, None] + y * np.sin(a)[:, None]); V.append((c[:, None] + .52 * s.r * (x[:, None] * np.cos(W)[None, :, None] + y[:, None] * np.sin(W)[None, :, None])).reshape(-1, 3))
        s.o.data.vertices.foreach_set('co', np.concatenate(V).astype(np.float32).ravel()); s.o.data.update()
def haengend(x, y, oben, unten, t=0., am=0., f=.55, ph=0., n=30): u = np.linspace(0, 1, n); return np.stack([x + am * u ** 1.4 * math.sin(2 * math.pi * f * t + ph), y + .4 * am * u ** 1.4 * math.sin(2 * math.pi * f * .83 * t + ph + 1), oben - (oben - unten) * u], 1)
def balken(x0=-9., x1=9., y=3.6, h=21.5, pfosten=True):       # einfacher Querbalken
    ho = holz((.040, .022, .012), (.095, .055, .030), .7, .02, 0, 'balken'); hz = holz((.040, .022, .012), (.095, .055, .030), .7, .02, 2, 'pfosten'); T = [quader(((x0 + x1) / 2, y, h), (x1 - x0 + 2, .95, .95), ho, .08)]
    if pfosten: T += [quader((x, y, h / 2), (.95, .95, h), hz, .08) for x in (x0, x1)]
    return T
# ---- Vogelkäfig: Ursprung am Tragering oben, hängt nach unten
def kaefig(r=1.25, h=2.7, staebe=20):
    e = bpy.data.objects.new('kaefig', None); bpy.context.scene.collection.objects.link(e); ho = holz((.060, .030, .012), (.150, .085, .040), .6, .1, 2, 'weide'); ei = metall((.36, .24, .11), .42, .85, 'draht'); T = []; z0 = -(h + 1.35)
    for a in np.arange(staebe) * 2 * math.pi / staebe: c, s_ = math.cos(a), math.sin(a); K = [(r * c, r * s_, z0 + .2)] + [(r * c, r * s_, z0 + h)] + [(r * math.cos(w) * c, r * math.cos(w) * s_, z0 + h + 1.05 * math.sin(w)) for w in np.linspace(.15, 1.5, 9)]; T.append(rohr(K, .030, ei, 8))
    for z in (z0 + .95, z0 + 1.85, z0 + h): T.append(rohr([(r * 1.01 * math.cos(a), r * 1.01 * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 49)], .036, ei, 8))
    T.append(dreh('boden', [(.0001, z0), (r * 1.06, z0), (r * 1.10, z0 + .08), (r * 1.10, z0 + .26), (r * 1.02, z0 + .30), (.0001, z0 + .26)], ho, 48)); T.append(dreh('kappe', [(.24, z0 + h + 1.02), (.20, z0 + h + 1.10), (.07, z0 + h + 1.16), (.0001, z0 + h + 1.17)], ei, 24)); T.append(rohr([(.20 * math.cos(a), 0, -.02 + .20 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)], .042, ei, 8)); T.append(rohr([(-r * .98, 0, z0 + 1.15), (r * .98, 0, z0 + 1.15)], .055, ho, 8))
    for o in T: o.parent = e
    return e, T, z0
class Vogel:       # kleiner Fink: Körper, Kopf, Schnabel, Schwanz, zwei Flügel, flattert
    def __init__(s, gr=1.):
        s.e = bpy.data.objects.new('vogel', None); bpy.context.scene.collection.objects.link(s.e); br = mat('brust', Base_Color=(.50, .16, .045, 1), Roughness=.8, Sheen_Weight=.4); rü = mat('ruecken', Base_Color=(.060, .070, .085, 1), Roughness=.75, Sheen_Weight=.4); sc = mat('schn', Base_Color=(.03, .025, .02, 1), Roughness=.4); g = gr; T = []
        def kugel(n, c, r, m): V = [(c[0] + r[0] * math.sin(b) * math.cos(a), c[1] + r[1] * math.sin(b) * math.sin(a), c[2] + r[2] * math.cos(b)) for b in np.linspace(1e-3, math.pi - 1e-3, 14) for a in np.linspace(0, 2 * math.pi, 22, False)]; return netz(n, np.array(V) * g, [[i * 22 + j, (i + 1) * 22 + j, (i + 1) * 22 + (j + 1) % 22, i * 22 + (j + 1) % 22] for i in range(13) for j in range(22)], m)
        T += [kugel('br', (0, -.04, 0), (.21, .32, .21), br), kugel('ru', (0, .03, .05), (.205, .33, .20), rü), kugel('ko', (0, -.32, .20), (.155, .165, .15), rü)]; T.append(netz('sn', np.array([(.045, -.45, .20), (-.045, -.45, .20), (0, -.45, .24), (0, -.62, .185)]) * g, [(0, 1, 3), (1, 2, 3), (2, 0, 3)], sc, False)); T.append(netz('sw', np.array([(-.07, .28, .04), (.07, .28, .04), (.13, .78, -.02), (-.13, .78, -.02)]) * g, [(0, 1, 2, 3)], rü, False)); s.f = []
        for v in (-1, 1): o = netz('fl', np.array([(0, -.20, 0), (.30, -.24, .02), (.62, -.10, .02), (.74, .16, 0), (.42, .22, 0), (.18, .26, 0), (0, .20, 0)]) * [v * g, g, g], [(0, 1, 5, 6), (1, 2, 4, 5), (2, 3, 4)], rü, False); o.location = (v * .15 * g, 0, .08 * g); o.modifiers.new('d', 'SOLIDIFY').thickness = .012; s.f.append((o, v)); T.append(o)
        for o in T: o.parent = s.e
        s.T = T
    def bild(s, t, p, dreh_=0., wild=1.): s.e.location = p; s.e.rotation_euler = (.25 * math.sin(t * 9), .22 * math.sin(t * 7 + 1), dreh_); [setattr(o, 'rotation_euler', (0, -v * (.15 + wild * (.55 + .95 * math.sin(2 * math.pi * 9.3 * t))), 0)) for o, v in s.f]
# ---- Brot auf dem Hackblock; die Hälften gehen getrennt auseinander
def hackblock(x=0, y=0, h=6.2, r=2.0): ho = holz((.050, .028, .014), (.125, .075, .040), .75, .02, 2, 'block'); hi = holz((.13, .080, .040), (.22, .145, .080), .8, 0., 0, 'schnitt'); q = np.random.default_rng(4); A = np.linspace(0, 2 * math.pi, 72, False); w = 1 + .035 * np.sin(A * 3 + 1) + .025 * np.sin(A * 7) + .012 * q.normal(0, 1, 72); V = [(x + r * w[j] * math.cos(a) * s_, y + r * w[j] * math.sin(a) * s_, z) for z, s_ in ((0, 1.10), (.6, 1.04), (h * .5, 1.), (h - .12, 1.), (h - .02, .975)) for j, a in enumerate(A)]; o = netz('block', V, [[i * 72 + j, i * 72 + (j + 1) % 72, (i + 1) * 72 + (j + 1) % 72, (i + 1) * 72 + j] for i in range(4) for j in range(72)], ho); d = netz('oben', [(x + r * w[j] * math.cos(a) * .977, y + r * w[j] * math.sin(a) * .977, h - .015) for j, a in enumerate(A)], [list(range(72))], hi, False); return o, d
class Brot:       # Laib: außen Kruste mit Einschnitten, innen helle Krume, in der Mitte geteilt
    def __init__(s, gr=(1.45, .85, .72)):
        kr = mat('kruste', Roughness=.75, Specular_IOR_Level=.3); n = N(kr); co = n('Attribute', attribute_name='ruhe').outputs[1]; a = n('TexNoise', co, Scale=1.3, Detail=6., Roughness=.6); f = n('TexNoise', co, Scale=9., Detail=5.); q = n.misch(n.rampe(a, (.35, (0, 0, 0)), (.68, (1, 1, 1))), (.13, .042, .010), (.31, .130, .036)); me = n.rampe(n.rechne('ADD', f, n.rechne('MULTIPLY', n('SeparateXYZ', co).outputs[2], .30)), (.80, (0, 0, 0)), (.95, (1, 1, 1))); q = n.misch(n.rechne('MULTIPLY', me, .45), q, (.72, .58, .40)); n.v(q, n.b.inputs['Base Color']); b = n('Bump', Strength=.5, Distance=.05); n.v(f, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal'])
        ku = mat('krume', Roughness=.9, Subsurface_Weight=.2, Subsurface_Scale=.06); n = N(ku); co = n('Attribute', attribute_name='ruhe').outputs[1]; vo = n('TexVoronoi', co, Scale=7.); w = n.rampe(vo.outputs[0], (.10, (.42, .27, .13)), (.32, (.80, .64, .40))); n.v(w, n.b.inputs['Base Color']); b = n('Bump', Strength=.8, Distance=.06); n.v(vo.outputs[0], b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); s.h = []; L, B_, H = gr
        for v in (-1, 1):
            e = bpy.data.objects.new('laib', None); bpy.context.scene.collection.objects.link(e); m, k_ = 26, 40; V = []
            for i in range(m):
                u = i / (m - 1); r = math.sqrt(max(1 - (u * .999) ** 2.6, 0)); ker = .07 * sum(math.exp(-((u * L - c) / .07) ** 2) for c in (.42, .95))
                for j in range(k_): w = 2 * math.pi * j / k_; y, z = math.cos(w), math.sin(w); V.append((v * u * L, B_ * r * y, H * (.62 + r * (z if z > 0 else z * .62) * (1 - (ker if z > .3 else 0)) - .0)))
            P = np.array(V); P[:, 2] -= P[:, 2].min(); o = netz('kruste', P, [[i * k_ + j, i * k_ + (j + 1) % k_, (i + 1) * k_ + (j + 1) % k_, (i + 1) * k_ + j] for i in range(m - 1) for j in range(k_)], kr); merke(o, P); sub(o, 1); c = netz('krume', P[:k_] * [0, .985, .985] + [v * .004, 0, .004], [list(range(k_))], ku, False); merke(c, P[:k_]); o.parent = c.parent = e; s.h.append((e, v))
    def setze(s, p, auf=0.):       # auf: 0 ganz, 1 auseinandergefallen
        for e, v in s.h: e.location = (p[0] + v * (.02 * (auf > 0) + .62 * auf), p[1], p[2] + .10 * math.sin(math.pi * min(1, auf))); e.rotation_euler = (0, v * .42 * auf, v * .16 * auf)
# ---- Kerze
def kerze(x, y, z, r=.26, hoch=2.4):
    wa = mat('wachs', Base_Color=(.72, .60, .40, 1), Roughness=.45, Subsurface_Weight=.5, Subsurface_Scale=.12); e = bpy.data.objects.new('kerze', None); bpy.context.scene.collection.objects.link(e); e.location = (x, y, z); me = metall((.30, .27, .22), .4, name='teller'); dreh('teller', [(.0001, 0), (.62, 0), (.74, .10), (.70, .13), (.34, .07), (.32, .22), (.0001, .22)], me, 40, (x, y, z)); s_ = dreh('stumpf', [(.0001, 0), (r, 0), (r * 1.02, .5), (r, .96), (r * .82, 1.), (.0001, .965)], wa, 28, (x, y, z + .1)); fm, fw = licht_stoff('flamme', (1, .55, .16), 34.); fl = dreh('flamme', [(.0001, 0), (.075, .10), (.10, .24), (.055, .48), (.0001, .72)], fm, 16, (x, y, z)); fl.visible_shadow = False; do = rohr([(0, 0, -.05), (0, .01, .14)], .018, schwarz(), 8); li = punkt((x, y, z), 260, (1, .62, .28), .12)
    def setze(h, t=0.): s_.scale = (1, 1, h); fl.location = (x, y, z + .1 + h + .08); fl.scale = (1, 1, 1 + .06 * math.sin(t * 9)); do.location = (x, y, z + .1 + h); li.location = (x, y, z + .1 + h + .42)
    setze(hoch); return setze, li, fw
