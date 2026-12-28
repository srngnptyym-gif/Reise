# Wer spielt mit: Kleidung und Bewegung der Figuren im echten Stil. rollen.py <Rolle> rechnet den Stoff und legt ihn unter $LAGER ab.
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE + '/../../../drei_d')
from orte_echt import *
CHEF = {'macrodetails/caucasian-male-old': 1, 'macrodetails/universal-male-old-averagemuscle-maxweight': 1., 'stomach/stomach-pregnant-incr': .5}
LAGER = os.environ.get('LAGER', '/tmp/claude-0/s/943395051818/scratchpad/b3d/lager'); os.makedirs(LAGER, exist_ok=True)
sw = lambda t, p, a, ph=0.: a * math.sin(2 * math.pi * t / p + ph)       # kleines Schwanken, damit niemand starr steht
def h_stehen(t):       # Laternenszene: Arme hängen, dann hebt sie die leuchtenden Hände und sieht sie an, dann Blick zur Seite
    u = lambda *p: kv(t, *p); hl = u((.75, (1.75, 8.5, .9)), (1.75, (1.45, 11.0, 3.0)), (3.0, (1.55, 11.25, 2.9)), (4.6, (1.75, 11.05, 2.7))); hr = u((.95, (-1.75, 8.5, .9)), (2.0, (-1.35, 10.8, 3.1)), (3.0, (-1.45, 11.1, 3.0)), (4.6, (-1.7, 10.9, 2.7)))
    fl = u((.75, (.05, -1, .15)), (1.75, (-.3, .72, .60)), (4.6, (-.15, .75, .62))); fr = u((.95, (-.05, -1, .15)), (2.0, (.3, .66, .66)), (4.6, (.15, .7, .68))); pl = u((.75, (-1, 0, -.1)), (1.75, (-.15, .62, -.78)), (4.6, (-.2, .6, -.78))); pr = u((.95, (1, 0, -.1)), (2.0, (.15, .68, -.72)), (4.6, (.2, .64, -.75)))
    k = u((.55, (4, 0, 0)), (1.6, (24, 6, 2)), (2.9, (22, -4, -2)), (3.6, (6, 30, 4)), (4.7, (3, 38, 5))); ko = np.array([sw(t, 3.1, .10), sw(t, 2.6, .025), 0]); c = u((.7, .30), (1.8, .10), (2.6, .28), (4.6, .12)); q = float(u((3.0, 0), (4.2, 9)))
    return dict(wurzel=(ko[0], 0, 0, sw(t, 4.3, 1.2)), spine04=(2 + sw(t, 2.6, .6), q * .3, 0), spine02=(3 + sw(t, 2.6, .8), q * .4, sw(t, 3.1, .6)), neck01=(k[0] * .35, k[1] * .35, k[2] * .4), head=(k[0] * .65, k[1] * .65, k[2] * .6), armL=dict(ziel=hl + ko, pol=(1, -.9, -.8), finger=fl, flaeche=pl), armR=dict(ziel=hr + ko, pol=(-1, -.9, -.8), finger=fr, flaeche=pr), faustL=float(c), faustR=float(c + .06), beinL=dict(ziel=(.95, .69, .25), pol=(.1, 0, 1), fuss=(0, 8, 0)), beinR=dict(ziel=(-.95, .69, -.1), pol=(-.1, 0, 1), fuss=(0, -8, 0)))
TISCH = 7.6
def h_malen(t, ph=0., lecken=None, runter=-4.0):       # sitzt am Tisch, links die Uhr, rechts der Pinsel; lecken = Zeit, zu der der Pinsel an den Mund geht
    s = t + ph; st = np.array([sw(s, .55, .035) + sw(s, 2.3, .05), sw(s, .8, .02), sw(s, .47, .03)]); hl = np.array([1.62, TISCH + .42, 3.0]) + [sw(s, 3.3, .02), 0, sw(s, 2.9, .02)]; hr = np.array([-1.42, TISCH + .62, 2.75]) + st; f = np.array([.52, -.12, .82]); p = np.array([.62, -.52, -.30]); k = np.array([15 + sw(s, 3.7, 1.4), 3 + sw(s, 5.1, 3), sw(s, 4.4, 1.6)])
    if lecken is not None: u = float(kv(t, (lecken - .55, 0), (lecken, 1), (lecken + .45, 1), (lecken + 1.0, 0))); hr = hr * (1 - u) + np.array([-1.05, 14.4 + runter, 2.9]) * u + np.array([0, 0, .9 * math.sin(math.pi * u)]); f = f * (1 - u) + np.array([.75, .65, -.25]) * u; p = p * (1 - u) + np.array([.3, -.5, -.8]) * u; k = k * (1 - u) + np.array([6, -4, 0]) * u
    return dict(wurzel=(0, runter, 0, 0), spine05=(2, 0, 0), spine04=(3 + sw(s, 2.7, .5), 0, 0), spine03=(3, 0, 0), spine02=(4 + sw(s, 2.7, .7), 0, sw(s, 5, .8)), neck01=(k[0] * .5, k[1] * .4, k[2] * .4), head=(k[0] * .6, k[1] * .6, k[2] * .6), armL=dict(ziel=hl - [0, runter, 0], pol=(1, -.7, -.6), finger=(-.80, -.05, .58), flaeche=(-.25, -.90, -.25)), armR=dict(ziel=hr - [0, runter, 0], pol=(-1, -.6, -.7), finger=f, flaeche=p), faustL={'1': .4, '2': .55, '3': .6, '4': .65, '5': .7}, faustR={'1': .55, '2': .62, '3': .72, '4': .95, '5': 1.05})
def h_chef(t, runter=-4.1):       # sitzt am Schreibtisch, winkt mit der Zigarrenhand ab
    w = kv(t, (.0, (-2.0, TISCH + .7, 3.6)), (.5, (-2.2, TISCH + 1.5, 3.9)), (1.05, (-2.5, TISCH + 3.9, 3.7)), (1.45, (-3.15, TISCH + 3.7, 3.7)), (1.85, (-2.55, TISCH + 3.95, 3.8)), (2.5, (-2.7, TISCH + 3.6, 3.8))); f = kv(t, (.3, (.55, -.1, .8)), (1.05, (.05, .92, .35)), (1.45, (-.35, .85, .35)), (1.85, (.05, .92, .35))); p = kv(t, (.3, (.1, -1, -.1)), (1.05, (.25, -.3, .9)))
    k = kv(t, (.0, (9, 0, 0)), (.9, (0, 0, 0)), (1.45, (-3, 7, 3)), (2.0, (0, -4, 0)), (2.6, (2, 0, 0))) + [sum(3.2 * math.exp(-((t - x) / .08) ** 2) for x in (.14, .30, .52, 1.18, 1.38, 1.56, 1.80)), 0, 0]; return dict(wurzel=(0, runter, 0, 0), spine04=(2 + sw(t, 2.8, .5), 0, 0), spine02=(3 + sw(t, 2.8, .7), k[1] * .2, k[2] * .5), neck01=(k[0] * .4, k[1] * .4, 0), head=(k[0] * .6, k[1] * .6, k[2]), **{'clavicle.L': (0, 0, 2)}, armL=dict(ziel=(2.1, TISCH + .62 - runter, 3.7), pol=(1, -.5, -.5), finger=(-.62, -.05, .78), flaeche=(-.05, -1, .0)), armR=dict(ziel=w - [0, runter, 0], pol=(-1, -.7, -.4), finger=f, flaeche=p), faustL=.25, faustR={'1': .55, '2': .45, '3': .5, '4': .7, '5': .8})
def anzug(k):       # Jackett
    n1 = k.kopf('neck01')[1]; y0 = k.kopf('root')[1]; wr = abs(k.kopf('wrist.L')[0]); wahl = lambda c: ((c[1] > y0 - .3 and abs(c[0]) < 2.3) or abs(c[0]) > 2.3 and c[1] > y0 + .6) and abs(c[0]) < wr - .12 and not (c[1] > n1 + .12 + .25 * abs(c[0]) and abs(c[0]) < .9)
    t = Kleid(k, 'helper-tights', wahl, lambda p: .16 + .08 * weich((np.abs(p[:, 0]) - 2.0) / .8), 2, name='jackett'); t.rand(lambda p: (p[:, 1] < y0 + .6) & (np.abs(p[:, 0]) < 2.4), 1).rand(lambda p: np.abs(p[:, 0]) > wr - .6, 1).fest(lambda p: (p[:, 1] > n1 - .45) & (np.abs(p[:, 0]) < 1.5), .8); t.art = dict(masse=.42, zug=40, scher=16, biege=5., guete=9, schrumpf=-.012); return t
def zeiten(d): return [i / FPS for i in range(int(round(d * FPS)))]
ROLLEN = dict(
    steht=lambda: (FRAU, lambda k: [bluse(k), rock(k)], [h_stehen(t) for t in zeiten(4.8)]),
    malt1=lambda: (FRAU, lambda k: [bluse(k)], [h_malen(t, 0., 2.2) for t in zeiten(4.8)]),
    malt2=lambda: (FRAU, lambda k: [bluse(k, puff=.24)], [h_malen(t, 1.7, None) for t in zeiten(4.8)]),
    chef=lambda: (CHEF, lambda k: [anzug(k)], [h_chef(t) for t in zeiten(2.6)]))
def rechne(name, nur=None):
    g, kl, P = ROLLEN[name](); k = Koerper(g); 
    if nur is not None: P = [P[int(nur * FPS)]] * 3
    M, E = simuliere(k, kl(k), P, f'{LAGER}/{name}_tmp{"" if nur is None else "p"}', vor=30, ruhe=12, sprich=True); pickle.dump((M, [e.astype(np.float32) for e in E]), open(f'{LAGER}/{name}{"" if nur is None else "_p"}.pkl', 'wb')); print(name, 'fertig', [e.shape for e in E], flush=True)
if __name__ == '__main__': rechne(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else None)
