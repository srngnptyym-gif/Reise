# Gemeinsame Zeiten für Musik und Geräusche
import json,os
from klang import FILM,tl
_P=json.load(open(FILM+'/ton/plan.json'));A={n:a for n,a,b in _P['schnitt']};E={n:b for n,a,b in _P['schnitt']};NAHT=_P['naht'];VERSATZ=_P.get('versatz',0)       # VERSATZ: um so viel liegt Teil 2 später als in der ersten Fassung
wo=lambda sz,w,k=0:[x[1] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and A[sz]-1e-6<=x[1]<E[sz]][k]
bis=lambda sz,w,k=0:[x[2] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and A[sz]-1e-6<=x[1]<E[sz]][k]
# macht an leisen Wörtern weich Platz im Bereich der Stimme (Bass und Höhen bleiben, darum hört man kein Pumpen). db = wie viel leiser
def platz(x,worte):
    import numpy as np;from scipy.signal import butter,sosfiltfilt
    SR=44100;n=len(x);g=np.zeros(n)
    for u,v,d in worte:
        i0=max(0,int((u-.30)*SR));i1=min(n,int((v+.30)*SR));t=np.arange(i0,i1)/SR;h=np.clip(np.minimum(t-u+.30,v+.30-t)/.28,0,1);g[i0:i1]=np.maximum(g[i0:i1],d*(.5-.5*np.cos(np.pi*h)))
    m=sosfiltfilt(butter(2,[300,4200],'band',fs=SR,output='sos'),x[:,0] if x.ndim==1 else x,axis=0);return x-m*(1-10**(-g/20))[:,None]
# (Wort, ungefähre Zeit, Musik leiser, Geräusche leiser)
_LEISE=[('mitgebracht',12.6,2,3),('Reiter',28,2,2),('vorneweg',29,4,4),('Zelt',30.9,4,5),('Schritte',31.7,5,5),('Fünfzig',32.5,2,1),('Zehn',33.6,3,1),('Plane',35.1,3,1),('auf',35.35,4,1),('ist',42.2,4,1),('tot',42.4,6,2),('hat',43.1,1,2),('wach',52.65,1,2),('entkommt',53.8,3,6),('hat',67.2,5,4)]
def leise(k):
    al=[x for l in tl['lines'] for x in l['w']];o=[]
    for w,z,*d in _LEISE:
        z+=VERSATZ*(z>41.5);x=min((x for x in al if x[0].startswith(w)),key=lambda x:abs(x[1]-z));o.append((x[1],x[2],d[k]))
    return o
