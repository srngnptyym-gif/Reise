# Der Henker von Nürnberg, Teil 3: alle Einstellungen aus den Bausteinen von Teil 2. szenen3.py <Ordner> <Breite> <Proben> <Szene>[:Sek,…|:alle]   (umgebung.sh vorher laden)
import os, sys, types; T3 = os.path.dirname(os.path.abspath(__file__)); _p = os.path.abspath(T3 + '/../teil2')
_m = types.ModuleType('schlicht'); _m.__file__ = _p + '/schlicht.py'; sys.modules['schlicht'] = _m; exec(compile(open(_m.__file__).read().replace("T2 + '/ton/plan.json'", repr(T3 + '/ton/plan.json')), _m.__file__, 'exec'), _m.__dict__)       # gleiche Figuren, aber der Schnittplan von Teil 3
from orte2 import *; import time; import szenen29 as S1
SZ = {}; DA = DAU2
def szene_(f): SZ[f.__name__.strip('_')] = f; return f
def stoss(t, t0, a=.10, f=60): return a * math.exp(-max(t - t0, 0) * 9) * math.sin(max(t - t0, 0) * f) * (t > t0)
FL = lambda t: 1 + .03 * math.sin(t * 7.1) + .02 * math.sin(t * 11.3 + 1)
ART.update(krank=dict(k='mann', stoff='leinen', rock=(5., .14), hut=None, kragen=0, guertel=1), kind_=dict(k='kind', stoff='vater', rock=(3.6, .16), hut=None, kragen=0, guertel=0)); HAAR.update(krank=(.10, .045, .018), kind_=(.10, .045, .018))
def flasche(x, y, z, c, r=.62, h=2.6):
    m = mat('glas', Base_Color=(*c, 1), Roughness=.12, Coat_Weight=.8, Emission_Color=(*c, 1), Emission_Strength=.12); e = dreh('flasche', [(.0001, 0), (r * .94, 0), (r, .08), (r, h * .52), (r * .80, h * .64), (r * .36, h * .74), (r * .34, h * .90), (r * .46, h * .92), (r * .46, h * .97), (.0001, h * .97)], m, 36, (0, 0, 0)); k = dreh('korken', [(.0001, h * .95), (r * .30, h * .95), (r * .34, h * 1.10), (.0001, h * 1.10)], glatt('kork', (.42, .24, .11), .9, .2), 20, (0, 0, 0)); k.parent = e; s = dreh('schild', [(r * 1.015, h * .14), (r * 1.015, h * .42)], glatt('schild', (.72, .62, .44), .9, .08), 36, (0, 0, 0)); s.parent = e; e.location = (x, y, z); return e
class Binde:       # Verband um den Kopf, folgt der Figur
    def __init__(s, P, ab=1.05, h=.66, n=60): s.P, s.ab, s.h, s.n = P, ab, h, n; s.o = netz('binde', np.zeros((3 * n, 3)), [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(2) for i in range(n)], glatt('binde', (.80, .76, .68), .95, .06)); s.top = None
    def setze(s):
        dg = bpy.context.evaluated_depsgraph_get()
        if s.top is None: s.top = max(max((o.matrix_world @ v.co).z for v in o.evaluated_get(dg).data.vertices) for o in s.P.obj)
        from scipy.spatial import ConvexHull
        z0 = s.top - s.ab - s.h / 2; L = np.vstack([huelle(s.P, z0 + dz, 0., 90)[:, :2] for dz in (0, s.h / 2, s.h)]); h = L[ConvexHull(L).vertices]; m = (h.min(0) + h.max(0)) / 2; a = np.arctan2(*(h - m).T[::-1]); o = np.argsort(a); r = np.linalg.norm(h - m, axis=1)[o]; a = a[o]; w = np.linspace(-math.pi, math.pi, s.n, False); R = np.interp(w, np.r_[a - 2 * math.pi, a, a + 2 * math.pi], np.tile(r, 3)); R = np.maximum(R, (np.roll(R, 1) + R + np.roll(R, -1)) / 3); V = []       # ein gemeinsamer Umriss für alle Ränder, damit nichts durchsticht
        for dz, d in ((0, .13), (s.h / 2, .19), (s.h, .13)): V.append(np.c_[m + np.c_[np.cos(w), np.sin(w)] * (R + d)[:, None], z0 + dz + .07 * np.sin(w)])
        s.o.data.vertices.foreach_set('co', np.vstack(V).ravel()); s.o.data.update()
def zimmer(b, p, sw=(3.4, 12.6, 25.0), kante=26., tief=9., watt=66000, **w):
    B_ = buehne(b, p, 'henker', 1.0, haupt=(-9, -18, 23), auf=(0, -3, 9), watt=watt, kwatt=9000, kante=FEUER, fuell=650, amb=.72, regal=False, **{**dict(fenster_x=-14.), **w}); tischplatte(kante, tief)
    if sw: hk = metall((.06, .06, .07), .45, name='haken'); [quader((sw[0] + q * 1.1, 12.9, sw[2] - .4), (.35, 1.2, .35), hk, .05) for q in (-1, 1)]; e, _ = schwert(); e.location = sw; e.rotation_euler = (math.pi, 0, 0); e.scale = (1.25,) * 3; wl = spot((sw[0] - 9, -2, 26), (sw[0], 12.6, 20), 26000, (1, .86, .66), 34, .5, .8); B_['wl'] = wl
    return B_, B_['k']
def liegend(e, x=0., y=-4.6, z=T_OBEN + .30, w=.20): d_ = ein(np.array([1, w, 0])); x_ = np.cross([0, 0, 1.], d_); e.matrix_world = Matrix([[x_[j], (0, 0, 1)[j], d_[j], (x, y, z)[j]] for j in range(3)] + [[0, 0, 0, 1]])
GLAS = ((.30, .03, .02), (.02, .20, .13), (.42, .20, .02), (.03, .09, .30), (.16, .04, .20), (.05, .22, .05), (.40, .10, .03))
# ---- 1, 2: der Arzt
@szene_
def arzt(b, p):
    B_, k = zimmer(b, p); D = DA['arzt']; [stuhl(x, .9, w) for x, w in ((-3.4, -30), (3.4, 30))]; ks, li, fw = kerze(0, -4.6, T_OBEN, hoch=2.4); [flasche(x, y, T_OBEN, c, r, h) for x, y, c, r, h in ((-5.9, -4.6, GLAS[1], .6, 2.6), (-4.6, -5.6, GLAS[2], .5, 1.9), (-1.9, -5.9, GLAS[0], .55, 2.2), (-6.9, -6.2, GLAS[3], .5, 1.7))]
    f = Puppe('franz', lambda t: sitzend2(t, -3.4, 34, (3, 14, 0)), D); f.roete(2.); q = Puppe('krank', lambda t: sitzend2(t, 3.4, -34, (3 - 12 * z_(t, 1.35, 1.8), -14 + 8 * z_(t, 1.35, 1.8), 0), 1.3), D); bi = Binde(q); w = wort('arzt', 'früher')
    def g(t): f.zeit(t); q.zeit(t); bi.setze(); ks(2.4, t); li.data.energy = 420 * FL(t); u = float(weich((t - w + .05) / .85)); v = t / D; kam(k, mische((-.6, -20.0, 13.0), (0, -27.5, 14.6), u) + np.array([0, 1.2 * v, 0]) + wackel(t, .03), mische((-.2, -1.5, 11.9), (1.2, 0, 16.4), u), 36, float(20 + 6 * u), hoch=.06 + .10 * u)
    return g
@szene_
def hand(b, p):       # die rote Hand gießt Tropfen für Tropfen ein
    B_, k = zimmer(b, p, None); k.data.dof.aperture_fstop = 5.6; D = DA['hand']; stuhl(0, .9); G = np.array([-1.0, T_OBEN + 3.1, 5.3]); ax = ein(np.array([.93, -.20, .10]))
    def h(t): P = sitzend2(t, 0, 0, (16, 8, 0)); return am_stab(P, 'R', G + [0, .015 * math.sin(t * 1.6), 0], tuple(ax), (.10, -.25, 1), (-1, -.4, -.5))
    f = Puppe('franz', h, D); f.roete(2.); f.zeit(0); e = flasche(0, 0, 0, GLAS[2], .50, 2.7); [bpy.data.objects.remove(o) for o in list(e.children) if o.name.startswith('korken')]; zb = Vector((ax[0], -ax[2], ax[1])); R = zb.to_track_quat('Z', 'Y').to_matrix().to_4x4(); gm = Vector((G[0], -G[2], G[1])); e.matrix_world = Matrix.Translation(gm - zb * .9) @ R; sp = gm + zb * 1.75; becher(sp.x + .05, sp.y, T_OBEN, (.05, .17, .20), 1.15); tm = mat('tropfen', Base_Color=(.60, .25, .02, 1), Roughness=.1, Emission_Color=(.7, .3, .03, 1), Emission_Strength=.5); T = [(dreh('tropfen', [(.0001, -.13), (.10, -.07), (.11, 0), (.06, .12), (.0001, .24)], tm, 16, (0, 0, 0)), a) for a in (.10, .52, .94, 1.36)]; ks, li, fw = kerze(-4.2, -3.2, T_OBEN, hoch=2.4)
    def g(t):
        f.zeit(t); ks(2.4, t); li.data.energy = 460 * FL(t)
        for o, a in T: q = t - a; z = sp.z - .15 - 22 * max(q, 0) ** 2; o.location = (sp.x + .05, sp.y, z); s = float(np.clip((q + .30) / .30, .01, 1)); o.scale = (s,) * 3; o.hide_render = not (-.30 < q and z > T_OBEN + .9)
        u = t / D; kam(k, np.array([1.5 - .5 * u, -16.8 + 1.4 * u, 14.0 - .4 * u]) + wackel(t, .015), (-.1, -5.2, T_OBEN + 2.5), 40, 11.6 - 1.2 * u, hoch=.10)
    return g
# ---- 3: der Henker
@szene_
def henker(b, p):
    s, k = huegel(b, p); D = DA['henker']; f = Puppe('franz', lambda t: h_steht(.3 + t * .9), D, 1.6); f.roete(2.); e, _ = schwert(); w = wort('henker', 'Henker')
    def g(t): f.zeit(t); schwert_setzen(e, f, True); e.matrix_world = Matrix.Translation((0, 0, 1.6)) @ e.matrix_world; u = float(weich(t / D)); kam(k, mische((6.5, -30, 3.4), (1.5, -21.5, 5.0), u) + wackel(t, .04), mische((0, 0, 11.4), (0, 0, 12.6), u), 30, float(30 - 8.5 * u), hoch=.04)
    return g
# ---- 4, 5: Schwert weg, Fläschchen hin
def tischbild(b, p): B_, k = zimmer(b, p, None, watt=56000); ks, li, fw = kerze(-2.9, -2.7, T_OBEN, hoch=2.0); k.data.dof.aperture_fstop = 5.; e, _ = schwert(); return B_, k, ks, li, e
KT = lambda u: (np.array([1.4 - 1.1 * u, -18.6 + 1.4 * u, 16.4 - .6 * u]), (.1, -5.2, 8.2))
@szene_
def weg(b, p):
    B_, k, ks, li, e = tischbild(b, p); D = DA['weg']; w = wort('weg', 'weg') - .06
    def g(t): q = float(np.clip((t + .25) / (w + .25), 0, 1)); y = 9.5 * (1 - weich(q)) ** 1.0; liegend(e, -2.5, -7.3, T_OBEN + .30 + float(y) + .06 * abs(math.sin(max(t - w, 0) * 40)) * math.exp(-max(t - w, 0) * 16), .80 + .5 * float(1 - weich(q))); ks(2., t); li.data.energy = 420 * FL(t); a, z = KT(t / D * .5); kam(k, a + wackel(t, .02) + [0, 0, stoss(t, w, .10)], z, 40, 12.5, hoch=.15)
    return g
@szene_
def kunden(b, p):
    B_, k, ks, li, e = tischbild(b, p); D = DA['kunden']; liegend(e, -2.5, -7.3, w=.80); a = wort('kunden', 'Kunden') - .35; X = (2.9, -2.9, .9, -1.2, 2.3, -.4, .9); Y = (-4.4, -4.6, -5.4, -6.3, -6.5, -7.9, -7.6); F = [(flasche(0, 0, 0, GLAS[i], (.66, .60, .74, .58, .66, .50, .52)[i], (2.7, 3.2, 2.4, 3.0, 2.1, 1.7, 1.9)[i]), X[i], Y[i], .12 + i * .20) for i in range(7)]
    def g(t):
        for o, x, y, t0 in F: q = float(np.clip((t - t0) / .16, 0, 1)); n = max(t - t0 - .16, 0); o.hide_render = q <= 0; o.location = (x, y, T_OBEN + 7 * (1 - q * q) + .10 * math.exp(-n * 18) * abs(math.sin(n * 34))); o.rotation_euler = (0, (1 - q) * .35 + .05 * math.exp(-n * 12) * math.sin(n * 38), 0)
        ks(2., t); li.data.energy = 420 * FL(t + 2); c, z = KT(.5 + .5 * t / D); kam(k, c + wackel(t, .02), z, 40, 12.2, hoch=.15)
    return g
# ---- 6: die Schlange der Patienten
@szene_
def schlange(b, p):
    B_ = buehne(b, p, 'hof', 1.0, versatz=(26, -42, -102)); k = B_['k']; k.data.dof.aperture_fstop = 6.; D = DA['schlange']; w = wort('schlange', 'selbst'); L = [('gast2', -9.6, 0), ('krank', -5.0, 1), ('kind', -1.2, 0), ('gast', 2.8, 1), ('gast3', 7.2, 0), ('gast4', 11.6, 1), ('gast2', 16.0, 0)]; F = []
    for i, (a, x, v) in enumerate(L): r = (lambda t, x=x, i=i: steht_kind(t, x, .4, -58, (-3, 0, 0))) if a == 'kind' else (lambda t, x=x, i=i: steht(t, x, .3 * (i % 2), -56 + 5 * (i % 3), kopf=(3, 60 * z_(t, w - .15, w + .15) * (i == 3), 0), ph=i)); q = Puppe(a, r, D); F.append((q, Binde(q) if v else None))
    def g(t):
        for q, c in F: q.zeit(t); c and c.setze()
        u = float(weich((t + .3) / (D + .3))); kam(k, np.array([-9.0 + 13.0 * u, -23.5 + 1.5 * u, 13.0]) + wackel(t, .04), (-7.2 + 11.0 * u, 0, 11.4), 34, 23, hoch=.07)
    return g
def steht_kind(t, x, z, dreh, kopf=(0, 0, 0), ph=.8):       # wie in Teil 2
    P = rumpf(t, 0, 0, 0, kopf, ph=ph); P['wurzel'] = P['ort'] = (x, -.02, z, dreh); k = koerper('kind'); y = k.kopf('foot.L')[1]; R = rot((0, 1, 0), dreh); o = np.array([x, 0, z])
    for q, v in (('L', 1), ('R', -1)): P['bein' + q] = dict(ziel=lok(P['wurzel'], o + R @ np.array([.75 * v, y, .1 * v])), pol=(.1 * v, 0, 1), fuss=(0, 10 * v, 0)); P['arm' + q] = dict(ziel=(1.75 * v, 6.9, .5), pol=(.6 * v, -.1, -1), finger=(-.05 * v, -.95, .25), flaeche=(-.93 * v, .02, -.15)); P['faust' + q] = LOCKER; P['daumen' + q] = (0, 0); P['spreiz' + q] = 2.
    return P
# ---- 7, 16: Vater und Kind von vorn, das Bild kommt zweimal: erst rot, dann rein
def paar(D, z=0., kv_=(4, -14, 0), kk=(-6, 16, 0)): f = Puppe('franz', lambda t: steht(t, 2.3, z, -4, kopf=kv_), D); c = Puppe('kind', lambda t: steht_kind(t, -2.9, z + .7, 8, kk), D); return f, c
@szene_
def schande(b, p):
    B_ = buehne(b, p, 'franz', 1.0); k = B_['k']; k.data.dof.aperture_fstop = 5.; D = DA['schande']; f, c = paar(D); a, w = wort('schande', 'Schande'), wort('schande', 'Kindern'); licht((-6, -16, 12), (0, 0, 8), 5000, (1, .74, .52), 4)
    def g(t): f.zeit(t); c.zeit(t); f.roete(2.4 * z_(t, .05, a + .1), .2); r = 2.0 * z_(t, w - .30, w + .10); c.roete(r, r); u = float(weich((t - 1.35) / .85)); v = t / D; kam(k, mische((-.2, -10.4, 8.6), (-1.2, -18.2, 9.8), u) + wackel(t, .02) + np.array([0, .8 * v, 0]), mische((.2, 0, 8.0), (-.9, 0, 9.0), u), 36, float(10.2 + 7.4 * u), hoch=.12 - .02 * u)
    return g
@szene_
def rein(b, p):
    s, k, T_ = tor(b, p); D = DA['rein']; f, c = paar(D, 12., (-4, -12, 0), (-10, 14, 0)); [setattr(e, 'rotation_euler', (0, 0, math.radians(v * 82))) for e, v in T_]; a, w = wort('rein', 'Ihm'), wort('rein', 'Kindern'); spot((-14, -44, 26), (0, -12, 9), 150000, (1, .82, .60), 34, .8, .8); licht((0, 14, 24), (0, -12, 10), 26000, (1, .70, .38), 8); q = zug_rot(f, c)
    def g(t): f.zeit(t); c.zeit(t); x = 2.4 * (1 - z_(t, a - .05, a + .55)); y = 2.0 * (1 - z_(t, w - .15, w + .45)); f.roete(x, 0.); c.roete(y, y); u = float(weich((t + .2) / (D + .2))); kam(k, mische((-.2, -23.4, 8.6), (-.8, -30.0, 9.8), u) + wackel(t, .02), mische((0, -12, 8.2), (-.6, -12, 9.6), u), 36, float(11.2 + 6.8 * u), hoch=.11)
    return g
def zug_rot(f, c): f.roete(2.4); c.roete(2., 2.)
# ---- 8 bis 11: der Brief
@szene_
def brief(b, p):
    D = DA['brief']; ba = Zeilen(('Allergnädigster Kaiser', 2.2, (-.32, 5.35), .02, 1.0), ('ich bitte um meine Ehre', 2.2, (-.32, 4.72), 1.08, D + .3)); h = lambda t: sitzt(t, (20, -4, 0), 0., schreibarm(ba, t)[0])
    B_ = S1.pultbuehne(b, p, 30000, fenster_x=-14.); f = Puppe('franz', h, D); f.roete(2.); buch(); ti = S1.dunkle_tinte(Tinte(ba, .0135)); fe = S1.Feder(f, ba); ks, li, fw = kerze(3.6, -8.2, BLATT - BU_D - .04, hoch=2.2); k = B_['k']; hk = metall((.06, .06, .07), .45, name='haken'); e, _ = schwert(); e.location = (3.0, 12.6, 25.); e.rotation_euler = (math.pi, 0, 0); e.scale = (1.25,) * 3; spot((-6, -2, 26), (3., 12.6, 20), 26000, (1, .86, .66), 34, .5, .8)
    def g(t): f.zeit(t); fe.bild(t); ti.bild(t); ks(2.2, t); li.data.energy = 520 * FL(t); u = float(weich(t / D)); kam(k, mische((3.4, -24.0, 13.4), (1.8, -19.6, 13.0), u) + wackel(t, .02), (0, -2.0, 10.9), 36, float(21 - 4 * u), hoch=.07)
    return g
class Zeilen(Bahn):
    def __init__(s, *Z):
        s.S, s.L, s.Z = [], [], []
        for z in Z: q = Bahn(*z); s.S += q.S; s.L += q.L; s.Z += q.Z
        s.ende = s.Z[-1][1]
def blattpapier(name='papier', c=(.74, .64, .45)): return glatt(name, c, .9, .08, 1.)
@szene_
def seiten(b, p):       # dreizehn Blätter fliegen auf den Stapel
    B_, k = zimmer(b, p, None, watt=56000); D = DA['seiten']; ks, li, fw = kerze(4.6, -3.4, T_OBEN, hoch=1.6); pa, ti = blattpapier(), glatt('zeilen', (.06, .035, .02), .9); r = np.random.default_rng(5); S = []
    for i in range(13):
        e = quader((0, 0, 0), (4.4, 6.0, .05), pa, .01)
        for j in range(10): o = quader((r.uniform(-.25, 0), 2.35 - j * .5, .035), (3.4 + r.uniform(-.5, .1), .085, .012), ti, 0.); o.parent = e
        S.append((e, -.12 + i * (D - .12) / 13, r.normal(0, .12), r.normal(0, .10), r.normal(0, 7)))
    def g(t):
        for i, (e, t0, x, y, w) in enumerate(S): q = float(np.clip((t - t0) / .15, 0, 1)); e.location = (x - (1 - q) * 5, -5.4 + y - (1 - q) * 2, T_OBEN + .06 + .055 * i + 5 * (1 - q)); e.rotation_euler = (math.radians(30 * (1 - q)), math.radians(-40 * (1 - q)), math.radians(w - 6 + 50 * (1 - q))); [setattr(o, 'hide_render', q <= 0) for o in (e, *e.children)]
        ks(1.6, t); li.data.energy = 420 * FL(t); u = t / D; kam(k, np.array([1.2, -17.0 + 1.2 * u, 16.6 - .4 * u]) + wackel(t, .02), (0, -5.2, 8.6), 40, 13., hoch=.15)
    return g
@szene_
def zeilen(b, p):
    D = DA['zeilen']; a, c, d = [wort('zeilen', x) for x in ('Vater', 'Kinder', 'Schande')]; ba = Zeilen(('mein Vater', 1.55, (-.30, 5.35), .02, a + .42), ('meine Kinder', 1.70, (-.26, 4.72), a + .50, c + .52), ('die Schande', 1.70, (-.26, 4.08), c + .62, D - .08)); h = lambda t: sitzt(t, (24, -4, 0), 0., schreibarm(ba, t)[0])
    B_ = S1.pultbuehne(b, p, 16000); f = Puppe('franz', h, D); f.roete(2.); buch(); ti = S1.dunkle_tinte(Tinte(ba, .0140)); fe = S1.Feder(f, ba); S1.ohne_kamera(f, ('kopf', 'hut', 'kragen', 'haar')); ks, li, fw = kerze(3.6, -8.2, BLATT - BU_D - .04, hoch=2.2); k = B_['k']; k.data.dof.aperture_fstop = 8.
    def g(t): f.zeit(t); fe.bild(t); ti.bild(t); li.data.energy = 330 * FL(t); ks(2.2, t); u = t / D; kam(k, np.array([1.05 - .35 * u, -2.35 + .1 * u, 11.7 - .45 * u]) + wackel(t, .010), (-.28, -4.62 + .25 * u, 7.62), 37 + 3 * u, hoch=.15)
    return g
def schreiben(siegel, sz):       # gefalteter Brief mit Siegel, Ursprung in der Mitte
    e = quader((0, 0, 0), (6.4, 4.2, .22), blattpapier(), .05); d = glatt('falz', (.40, .31, .18), .9, .08); o = quader((0, .95, .12), (6.3, .05, .02), d, 0.); o.parent = e; m = mat('siegel', Base_Color=(*siegel, 1), Roughness=.32, Coat_Weight=.6, Emission_Color=(*siegel, 1), Emission_Strength=.10); s_ = dreh('siegel', [(.0001, 0), (sz * .93, 0), (sz * 1.04, .08), (sz, .20), (sz * .82, .24), (sz * .76, .17), (.0001, .17)], m, 40, (0, 0, 0)); s_.parent = e; return e, s_
@szene_
def adresse(b, p):
    B_, k = zimmer(b, p, None, watt=60000); D = DA['adresse']; ks, li, fw = kerze(4.9, -3.2, T_OBEN, hoch=1.5); e, s_ = schreiben((.50, .010, .008), .62); s_.location = (0, -1.25, .11); e.location = (0, -5.5, T_OBEN + .12); e.rotation_euler = (0, 0, math.radians(4)); w, n = wort('adresse', 'Kaiser'), .10; ti = glatt('tinte_', (.05, .022, .012), .8); x = goldtext('AN DEN', .62, ti, .015); x.location = (0, 1.42, .13); y = goldtext('KAISER', 1.25, ti, .015); y.location = (0, .30, .13); x.parent = y.parent = e
    def g(t): x.hide_render = t < n; y.hide_render = t < w; q = 1 + .5 * math.exp(-max(t - w, 0) * 16); y.scale = (q, q, 1); v = float(np.clip((t - w - .02) / .10, 0, 1)); s_.hide_render = v <= 0; s_.location.z = .11 + 4 * (1 - v); ks(1.5, t); li.data.energy = 420 * FL(t); u = t / D; kam(k, np.array([.8 - .5 * u, -16.6 + 1.6 * u, 16.4 - .6 * u + stoss(t, w + .1, .08)]) + wackel(t, .02), (.05, -5.3, 8.7), 42, 12.6, hoch=.15)
    return g
# ---- 12: er wartet, die Kerze brennt herunter
@szene_
def wartet(b, p):
    B_, k = zimmer(b, p, (0, 12.6, 27.0)); D = DA['wartet']; stuhl(0, .9); ks, li, fw = kerze(2.6, -5.2, T_OBEN, hoch=3.4); f = Puppe('franz', lambda t: sitzend2(t, 0, 0, (4 + 8 * z_(t, .5, 2.2), -6, 0)), D); f.roete(2.)
    def g(t): q = float(np.clip((t - .10) / (D - .25), 0, 1)); f.zeit(t); ks(3.4 - 3.0 * q ** .8, t); li.data.energy = 520 * FL(t * 3) * (1 - .45 * q); B_['haupt'].data.energy = 34000 * (1 - .55 * q) * (1 + .10 * math.sin(t * 13)); u = t / D; kam(k, np.array([.6 * u, -25.0 + 3.0 * u, 13.8]) + wackel(t, .02), (.3, -1.0, 12.4 + .4 * u), 36, 21, hoch=.07)
    return g
# ---- 13, 14: die Antwort
@szene_
def haus_(b, p):
    s, k = grund(b, p, .15); mp = fluss(); D = DA['haus']
    def g(t): mp.inputs['Location'].default_value = (t * .10 + .5, t * .05, 0); u = float(weich((t + .3) / (D + .3))); kam(k, mische((-6, -84, 9.), (8, -62, 13.), u) + wackel(t, .05), mische((15, 0, 28), (19, 0, 33), u), 26, 66, hoch=.04)
    return g
@szene_
def antwort(b, p):
    B_, k = zimmer(b, p, None, watt=62000); D = DA['antwort']; ks, li, fw = kerze(-4.4, -3.4, T_OBEN, hoch=.35); e, s_ = schreiben((.80, .48, .10), .95); s_.data.materials[0] = metall((.95, .62, .16), .26, name='gsiegel'); s_.location = (0, .1, .11); ba = glatt('band', (.50, .012, .010), .6, .1); [setattr(o, 'parent', e) for o in (quader((0, .1, .125), (6.45, .55, .03), ba, .01), quader((-.5, -1.7, .10), (.5, 3.0, .03), ba, .01), quader((.45, -1.6, .11), (.5, 2.7, .03), ba, .01))]; kr = krone(metall((.95, .62, .16), .25, name='kgold')); w = .30; kr.hide_render = True; [setattr(o, 'hide_render', True) for o in kr.children_recursive]
    def g(t): q = float(np.clip((t - w + .24) / .24, 0, 1)); n = max(t - w, 0); e.location = (.2, -5.6, T_OBEN + .12 + 8 * (1 - q * q) + .05 * math.exp(-n * 16) * abs(math.sin(n * 40))); e.rotation_euler = ((1 - q) * .5, (1 - q) * -.4, math.radians(-5 + 25 * (1 - q))); ks(.35, t); li.data.energy = 380 * FL(t) * (1 - .4 * math.exp(-n * 6) * (t > w)); u = t / D; kam(k, np.array([-1.0 + .7 * u, -17.4 + 2.2 * u, 16.2 - .8 * u + stoss(t, w, .12)]) + wackel(t, .02), (.15, -5.4, 8.7), 42, 12.8, hoch=.15)
    return g
# ---- 15: der Kaiser
@szene_
def kaiser(b, p):
    s, k, T_ = tor(b, p); D = DA['kaiser']; f = Puppe('franz', lambda t: steht(t, 4.1, 30., 180, kopf=(-10, 0, 0)), D); c = Puppe('kind', lambda t: steht_kind(t, -3.7, 30., 180, (-16, 0, 0)), D); f.roete(2.); c.roete(1.6, 1.6); spot((-20, -62, 40), (0, -24, 8), 200000, (1, .80, .58), 30, 1., .8); hl = spot((0, 35, 40), (0, -24, 0), 0., (1, .78, .46), 60, .5, .6); q = Puppe('kaiser', lambda t: steht(t, 0, -26, 0, kopf=(2 + 9 * z_(t, 1.0, 1.4), 0, 0)), D); kr = krone(metall((.95, .62, .16), .25, name='kgold')); y0 = koerper('chef').v[:koerper('chef').nk, 1].max(); GR, HO = 1.75, 6.
    for o in q.obj: o.scale = (GR,) * 3; o.location = (0, 26 * (GR - 1) * -1, HO)
    kr.scale = (GR * 1.02,) * 3; kr.location = (0, 26.1, HO + (y0 - .75) * GR); st = glatt('stufe', (.36, .30, .26), .5, .1); [quader((0, 30 - i, 1 + 2 * i), (23.6, 10 + 2 * (2 - i) * 2, 2), st, .1) for i in range(3)]
    def g(t):
        f.zeit(t); c.zeit(t); q.zeit(t); u = float(weich((t + .15) / .95)); hl.data.energy = 900000 * u; kr.rotation_euler = (math.radians(9 * z_(t, 1.0, 1.4)), 0, 0)
        for e, v in T_: e.rotation_euler = (0, 0, math.radians(v * 82 * u))
        z = t / D; kam(k, np.array([0, -54 + 10 * z, 8.6 + 1.2 * z]) + wackel(t, .05), (0, 0, 17.4 - .4 * z), 30 + 3 * z, 34, hoch=.09)
    return g
# ---- 17: das Grab
@szene_
def grab(b, p):
    s, k = huegel(b, p); D = DA['grab']; st = glatt('grabstein', (.050, .052, .062), .7, .2, .4); go = mat('ggold', Base_Color=(1., .66, .20, 1), Roughness=.45, Metallic=.2, Emission_Color=(1., .58, .15, 1), Emission_Strength=.45); quader((0, 0, 2.2), (11, 4.4, 1.2), st, .15); quader((0, .4, 8.6), (8.6, 1.8, 11.8), st, .25); quader((0, .4, 14.9), (9.6, 2.4, 1.0), st, .2); X = [(goldtext('FRANZ', 2.0, go, .06), 12.6), (goldtext('SCHMIDT', 1.62, go, .06), 10.6), (goldtext('1634', 1.9, go, .06), 8.3)]
    for o, z in X: o.location = (0, -.56, z); o.rotation_euler = (math.pi / 2, 0, 0)
    K = [kerze(x, y, z, .24) for x, y, z in ((-4.6, -1.5, 2.8), (4.6, -1.5, 2.8), (-6.8, -3.4, 1.6), (6.8, -3.4, 1.6), (-2.6, -4.0, 1.6), (2.7, -4.2, 1.6))]; H = (1.9, 1.7, 2.8, 2.4, 1.5, 1.8); L = [Puppe(a, lambda t, x=x, z=z, d=d, i=i: steht(t, x, z, d, kopf=(16, 0, 0), ph=i), D, 1.6) for i, (a, x, z, d) in enumerate((('gast2', -7.4, -3.2, 24), ('gast3', 7.4, -3.0, -24), ('gast', -10.6, -5.4, 30), ('gast4', 10.8, -5.2, -30)))]
    def g(t):
        [q.zeit(t) for q in L]
        for i, ((ks, li, fw), h) in enumerate(zip(K, H)): ks(h, t + i); li.data.energy = 330 * FL(t * 1.3 + i)
        u = float(weich((t + .2) / (D + .2))); kam(k, mische((-3.5, -34, 6.0), (0, -26.5, 8.6), u) + wackel(t, .04), (0, 0, 9.8), 35, float(33 - 7 * u), hoch=.0)
    return g
# ---- 18: das Kind probiert Hüte
@szene_
def kinder(b, p):
    B_ = buehne(b, p, 'hof', 1.0, versatz=(26, -42, -102)); k = B_['k']; k.data.dof.aperture_fstop = 5.; D = DA['kinder']; c = Puppe('kind_', lambda t: steht_kind(t, 0, .4, -3, (-4, 0, 0)), D); c.roete(0., 0.); c.zeit(0); dg = bpy.context.evaluated_depsgraph_get(); y0 = max(max((o.matrix_world @ v.co).z for v in o.evaluated_get(dg).data.vertices) for o in c.obj); HU = [(hutding('h1', (.36, .070, .012), art='filz', r=.98), .10), (hutding('h2', (.02, .14, .30), art='barett', r=1.0), wort('kinder', 'werden')), (hutding('h3', (.50, .32, .03), art='kappe', r=1.02), wort('kinder', 'was') + .05), (hutding('h4', (.03, .24, .09), 1.9, 1.35, 'filz', .98), wort('kinder', 'wollten') + .08)]; Z = y0 - .98; hu = huelle(c, y0 - 1.0, 0.)[:, :2]; mi = (hu.max(0) + hu.min(0)) / 2; ra = float(np.linalg.norm(hu - mi, axis=1).max()) * 1.04; [setattr(e, 'scale', (ra,) * 3) for e, _ in HU]
    def g(t):
        c.zeit(t)
        for i, (e, t0) in enumerate(HU): q = float(np.clip((t - t0 + .14) / .14, 0, 1)); n = max(t - t0, 0); weg_ = float(np.clip((t - HU[i + 1][1] + .10) / .22, 0, 1)) if i < 3 else 0.; e.location = (mi[0] + 7 * weg_, mi[1], Z + 5 * (1 - q * q) + 3.5 * weg_ + .10 * math.exp(-n * 14) * abs(math.sin(n * 30))); e.rotation_euler = (math.radians(-6), math.radians(120 * weg_ + 5), 0); [setattr(o, 'hide_render', q <= 0 or weg_ >= 1) for o in (e, *e.children_recursive)]
        u = t / D; kam(k, np.array([-1.0 + 1.0 * u, -18.6 + 1.8 * u, 8.6]) + wackel(t, .03), (0, 0, Z - 1.6), 36, 18., hoch=.08)
    return g
# ---- 19: sein Platz bleibt leer, das Schwert bleibt hängen, die Kerze geht aus
@szene_
def nie(b, p):
    B_, k = zimmer(b, p, (0, 12.6, 25.0)); D = DA['nie']; stuhl(0, .9); ks, li, fw = kerze(-2.7, -4.4, T_OBEN, hoch=1.2); [flasche(x, y, T_OBEN, c, r, h_) for x, y, c, r, h_ in ((2.0, -4.6, GLAS[0], .62, 2.4), (3.1, -5.2, GLAS[1], .5, 1.8))]; w = wort('nie', 'nie') + .06; mo = spot((-12, -16, 34), (0, 12.6, 19), 0., (.55, .74, 1.), 20, .3, .7); E0 = {o: o.data.energy for o in (B_['haupt'], B_['kante'], B_['fuell'], B_['wl'])}; Fl = [o for o in bpy.data.objects if o.name.startswith('flamme')]
    def g(t):
        a = 1 - z_(t, w, w + .12); [setattr(o.data, 'energy', v * (.10 + .90 * a)) for o, v in E0.items()]; ks(1.2, t); li.data.energy = 460 * FL(t) * a; [setattr(o, 'hide_render', a < .5) for o in Fl]; mo.data.energy = 300000 * z_(t, w + .05, w + .7); u = float(weich((t - .15) / 1.5)); v = t / D; kam(k, mische((1.6, -19.5, 13.2), (.3, -20.5, 14.8), u) + np.array([0, 1.4 * v, 0]) + wackel(t, .02), mische((.3, -3.0, 9.8), (0, 4., 16.6), u), 40, float(15 + 15 * u), hoch=.10 - .02 * u)
    return g
SCHNELL3 = {}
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
                t0 = time.time(); S1.malen(f, i, f'{o}/{i:04d}.t.png', SCHNELL3.get(n) if alle else None, 5, 62); os.rename(f'{o}/{i:04d}.t.png', f'{o}/{i:04d}.png'); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
        except Exception as x:
            import traceback; print('FEHLER', n, repr(x), traceback.format_exc().splitlines()[-3:], flush=True)
    print('FERTIG', *sys.argv[4:], flush=True)
