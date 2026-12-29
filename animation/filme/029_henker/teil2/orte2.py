# Einfache neue Orte für Teil 2: Haus am Fluss, Kerker, Hügel mit Rad, Wand mit Hüten, Tor. Alles aus Kästen und Drehformen, ruhige Farben.
from schlicht import *
def grund(b, p, bel=0.): s = bereit(b, p, bel=bel); rasch(); return s, kamera((0, -30, 12), (0, 0, 12), 45, 8.)
def tischplatte(b=22., tief=6.5, h=T_OBEN, y0=-1.7, c=(.17, .070, .026)):       # Tisch mit Blende nach vorn, y0 = Kante zu den Sitzenden
    m, m2 = glatt('tisch', c, .45, .18, .5, .45), glatt('blende', tuple(x * .6 for x in c), .6, .15, .5); return [quader((0, y0 - tief / 2, h - .3), (b, tief, .6), m, .1), quader((0, y0 - tief + .5, (h - .6) / 2), (b - 1.2, .45, h - .6), m2, .08)]
def becher(x, y, z, c=(.30, .14, .05), gr=1.): m = glatt('becher', c, .4, .15, 1.); e = dreh('becher', [(.0001, .05), (.55, 0), (.62, .1), (.58, 1.35), (.63, 1.5), (.54, 1.5), (.50, .2), (.0001, .18)], m, 28, (0, 0, 0)); e.location = (x, y, z); e.scale = (gr,) * 3; h = rohr([(.58 + .42 * math.sin(a), 0, .75 + .42 * -math.cos(a)) for a in np.linspace(.15, math.pi - .15, 12)], .08, m, 8); h.parent = e; return e
def stuhl(x, y, dreh_=0., c=(.13, .055, .022)):       # Lehne hinter dem Sitzenden
    m = glatt('stuhl', c, .5, .2, .6); e = bpy.data.objects.new('stuhl', None); bpy.context.scene.collection.objects.link(e)
    for p, g in (((-1.75, 1.5, 6.6), (.4, .4, 13.2)), ((1.75, 1.5, 6.6), (.4, .4, 13.2)), ((0, 1.5, 12.4), (3.2, .3, 1.5)), ((0, 1.5, 9.8), (3.2, .3, .9)), ((0, 0, 4.7), (3.9, 3.6, .4))): o = quader(p, g, m, .08); o.parent = e
    e.location = (x, y, 0); e.rotation_euler = (0, 0, math.radians(dreh_)); return e
def muenze(x, y, z, r=.62, m=None): return dreh('muenze', [(.0001, 0), (r * .96, 0), (r, .03), (r, .11), (r * .96, .14), (r * .80, .14), (r * .78, .115), (.0001, .115)], m, 32, (0, 0, 0))
# ---- das Haus über dem Fluss
def wasserstoff(c=(.010, .060, .075)):
    m = mat('fluss', Base_Color=(*c, 1), Roughness=.10, Specular_IOR_Level=.6); n = N(m); mp = n('Mapping', n('NewGeometry').outputs[0], Scale=(.16, .42, 1)); no = n('TexNoise', mp, Scale=1., Detail=2.); b = n('Bump', Strength=.35, Distance=.5); n.v(no, b.inputs['Height']); n.v(b.outputs[0], n.b.inputs['Normal']); return m, mp
def fluss():       # Brücke von links zum Haus, dahinter die Stadt; Wasser bei z = 0, Brücke bei z = 15
    F = {k: tuple(x * .82 for x in c) for k, c in HAUS.items()}; M = hausstoffe(F); M.update(mauer=glatt('quader', (.40, .30, .22), .9, .22, .25), mauer2=glatt('quader2', (.50, .39, .28), .9, .18), holz=glatt('steg', (.24, .11, .045), .7, .25)); neu = lambda f: (lambda v: (f(), [o for o in bpy.data.objects if o not in v])[1])(set(bpy.data.objects))
    def haupt(): B_ = Bau(); haus(B_, 21, 3, 0, 34, 'lachs', 'petrol_l', 2, giebel=True, saat=2, licht=.7, h0=16., tuer=-9.); B_.fertig(M)
    for o in neu(haupt): o.location.z += 15.
    B_ = Bau(); B_.lage(0, 0, 0)
    for x in (6.5, 21, 35.5): B_.box('mauer', (x, 12.5, 4), (6, 30, 26))
    for x in (13.8, 28.3): B_.box('mauer2', (x, 12.5, 13.6), (10, 30, 3.4))
    B_.box('mauer2', (21, 13.0, 15.0), (37, 31.4, 1.0))
    for x in (-62, -36, -12): B_.box('mauer', (x, -4, 4), (6, 11, 26))
    B_.box('mauer2', (-36, -4, 14.2), (84, 11, 1.8)); [B_.box('mauer', (-36, -4 + q * 5.2, 16.4), (84, .9, 3.0)) for q in (1,)]; [B_.box('mauer2', (x, 1.1, 16.1), (1.2, 1.1, 2.6)) for x in np.arange(-76, 4, 5.)]
    B_.lage(0, 60, 0); B_.box('mauer', (0, 0, 7), (260, 6, 18)); B_.fertig(M)
    def stadt():
        B2 = Bau()
        for i, (x, b, c, l, g) in enumerate(((-84, 34, 'ocker', 'gruen', 1), (-49, 33, 'petrol', 'braun', 0), (-14, 35, 'creme', 'blau', 1), (24, 36, 'oliv', 'braun', 1), (62, 34, 'blau', 'petrol', 0), (97, 34, 'ocker', 'gruen', 1))): haus(B2, x, 66, 0, b, c, l + '_l', 2, giebel=bool(g), saat=i + 3, licht=.5)
        B2.fertig(M); dreh('turm', [(13.5, 0), (13, 62), (14.8, 65), (14.8, 74), (.0001, 74)], M['mauer'], 40, (-30, 92, 0)); dreh('turmdach', [(16.5, 73), (11, 86), (5, 100), (.0001, 118)], M['ziegel'], 40, (-30, 92, 0))
    for o in neu(stadt): o.location.z += 14.
    w, mp = wasserstoff(); netz('wasser', [(-260, -160, 0), (260, -160, 0), (260, 70, 0), (-260, 70, 0)], [(0, 1, 2, 3)], w); himmelsbild((.15, .19, .46), (1., .48, .23), (1., .62, .44), 1.0, (.80, .68, .80), .60, .50); so = sonne((-30, -34, 26), 3.4, (1, .72, .44), 1.8); return mp
# ---- Kerker
def kerker(b, p, bel=.15):
    s, k = grund(b, p, bel); r = np.random.default_rng(7); T = [glatt(f'stein{i}', c, .9, .16, .5) for i, c in enumerate(((.115, .135, .165), (.145, .165, .195), (.095, .115, .150)))]; B_ = Bau(); B_.lage(0, 7, 0); M = {f's{i}': T[i] for i in range(3)}; M.update(fuge=glatt('fuge', (.035, .042, .055), .95), eisen=mat('eisen_k', Base_Color=(.02, .02, .025, 1), Roughness=.45, Metallic=.6), licht=licht_stoff('mond', (.62, .78, 1.), 5.)[0], boden=glatt('kboden', (.075, .080, .090), .6, .25, .3))
    for j in range(9):
        x = -34 + (j % 2) * 2.4
        while x < 34:
            b_ = r.uniform(4.2, 6.4); z = 1.75 + 3.5 * j
            if not (8.5 < x + b_ / 2 < 16.5 and 16 < z < 26): B_.box(f's{r.integers(3)}', (x + b_ / 2, .1 + .18 * r.random(), z), (b_ - .28, 1.2, 3.24))
            x += b_
    B_.box('fuge', (-13, -.8, 16), (42, 1, 32)); B_.box('fuge', (26, -.8, 16), (20, 1, 32)); B_.box('fuge', (12, -.8, 8), (10, 1, 16)); B_.box('licht', (12.4, -2.6, 21.5), (12, .3, 13)); [B_.box('eisen', (9.4 + 1.55 * i, -.2, 21.2), (.42, .42, 11)) for i in range(5)]
    for q in (-1, 1): B_.lage(q * 30, -10, 90 * -q); B_.box('s0', (0, -.5, 16), (60, 1, 32))
    B_.fertig(M, .16); netz('boden', [(-40, -60, 0), (40, -60, 0), (40, 8, 0), (-40, 8, 0)], [(0, 1, 2, 3)], M['boden']); himmelsbild(amb=(.45, .58, 1.), ambst=.28); mo = spot((15, 9, 30), (-1, -8, 5), 90000, (.60, .76, 1.), 34, .5, .6); return s, k, mo
# ---- Hügel mit Rad
def rad(r=5.2, d=.95):
    e = bpy.data.objects.new('rad', None); bpy.context.scene.collection.objects.link(e); h1, h2 = glatt('radholz', (.26, .115, .045), .6, .25, .6), glatt('radholz2', (.17, .075, .030), .6, .25, .6); ei = mat('radeisen', Base_Color=(.05, .05, .055, 1), Metallic=.8, Roughness=.4); n = 96
    def ring(ri, ra, b, m): V = [(q * math.sin(a), y, q * math.cos(a)) for a in np.linspace(0, 2 * math.pi, n, False) for q, y in ((ri, -b), (ra, -b), (ra, b), (ri, b))]; o = netz('felge', V, [[i * 4 + j, i * 4 + (j + 1) % 4, ((i + 1) % n) * 4 + (j + 1) % 4, ((i + 1) % n) * 4 + j] for i in range(n) for j in range(4)], m, False); q = o.modifiers.new('r', 'BEVEL'); q.width = .06; q.limit_method = 'ANGLE'; o.parent = e
    ring(r - .85, r - .10, d * .42, h1); ring(r - .10, r, d * .45, ei)
    for i in range(10): a = i * math.pi / 5; o = quader((0, 0, 0), (.42, .36, r - 1.3), h2, .08); o.location = ((r - .3) * .5 * math.sin(a), 0, (r - .3) * .5 * math.cos(a)); o.rotation_euler = (0, a, 0); o.parent = e
    o = dreh('nabe', [(.0001, -.95), (.55, -.95), (.62, -.85), (.85, -.4), (.85, .4), (.62, .85), (.55, .95), (.0001, .95)], h1, 32, (0, 0, 0)); o.rotation_euler = (math.pi / 2, 0, 0); o.parent = e; o = dreh('achse', [(.0001, -1.05), (.30, -1.05), (.30, 1.05), (.0001, 1.05)], ei, 24, (0, 0, 0)); o.rotation_euler = (math.pi / 2, 0, 0); o.parent = e; return e
def huegel(b, p, bel=.1):
    s, k = grund(b, p, bel); g = 60; X, Y = np.meshgrid(np.linspace(-160, 160, g), np.linspace(-80, 200, g)); r = np.sqrt(X ** 2 + (Y * .8) ** 2); Z = -26 * np.clip((r - 22) / 90, 0, 1) ** 1.3 + .5 * np.sin(X * .11) * np.cos(Y * .09) * np.clip((r - 16) / 20, 0, 1); netz('wiese', np.stack([X, Y, Z], -1).reshape(-1, 3), [[j * g + i, j * g + i + 1, (j + 1) * g + i + 1, (j + 1) * g + i] for j in range(g - 1) for i in range(g - 1)], glatt('wiese', (.075, .115, .030), .95, .35, .12))
    st = glatt('podest', (.36, .28, .20), .9, .2, .3); dreh('podest', [(.0001, 1.6), (13, 1.6), (13.6, 1.4), (13.6, 0), (14.6, 0), (14.6, -2)], st, 10, (0, 1, 0)); si = glatt('ferne', (.085, .050, .085), .95, .1); B_ = Bau(); q = np.random.default_rng(3)
    for x in np.arange(-120, 120, 11.): h = q.uniform(14, 26); B_.lage(x, 150, 0); B_.box('f', (0, 0, h / 2 - 26), (11.5, 8, h + 10)); B_.netz('f', [(-6, 0, h - 21), (6, 0, h - 21), (0, 0, h - 21 + q.uniform(7, 13))], [(0, 1, 2)])
    for x, h in ((-46, 62), (-36, 62), (30, 54)): B_.lage(x, 152, 0); B_.box('f', (0, 0, h / 2 - 26), (6, 6, h)); B_.netz('f', [(-4, 0, h - 26), (4, 0, h - 26), (0, 0, h - 8)], [(0, 1, 2)])
    B_.fertig(dict(f=si)); himmelsbild((.10, .13, .36), (1., .36, .14), (1., .50, .30), 1.0, (.70, .55, .75), .42, .50); so = sonne((-26, 34, 17), 5.2, (1, .55, .26), 2.); fu = licht((-14, -26, 20), (0, 0, 9), 16000, (1, .74, .55), 12); return s, k
# ---- Wand mit Hüten
def hutwand(b, p, zahl=15, ab=5.0):
    s, k = grund(b, p, .05); B_ = Bau(); B_.lage(0, 0, 0); M = dict(wand=glatt('hwand', (.075, .230, .255), .9, .10, .15), leiste=glatt('hleiste', (.20, .080, .030), .5, .2, .5), pflock=glatt('pflock', (.30, .14, .055), .5, .2, 1.), tafel=glatt('htafel', (.13, .055, .022), .5, .2, .4), zettel=glatt('zettel', (.72, .62, .44), .9, .08)); L = zahl * ab
    B_.box('wand', (L / 2, -1, 14), (L + 120, 1, 60)); B_.box('leiste', (L / 2, .15, 15.0), (L + 120, .8, 1.6)); B_.box('leiste', (L / 2, .15, 6.2), (L + 120, .8, .8)); [B_.box('tafel', (x, -.1, 2.6), (4.7, .5, 6.6)) for x in np.arange(-30, L + 30, 5.)]; [B_.box('zettel', (i * ab, -.2, 10.4), (2.5, .3, 1.5)) for i in range(zahl)]; [B_.box('tinte', (i * ab - .15 * j, -.02, 10.7 - .42 * j), (1.7 - .3 * j, .04, .12)) for i in range(zahl) for j in range(2)]; M['tinte'] = glatt('zeile', (.05, .035, .025), .9); B_.fertig(M, .08); r = np.random.default_rng(11); H = []
    for i in range(zahl):
        o = dreh('pflock', [(.0001, 0), (.20, 0), (.20, .95), (.32, 1.02), (.32, 1.20), (.0001, 1.25)], M['pflock'], 20, (0, 0, 0)); o.location = (i * ab, -.4, 15.2); o.rotation_euler = (math.radians(82), 0, 0); art = ('filz', 'filz', 'filz', 'kappe')[i % 4]; kr_, ho_ = ((1.62, 1.0), (1.42, 1.65), (2.0, .85), (1.5, 1.1))[i % 4]; c = [(.22, .10, .04), (.50, .42, .28), (.10, .16, .30), (.13, .13, .12), (.26, .035, .05), (.38, .26, .06), (.10, .22, .10), (.30, .13, .30)][(i * 5 + i // 7) % 8]; e = hutding(f'h{i}', HUT if i == zahl - 1 else c, 1.62 if i == zahl - 1 else kr_, .95 if i == zahl - 1 else ho_, 'filz' if i == zahl - 1 else art, 1.18); H.append(e)
    himmelsbild(amb=(.92, .88, 1.), ambst=.55); return s, k, H, ab
def haenge(e, x, z=14.3, y=-1.45, w=0., kipp=66): e.location = (x, y, z); e.rotation_euler = (math.radians(kipp), 0, math.radians(w))
# ---- das große Tor
def tor(b, p, bel=.05):
    s, k = grund(b, p, bel); B_ = Bau(); B_.lage(0, 20, 0); M = dict(wand=glatt('pwand', (.165, .030, .040), .85, .10, .12), sockel=glatt('psockel', (.095, .018, .024), .7, .1), gold=metall((.78, .50, .16), .30, name='tgold'), marmor=glatt('saeule', (.58, .52, .46), .35, .12, .25, .5), licht=licht_stoff('torlicht', (1, .70, .34), 2.6)[0], tuer=glatt('ttuer', (.115, .045, .018), .45, .2, .25, .5)); TB, TH = 12., 44.
    for q in (-1, 1):
        B_.box('wand', (q * (TB + 30), -.5, 40), (60, 1, 80)); B_.box('sockel', (q * (TB + 30), .2, 4), (60, 1.2, 8)); B_.box('gold', (q * (TB + 1.0), .8, TH / 2), (2.0, 2.2, TH)); B_.box('gold', (q * (TB + 30), .5, 8.2), (60, 1.2, .5))
        for x in (19, 34): B_.box('marmor', (q * x, 2.4, 2), (6.4, 6.4, 4)); B_.box('marmor', (q * x, 2.4, 61), (6.4, 6.4, 4))
    B_.box('wand', (0, -.5, TH + 18), (2 * TB, 1, 36)); B_.box('gold', (0, .8, TH + 1), (2 * TB + 5, 2.4, 2.4)); B_.box('gold', (0, 1.0, TH + 5.5), (9, 1.6, 5)); B_.box('licht', (0, -16, TH / 2), (60, .4, TH + 20)); B_.fertig(M, .12)
    for q in (-1, 1):
        for x in (19, 34): dreh('saeule', [(2.7, 4), (2.5, 6), (2.2, 34), (2.1, 59)], M['marmor'], 32, (q * x, 17.6, 0))
    D = []
    for q in (-1, 1):       # Flügel, Drehpunkt außen
        e = bpy.data.objects.new('fluegel', None); bpy.context.scene.collection.objects.link(e); e.location = (q * TB, 19.6, 0); v = -q; o = quader((v * TB / 2, 0, TH / 2), (TB - .05, 1.0, TH), M['tuer'], .1); o.parent = e
        for z in (6.5, 17.5, 28.5, 38.5): o = quader((v * TB / 2, -.55, z), (TB - 3.0, .35, 8.6 if z < 38 else 7.), M['tuer'], .25); o.parent = e; o = quader((v * TB / 2, -.80, z), (TB - 5.0, .25, 6.4 if z < 38 else 4.8), M['gold'], .2); o.parent = e; o = quader((v * TB / 2, -.95, z), (TB - 5.6, .2, 5.8 if z < 38 else 4.2), M['tuer'], .2); o.parent = e
        o = dreh('ring', [(1.0 + .16 * math.cos(a), .16 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 13)], M['gold'], 32, (0, 0, 0)); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (v * (TB - 1.7), -1.25, 13.2); o.parent = e; D.append((e, q))
    netz('boden', [(-90, -90, 0), (90, -90, 0), (90, 60, 0), (-90, 60, 0)], [(0, 1, 2, 3)], fliesen((.46, .40, .34), (.075, .050, .055), 6.)); te = glatt('teppich', (.40, .018, .022), .95, .1, .3); quader((0, -25, .08), (11, 90, .16), te, .03); [quader((q * 5.0, -25, .10), (.5, 90, .17), M['gold'], .02) for q in (-1, 1)]; himmelsbild(amb=(1, .84, .78), ambst=.42); return s, k, D
def krone(m): 
    V, F, n = [], [], 80
    for i in range(n): a = 2 * math.pi * i / n; z = .95 + .75 * abs(math.cos(a * 4)) ** 3; V += [(1.08 * math.sin(a), 1.08 * math.cos(a), 0), (1.16 * math.sin(a), 1.16 * math.cos(a), z)]; j = (i + 1) % n; F.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
    o = netz('krone', V, F, m); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .10; return o
