# Wie die rechte Hand die Schreibfeder hält: Daumen, Zeige- und Mittelfinger am Halter, Handkante auf dem Papier. Alle Gelenke werden zusammen gesucht. feder.py such <Startzahl> | bild <Datei…>   Ergebnis: feder.json (alles relativ zur Federspitze)
from wer import *; from greifen import *; import time
from scipy.optimize import differential_evolution
k = Koerper(MANN_); H = Hand(k, 'R'); SPITZE = np.array([-.3, 7.60, 4.3]); RF = .046; ELL = np.array([-3.4, 7.95, 1.6])       # Tischhöhe 7,6; Ellbogen liegt neben dem Blatt
def haltung(x):
    el, az, ro = x[:3]; f = np.array([math.cos(el) * math.sin(az), math.sin(el), math.cos(el) * math.cos(az)]); p = ein(np.cross(np.cross(f, [0, -1, 0]), f)); p = rot(f, math.degrees(ro)) @ p
    return {'wurzel': (0, -4.1, 0, 0), 'armR': dict(ziel=SPITZE + x[3:6] + [0, 4.1, 0], pol=(-1, -.6, -.5), finger=f, flaeche=p), 'spreizR': 0., 'daumenR': (x[6], x[7]), 'faustR': {'1': (x[8], x[9], x[10]), '2': (x[11], x[12], x[13]), '3': (x[14], x[15], x[16]), '4': (x[17], x[18], x[18] * .8), '5': (x[17] + x[19], x[18], x[18] * .8)}}
def kosten(x, voll=False):
    P = haltung(x); M = k.pose(P); p = H.punkte(P, M); l = H.lage; w = lambda b, q: np.asarray(q) @ M[k.nr[b]][:, :3].T + M[k.nr[b]][:, 3]; g = [k.b[f'finger{i}-3.R'][2] for i in '123']; ku = [w(f'finger{i}-3.R', q) for i, q in zip('123', g)]
    m = (ku[0] + ku[1]) / 2; d = m - SPITZE; L = np.linalg.norm(d); d = d / L; ab = lambda q: np.linalg.norm((q - SPITZE) - ((q - SPITZE) @ d)[:, None] * d, axis=1) - RF; s_ = lambda q: (q - SPITZE) @ d
    a = ab(p); la = s_(p); a = np.where(la < 0, 9, a); e = 0
    for i, g_ in (('1', 1.), ('2', 1.), ('3', .8)): q = l[f'finger{i}-3']; e += g_ * (6 * max(0, a[q].min() - .006) + 25 * max(0, -a[q].min() - .004))
    for n, q in l.items():
        if a[q].size and n not in ('finger1-3', 'finger2-3', 'finger3-3'): e += 14 * max(0, -a[q].min() - .002)
    y = p[:, 1] - SPITZE[1]; e += 30 * max(0, -y.min() - .002) + 3 * max(0, y[l['finger5-3']].min() - .02) + 1.5 * max(0, y[l['finger5-1']].min() - .10) + 2 * abs(L - .46)       # Hand liegt auf dem Papier, nichts taucht ein
    n = math.degrees(math.asin(np.clip(d[1], -1, 1))); e += .02 * max(0, 42 - n) + .02 * max(0, n - 62); kn = w('finger2-1.R', k.kopf('finger2-1.R')); e += 1.2 * max(0, ab(kn[None])[0] - .16)       # Halter lehnt am Grundgelenk des Zeigefingers
    q_ = np.array([d[0], d[2]]); q_ = q_ / max(np.linalg.norm(q_), 1e-6); e += 1.5 * max(0, .92 - q_ @ np.array([-.57, -.82])) + 1.2 * max(0, .30 - P['armR']['flaeche'][0]) + 1.2 * max(0, P['armR']['flaeche'][0] - .80)       # der Halter zeigt über die Daumenbeuge zur rechten Schulter, die Handfläche schaut halb nach links
    we = (w('finger2-1.R', k.kopf('finger2-1.R')) + w('finger1-2.R', k.kopf('finger1-2.R'))) / 2; e += .8 * max(0, ab(we[None])[0] - .22)
    eb = w('lowerarm01.R', k.kopf('lowerarm01.R')); hw = w('wrist.R', k.kopf('wrist.R')); un = ein(hw - eb); f = np.asarray(P['armR']['finger']); kn_ = math.degrees(math.acos(np.clip(un @ f, -1, 1))); e += .012 * max(0, kn_ - 18) + .3 * max(0, abs(eb[1] - 8.05) - .35)
    opp = (ku[0] - m) @ (ku[1] - m); e += .5 * max(0, np.linalg.norm(ku[0] - ku[1]) - .28) + .1 * (abs(x[6]) + abs(x[7])) / 60 + .15 * max(0, x[12] - .9) + .1 * abs(x[14] - x[11]); return (e, kn_, a, y, n, L, eb) if voll else e
if __name__ == '__main__':
    DU = os.environ['B3D'] + '/durch/'
    if sys.argv[1] == 'such':
        n = int(sys.argv[2]); t0 = time.time(); G_ = [(-.9, .1), (-.2, .9), (-1.6, 1.6), (-1.3, -.2), (.1, .9), (-1.3, -.3), (-60, 90), (-60, 70), (0, .9), (0, 1.), (0, 1.), (.2, 1.1), (.2, 1.2), (0, .7), (.3, 1.3), (.3, 1.3), (0, .8), (.5, 1.4), (.5, 1.4), (-.1, .25)]
        e = differential_evolution(kosten, G_, popsize=6, maxiter=2000, seed=n, callback=lambda x, convergence=0: time.time() - t0 > 48, polish=False, mutation=(.4, .9), recombination=.85); x = e.x; c, kn, a, y, ne, L, eb = kosten(x, True); l = H.lage
        print(n, 'Kosten', round(c, 3), 'Knick', round(kn), 'Neigung', round(ne), 'Abstand Kuppen mm', [round(100 * a[l[f'finger{i}-3']].min(), 1) for i in '123'], 'tiefste Stelle Hand/Tisch mm', round(100 * y.min(), 1), 'Kleinfinger mm', round(100 * y[l['finger5-3']].min(), 1), 'Griff bei', round(L, 2), 'Ellbogen', eb.round(2), 'Runden', e.nit, flush=True); json.dump(list(map(float, x)), open(f'{DU}feder_{n}.json', 'w'))
    else:
        D0 = []; L = []
        for d in sys.argv[2:]:
            x = json.load(open(d)); P = haltung(np.array(x)); M = k.pose(P); w = lambda b, q: np.asarray(q) @ M[k.nr[b]][:, :3].T + M[k.nr[b]][:, 3]; m = (w('finger1-3.R', k.b['finger1-3.R'][2]) + w('finger2-3.R', k.b['finger2-3.R'][2])) / 2; r = ein(m - SPITZE); D = [('stab', SPITZE + r * .06, SPITZE + r * 1.9, RF), ('ebene', SPITZE, (0, 1, 0))]; L += [(P, D, m, (2.2, 2.2, 3.4), 40, 'R'), (P, D, m, (-3.2, 2.4, 2.2), 40, 'R')]
        griffbild(DU + 'feder', k, L, 300)
