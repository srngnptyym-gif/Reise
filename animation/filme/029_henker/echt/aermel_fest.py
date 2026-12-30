# aermel_fest.py <Rolle>:<R|L|RL> …: rutscht ein gerechneter Ärmel vom Arm (heftige Armbewegung), folgt er hier wieder genau der Haltung; Rumpf und Rock behalten ihre gerechneten Falten. Vorher liegt das Original als …_roh.pkl daneben.
import sys, os; os.environ['OHNESTOFF'] = '1'; L_ = sys.argv[1:]; sys.argv = ['x']
from szenen29 import *
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stoff29.py')).read().split('\n')[3])
for a in L_:
    r, _, seiten = a.partition(':'); f = f'{LAGER}/henker_{r}.pkl'; roh = f.replace('.pkl', '_roh.pkl')
    if not os.path.exists(roh): os.replace(f, roh)
    M, E = pickle.load(open(roh, 'rb')); A = ART[WER[r]]; k = koerper(A['k']); T = schnitt(k, A)
    for j, t in enumerate(T):
        W = np.asarray(t.W.todense()) if hasattr(t.W, 'todense') else np.asarray(t.W); w = sum(W[:, i] for b, i in k.nr.items() if ('arm' in b or 'wrist' in b) and b[-1] in seiten); g = np.clip((w - .15) / .5, 0, 1); g = (g * g * (3 - 2 * g))[:, None]
        if g.max() == 0: continue
        E[j] = np.stack([k.beuge(m, t.p, t.W) * g + e * (1 - g) for m, e in zip(M, E[j])]).astype(np.float32)
    pickle.dump((M, E), open(f + '.neu', 'wb')); os.replace(f + '.neu', f); print('AERMEL FEST', r, seiten, flush=True)
