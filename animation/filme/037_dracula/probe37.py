# probe37.py <Ordner> <Nr>: Bausteine ansehen
import sys; from orte37 import *; from szenen33 import *; from bau33 import _L; import time
import orte_echt
ziel, b = sys.argv[1], int(sys.argv[2])
def start(bel=-.3): _L.clear(); s = bereit(b, 1, bel=bel); rasch(); s.cycles.use_light_tree = False; s.world.cycles.sampling_method = 'NONE'; k = kamera((0, -30, 12), (0, 0, 12), 45, 16.); k.data.clip_end = 300000; return s, k
def mal(n, t=0): s = bpy.context.scene; s.render.filepath = f'{ziel}/{n}.png'; t0 = time.time(); bpy.ops.render.render(write_still=True); print('BILD', n, round(time.time() - t0, 1), flush=True)
def p1():       # Figuren
    s, k = start(); wetter(ABEND); feld(ABEND); t0 = time.time(); F = [vlad(lambda t: steht(t, -9, 0, 20)), vlad(lambda t: steht(t, -3, 0, -10), hut='turban'), sultan(lambda t: steht(t, 3.5, 0, 0)), wesir(lambda t: steht(t, 9, 0, -15))]; [f.zeit(0) for f in F]; print('bau', time.time() - t0); kam(k, (0, -34, 13), (0, 0, 9.5), 40, 30, 0); mal('p1')
def p2():
    s, k = start(); wetter(ABEND); feld(ABEND); F = [radu(lambda t: steht(t, -9, 0, 20)), soldat('k_gruen', lambda t: steht(t, -3, 0, -10)), soldat('k_blau', lambda t: mit_speer(steht(t, 3, 0, 0), t)), vlad(lambda t: gehen(t, 9, 0, 80), 1.2, wind=lambda t: (-3, 0, 0))]; [f.zeit(.3) for f in F]; e = speer(); halte(e, F[2]); e.matrix_world = Matrix.Translation(tuple(B(np.array([handlage(F[2])[0]]))[0] * [1, 1, 0])); kam(k, (0, -34, 13), (0, 0, 9.5), 40, 30, 0); mal('p2')
def p3():       # Lager am Abend
    s, k = start(); wetter(ABEND); feld(ABEND); L = Lager(0.); t0 = time.time(); lagerfeld(L); L.gross(0, 260, 24); dunst(ABEND['luft'], 120, 900, .8); print('bau', time.time() - t0); kam(k, (0, -30, 26), (0, 60, 14), 26, 100, .1); mal('p3')
def p4():       # Lager nachts
    s, k = start(-.1); wetter(NACHT); feld(NACHT); L = Lager(.55, 3.); lagerfeld(L); L.gross(0, 200, 24); dunst(NACHT['luft'], 120, 900, .8); kam(k, (0, -30, 26), (0, 60, 14), 26, 100, .1); mal('p4')
def p5():       # Pferd und Reiter
    s, k = start(-.1); wetter(NACHT); feld(NACHT); t0 = time.time(); R = Reiterei(('w_braun',), ('braun',)); print('bau', time.time() - t0); fu = Funken(4)
    for i, (x, d) in enumerate(((-16, 90), (16, 30))): o = R.neu(0); p = R.setze(o, .1 + .25 * i, x, 12, 0, d); fu.setze(i, p, .1)
    kam(k, (0, -46, 16), (0, 8, 10), 35, 40, 0); mal('p5')
def p6():       # Zelt innen
    s, k = start(.1); himmelsbild(amb=(.45, .58, 1.), ambst=.30); R = zeltraum(); kl = schlitzklappen(R); kl(.9, 2.); bett37(); d = Decke37(); d.setze(.0); l = spot((0, 60, 34), (0, 0, 4), 420000, (.60, .76, 1.), 40, .5, .6); licht((-10, -20, 18), (0, 0, 6), 1500, (.5, .7, 1.), 8); kam(k, (2, -38, 15), (0, 4, 9), 26, 40, .05); mal('p6')
def p7():
    s, k = start(-.2); himmelsbild(amb=(1., .90, .78), ambst=.55); zeltraum(False, oeffnung=False); kartentisch(); kleinstadt(STADT); kleinburg(BURG); q = figurstein(1., True); q.location = (1, -1, TI['z'] + .6); q = figurstein(1., False, (.80, .74, .58)); q.location = (3, -2, TI['z'] + .6); spot((-10, -16, 34), (0, 0, 9), 52000, (1, .84, .6), 60, .8, .8); kam(k, (0, -24, 26), (0, 0, 9), 34, 26, .05); mal('p7')
def p8():
    s, k = start(-.3); wetter(MORGEN); feld(MORGEN); F, M = stadttor(MORGEN); [setattr(e, 'rotation_euler', (0, 0, math.radians(q * -72))) for e, q in F]; gassehinten(M); dunst(MORGEN['luft'], 60, 380, .85); kam(k, (0, -46, 15), (0, 40, 24), 24, 80, .1); mal('p8')
def p9():
    s, k = start(-.3); wetter(MORGEN); feld(MORGEN); pfahlwald(); dunst(MORGEN['luft'], 20, 190, .96); kam(k, (0, -30, 14), (0, 40, 18), 24, 60, .05); mal('p9')
def p10():
    s, k = start(-.3); himmelsbild(amb=(1., .92, .82), ambst=.55); halle(); thron(0, 8); v = vlad(lambda t: steht(t, -6, 4, 90)); r = radu(lambda t: steht(t, 6, 4, -90)); [f.zeit(0) for f in (v, r)]; S_ = Schattenform(21.4); S_.setze(u_kind(14, 1), (-5, .5), 1.7); S2 = Schattenform(21.4); S2.setze(u_kind(10.5, -1), (5, .5), 1.7); spot((-14, -30, 34), (0, 10, 12), 70000, (1, .84, .6), 60, .8, .8); kam(k, (0, -40, 14), (0, 10, 13), 34, 40, .05); mal('p10')
for n in sys.argv[3:]: globals()['p' + n]()
