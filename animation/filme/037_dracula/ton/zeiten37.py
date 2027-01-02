# Gemeinsame Zeiten für Musik und Geräusche
import json,os
from klang import FILM,tl
_P=json.load(open(FILM+'/ton/plan.json'));A={n:a for n,a,b in _P['schnitt']};E={n:b for n,a,b in _P['schnitt']};NAHT=_P['naht']
wo=lambda sz,w,k=0:[x[1] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and A[sz]-1e-6<=x[1]<E[sz]][k]
bis=lambda sz,w,k=0:[x[2] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and A[sz]-1e-6<=x[1]<E[sz]][k]
