# eigene Melodie: ruhiger Walzer in d-Moll, 126 Schlaege pro Minute, ein Takt = 40 s / 28
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
Q=40/28/3; B=40/28
P,C,Z,S=Bus(),Bus(),Bus(),Bus()
#      chord notes for beats 2 and 3, bass, melody (beat, length, note), colours: p piano, c celesta, z pizzicato, s strings, t tremolo
dm,gm,a7,bb,f_,c7=[62,65,69],[62,67,70],[61,64,67],[62,65,70],[60,65,69],[60,64,70]
BAR=[(dm,38,[(0,1,69),(1,1,74),(2,1,77)],'c'),(a7,45,[(0,2,76),(2,1,73)],'cz'),
(dm,38,[(0,2,74),(2,.5,76),(2.5,.5,77)],'pcs'),(gm,43,[(0,1.5,79),(1.5,.5,77),(2,1,74)],'ps'),(a7,45,[(0,2,76),(2,1,73)],'ps'),
(bb,46,[(0,2,77),(2,1,76)],'cs'),(gm,43,[(0,1,74),(1,1,70),(2,1,74)],'cs'),(a7,45,[(0,.5,73),(1,.5,76),(2,.5,79)],'z'),
([58,61,64],33,[],'t'),None,
(f_,41,[(0,1,72),(1,1,77),(2,1,81)],'pz'),(c7,36,[(0,1.5,79),(1.5,.5,77),(2,1,76)],'pz'),(f_,41,[(0,2,77)],'pz'),
(a7,45,[(0,1,73),(1,1,76),(2,1,79)],'cs'),(dm,38,[(0,1.5,81),(1.5,.5,79),(2,1,77)],'pt'),(gm,43,[(0,1.5,82),(1.5,.5,81),(2,1,79)],'pt'),
(dm,38,[(0,1,77),(1,1,74),(2,1,69)],'pz'),(gm,43,[(0,2,70),(2,1,74)],'ps'),(bb,46,[(0,1.5,77),(1.5,.5,76),(2,1,74)],'ps'),(a7,45,[(0,2,73),(2,1,76)],'cs'),
(dm,38,[],'z'),(a7,45,[],'z'),
(f_,41,[(0,1,77),(1,1,81),(2,1,84)],'pcs'),(c7,36,[(0,1.5,82),(1.5,.5,81),(2,1,79)],'pcs'),
(dm,38,[(0,2,77),(2,1,74)],'cs'),(gm,43,[(0,1.5,79),(1.5,.5,77),(2,1,74)],'cs'),(a7,45,[(0,2,73)],'cs'),None]
rg=np.random.default_rng(3)
hum=lambda:rg.normal(0,.006)
for i,b in enumerate(BAR):
    if b is None: continue
    ch,bass,mel,k=b;t0=i*B
    if 's' in k: S.put(strings([c-12 if c>64 else c for c in ch],B*.98),t0,-25)
    if 't' in k: S.put(strings(ch,B*.98 if i!=8 else 1.62,trem=9,att=.5 if i!=8 else 1.2),t0,-25)
    if i==8:
        S.put(strings([33,45],1.62,att=1.2),t0,-24);continue
    (Z if 'z' in k else P).put((pizz if 'z' in k else lambda m,v:piano(m,Q*2.2,v))(bass+(12 if 'z' in k else 0),.8),t0+hum(),-17,-.2)
    for q in(1,2):
        if i==12 and q==2: continue
        for c in ch:
            if 'z' in k: Z.put(pizz(c,.42),t0+q*Q+hum(),-22,.25)
            else: P.put(piano(c,Q*.7,.34),t0+q*Q+hum(),-22,-.1)
    for(bt,d,m)in mel:
        if 'p' in k: P.put(piano(m,d*Q*1.05,.72),t0+bt*Q+hum(),-14,.1)
        if 'c' in k: C.put(celesta(m+(12 if 'p' in k else 0),.55 if 'p' not in k else .3),t0+bt*Q+hum(),-19,.2)
        if k=='z': Z.put(pizz(m,.6),t0+bt*Q+hum(),-17,.1)
# "Doch": one low string note opens the cinema part;  last chord after the last word
S.put(strings([45,57],.62,att=.12),18.02,-24)
S.put(strings([38,50,53],.42,att=.05),28.73,-22)
P.put(piano(38,1.2,.7),39.16,-16,-.1);[P.put(piano(m,1.1,.45),39.16+.03*j,-20) for j,m in enumerate([57,62,65])];C.put(celesta(86,.5),39.3,-21,.2)
ir=hall(rg,2.2,3600)
# the bang cuts the music off, the room rings on
cut=int(13.13*SR);re=int(14.2*SR)
y=np.zeros_like(P.y)
for b,w in((P,.30),(C,.42),(Z,.25),(S,.40)):
    d=b.y;d[cut:cut+300]*=np.linspace(1,0,300)[:,None];d[cut+300:re]=0;y+=reverb(d,ir,w)
y=flt(y,45,None,1)[:N];y=flt(y,None,7500,1);y=y/np.abs(y).max()*.5
speichern('melodie.wav',y)
print('music peak',np.abs(y).max(),'rms per bar',[round(20*np.log10(np.sqrt((y[int(i*B*SR):int((i+1)*B*SR)]**2).mean())+1e-9),1) for i in range(28)])
