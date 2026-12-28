# Steckt irgendwo eine Hand in einem Ding? pruef_griffe.py [Rolle …] misst jedes Bild der Bewegung (ohne Stoff, wenige Sekunden) und meldet alles über 3 Millimeter.
import os, sys; os.environ.setdefault('SCHRIFT', '/home/user/Reise/animation/schrift.ttf'); from rollen import *; from greifen import *
TI = lambda h=0.: ('ebene', (0, TISCH + h, 0), (0, 1, 0)); c = np.array([UHR_ORT[0], UHR_ORT[2], -UHR_ORT[1]]); n = ein(ziffer(12, 0, 0, 1.) - ziffer(12, 0, 0, 0.)); kx = ein(ziffer(3) - ziffer(9)); g_ = UHR_GR
UHR_D = [('zyl', c - n * .1 * g_, n, 1.18 * g_, .315 * g_), ('stab', c + kx * 1.2 * g_, c + kx * 1.30 * g_, .10 * g_)]
def pinsel(k, M, s): m = (k.starr(M, 'finger1-3.R', k.b['finger1-3.R'][2]) + k.starr(M, 'finger2-3.R', k.b['finger2-3.R'][2])) / 2; return ('stab', s, s + ein(m - s) * 2.70, .045)
def rucken(i, S={}):       # die Bluse der anderen Frau, aus ihrer fertigen Rechnung
    if not S: k = Koerper(FRAU); S['F'] = [tuple(int(x) for x in f) for f in bluse(k).F]; S['E'] = pickle.load(open(f'{LAGER}/zahn1.pkl', 'rb'))[1][0]
    V = np.asarray(S['E'][min(i, len(S['E']) - 1)], float) + [3.5, 0, .3]; return ('netz', BVHTree.FromPolygons([tuple(q) for q in V], S['F']), .05, V, S['F'])
X, Y, L_ = DOSE[0], DOSE[2], BANK_L
def dinge(name, k, M, t):       # gibt [(Name, Hand, Dinge, erlaubte Tiefe mm)]
    if name in ('malt1', 'malt2'): s = spitze(t); return [('Uhr', 'L', UHR_D, 3), ('Tisch', 'L', [TI()], 3), ('Tisch', 'R', [TI()], 3), ('Uhr', 'R', UHR_D[:1], 3), ('Pinsel', 'R', [pinsel(k, M, s)], 4)]
    if name == 'leckt': return [('Uhr', 'L', UHR_D, 3), ('Tisch', 'L', [TI()], 3), ('Uhr', 'R', UHR_D[:1], 3), ('Pinsel', 'R', [pinsel(k, M, spitze_l(t))], 4)]
    if name == 'zahn1': return [('Pinsel', 'R', [pinsel(k, M, spitze_z(t))], 4)]
    if name == 'zahn2': return [('Rücken', 'L', [rucken(int(t * FPS))], 3)]
    if name == 'hand': G = [('zyl', GLAS, (0, 1, 0), GLAS_R, GLAS_H)]; return ([('Glas', 'L', G, 3), ('Glas', 'R', G, 3), ('Pinsel', 'R', [pinsel(k, M, spitze_h(t))], 4)] if t < 2.15 else []) + [('Tisch', 'L', [TI()], 3)]
    if name == 'chef': return [('Tisch', 'L', [TI(.05)], 3), ('Tisch', 'R', [TI(.05)], 3)]
    if name == 'richter': return [('Bank', 'L', [TI(.35)], 3), ('Bank', 'R', [TI(.35)], 3)]
    if name == 'zahlt': z = 4.64 + geldweg(t); D = [('kasten', (x, TISCH + .07 + h / 2, z + .95), (.94, h / 2, .95), None) for x, h in ((-1.95, 1.30), (-.02, 1.72), (1.93, 1.30))]; return [(a, q, d, 3) for q in 'LR' for a, d in (('Geld', D), ('Tisch', [TI(.05)]))]
    if name == 'chemiker':
        r = deckel(t); D = [('zyl', r, (0, 1, 0), 1.33, .39), ('stab', r + [-.68, 1.12, 0], r + [.72, 1.12, 0], .10)]; w, f, p, c_ = zange(t); a = ampulle(t); d = ein(a - c_); return [('Deckel', 'R', D, 0), ('Zange', 'L', [('stab', c_ - d * .9, a, .075)], 0), ('Ziegel', 'R', [('kasten', (-.4, L_ + 1.26, 6.35), (7, 1.26, .42), None)], 0), ('Topf', 'R', [('zyl', (X, L_, Y), (0, 1, 0), 1.3, 1.15)], 0)]
    return []
if __name__ == '__main__':
    for name in sys.argv[1:] or ['malt1', 'malt2', 'leckt', 'zahn1', 'zahn2', 'hand', 'chef', 'richter', 'zahlt', 'chemiker']:
        gr, _, P = ROLLEN[name](); k = Koerper(gr); H = {q: Hand(k, q) for q in 'LR'}; S = {}
        for i, p in enumerate(P):
            M = k.pose(p)
            for a, q, D, ok in dinge(name, k, M, i / FPS):
                e = H[q].tiefe(None, D, M); b = max(e, key=e.get); S.setdefault((a, q), []).append((e[b], b, i, ok))
        for (a, q), v in S.items(): x = max(v); s = [y[2] for y in v if y[0] > y[3] + .05]; print(f'{name:9} {a:7} {q}  größte Tiefe {x[0]:6.1f} mm ({x[1]}, Bild {x[2]})  ' + ('gut' if not s else f'ZU TIEF in {len(s)} Bildern: {s[0]}–{s[-1]}'), flush=True)
