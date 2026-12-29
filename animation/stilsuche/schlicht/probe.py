# Test: schlichte Bühne statt ganzer Gasse. probe.py <Ordner> <Breite> <Proben> <Sekunden,…>
import sys, os; sys.path.insert(0, os.getcwd())
from szenen28 import *
def schlicht(b, p):
    s = bereit(b, p, bel=1.0); himmel(.10, 'night'); G = (.050, .078, .070)
    wa = putz(G, .9); ho = putz((.11, .035, .018), .6); go = putz((.45, .26, .06), .4); d = Doktor('bitte'); R = Ratte(9000)
    n = 24; prof = [(-60, 0), (9, 0)] + [(9 + 5 * math.sin(a), 5 - 5 * math.cos(a)) for a in np.linspace(0, math.pi / 2, n)] + [(14, 60)]
    V = [(x, y, z) for y, z in prof for x in (-70, 70)]; netz('hohlkehle', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)], wa)
    quader((7.2, 13.4, 10.5), (7.6, .9, 21), ho, .18); quader((4.4, 12.7, 10.2), (.5, .6, .5), go, .2)      # eine Tür, mehr nicht
    k = kamera((0, -30, 12), (0, 0, 12), 45, 5.6); haupt = spot((-17, -21, 25), (0, 0, 9), 95000, (1, .80, .56), 40, .25, .5); kante = licht((13, 9, 22), (0, 0, 13), 9000, (.62, .85, .10), 3); fuell = licht((10, -22, 9), (0, 0, 10), 900, MOND, 6)
    def f(t):
        d.bild(t * FPS); R.stelle(t, (5.6, -1.2, .02), -150, 0., (0, 10 * math.sin(t * 2), 0), gr=1.5); q = d.kopf(); u = t / 2.9; kam(k, np.array([-1.5 + 2 * u, -31 + 2 * u, 12.5]) + wackel(t, .04), (.6, 0, 11.2), 40 + 3 * u, hoch=.06)
    return f
ziel, b, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); f = schlicht(b, p); os.makedirs(ziel, exist_ok=True)
for x in sys.argv[4].split(','):
    i = int(round(float(x) * FPS)); t0 = time.time(); f(i / FPS); t1 = time.time(); bpy.context.scene.cycles.seed = i + 1; bpy.context.scene.render.filepath = f'{ziel}/{i:04d}.png'; bpy.ops.render.render(write_still=True); print('BILD', i, 'Figur', round(t1 - t0, 1), 'rechnen', round(time.time() - t1, 1), flush=True)
