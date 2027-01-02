# Spannung ab dem ersten Bild, in der Rückblende gedämpft wie eine Erinnerung, harter Stopp bei „Dann Stille“. Ab dem leeren Meer ruhige eigene Musik, zum Schluss ein heller Akkord auf „Florida“
import os,sys,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from melodien import spiele,bass,pauke
P=json.load(open(FILM+'/ton/plan.json'))['schnitt'];A={n:a for n,a,b in P};E_={n:b for n,a,b in P};wo=lambda sz,w:next(x[1] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and A[sz]-1e-6<=x[1]<E_[sz]);FL=next(x for l in tl['lines'] for x in l['w'] if x[0]=='Florida.')
STOP=A['stille']+.16;NEU=A['spur']-.05;AU=A['aus'];PO=FL[2]+.16
spiele(os.environ.get('MELODIE_ART','thriller'),0.,STOP,NEU,PO,hiebe=[wo('funk1','Das'),A['meer'],A['kompass'],wo('kompass','Alle'),A['weg'],wo('kamerad','Verdammt')-.1,wo('dreht','Und')+.3,wo('umkehr','Umdrehen')-.05,wo('umkehr','Raus'),wo('sprit','gehen')-.05,wo('wahl','A'),wo('wahl','B')])
f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;pk=np.abs(m[t<STOP]).max()
u=np.clip((t-A['uebung']+.06)/.10,0,1)*np.clip((E_['uebung']+.04-t)/.10,0,1);d=flt(m,90,620,1);m=m*(1-u)[:,None]+d*u[:,None]*.95
m*=1-np.clip((t-NEU+.04)/.03,0,1)[:,None]*np.clip((AU+.25-t)/.02,0,1)[:,None];m*=1-((t>STOP+.45)&(t<NEU-.02))[:,None]       # ab hier eigene Musik, davor ganz still
S=Bus();AK=((0.,(50,57,62,65)),(1.85,(46,58,62,65)),(3.70,(53,57,60,65)),(None,(50,57,62,66)));T4=FL[1]-NEU
for i,(a,ch) in enumerate(AK):
    a=T4 if a is None else a;b=(T4 if i==2 else AK[i+1][0] if i<2 else AU+.28-NEU);b=min(b,T4) if i<3 else b
    if b-a>.3: S.put(strings(list(ch),b-a,att=.30 if i else .5),NEU+a,-13);S.put(strings([c+12 for c in ch[1:]],b-a,att=.5),NEU+a,-21);S.put(bass(ch[0]-12 if ch[0]>48 else ch[0],b-a,.8),NEU+a,-13)
for a,p,l in((.15,69,.8),(1.0,74,.8),(1.95,72,.6),(2.55,70,1.1),(3.75,69,.7),(4.45,72,.7)): a<T4-.25 and (S.put(piano(p,l,.9),NEU+a,-11,.1),S.put(celesta(p+12,.5),NEU+a,-20,-.2))
for p,d_ in((74,0),(78,.16),(81,.32)): S.put(piano(p,1.2,.95),NEU+T4+d_,-10,.1);S.put(celesta(p+12,.7),NEU+T4+d_,-16,-.2)
S.put(pauke(73.4),NEU+T4,-10)
y=reverb(S.y,hall(rg,2.0,4200),.35)[:N];y=y/np.abs(y).max()*np.clip((AU+.28-t)/.04,0,1)[:,None];m+=y*pk*.5
for sz,w,v in(('wahl','ab.',.80),('karte','recht.',.60),('umkehr','Nacht.',.40)): a=wo(sz,w);m*=(1-v*np.clip(np.minimum((t-a+.16)/.14,(a+.50-t)/.22),0,1))[:,None]       # leise Satzenden frei halten
speichern('melodie.wav',m)
