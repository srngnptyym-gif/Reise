# Stoff rechnen: stoff29.py <Rolle> …  -> $LAGER/henker_<Rolle>.pkl (je Rolle etwa fünf Minuten)
import sys, os; os.environ['OHNESTOFF'] = '1'
from szenen29 import *
WER = dict(schreibt='franz', frage='franz', hieb='franz', steht='franz', koepft='franz', flickt='franz', nachbar='verletzt', will='markgraf', sofort='markgraf', menge='markgraf', duda='markgraf', zeigend='markgraf', vater='vater', kaefig='vater', nein='vater', mit='vater', tut='vater', los='vater', hand='vater', ehr_vater='vater', ehr_nachbar='nachbar', so_vater='vater', so_kind='kind', baecker='baecker')
for r in sys.argv[1:]:
    t0 = time.time(); A = ART[WER[r]]; k = koerper(A['k']); M, E = simuliere(k, schnitt(k, A), BEW[r](), f'{LAGER}/henker_{r}_tmp', vor=30, ruhe=10, sprich=True, reibung=REIB_); pickle.dump((M, [e.astype(np.float32) for e in E]), open(f'{LAGER}/henker_{r}.pkl', 'wb')); print(r, 'fertig', [e.shape for e in E], round(time.time() - t0), flush=True)
