# Bewegungsskizzen: skizzen.py <Rolle> <datei> <Sekunden,…> [Drehung] [Neigung] [Mitte x,y,z] [Höhe]
from rollen import *; from skizze import skizze
r, d, z = sys.argv[1:4]; g, _, P = ROLLEN[r](); k = Koerper(g); f = lambda i, s: s if len(sys.argv) <= i else sys.argv[i]
SP = dict(leckt=spitze_l, zahn1=spitze_z, hand=lambda t: spitze_h(t))
def zusatz(t):
    if r in SP:
        M = k.pose(P[min(int(round(t * FPS)), len(P) - 1)]); q = (k.starr(M, 'finger1-3.R', k.b['finger1-3.R'][2]) + k.starr(M, 'finger2-3.R', k.b['finger2-3.R'][2])) / 2; s = SP[r](t); print(r, round(t, 2), 'Griff-Spitze', np.round(q - s, 2), 'Abstand', round(float(np.linalg.norm(q - s)), 2), 'Mund-Spitze', np.round(k.starr(M, 'head', MUND) - s, 2)); return [s + (q - s) * u for u in np.linspace(0, 2.2, 24)]
    if not r.startswith('malt'): return []
    M = k.pose(P[min(int(round(t * FPS)), len(P) - 1)]); q = (k.starr(M, 'finger1-3.R', k.b['finger1-3.R'][2]) + k.starr(M, 'finger2-3.R', k.b['finger2-3.R'][2])) / 2; s = spitze(t); print(round(t, 2), 'Griff-Spitze', np.round(q - s, 2), 'Abstand', round(float(np.linalg.norm(q - s)), 2)); return [s + (q - s) * u for u in np.linspace(0, 2.2, 24)]
skizze(k, P, [float(x) for x in z.split(',')], d, float(f(4, 15)), float(f(5, 8)), [float(x) for x in f(6, '0,9,1').split(',')], float(f(7, 12)), zusatz=zusatz)
