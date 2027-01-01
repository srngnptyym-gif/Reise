# Geraeusche zu Pompeji. Zeiten aus dem Schnittplan
import os,sys,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put;E=tl['total'];S_=json.load(open(FILM+'/ton/plan.json'))['schnitt'];s={n:a for n,a,b in S_};en={n:b for n,a,b in S_}
def feuer(a,b,g,dichte=26):       # Ofenfeuer: Rauschen und Knistern
    d=b-a;put(fade(flt(nz(d),90,520)*(.7+.3*np.sin(2*np.pi*1.7*T(d))),.05,.05),a,g-4)
    for _ in range(int(d*dichte)): put(click(1400+3200*rg.random(),.012+.02*rg.random(),1),a+d*rg.random(),g-2-9*rg.random(),rg.uniform(-.5,.5))
def topf(t,g,f=900): put(ting(f,16,.20),t,g,rg.uniform(-.6,.6));put(click(1700,.03,.8),t,g-5)
def beben(a,b,g): d=b-a;put(fade(rumble(d,22,120)*np.linspace(.15,1,int(d*SR)),.1,.03),a,g);put(fade(flt(nz(d),60,260)*np.linspace(.1,1,int(d*SR)),.1,.03),a,g-7)
def grollen(a,b,g,auf=1.,ab=1.): d=b-a;n=int(d*SR);put(fade(np.stack([rumble(d,24,150)+.5*rumble(d,90,420) for _ in(0,1)],1)*(np.linspace(auf,ab,n)*(.8+.2*np.sin(2*np.pi*.9*T(d))))[:,None],.06,.12),a,g)
def stein(t,g,p=0.): put(thump(150+120*rg.random(),.10,.9),t,g,p);put(flt(nz(.05),900,5200)*np.exp(-T(.05)*80),t,g-5,p)
def steinregen(a,b,g,rate=34):
    for _ in range(int((b-a)*rate)): stein(a+(b-a)*rg.random(),g-10*rg.random(),rg.uniform(-.8,.8))
def schrei(a,d,g): put(crowd(d,16,320,2900),a,g)
def schritte(a,b,g,f,p=0.):
    for i,t in enumerate(np.arange(a,b,1/f)): put(thump(95,.12,.9),t,g,p+.2*(-1)**i);put(flt(nz(.06),900,5000)*np.exp(-T(.06)*60),t+.01,g-9,p)
def eisen(t,g,f=(210,345,560,930,1480)):
    for i,q in enumerate(f): put(room(ting(q,3.0+i,1.5),1.2,.4),t,g-3*i)
def atem(t,g,d=.34,hin=True): put(fade(flt(nz(d),500 if hin else 350,2600 if hin else 1700)*np.sin(np.pi*T(d)/d)**1.5,.02,.05),t,g)
# 1: Ofen, das Brot gleitet hinein, die Erde zittert
k=s['berg'];feuer(0,k,-17);put(fade(flt(nz(1.1),350,1500)*np.sin(np.pi*T(1.1)/1.1)**.7,.05,.1),.05,-20,-.1);put(thump(120,.18,.8),1.12,-15);beben(.55,k,-9)
for i in range(26): topf(.75+(k-.78)*(i/26)**.8,-27+12*i/26,(760,980,1240,1530)[i%4])
# 2: der Knall
put(thump(38,1.5,.5),k,1);put(thump(60,.9,.9),k+.01,-2);put(fade(flt(nz(2.6),40,900)*np.exp(-T(2.6)*1.6),.002,.3),k,-3);put(fade(flt(nz(1.1),700,7500)*np.exp(-T(1.1)*5),.001,.2),k,-9)
for i in range(3): put(room(thump(44-4*i,1.1,.3),1.6,.5,900),k+.16+.21*i,-9-3*i,(-.5,.5,0)[i])
for i,t in enumerate((.20,.26,.34,.47,.60)): put(ting(1900+340*i,7,.5),k+t,-19,(-.5,.4)[i%2]);put(click(2600,.05,1),k+t,-17,(-.5,.4)[i%2])
put(swish(.34,300,1900),k+.05,-14);grollen(k+.5,s['strasse'],-15,1,.8);schrei(k+.45,2.4,-27)
for t in(.95,1.25,1.34,1.9): stein(k+t,-22,.5)
# 3: Strasse: Grollen, Leute, Schritte
a,b=s['strasse'],s['steine'];grollen(a,b,-16,.8,1.);schrei(a,b-a,-23);schritte(a+.05,a+1.6,-17,2.0)
for i,t in enumerate((.5,1.3,2.2)): put(room(fade(flt(nz(.5),300,1100)*np.exp(-T(.5)*4),.01,.1),.8,.4),a+t,-25,(-.6,.6,.2)[i])
# 4: Steine prasseln, einer in die Hand
a,b=s['steine'],s['kissen'];grollen(a,b,-19);steinregen(a-.25,b,-17,44);put(thump(135,.16,.7),a+.30,-7);put(flt(nz(.05),500,2600)*np.exp(-T(.05)*60),a+.30,-13);stein(a+.78,-9,.2);schrei(a,b-a,-26)
# 5: sie rennen vorbei, Steine auf Kissen
a,b=s['kissen'],s['brot'];grollen(a,b,-20);steinregen(a,b,-20,34);schrei(a,b-a,-24);schritte(a+.1,a+1.35,-18,3.6,.4);schritte(a+.3,a+1.5,-20,3.3,-.5);put(swish(.3,300,1500),a+1.15,-20,.4)
for t in(1.62,2.02,2.26): put(fade(flt(nz(.16),60,420)*np.exp(-T(.16)*26),.002,.05),a+t,-9)
# 6: wieder drinnen: dumpf, Ofen, Staub rieselt
a,b=s['brot'],s['zahl'];feuer(a,b,-22);grollen(a,b,-25);put(fade(flt(nz(b-a),2500,9000)*.5,.1,.1),a,-36);put(thump(140,.12,.8),W(9,0)-.05,-19);topf(a+.9,-25,980);topf(a+1.02,-27,1240);steinregen(a,b,-32,18)
# 7: Brote zaehlen
a,b=s['zahl'],s['nacht'];feuer(a,b,-15,40);put(swish(.5,200,1200),a-.1,-22)
for i in range(18): put(click(2300+60*i,.02,.8),a+.08+.85*(i/18)**1.1,-20,.1)
put(ting(1760,6,.7),a+.95,-17)
# 8: der Tag wird zur Nacht: alles wird tiefer
a,b=s['nacht'],s['wahl'];grollen(a,b,-17,.5,1.2);x=T(1.5);put(fade(np.sin(2*np.pi*np.cumsum(150*np.exp(-x*1.1)+34)/SR)*np.linspace(.3,1,len(x)),.1,.15),a+.05,-15);put(sweep(1.3,2600,160),a+.05,-20);schritte(a+.2,b,-22,3.5,.3);schrei(a,b-a,-25);steinregen(a,b,-25,24)
# 9: bleiben? rennen?
a,b=s['wahl'],s['zu'];feuer(a,W(14,0)-.1,-18);grollen(a,b,-19);put(swish(.24,350,2300),W(14,0)-.24,-13);schrei(W(14,0)-.1,b-W(14,0)+.1,-25);steinregen(W(14,0)-.1,b,-25,40)
for i,t in enumerate(np.arange(a+.05,b,.5)): put(thump(54,.22,.05),t,-10);put(thump(47,.22,.05),t+.16,-14)
# 10: Ofentuer
a=s['zu'];z=W(15,4)-.02;put(fade(flt(nz(.55),250,1700)*(1+.6*np.sin(T(.55)*2*np.pi*61)),.03,.03),a+.06,-17);put(thump(74,.5,.6),z+.10,-3);eisen(z+.10,-10);put(click(900,.08,1),z+.10,-9);feuer(a,z,-18)
# 11: rennen: eigene Schritte, Atem, Steine
a,b=s['rennen'],s['weg'];schritte(a+.05,b,-11,2.9);grollen(a,b,-18);schrei(a,b-a,-23);steinregen(a,b,-19,46)
for i,t in enumerate(np.arange(a+.1,b-.2,.345)): atem(t,-19 if i%2 else -17,.28,i%2==0)
put(room(ting(620,1.6,1.4),1.6,.5),a+1.28,-27,-.5)
# 12: Asche, Stille, Wind
a,b=s['weg'],s['finden'];put(fade(flt(nz(1.5),50,700)*np.exp(-T(1.5)*1.9),.005,.3),a,-10);put(wind(b-a),a+.1,-27)
# 13: 1862: Klopfen und Scharren an der Tuer, dann geht sie auf
a=s['finden'];z=W(19,2)-.12;put(fade(rumble(z-a,30,120),.2,.1),a,-33)
for t in(-.95,-.72,-.49): put(room(thump(120,.2,.9),.7,.5,1500),z+t,-14);put(room(ting(380,7,.5),.7,.4,1500),z+t,-22)
put(fade(flt(nz(.5),300,1900)*(1+.7*np.sin(T(.5)*2*np.pi*43)),.02,.1),z-.05,-14);eisen(z+.42,-16);put(sweep(.8,300,3600),z,-22);put(strings([62,66,69,74],1.2,att=.3),z+.05,-25)
for i in range(7): x=T(.09);put(room(fade(np.sin(2*np.pi*np.cumsum(3300+900*np.sin(x*70+i))/SR),.01,.03),.6,.3),z+.7+.34*i+.1*rg.random(),-34,.5*(-1)**i)
# 14, 15: Brot nehmen, klopfen: steinhart
a=s['brote'];put(fade(flt(nz(.4),500,2600),.05,.1),a+.5,-25);put(thump(160,.10,.8),a+.48,-18);put(wind(E-1.25-a),a,-38)
for i in range(6): put(click(1500+900*rg.random(),.02,.9),a+.95+.07*i,-27)
z=W(22,2)
for t in(.36,.56): put(room(click(640,.09,1),.25,.25),z+t,-6);put(thump(210,.09,.7),z+t,-8);put(ting(1150,30,.12),z+t,-15)
# Festes Ende: Schnur, Klick, Augen blinzeln
a=s['aus'];put(sweep(.25,900,300),a-.03,-22);put(click(1500,.08,1),a+.28,-3);put(thump(82,.28,.5),a+.285,-6)
for q in(.36,.57,.78,.99): put(pop(1200,.035),a+q,-30)
speichern('geraeusche.wav',O.y[:N])
