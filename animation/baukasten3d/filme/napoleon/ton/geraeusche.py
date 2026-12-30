# alle Geraeusche, selbst erzeugt
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put;amb=lambda a,b,lo,hi,g:raum(O,a,b,lo,hi,g);E=tl['total']
s=dict(anfang=0,zielen=W(1,0)-.08,name=W(2,0)-.12,urteil=W(4,0)-.1,elba=W(5,0)-.08,ausflug=W(6,0)-.1,weg=W(7,0)-.1,schiff=W(8,0)-.1,bug=W(8,3)-.06,koenig=W(9,0)-.1,gewehre=W(10,0)-.1,allein=W(11,0)-.1,mantel=W(12,0)-.08,finger=W(13,0)-.4,auge=WE(13,0)+.12,jubel=W(14,0)-.06,ueber=W(15,0)-.08,ney=W(16,0)-.1,kaefig=W(17,0)-.08,umarmt=W(18,0)-.1,palast=W(19,0)-.1,flucht=W(20,0)-.1,tage=W(21,0)-.1,waterloo=W(22,0)-.08,urteil2=W(23,0)-.3,helena=W(23,6)-.1,bewacht=W(24,0)-.1,ende=W(25,0)-.1)
wh=lambda t,g=-20:put(sweep(.4,300,2600),t-.2,g)
def schritte(a,b,rate,g,f=110):
    t=a;i=0
    while t<b: put(thump(f*(1+.12*(i%2)),.12,.8),t,g,.25*(-1)**i);put(flt(nz(.09),900,4000)*np.exp(-T(.09)*45),t,g-9,.2*(-1)**i);t+=1/rate;i+=1
def wellen(a,b,g):
    d=b-a;x=T(d);put(fade(flt(nz(d),200,1800)*(.45+.4*np.sin(2*np.pi*x/2.6-1)),.15,.2),a,g)
def moewe(t,g,p=0):
    d=.34;x=T(d);f=1500-650*(x/d)+160*np.sin(2*np.pi*9*x);put(room(fade(norm(np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(4*np.pi*np.cumsum(f)/SR)),.03,.1),.9,.3),t,g,p)
def klirr(t,g,p=0): put(ting(2100,18,.25),t,g,p);put(click(3400,.05,.8),t,g+2,p)
def holzstempel(t,g): put(thump(72,.42,.35),t,g);put(click(900,.07,.9),t,g-6)
def kanone(t,g):
    d=1.6;x=T(d);put(room(fade(norm(np.sin(2*np.pi*48*x*(1+.7*np.exp(-x*22)))*np.exp(-x*5)+.6*flt(nz(d),60,700)*np.exp(-x*7)),.001,.3),1.6,.4,1400),t,g,rg.uniform(-.5,.5))
# 1 bis 3: Schritte, Gewehre klappern
wh(.22,-24);put(thump(60,.5,.3),.02,-11);schritte(.12,s['name'],2.4,-15);amb(0,s['name'],200,1500,-42);put(wind(s['name']),0,-38)
for i in range(7): klirr(.08+.33*i+.05*rg.random(),-27,(-.6,.6,-.3,.4)[i%4])
wh(s['name'],-19);put(thump(58,.7,.25),s['name']+.05,-10);put(rumble(.8,60,200)*np.hanning(int(.8*SR)),s['name'],-24)
# 4, 5: Urteil, Meer
put(paper(.2),s['urteil']+.05,-18);holzstempel(W(4,3)+.18,-9)
wellen(s['elba'],s['schiff'],-29);moewe(s['elba']+.25,-27,.5);put(ting(2600,14,.35),s['elba']+.55,-27,-.4);wh(s['ausflug'],-22);schritte(s['ausflug']+.1,s['weg'],2.7,-25);moewe(s['ausflug']+1.2,-31,-.5)
put(room(np.concatenate([pop(620,.11),pop(760,.12)]),.4,.2),W(6,3),-27,.4)
schritte(s['weg']+.02,W(7,3)-.06,2.7,-24);t=W(7,3)-.05;put(fade(sweep(.25,500,1500,1),.02,.05),t,-24);put(thump(90,.35,.7),t+.36,-12);put(click(700,.08,.9),t+.37,-18)
wh(s['schiff'],-20);wellen(s['schiff'],s['koenig'],-26);put(wind(s['koenig']-s['schiff']),s['schiff'],-33)
for t in(s['schiff']+.35,s['bug']+.5): d=.5;x=T(d);put(fade(flt(nz(d),200,900)*(1+.9*np.sin(2*np.pi*(26+20*x)*x)),.1,.15),t,-31,-.3)     # Holz knarrt
# 10, 11: Koenig kaut, Gewehre hoch
wh(s['koenig'],-21);amb(s['koenig'],s['gewehre'],120,700,-42)
for i in range(4): put(flt(nz(.09),500,2600)*np.exp(-T(.09)*30),s['koenig']+.2+.24*i,-29,.2)
put(ting(1900,9,.5),s['koenig']+.12,-28,.4)
for i in range(5): t=W(10,1)-.05+.05*i;put(swish(.16,500,2000),t,-26,-.6+.3*i);klirr(t+.17,-20,-.6+.3*i)
put(thump(80,.3,.6),W(10,1)+.2,-13);put(wind(s['finger']-s['allein']),s['allein'],-28);schritte(s['allein']+.1,W(12,2)-.05,2.4,-20,95);t=W(12,2)-.05;put(swish(.3,250,1400),t,-14);put(thump(66,.4,.2),t+.1,-14)
# 14, 15: Stille mit Herzschlag, Fliege
for t in np.arange(s['finger']+.12,s['jubel']-.15,.62): put(thump(52,.24,.05),t,-11);put(thump(46,.24,.05),t+.19,-15)
d=.75;x=T(d);put(pan2(fade(norm(np.sign(np.sin(2*np.pi*np.cumsum(175+22*np.sin(2*np.pi*3.1*x))/SR))*.4+np.sin(2*np.pi*np.cumsum(350+44*np.sin(2*np.pi*3.1*x))/SR))*(.4+.6*np.sin(np.pi*x/d)),.05,.1),np.linspace(-.8,.8,int(d*SR))),s['auge']+.05,-31)
for i in range(3): put(click(2600,.03,.5),s['finger']+.5+.13*i,-33)
# 16, 17: Jubel, Marsch
d=s['ney']-s['jubel']+.2;x=crowd(d,34,350,3000);e=np.interp(T(d),[0,.08,.95,1.05,1.3,1.5,d-.3,d],[0,.3,.3,1,.8,.3,.2,0]);put(x*e[:,None],s['jubel'],-15);put(thump(58,.6,.3),s['jubel']+.03,-9);put(clap(d,60)*e[:len(clap(d,60))] if clap(d,60).ndim==1 else clap(d,60)*e[:,None],s['jubel'],-26)
for i in range(3): put(swish(.35,300,1600),s['jubel']+.05+.12*i,-23,(-.5,.5,0)[i])
schritte(s['ueber'],s['ney']-.05,2.68,-18,80)
for f in(392,523,659): put(room(fade(norm(sum(np.sin(2*np.pi*f*k*T(.5))/k for k in(1,2,3,4))),.03,.2),1.0,.35),s['jubel']+.12+(f-392)/900,-29)
# 18 bis 20: Ney und der Kaefig
wh(s['ney'],-20);amb(s['ney'],s['umarmt'],120,700,-41);put(swish(.25,400,1600),s['ney']+.12,-22)
t=W(17,5)-.06;put(sweep(.35,1800,300,1),t-.15,-22);put(thump(62,.8,.3),t+.2,-7)
for f,g in((410,-17),(655,-19),(1130,-22),(1710,-25)): put(room(ting(f,4,1.2),1.3,.4),t+.2,g)
wh(s['umarmt'],-24);put(pop(300,.12),W(18,3),-21);d=.5;x=T(d);put(fade(norm(np.sin(2*np.pi*np.cumsum(720+130*np.sin(2*np.pi*3.2*x))/SR)),.1,.2),W(18,4)+.1,-34,.6)   # Schild quietscht
# 21, 22: Thron, Flucht
wh(s['palast'],-20);t=W(19,3)+.1;put(thump(76,.4,.6),t,-10);put(fade(flt(nz(.35),150,900)*np.exp(-T(.35)*8),.01,.1),t+.03,-19)
put(ting(1500,5,.9),t+.12,-26)
b=s['flucht'];put(rumble(s['tage']-b,60,420)*(.6+.4*np.abs(np.sin(2*np.pi*2.4*T(s['tage']-b)))),b,-22)
t=b+.05
while t<s['tage']-.1:
    for o in(0,.09,.2): put(click(620,.06,.9),t+o,-20,.5);put(thump(150,.07,.6),t+o,-22,.5)
    t+=.36
for i in range(3): put(ting(2900,16,.25),b+.3+.5*i,-31)
# 23, 24: Waterloo, fern
put(wind(s['urteil2']-s['tage']),s['tage'],-27)
for d_ in(.25,.8): kanone(s['tage']+d_,-17)
put(swish(.5,250,1100),W(21,4)-.05,-20);put(thump(70,.4,.1),s['waterloo']+.9,-15);kanone(W(22,0)-.28,-19)
# 25 bis 28
put(paper(.2),s['urteil2']+.06,-18);holzstempel(W(23,4)+.13,-8)
wellen(s['helena'],E,-28);put(wind(E-s['helena']),s['helena'],-31);moewe(s['helena']+.5,-30,.4)
for i in range(9): put(thump(120,.09,.8),s['bewacht']+.04+.075*i,-19,-.6+.15*i)
put(thump(64,.5,.3),s['bewacht']+.78,-14)
for i in range(6): put(ting(1500+180*(i%3),22,.18),s['ende']+.15+.09*i,-26,.2)
z=WE(25)+.12;klirr(z,-17,.3);put(thump(60,.6,.2),z,-13);put(ting(980,9,.5),z+.02,-24,.3)
speichern('geraeusche.wav',O.y[:N])
