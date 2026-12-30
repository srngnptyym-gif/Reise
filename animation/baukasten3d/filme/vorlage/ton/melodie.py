# kleine Beispiel-Melodie: Walzer in d-Moll. Eigene Akkorde und Toene eintragen, Taktlaenge B so waehlen, dass Takte auf wichtige Stellen fallen
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
B=DUR/8;Q=B/3;P,C,S=Bus(),Bus(),Bus()
dm,gm,a7=[62,65,69],[62,67,70],[61,64,67]
TAKTE=[(dm,38,[69,74,77]),(gm,43,[79,77,74]),(a7,45,[76,73,69]),(dm,38,[74,77,81]),(gm,43,[82,79,74]),(a7,45,[73,76,79]),(dm,38,[77,74,69]),(dm,38,[74])]
for i,(ak,bass,mel) in enumerate(TAKTE):
    t=i*B;P.put(piano(bass,B,.8),t,-17,-.2);S.put(strings(ak,B*.98),t,-26)
    for q in(1,2): [P.put(piano(n,Q*.7,.34),t+q*Q,-23) for n in ak]
    for j,n in enumerate(mel): C.put(celesta(n,.55),t+j*Q,-18,.2)
ir=hall(rg,2.2,3600);y=sum(reverb(b.y,ir,w) for b,w in((P,.3),(C,.42),(S,.4)))[:N];y=flt(y,45,None,1);speichern('melodie.wav',y/np.abs(y).max()*.5)
