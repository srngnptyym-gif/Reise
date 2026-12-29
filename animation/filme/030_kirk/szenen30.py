# Charlie Kirk, sachlicher Film: alle Einstellungen. szenen30.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden). Bausteine aus 029_henker/teil2, Schnittplan von hier
import os, sys, types; T3 = os.path.dirname(os.path.abspath(__file__)); _p = os.path.abspath(T3 + '/../029_henker/teil2')
_m = types.ModuleType('schlicht'); _m.__file__ = _p + '/schlicht.py'; sys.modules['schlicht'] = _m; exec(compile(open(_m.__file__).read().replace("T2 + '/ton/plan.json'", repr(T3 + '/ton/plan.json')), _m.__file__, 'exec'), _m.__dict__)
from orte2 import *; import time; import szenen29 as S1
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def stoss(t, t0, a=.10, f=60): return a * math.exp(-max(t - t0, 0) * 9) * math.sin(max(t - t0, 0) * f) * (t > t0)
BETON, HELL, GLAS_, HOLZ = (.42, .40, .37), (.56, .47, .37), (.05, .09, .13), (.20, .085, .035)
STOFF = dict(weiss=(.80, .79, .76), k_blau=(.045, .13, .26), k_rot=(.33, .045, .035), k_gruen=(.06, .17, .09), k_grau=(.20, .21, .23), k_sand=(.50, .37, .20), k_dunkel=(.018, .020, .026), k_lila=(.15, .07, .20))
for n, c in STOFF.items(): FARBE[n] = c; F_[n] = (c, c)
HF = ((.16, .075, .03), (.045, .026, .015), (.30, .17, .07), (.09, .045, .022), (.55, .36, .15), (.03, .018, .012))
for i, (n, s) in enumerate((('kirk', 'weiss'), ('m1', 'k_blau'), ('m2', 'k_rot'), ('m3', 'k_grau'), ('m4', 'k_sand'), ('m5', 'k_gruen'), ('m6', 'k_lila'), ('dunkel', 'k_dunkel'), ('frau', 'weiss'), ('mutter', 'k_blau'), ('vater_', 'k_grau'))): ART[n] = dict(k='mann', stoff=s, rock=(8.3, .10), hut=None, kragen=0, guertel=0); HAAR[n] = HF[(i + 1) % 6] if n not in ('kirk', 'frau', 'mutter') else dict(kirk=(.10, .05, .022), frau=(.52, .30, .095), mutter=(.12, .055, .024))[n]
def tag(st=4.4, von=(-60, -70, 95), bel=.25): himmelsbild(oben=(.05, .19, .50), unten=(.50, .66, .80), amb=(.50, .66, 1.), ambst=.42); return sonne(von, st, (1, .84, .62), 1.2)
def langhaar(c, x, y, z, unten=5.2, r=1.45):       # glattes langes Haar von hinten
    m = glatt('langhaar', c, .62, .04, .9, .2); e = dreh('langhaar', [(.0001, 1.25), (.75, 1.12), (1.15, .75), (r * .92, .1), (r, -1.4), (r * 1.06, -3.2), (r * .95, -unten + .5), (r * .6, -unten), (.0001, -unten + .1)], m, 48, (0, 0, 0)); e.scale = (1., .74, 1.); e.location = (x, y, z); return e
# ---- der Platz im Kleinen: 1 Einheit = 1 Meter
class Leute:       # viele einfache Figuren, jede läuft für sich
    P_ = [(.02, 0), (.20, .05), (.27, .75), (.36, 1.28), (.16, 1.46)]; K_ = [(.13, 1.42), (.21, 1.56), (.235, 1.72), (.17, 1.88), (.01, 1.94)]
    def __init__(s, n=1500, saat=4):
        r = np.random.default_rng(saat); w = np.radians(r.uniform(-78, 78, n * 3)); d = 9 + 33 * r.random(n * 3) ** .62; X = np.stack([d * np.sin(w), -d * np.cos(w)], 1); q = [];
        for p in X:
            if len(q) < n and all((p[0] - u[0]) ** 2 + (p[1] - u[1]) ** 2 > .75 for u in q[-400:]): q.append(p)
        s.X = np.array(q); s.n = len(s.X); s.r = r.uniform(.8, 1.3, s.n); s.v = r.uniform(.05, .32, s.n); a = np.arctan2(s.X[:, 1], s.X[:, 0]) + r.normal(0, .35, s.n); s.d = np.stack([np.cos(a), np.sin(a)], 1); s.ph = r.uniform(0, 7, s.n); s.gr = r.uniform(1.2, 1.5, s.n); s.f = r.integers(0, 6, s.n); s.O = []
        for prof, wahl, m in [(s.P_, s.f == i, glatt(f'jacke{i}', c, .8, .05)) for i, c in enumerate([STOFF[k] for k in ('k_blau', 'k_rot', 'k_grau', 'k_sand', 'k_gruen', 'weiss')])] + [(s.K_, s.f >= 0, mat('kopfschwarz', Base_Color=(.012, .010, .010, 1), Roughness=.9))]:
            ix = np.where(wahl)[0]; V = np.array([(x * math.cos(b), x * math.sin(b), z) for x, z in prof for b in np.linspace(0, 2 * math.pi, 8, False)]); F = [[i * 8 + j, i * 8 + (j + 1) % 8, (i + 1) * 8 + (j + 1) % 8, (i + 1) * 8 + j] for i in range(len(prof) - 1) for j in range(8)]; F = (np.array(F)[None] + (np.arange(len(ix)) * len(V))[:, None, None]).reshape(-1, 4); s.O.append((netz('leute', np.tile(V, (len(ix), 1)), F.tolist(), m), ix, V))
    def setze(s, weg, duck=0.):       # weg: wie weit jeder gelaufen ist (Meter), duck: 0 bis 1
        weg = np.broadcast_to(weg, s.n); P = s.X + s.d * weg[:, None]; h = np.abs(np.sin(weg * 1.7 + s.ph)) * .16 * np.minimum(1, weg); g = s.gr * (1 - .42 * duck)
        for o, ix, V in s.O: Q = V[None] * np.stack([s.gr[ix], s.gr[ix], g[ix]], 1)[:, None]; Q = Q + np.stack([P[ix, 0], P[ix, 1], h[ix]], 1)[:, None]; o.data.vertices.foreach_set('co', Q.astype(np.float32).ravel()); o.data.update()
def campus(b, p, leute=1500, abend=False):
    s, k = grund(b, p, -.12); tag(6.2, (-85, -40, 62)); B_ = Bau(); M = dict(platz=glatt('platz', (.42, .335, .245), .95, .12, .08), wiese=glatt('wiese_', (.10, .19, .055), .95, .3, .10), beton=glatt('beton', HELL, .85, .12, .1), glas=mat('glas_', Base_Color=(*GLAS_, 1), Roughness=.12), dach=glatt('dachfl', (.33, .32, .31), .9, .15, .1), stufe=glatt('stufe_', (.54, .50, .44), .9, .1))
    B_.box('platz', (0, 0, -.6), (124, 124, 1.2)); [B_.box('wiese', (x, y, -.5), g) for x, y, g in ((0, 150, (500, 176, 1.1)), (0, -262, (500, 400, 1.1)), (-160, 0, (196, 124, 1.1)), (160, 0, (196, 124, 1.1)))]
    def halle(x, y, g, h, n):       # Gebäude mit Fensterbändern; Lage mit y nach vorn negativ
        B_.box('beton', (x, y, h / 2), (g[0], g[1], h)); B_.box('dach', (x, y, h + .1), (g[0] - 1.6, g[1] - 1.6, .7)); [B_.box('beton', (x + q * (g[0] / 2 - .3), y, h + .5), (.6, g[1], 1.2)) for q in (-1, 1)]; [B_.box('beton', (x, y + q * (g[1] / 2 - .3), h + .5), (g[0], .6, 1.2)) for q in (-1, 1)]
        for i in range(n): z = (i + .55) * h / n; [B_.box('glas', (x, y + q * g[1] / 2, z), (g[0] - 4, .3, h / n * .5)) for q in (-1, 1)]; [B_.box('glas', (x + q * g[0] / 2, y, z), (.3, g[1] - 4, h / n * .5)) for q in (-1, 1)]
    halle(0, -58, (92, 26), 24, 4); halle(-76, 8, (24, 70), 17, 3); halle(77, 14, (24, 62), 20, 4); halle(0, 112, (70, 24), 16, 3); O = B_.fertig(M, .15); r = np.random.default_rng(2); la, st = glatt('laub', (.07, .17, .045), .95, .35, .5), glatt('stamm', (.12, .07, .04), .9)
    for x, y in ((-46, -34), (46, -30), (-52, 26), (50, 40), (-34, 66), (30, 70), (-16, 74), (56, -4), (-54, -4), (44, 92), (-46, 96), (52, 122), (-50, 130), (14, 138), (-12, 142), (66, 104), (74, 126), (62, 146), (84, 108)): h = r.uniform(5, 8); dreh('stamm', [(.5, 0), (.4, h * .5), (.0001, h * .55)], st, 8, (x, -y, 0)); dreh('laub', [(.0001, h * .35), (h * .34, h * .45), (h * .46, h * .75), (h * .38, h * 1.05), (h * .18, h * 1.25), (.0001, h * 1.3)], la, 14, (x, -y, 0))
    X = np.linspace(-700, 700, 90); H = 70 + 55 * np.abs(np.sin(X * .011 + 1)) + 26 * np.abs(np.sin(X * .037)) + 9 * np.sin(X * .13); V = [(x, 620 - .0 * i, z) for x, h in zip(X, H) for i, z in enumerate((-40, h))]; netz('berge', V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(89)], mat('berge', Base_Color=(.16, .20, .27, 1), Roughness=1., Emission_Color=(.20, .27, .38, 1), Emission_Strength=.45), False)
    zelt_klein(); return s, k, Leute(leute) if leute else None
def zelt_klein(x=0, y=0, gr=1.):
    w = glatt('plane', (.86, .85, .82), .7, .03); a = 2.7; V = [(-a, -a, 3.0), (a, -a, 3.0), (a, a, 3.0), (-a, a, 3.0), (0, 0, 4.6)] + [(q * a, v * a, 2.6) for q, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; netz('zelt', V, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (5, 6, 1, 0), (6, 7, 2, 1), (7, 8, 3, 2), (8, 5, 0, 3)], w, False); [quader((q * a, v * a, 1.5), (.14, .14, 3.0), w, .02) for q in (-1, 1) for v in (-1, 1)]
# ---- der Platz in Lebensgröße: 1 Einheit = 10 Zentimeter
def platz(b, p, bel=-.1, hinten=True):
    s, k = grund(b, p, bel); tag(5.8, (-70, -46, 72)); netz('boden', [(-900, -300, 0), (900, -300, 0), (900, 900, 0), (-900, 900, 0)], [(0, 1, 2, 3)], glatt('platz_', (.42, .335, .245), .95, .12, .03)); B_ = Bau(); M = dict(beton=glatt('beton_', HELL, .85, .12, .02), glas=mat('glas2', Base_Color=(*GLAS_, 1), Roughness=.15), stufe=glatt('stufe2', (.52, .48, .42), .9, .1, .05))
    if hinten:
        B_.lage(0, 430, 0); B_.box('beton', (0, 0, 110), (900, 30, 220)); [B_.box('glas', (x, 15, z), (54, 3, 34)) for x in range(-390, 420, 65) for z in (40, 95, 150)]
        for i in range(4): B_.lage(0, 150 + 24 * i, 0); B_.box('stufe', (0, 0, 3 * i + 1.5), (900, 24, 6 * i + 3))
    B_.fertig(M, .2); la, st = glatt('laub_', (.075, .18, .05), .95, .35, .05), glatt('stamm_', (.12, .07, .04), .9)
    for x, y, h in ((-120, 250, 90), (115, 270, 100), (-230, 300, 100), (230, 250, 90), (30, 330, 95)): dreh('stamm', [(3, 0), (2.4, h * .5), (.0001, h * .52)], st, 10, (x, y, 0)); dreh('laub', [(.0001, h * .35), (h * .32, h * .45), (h * .44, h * .75), (h * .34, h * 1.05), (.0001, h * 1.25)], la, 20, (x, y, 0))
    return s, k
def zelt(x=0., y=0., a=17., h=27., hd=40.):
    w = glatt('plane2', (.86, .85, .82), .7, .04, .1); V = [(x + q * a, y + v * a, z) for z in (h, h - 3.2) for q, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(x, y, hd)]; netz('zelt', V, [(0, 1, 8), (1, 2, 8), (2, 3, 8), (3, 0, 8), (4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], w, False); [quader((x + q * a, y + v * a, h / 2), (.8, .8, h), w, .1) for q in (-1, 1) for v in (-1, 1)]
MA = ('m1', 'm2', 'm3', 'm4', 'm5', 'm6')
class Menge:       # sechs gerechnete Leute, weitere Reihen sind Kopien
    def __init__(s, D, h, x0=-13.5, ab=5.4, reihen=((3., 7.), (-1.5, 14.), (2., 21.), (-2., 28.)), arten=MA):
        s.F = [Puppe(a, (lambda t, i=i, x=x0 + ab * i: h(t, x, i)), D) for i, a in enumerate(arten)]
        co = bpy.data.collections.new('menge'); [co.objects.link(o) for f in s.F for o in f.obj]
        for dx, dy in [(0, 0)] + list(reihen):
            for q in (-1, 0, 1):
                if (dy, q) != (0, 0): e = bpy.data.objects.new('reihe', None); e.instance_type = 'COLLECTION'; e.instance_collection = co; e.location = (dx + q * ab * len(arten), dy, 0); bpy.context.scene.collection.objects.link(e)
    def zeit(s, t): [f.zeit(t) for f in s.F]
def duckt(t, x, i, t0, z=0., dreh=0.):       # steht und hört zu, geht bei t0 in Deckung
    q = float(weich((t - t0 - .05 - .035 * (i * 3 % 5)) / .34)); v = 1 if i % 2 else -1; return steht(t, x, z, dreh + v * 22 * q, .05 + 5.2 * q, (4 * (1 - q) + 26 * q, v * (8 + 20 * q), 0), 34 * q, 0, 0, i * 1.3)
def mikro(x, y, h=13.2, fuss=True, name='mikro'):       # Ständer mit Mikrofon, Ursprung am Fuß; Kapsel zeigt nach hinten (+y)
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e); s_ = metall((.10, .10, .11), .35, name='staender'); g = mat('gitter', Base_Color=(.16, .16, .17, 1), Metallic=.8, Roughness=.45); T = [dreh('fuss', [(.0001, 0), (2.0, 0), (2.0, .25), (.4, .45), (.0001, .45)], s_, 40, (0, 0, 0)), rohr([(0, 0, .3), (0, 0, h - .6)], .14, s_, 12)] if fuss else []; m = bpy.data.objects.new('kopf_m', None); bpy.context.scene.collection.objects.link(m); m.location = (0, 0, h); m.rotation_euler = (math.radians(-62), 0, 0)
    for o in (dreh('griff', [(.0001, -2.4), (.26, -2.4), (.34, -.2), (.40, 0), (.0001, 0)], s_, 24, (0, 0, 0)), dreh('kapsel', [(.0001, -.05), (.42, 0), (.62, .25), (.68, .62), (.60, 1.0), (.34, 1.26), (.0001, 1.32)], g, 32, (0, 0, 0)), dreh('ring', [(.63, .52), (.72, .54), (.72, .68), (.63, .70)], s_, 32, (0, 0, 0))): o.parent = m
    for o in T + [m]: o.parent = e
    e.location = (x, y, 0); return e
def faellt(e, t, t0, seite=1, dauer=.55):       # Ständer kippt um
    q = float(np.clip((t - t0) / dauer, 0, 1)); n = max(t - t0 - dauer, 0); e.rotation_euler = (0, math.radians(seite * (88 * q ** 2.1 - 5 * math.exp(-n * 9) * abs(math.sin(n * 22)))), math.radians(8 * q))
def kirk_sitzt(D, y=0.): return Puppe('kirk', lambda t: sitzend2(t, 0, 180, (2, 10 * math.sin(t * .8), 0), 0., ZUR), D)
def sitz(x, y, dreh_=0.):       # Klappstuhl mit niedriger Lehne
    m, s_ = glatt('sitz', (.030, .032, .040), .7, .1), metall((.30, .30, .32), .35, name='rahmen_'); e = bpy.data.objects.new('sitz', None); bpy.context.scene.collection.objects.link(e)
    for o in [quader((0, 0, 4.7), (4.4, 4., .45), m, .12), quader((0, 2.05, 8.3), (4.4, .4, 2.0), m, .15)] + [rohr([(q * 2.1, 1.9, 0), (q * 2.1, 2.1, 9.2)], .17, s_, 10) for q in (-1, 1)] + [rohr([(q * 2.1, -1.8, 0), (q * 2.1, -1.8, 4.6)], .17, s_, 10) for q in (-1, 1)]: o.parent = e
    e.location = (x, y, 0); e.rotation_euler = (0, 0, math.radians(dreh_)); return e
KN = .33       # Zeitpunkt des Knalls in der ersten Einstellung
@szene_
def schuss(b, p):
    s, k = platz(b, p); k.data.dof.aperture_fstop = 1.6; D = DA['schuss']; m = mikro(.6, -9.5, 13.0); M_ = Menge(D, lambda t, x, i: duckt(t, x, i, KN, -9, 0)); r = np.random.default_rng(3); vm = mat('vogel', Base_Color=(.02, .02, .025, 1), Roughness=.9); VO = []
    for i in range(16): e = netz('vogel', [(-2.4, 0, .9), (0, -.7, 0), (0, .9, 0), (2.4, 0, .9)], [(0, 1, 2), (3, 2, 1)], vm, False); VO.append((e, np.array([r.uniform(-34, 34), r.uniform(60, 120), r.uniform(20, 34)]), np.array([r.uniform(-28, 28), 12, r.uniform(26, 48)]), r.uniform(0, 6)))
    def g(t):
        M_.zeit(t); faellt(m, t, KN + .16, 1, .6); a = max(t - KN, 0)
        for e, p0, v, ph in VO: e.location = tuple(p0 + v * a); f = math.sin(t * 26 + ph); e.scale = (1, 1, .3 + 1.6 * f); e.hide_render = a <= 0
        u = t / D; ru = np.array([stoss(t, KN, .75, 58), 0, stoss(t, KN, .55, 71)]); kam(k, np.array([-1.0, -23.5 + 1.6 * u + .9 * math.exp(-a * 6) * (a > 0), 12.2]) + ru + wackel(t, .03), np.array([.1, 0, 12.9]) + ru * .6, 40, float(14.4 + 9.5 * weich(a / .5)), hoch=.10)
    return g
@szene_
def rennen(b, p):
    s, k, L = campus(b, p); D = DA['rennen']; k.data.dof.use_dof = False; k.data.clip_end = 3000
    def g(t): a = np.maximum(t + .45 - L.v, 0); L.setze(8.5 * L.r * a, 0.); u = float(weich((t + .2) / (D + .2))); kam(k, mische((10, -50, 27), (4, -66, 46), u) + wackel(t, .12), mische((0, -12, 1), (0, -8, 0), u), 30, 60, hoch=.10)
    return g
@szene_
def zurueck(b, p):       # die Zeit läuft zurück: alle kommen wieder und hören zu
    s, k, L = campus(b, p); D = DA['zurueck']; k.data.dof.use_dof = False; k.data.clip_end = 3000
    def g(t): q = float(np.clip(1 - t / 1.25, 0, 1)) ** 1.5; L.setze(20 * L.r * q); u = float(weich(t / D)); w = .55 * (1 - u); kam(k, np.array([72 * math.sin(w), -72 * math.cos(w), 50 - 12 * u]) + wackel(t, .10), (0, -8, 3 + 2 * u), 30, 60, hoch=.10)
    return g
def redner(b, p, D, fst=4.):       # Blick über seine Schulter in die Menge
    s, k = platz(b, p, 0.); k.data.dof.aperture_fstop = fst; zelt(0, 2); quader((0, 8.2, 7.2), (11, 5.4, .5), glatt('tisch_', (.70, .68, .64), .5, .06), .1); quader((0, 8.2, 3.5), (10.6, 5.0, 7.0), glatt('tuch_', (.035, .06, .12), .9, .08), .1); m = mikro(1.5, 7.6, 3.4); m.location = (1.5, 7.4, 7.45); m.rotation_euler = (0, 0, math.pi); f = kirk_sitzt(D); sitz(0, -.6, 180); return s, k, f
@szene_
def zelt_(b, p):
    D = DA['zelt']; s, k, f = redner(b, p, D); M_ = Menge(D, lambda t, x, i: steht(t, x, -34, (-1) ** i * 6, kopf=(0, -x * .8, 0), ph=i))
    def g(t): f.zeit(t); M_.zeit(t); u = float(weich((t + .2) / (D + .2))); kam(k, mische((-7.5, -31, 17.5), (-4.0, -25, 16.2), u) + wackel(t, .03), mische((.5, 4, 13.6), (.8, 6, 13.2), u), 33, float(31 - 6 * u), hoch=.05)
    return g
SZ['zelt'] = SZ.pop('zelt')
@szene_
def person(b, p):       # zwei Blicke: nah von hinten, dann die Zuhörer
    D = DA['person']; s, k, f = redner(b, p, D, 2.8); M_ = Menge(D, lambda t, x, i: steht(t, x, -34, (-1) ** i * 6, kopf=(-2 + 7 * max(0, math.sin(t * 2.2 + i * 2)) * (i % 3 == 0), -x * .8, 0), ph=i)); w = wort('person', 'und') - .08
    def g(t):
        f.zeit(t); M_.zeit(t)
        if t < w: u = t / w; kam(k, np.array([4.6 - 1.2 * u, -13.2 + .8 * u, 13.8]) + wackel(t, .02), (.3, 0, 13.0), 40, 13.2, hoch=.05)
        else: u = (t - w) / (D - w); kam(k, np.array([-9 + 7 * u, 14.5, 14.6]) + wackel(t, .03), (-4 + 6 * u, 38, 13.0), 34, 21, hoch=.05)
    return g
@szene_
def frage(b, p):       # aus der Menge: jemand fragt, er antwortet. Beim Schuss kippt das Mikrofon
    s, k = platz(b, p, 0.); D = DA['frage']; k.data.dof.aperture_fstop = 3.2; w = wort('frage', 'Schuss'); zelt(0, 40); f = Puppe('kirk', lambda t: sitzend2(t, 0, 0, (2, 6 * math.sin(t), 0), 0., -40), D); quader((0, 34.2, 7.2), (11, 5.4, .5), glatt('tisch_', (.70, .68, .64), .5, .06), .1); quader((0, 34.2, 3.5), (10.6, 5.0, 7.0), glatt('tuch_', (.035, .06, .12), .9, .08), .1); q = Puppe('m1', lambda t: duckt(t, -1.6, 1, w, 0, 180), D); m = mikro(-1.4, 3.2, 14.2); m.rotation_euler = (0, 0, math.pi); L = [Puppe(a, lambda t, x=x, z=z, i=i: duckt(t, x, i, w, z, 180), D) for i, (a, x, z) in enumerate((('m4', -8.6, -3), ('m2', 6.8, -4), ('m5', 11.6, -9), ('m3', -13, -8)))]
    for o in f.obj: o.hide_render = False
    du = bpy.data.objects.new('du', None); bpy.context.scene.collection.objects.link(du); du.location = (-1.4, 3.2, 0); m.parent = du; m.location = (0, 0, 0)
    def g(t):
        f.zeit(t); q.zeit(t); [e.zeit(t) for e in L]; faellt(m, t, w + .16, -1, .6); m.rotation_euler = (m.rotation_euler[0], m.rotation_euler[1], math.pi); a = max(t - w, 0); aus = a > .16
        for o in f.obj: o.hide_render = aus       # im Moment des Schusses ist er nicht mehr zu sehen
        ru = np.array([stoss(t, w, .75, 58), 0, stoss(t, w, .55, 71)]); u = t / D; z = a > .16; kam(k, (np.array([5.6 - 1.6 * u, -22 + 2.5 * u, 17.0]) if not z else np.array([-16., -14., 5.5])) + ru + wackel(t, .03), np.array([-.6, 14, 12.6] if not z else [2., 6, 6.5]) + ru * .6, 34 if not z else 30, 26 if not z else 21, hoch=.05)
    return g
@szene_
def stuhl_(b, p):       # der leere Platz
    s, k = platz(b, p, -.55); D = DA['stuhl']; k.data.dof.aperture_fstop = 3.2; zelt(0, 2); sitz(0, 0, 24); quader((-9.4, 3, 7.2), (6, 5.4, .5), glatt('tisch_', (.70, .68, .64), .5, .06), .1); quader((-9.4, 3, 3.5), (5.6, 5.0, 7.0), glatt('tuch_', (.035, .06, .12), .9, .08), .1); m = mikro(3.4, -3.4, 1.0, False); m.location = (3.6, -4.2, .7); m.rotation_euler = (math.radians(62), 0, math.radians(115))
    def g(t): u = float(weich((t + .3) / (D + .3))); kam(k, mische((1.2, -27, 11.5), (.8, -21.5, 11.0), u) + wackel(t, .02), (.5, 0, 7.2), 34, float(27 - 5.5 * u), hoch=.12)
    return g
SZ['stuhl'] = SZ.pop('stuhl')
# ---- das Dach
def dachlage(b, p): s, k, L = campus(b, p, 900); k.data.dof.use_dof = False; k.data.clip_end = 3000; return s, k, L
@szene_
def dach(b, p):       # Bau mit y nach vorn: das Gebäude steht bei y = -112
    s, k, L = dachlage(b, p); D = DA['dach']; w = wort('dach', 'Dach') - .45; L.setze(0.); rm, _ = licht_stoff('linie', (1., .30, .06), 5.); A, E = np.array([4., -101, 17.6]), np.array([0, 0, 2.0]); ln = rohr([(0, 0, 0), (0, 0, 1)], .22, rm, 8); d = Vector(tuple(E - A)); ln.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); ln.location = tuple(A); pk = dreh('punkt', [(.0001, -.9), (.9, 0), (.0001, .9)], rm, 20, tuple(A))
    def g(t): q = float(np.clip((t - w) / .40, 0, 1)); ln.scale = (1, 1, max(q, .001) * d.length); ln.hide_render = q <= 0; pk.hide_render = t < w - .15; u = float(weich((t + .35) / (D + .35))); kam(k, mische((26, -52, 13), (17, -150, 46), u) + wackel(t, .12), mische((0, -100, 10), (0, -62, 4), u), 32, 60, hoch=.08)
    return g
@szene_
def flucht(b, p):       # eine dunkle Gestalt läuft über das Dach und verschwindet
    s, k, L = dachlage(b, p); D = DA['flucht']; [setattr(o, 'hide_render', True) for o, _, _ in L.O]; m = mat('gestalt', Base_Color=(.008, .008, .010, 1), Roughness=.9); e = dreh('gestalt', [(.02, 0), (.24, .05), (.32, .8), (.42, 1.3), (.16, 1.5), (.24, 1.62), (.26, 1.8), (.01, 2.0)], m, 16, (0, 0, 0)); e.scale = (1.7,) * 3
    def g(t):
        x = 2 + 34 * min(t / .74, 1); a = max(t - .74, 0); e.location = (x + 9 * a, -106, 16.5 + abs(math.sin(t * 17)) * .5 + 6 * a - 70 * a * a); e.rotation_euler = (0, math.radians(14), 0); u = t / D; kam(k, np.array([34 + 6 * u, -150, 27]) + wackel(t, .12), (17 + 14 * u, -106, 14), 40, 60, hoch=.06)
    return g
# ---- die Suche
@szene_
def foto(b, p):       # Bild einer Überwachungskamera im Treppenhaus
    s, k = grund(b, p, .1); D = DA['foto']; B_ = Bau(); B_.lage(0, 0, 0); M = dict(w=glatt('twand', (.36, .37, .38), .9, .12, .06), s=glatt('tstufe', (.24, .25, .26), .8, .1), g=metall((.12, .12, .13), .4, name='tgel'))
    for i in range(12): B_.box('s', (0, -6 * i + 6, 1.7 * i + .85), (30, 6, 1.7 * i + 1.7 if False else 1.7))
    B_.box('w', (0, -74, 30), (60, 2, 90)); B_.box('w', (-17, -30, 30), (2, 130, 90)); B_.box('w', (17, -30, 30), (2, 130, 90)); B_.box('s', (0, 40, -.5), (60, 70, 1)); O = B_.fertig(M, .08); [rohr([(q * 14.5, 0, 11), (q * 14.5, 66, 29.7)], .5, M['g'], 10) for q in (-1, 1)]; [rohr([(q * 14.5, 12 * i, 2.4 + 3.4 * i), (q * 14.5, 12 * i, 14.4 + 3.4 * i)], .3, M['g'], 8) for q in (-1, 1) for i in range(6)]; himmelsbild(amb=(.8, .86, 1.), ambst=.35); licht((0, 10, 46), (0, 12, 0), 30000, (.92, .96, 1.), 14); f = Puppe('dunkel', lambda t: steht(t, 0, 0, 180, .5, (12, 0, 0), 10), D); HU = hutding('kappe_d', (.012, .012, .015), 1.25, .8, 'filz', 1.02); y0 = koerper('mann').v[:koerper('mann').nk, 1].max()
    def g(t): f.zeit(t); st = math.floor(t * 2.6); y, z = 14 + 6 * (st + weich((t * 2.6 - st) / .6)), 1.7 * (st + weich((t * 2.6 - st) / .6)) + 5.1; [setattr(o, 'location', (1.5, y, z)) for o in f.obj]; h = f.kopf(); HU.location = (h[0] + 1.5, h[1] + y, h[2] + z + .55); HU.rotation_euler = (math.radians(-10), 0, 0); kam(k, (-11.5, -14, 44), (1.6, 27, 15.5), 44, 60, hoch=.05)
    return g
@szene_
def eltern(b, p):       # zwei Menschen vor dem Fernseher
    s, k = grund(b, p, .35); D = DA['eltern']; k.data.dof.aperture_fstop = 4.; B_ = Bau(); B_.lage(0, 24, 0); M = dict(w=glatt('zwand', (.060, .075, .10), .9, .10, .08), h=glatt('zholz', (.13, .06, .03), .6, .2, .3), d=mat('zdunkel', Base_Color=(.01, .01, .012, 1), Roughness=.4)); B_.box('w', (0, -1, 25), (140, 1, 60)); B_.box('h', (0, 2, 3.2), (30, 5, 6.4)); B_.box('d', (0, 1.4, 16.4), (25, .8, 15.4)); B_.fertig(M, .1); netz('boden', [(-90, -90, 0), (90, -90, 0), (90, 40, 0), (-90, 40, 0)], [(0, 1, 2, 3)], glatt('zboden', (.10, .055, .032), .6, .2)); himmelsbild(amb=(.4, .5, .8), ambst=.10); lm, ls = licht_stoff('schirm', (.62, .76, 1.), 1.7); sm = mat('sil', Base_Color=(.004, .004, .006, 1), Roughness=1.); gm = licht_stoff('schirm2', (.32, .42, .60), 1.0)[0]
    q = quader((0, 21.9, 16.4), (24, .1, 14.2), lm, 0.); [quader((0, 21.8, 9.8 + 1.5 * i), (22 - 2.6 * i, .06, .5), gm, 0.) for i in range(5)]; o = dreh('sil', [(.0001, -5.2), (1.9, -5.2), (2.2, -1.0), (2.0, 1.2), (.6, 1.9), (1.05, 2.5), (1.15, 3.4), (.8, 4.2), (.0001, 4.4)], sm, 32, (0, 0, 0)); o.scale = (1, .02, 1); o.location = (.6, 21.75, 15.2); c = quader((.2, 21.7, 18.5), (2.9, .04, .35), sm, 0.); w = wort('eltern', 'erkennen'); w2 = wort('eltern', 'Sohn'); li = licht((0, 20, 17), (0, 0, 12), 30000, (.62, .78, 1.), 14); li2 = spot((-16, -26, 26), (0, 0, 12), 9000, (1, .70, .42), 50, 1.)
    va = Puppe('vater_', lambda t: steht(t, 4.3, 0, 180, kopf=(2 + 10 * z_(t, w2, w2 + .5), 26 * z_(t, w + .2, w + .7), 0)), D); mu = Puppe('mutter', lambda t: steht(t, -4.3, .4, 180, kopf=(2 + 14 * z_(t, w2, w2 + .5), -26 * z_(t, w + .35, w + .85), 0), ph=1), D); y0 = koerper('mann').v[:koerper('mann').nk, 1].max(); lh = langhaar((.12, .055, .024), -4.3, -.25, y0 - 1.25)
    def g(t): va.zeit(t); mu.zeit(t); lh.rotation_euler = (0, 0, math.radians(-14 * z_(t, w + .35, w + .85))); fl = 1 + .10 * math.sin(t * 9) + .06 * math.sin(t * 17); li.data.energy = 30000 * fl; ls.default_value = 1.7 * fl; u = float(weich((t + .2) / (D + .2))); kam(k, mische((0, -34, 14.5), (0, -23, 15.2), u) + wackel(t, .02), mische((0, 6, 13.6), (0, 8, 15.0), u), 34, float(34 - 11 * u), hoch=.06)
    return g
@szene_
def haft(b, p):       # das Gitter fährt zu
    s, k = grund(b, p, .15); D = DA['haft']; w = wort('haft', 'Haft') - .05; B_ = Bau(); B_.lage(0, 26, 0); M = dict(w=glatt('gwand', (.30, .32, .34), .9, .14, .08), b=glatt('gboden', (.16, .17, .18), .6, .15), l=licht_stoff('roehre', (.86, .94, 1.), 6.)[0]); B_.box('w', (0, -1, 25), (90, 1, 60)); B_.box('w', (0, 3, 6.0), (26, 7, 1.2)); B_.box('l', (0, 0, 38), (16, .6, .8)); [B_.lage(q * 22, 0, 90 * -q).box('w', (0, -.5, 25), (90, 1, 60)) for q in (-1, 1)]; B_.fertig(M, .1); netz('boden', [(-60, -60, 0), (60, -60, 0), (60, 40, 0), (-60, 40, 0)], [(0, 1, 2, 3)], M['b']); himmelsbild(amb=(.7, .8, 1.), ambst=.25); licht((0, 12, 36), (0, 10, 0), 24000, (.88, .95, 1.), 10); f = Puppe('dunkel', lambda t: steht(t, 0, 0, -8, kopf=(20, 0, 0)), D); [setattr(o, 'location', (0, 12, 0)) for o in f.obj]; ei = metall((.055, .058, .065), .38, name='gitter_'); e = bpy.data.objects.new('gitter', None); bpy.context.scene.collection.objects.link(e)
    for o in [rohr([(x, 0, 0), (x, 0, 40)], .42, ei, 12) for x in np.arange(-19, 19.1, 3.17)] + [quader((0, 0, z), (39.5, 1.0, 1.2), ei, .1) for z in (3, 20.5, 36)]: o.parent = e
    spot((-12, -34, 30), (0, 6, 12), 36000, (.80, .90, 1.), 44, .5, .7)
    def g(t): f.zeit(t); q = float(np.clip((t - w + .62) / .62, 0, 1)); n = max(t - w, 0); e.location = (42 * (1 - q ** 1.8) + .5 * math.exp(-n * 12) * math.sin(n * 60) * (n > 0), 0, 0); u = t / D; kam(k, np.array([1.5 - 1.5 * u, -31 + 3 * u, 14.6 + stoss(t, w, .16)]) + wackel(t, .02), (0, 6, 12.2), 32, 42, hoch=.06)
    return g
# ---- das Gericht
def saal(b, p, bel=.05):
    s, k = grund(b, p, bel); B_ = Bau(); B_.lage(0, 44, 0); M = dict(w=glatt('swand', (.15, .068, .030), .5, .22, .10, .4), l=glatt('sleiste', (.085, .036, .016), .5, .2, .2), p=glatt('spult', (.22, .100, .042), .45, .2, .2, .5), g=metall((.80, .56, .20), .32, name='sgold'), s=glatt('sleder', (.030, .012, .010), .5, .2, .4)); B_.box('w', (0, -1, 40), (200, 1, 90)); [B_.box('l', (x, .3, 30), (1.4, 1.2, 70)) for x in range(-84, 90, 14)]; B_.box('l', (0, .5, 9), (200, 1.6, 2)); B_.box('p', (0, 9, 9), (52, 13, 18)); B_.box('l', (0, 9, 18.4), (54, 14.5, 1.2)); [B_.box('l', (x, 15.8, 9), (10, .6, 12)) for x in (-20, -7, 7, 20)]; B_.fertig(M, .15); quader((0, 41.4, 25), (13, 1.6, 20), M['p'], .7); quader((0, 40.3, 25.4), (10.4, 1.6, 16.4), M['s'], .75); [dreh('niete', [(.0001, 0), (.24, 0), (.18, .16), (.0001, .2)], M['g'], 12, (0, 0, 0)).__setattr__('matrix_world', Matrix.Translation((q * 5.6, 40.55, 18.4 + 1.75 * i)) @ Matrix.Rotation(math.pi / 2, 4, 'X')) for q in (-1, 1) for i in range(9)]
    o = dreh('siegel_', [(.0001, 0), (5.2, 0), (5.6, .4), (5.2, .8), (4.4, .6), (.0001, .6)], M['g'], 48, (0, 0, 0)); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 43.4, 46); netz('boden', [(-140, -90, 0), (140, -90, 0), (140, 50, 0), (-140, 50, 0)], [(0, 1, 2, 3)], glatt('sboden', (.10, .075, .055), .55, .15, .1)); himmelsbild(amb=(.9, .86, .80), ambst=.30); spot((-30, -20, 60), (0, 30, 20), 260000, (1, .86, .68), 50, 1.2, .8); licht((26, 10, 50), (0, 20, 14), 40000, (1, .82, .62), 14); return s, k, M
@szene_
def gericht(b, p):
    s, k, M = saal(b, p); D = DA['gericht']; quader((0, 7, 7.6), (24, 6, .7), M['p'], .1); quader((0, 9.6, 3.8), (23, .6, 7.4), M['l'], .1); a = Puppe('dunkel', lambda t: steht(t, -2.6, 0, 180, kopf=(4, 0, 0)), D); c = Puppe('vater_', lambda t: steht(t, 4.6, .2, 184, kopf=(2, 24 * z_(t, .1, .5), 0), ph=2), D); w = wort('gericht', 'nicht')
    def g(t): a.zeit(t); c.zeit(t); u = float(weich((t + .2) / (D + .2))); kam(k, mische((-1, -40, 15.5), (-1.5, -27, 16.0), u) + wackel(t, .03), mische((0, 10, 17.5), (-.4, 10, 16.4), u), 34, float(40 - 13 * u), hoch=.05)
    return g
def hammer(h=.95):
    ho = glatt('hammerholz', (.24, .085, .028), .35, .22, .6, .6); go = metall((.86, .60, .20), .28, name='hgold'); e = bpy.data.objects.new('hammer', None); bpy.context.scene.collection.objects.link(e); k_ = dreh('hk', [(.0001, -1.7), (.95, -1.7), (1.05, -1.5), (1.05, -1.1), (.82, -.9), (.82, .9), (1.05, 1.1), (1.05, 1.5), (.95, 1.7), (.0001, 1.7)], ho, 40, (0, 0, 0)); rg = [dreh('hr', [(.84, z - .14), (.90, z - .12), (.90, z + .12), (.84, z + .14)], go, 40, (0, 0, 0)) for z in (-.45, .45)]
    for o in [k_] + rg: o.rotation_euler = (math.pi / 2, 0, 0); o.parent = e
    st = dreh('hs', [(.0001, 0), (.26, 0), (.22, 1.), (.20, 4.6), (.32, 5.2), (.34, 5.8), (.22, 6.2), (.0001, 6.25)], ho, 24, (0, 0, 0)); st.rotation_euler = (0, math.pi / 2, 0); st.parent = e; return e, dreh('klotz', [(.0001, 0), (2.0, 0), (2.1, .15), (2.0, .55), (1.7, .7), (.0001, .7)], ho, 48, (0, 0, 0))
def aktentisch(b, p): s, k, M = saal(b, p, .1); quader((0, 0, 7.3), (44, 22, .6), M['p'], .1); k.data.dof.aperture_fstop = 4.; spot((-12, -16, 30), (0, 0, 7), 30000, (1, .84, .62), 50, .6, .7); return s, k, M
TZ = 7.62
@szene_
def strafe(b, p):       # der Antrag der Anklage fällt auf den Tisch
    s, k, M = aktentisch(b, p); D = DA['strafe']; w, w2 = .26, wort('strafe', 'Todesstrafe'); e = quader((0, 0, 0), (7.6, 9.6, .12), glatt('papier', (.74, .69, .58), .9, .06, 1.), .03); ti = glatt('tinte_', (.030, .022, .020), .8); ro = mat('rot_', Base_Color=(.55, .012, .010, 1), Roughness=.6, Emission_Color=(.6, .01, .008, 1), Emission_Strength=.25); T = [goldtext('ANTRAG', 1.25, ti, .012), goldtext('DER ANKLAGE', .62, ti, .012), goldtext('TODESSTRAFE', 1.02, ro, .015)]
    for o, y in zip(T, (3.0, 1.95, .2)): o.location = (0, y, .07); o.parent = e
    for i in range(6): o = quader((-.3 * (i % 2), -1.5 - .5 * i, .066), (6.0 - .7 * (i % 3), .09, .012), ti, 0.); o.parent = e
    h, kl_ = hammer(); kl_.location = (6.2, 4.6, TZ); h.location = (6.0, 4.6, TZ + 1.75); h.rotation_euler = (0, math.radians(8), math.radians(-35))
    def g(t): q = float(np.clip((t - w + .24) / .24, 0, 1)); n = max(t - w, 0); e.location = (-.3, 0, TZ + .08 + 8 * (1 - q * q)); e.rotation_euler = ((1 - q) * .5, (1 - q) * -.4, math.radians(4 + 24 * (1 - q))); v = float(np.clip((t - w2) / .10, 0, 1)); T[2].hide_render = t < w2; z = 1 + .6 * (1 - v); T[2].scale = (z, z, 1); u = float(weich((t - .4) / 2.2)); kam(k, mische((1.6, -13.8, 19.5), (.4, -9.6, 18.0), u) + wackel(t, .02) + [0, 0, stoss(t, w, .12) + stoss(t, w2 + .1, .10)], mische((.6, -.3, 7.8), (-.2, .4, 7.8), u), 40, float(17.5 - 3.6 * u), hoch=.13)
    return g
@szene_
def urteil(b, p):       # der leere Richterstuhl, davor der Hammer
    s, k, M = saal(b, p, .1); D = DA['urteil']; k.data.dof.aperture_fstop = 3.5; h, kl_ = hammer(); kl_.location = (1.5, 31.5, 19.0); h.location = (1.3, 31.5, 20.75); h.rotation_euler = (0, math.radians(8), math.radians(-28)); kl_.scale = h.scale = (1.15,) * 3; spot((-14, 2, 44), (0, 34, 20), 60000, (1, .84, .62), 40, .6, .7)
    def g(t): u = float(weich((t + .2) / (D + .2))); kam(k, mische((-7, 9, 27.5), (-2.5, 14.5, 25.5), u) + wackel(t, .02), mische((.5, 34, 23.5), (.8, 34, 22.8), u), 36, float(24 - 6 * u), hoch=.06)
    return g
@szene_
def ende(b, p):       # der Kalender blättert bis Juni 2028
    s, k, M = aktentisch(b, p); D = DA['ende']; w = wort('ende', 'Juni'); pa = glatt('kpapier', (.76, .72, .63), .9, .05, 1.); ro = glatt('krot', (.42, .020, .016), .6, .1); ti = glatt('ktinte', (.022, .018, .018), .8); quader((0, 1.6, TZ + 4.6), (8.2, .5, 9.4), glatt('kruck', (.05, .035, .025), .6), .1); MO = [('SEPT', '2025'), ('JAN', '2026'), ('JULI', '2026'), ('NOV', '2026'), ('APRIL', '2027'), ('OKT', '2027'), ('MÄRZ', '2028'), ('JUNI', '2028')]; S_ = []
    for i, (m, j) in enumerate(MO):
        e = bpy.data.objects.new('seite', None); bpy.context.scene.collection.objects.link(e); T = [quader((0, 0, -4.3), (7.6, .04, 8.4), pa, .01), quader((0, -.03, -1.3), (7.6, .04, 2.4), ro, .01)]
        for tx, g_, z, mm in ((j, 1.7, -1.35, pa), (m, 2.55 if len(m) < 5 else 2.1, -5.2, ti)): o = goldtext(tx, g_, mm, .01); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -.07, z); T.append(o)
        for o in T: o.parent = e
        e.location = (0, .90 - .05 * (len(MO) - 1 - i) if False else .40 + .10 * i, TZ + 9.0); S_.append((e, T, .25 + (w - .25) * ((i + 1) / (len(MO) - 1)) ** .85 if i < len(MO) - 1 else 99))
    [rohr([(x + .0, .9 + .55 * math.cos(a), TZ + 9.1 + .55 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 20)] if False else [(x, .55 - .5 * math.cos(a), TZ + 9.15 + .5 * math.sin(a)) for a in np.linspace(-.4, math.pi + .4, 14)], .10, metall((.5, .5, .52), .3, name='kring'), 8) for x in (-2.6, 2.6)]; h, kl_ = hammer(); kl_.location = (6.6, -.5, TZ); h.location = (6.4, -.5, TZ + 1.75); h.rotation_euler = (0, math.radians(8), math.radians(-30))
    def g(t):
        for e, T, t0 in S_: q = float(np.clip((t - t0 + .16) / .16, 0, 1)); e.rotation_euler = (math.radians(-165 * q ** 1.4), 0, 0); [setattr(o, 'hide_render', q >= 1) for o in T]
        u = float(weich((t - .2) / (D - .2))); kam(k, mische((-3.2, -19.5, 14.2), (-.6, -14.4, 13.0), u) + wackel(t, .02), mische((.6, 0, 12.2), (.1, 0, 12.2), u), 38, float(20 - 5.4 * u), hoch=.08)
    return g
# ---- der Abschied
def lichter(n, bereich, gr, saat=5, st=9.):       # viele kleine warme Lichter als ein Netz
    r = np.random.default_rng(saat); P = bereich(r, n); q = np.array([[a, b, c] for a in (-.5, .5) for b in (-.5, .5) for c in (-.5, .5)]) * gr; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; V = (P[:, None] + q[None] * r.uniform(.6, 1.3, (len(P), 1, 1))).reshape(-1, 3); netz('lichter', V, (np.array(F)[None] + np.arange(len(P))[:, None, None] * 8).reshape(-1, 4).tolist(), licht_stoff(f'licht{saat}', (1, .58, .22), st)[0], False)
def schuessel(r, n):       # Ränge eines Stadions, Oval, Meter
    a = r.uniform(0, 2 * math.pi, n); h = r.integers(0, 30, n); d = 1 + h * .028 + (h > 14) * .10; return np.stack([62 * d * np.cos(a), 84 * d * np.sin(a), 3 + h * 1.15 + (h > 14) * 5 + r.normal(0, .15, n)], 1)
@szene_
def stadion(b, p):
    s, k = grund(b, p, .3); D = DA['stadion']; k.data.dof.use_dof = False; k.data.clip_end = 2000; ra = glatt('raenge', (.040, .045, .070), .9, .1, .1); V, F = [], []; n = 72
    for i, (d, z) in enumerate(((1, 0), (1, 2.6), (1.42, 19), (1.42, 24), (1.52, 25), (1.95, 42), (1.98, 52), (2.05, 52))): V += [(62 * d * math.cos(a), 84 * d * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, n, False)]; F += [[(i - 1) * n + j, (i - 1) * n + (j + 1) % n, i * n + (j + 1) % n, i * n + j] for j in range(n)] if i else []
    netz('raenge', V, F, ra, False); netz('rasen', [(-70, -92, 0), (70, -92, 0), (70, 92, 0), (-70, 92, 0)], [(0, 1, 2, 3)], glatt('sfeld', (.030, .034, .050), .8, .1, .05)); lichter(13000, schuessel, .50, 5, 3.2); lichter(4200, lambda r, n: np.stack([r.uniform(-46, 46, n), r.uniform(-66, 40, n), np.full(n, 1.7)], 1), .34, 6, 3.2); quader((0, 62, 1.6), (44, 16, 3.2), glatt('buehne_', (.20, .21, .26), .5), .2); lw = licht_stoff('wand_l', (.55, .68, 1.), 2.2)[0]; quader((0, 71, 13), (40, .6, 17), lw, .1); himmelsbild(amb=(.35, .45, .8), ambst=.16, oben=(.01, .012, .03), unten=(.02, .02, .04), wolke=(.02, .02, .04)); [spot((q * 40, 40, 60), (0, 62, 2), 900000, (.8, .88, 1.), 24, 2., .5) for q in (-1, 1)]
    def g(t): u = float(weich((t + .3) / (D + .3))); kam(k, mische((-26, -118, 62), (4, -92, 40), u) + wackel(t, .12), mische((0, 20, 4), (0, 40, 9), u), 26, 100, hoch=.08)
    return g
@szene_
def witwe(b, p):       # von hinten am Pult, vor ihr die Lichter
    s, k = grund(b, p, .3); D = DA['witwe']; k.data.dof.aperture_fstop = 1.1; w = wort('witwe', 'Ich'); f = Puppe('frau', lambda t: steht(t, 0, 0, 180, kopf=(3 + 9 * z_(t, .3, 1.1) - 11 * z_(t, w - .35, w + .1), 0, 0)), D); y0 = koerper('mann').v[:koerper('mann').nk, 1].max(); lh = langhaar((.52, .30, .095), 0, -.25, y0 - 1.25, 5.6); pu = glatt('pult_', (.055, .060, .080), .5, .1); quader((0, 5.2, 5.6), (8.5, 4, 11.2), pu, .2); o = quader((0, 5.0, 11.6), (9.5, 5, .5), pu, .1); o.rotation_euler = (math.radians(-12), 0, 0); m = mikro(1.7, 6.4, 1.2, False); m.location = (1.6, 6.2, 13.4); m.rotation_euler = (0, 0, math.pi); rohr([(1.6, 6.2, 11.6), (1.6, 6.2, 13.2)], .12, metall((.1, .1, .11), .4), 8); netz('boden', [(-90, -60, 0), (90, -60, 0), (90, 14, 0), (-90, 14, 0)], [(0, 1, 2, 3)], glatt('bboden', (.05, .055, .08), .4, .1)); lichter(5200, lambda r, n: np.stack([r.uniform(-420, 420, n), 120 + 620 * r.random(n) ** .8, r.normal(0, 3, n)], 1) * np.array([1, 1, 1]) + np.array([0, 0, 0]), 1.7, 7, 4.); lichter(6500, lambda r, n: (lambda h: np.stack([r.uniform(-560, 560, n), 740 + h * 1.4, 10 + h], 1))(r.uniform(0, 330, n)), 2.0, 8, 3.6); himmelsbild(amb=(.35, .45, .8), ambst=.14, oben=(.008, .010, .025), unten=(.012, .014, .035), wolke=(.012, .014, .035)); spot((-20, 26, 40), (0, 0, 14), 90000, (.86, .92, 1.), 34, .8, .7); spot((22, 20, 38), (0, 0, 14), 60000, (1, .82, .60), 34, .8, .7); licht((0, -26, 24), (0, 0, 13), 5000, (.6, .72, 1.), 8)
    def g(t): f.zeit(t); lh.rotation_euler = (math.radians(3 * z_(t, .3, 1.1) - 4 * z_(t, w - .35, w + .1)), 0, 0); u = float(weich((t + .2) / (D + .2))); kam(k, mische((7.5, -26, 15.0), (2.0, -18.5, 15.6), u) + wackel(t, .02), mische((0, 3, 13.4), (0, 3, 14.6), u), 38, float(27 - 8 * u), hoch=.06)
    return g
if __name__ == '__main__':
    ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ZZ0 = orte_echt.zz.bit_generator.state
    for a in sys.argv[4:]:
        n, _, w = a.partition(':'); alle = w in ('', 'alle'); L = list(range(round(DA[n] * FPS))) if alle else [min(int(round(float(x) * FPS)), round(DA[n] * FPS) - 1) for x in w.split(',')]; o = f'{ziel}/{n}'; os.makedirs(o, exist_ok=True); L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.png') or not alle]
        if alle: L = [i for i in L if not os.path.exists(f'{o}/{i:04d}.nimmt')]
        if not L: continue
        try:
            t1 = time.time(); orte_echt.zz.bit_generator.state = ZZ0; f = SZ[n](b, p); print('AUFBAU', n, round(time.time() - t1, 1), flush=True)
            for i in L:
                if alle:
                    try: os.close(os.open(f'{o}/{i:04d}.nimmt', os.O_CREAT | os.O_EXCL))
                    except FileExistsError: continue
                t0 = time.time(); S1.malen(f, i, f'{o}/{i:04d}.t.png', None, 5, 62); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
        except Exception as x:
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-6:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
