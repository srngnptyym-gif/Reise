# Spannung ab dem ersten Bild, harter Stopp vor „B: aufmachen“, Stille, dann geht der Schlagbaum hoch und die Musik wird hell. Am Telefon zum Schluss klingt sie wie von weit weg
import os,sys,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from melodien import spiele,bass,pauke,synth
A={n:a for n,a,b in json.load(open(FILM+'/ton/plan.json'))['schnitt']};L_=[[w[0] for w in l['w']] for l in tl['lines']];wo=lambda sz,w:next(x[1] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and x[1]>=A[sz]);HA=[x[1] for l in tl['lines'] for x in l['w'] if x[0]=='Hallo?']
STOP=A['riegel']+.10;NEU=A['auf']+.08;EN=A['ende'];AU=A['aus'];PO=HA[1]+.62;S1,S2,S3=wo('schraube1','fliegt')+.12,wo('bricht','bricht')+.15,wo('schraube2','Schraube')+.10
spiele(os.environ.get('MELODIE_ART','thriller'),0.,STOP,NEU,PO,hiebe=[1.95,A['blick'],A['fern'],A['anruf1'],A['warten'],wo('warten','kein'),S1,A['anruf2'],A['druck'],S2,S3,A['wahl']])
f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;pk=np.abs(m[t<STOP]).max();m*=1-np.clip((t-NEU+.04)/.03,0,1)[:,None]*np.clip((AU+.25-t)/.02,0,1)[:,None]       # ab hier eigene helle Musik
S,B,K=Bus(),Bus(),Bus();be=60/132;AK=((38,(62,66,69)),(33,(61,64,69)),(35,(62,66,71)),(31,(59,62,67)));ME=((74,1.5),(76,.5),(78,1),(81,1),(81,1.5),(78,.5),(76,2),(78,1.5),(76,.5),(74,1),(78,1),(83,1.5),(81,.5),(81,2));n=int((AU+.28-NEU)/be)+1
for q in range(n):
    u=NEU+q*be;gr,ch=AK[(q//4)%4]
    if q%4==0: S.put(strings([c for c in ch]+[ch[0]+12],4*be*.98,att=.06 if q else .03),u,-15);S.put(strings([c+12 for c in ch[1:]],4*be*.98,att=.15),u,-21);K.put(pauke(hz(gr+12)),u,-9 if q%8==0 else -13)
    for h in(0,.5): B.put(bass(gr+(12 if h else 0),be*.46,.95),u+h*be,-11)
    K.put(thump(62,.26,.25),u,-9);q%2 and K.put(clap(.16,160),u,-15)
    for h in(0,.25,.5,.75): K.put(click(5200,.025,1),u+h*be,-27 if h else -24,.3)
    for h,i in((0,0),(.25,1),(.5,2),(.75,1)): S.put(synth(ch[i]+12,be*.24,.5,1.6),u+h*be,-19,(-.4,.4)[i%2])
u=NEU;i=0
while u<AU: p,l=ME[i%len(ME)];S.put(piano(p,l*be*.95,.95),u,-10,.1);S.put(celesta(p+12,.7),u,-17,-.2);S.put(strings([p,p-12],l*be*.95,att=.05),u,-19);u+=l*be;i+=1
ir=hall(rg,1.7,4500);y=(reverb(S.y,ir,.30)+reverb(K.y,ir,.08)+B.y)[:N];y=y/np.abs(y).max();fern=flt(y,120,900,1);fern=fern/np.abs(fern).max()*.16;x=np.clip((t-EN+.05)/.25,0,1)[:,None];y=y*(1-x)+fern*x;y*=np.clip((AU+.28-t)/.04,0,1)[:,None]
for w0 in HA: a=w0-.12;y*=(1-.65*np.clip(np.minimum((t-a)/.1,(a+.75-t)/.2),0,1))[:,None]
m*=1-((t>STOP+.45)&(t<NEU-.02))[:,None]       # ganz still, das Herz liegt in den Geräuschen
m+=y*pk*.75
for j,(d,p) in enumerate(((0,45),(.17,38))): x=bass(p,.14,1);i0=int((PO+d)*SR);m[i0:i0+len(x)]+=x[:,None]*pk*.2;x=pizz(p+24,1);m[i0:i0+len(x)]+=x[:,None]*pk*.1
speichern('melodie.wav',m)
