# alle Geraeusche, selbst erzeugt
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put;E=tl['total'];AUS=1.25
s=dict(alarm=.30,petrow=W(1,0)-.10,bunker=W(2,0)-.12,frei=W(3,0)-.10,anflug=W(4,0)-.12,zwei=W(5,0)-.10,fuenf=W(6,0)-.10,sicher=W(7,0)-.12,anruf=W(8,0)-.10,silo=W(8,4)-.08,nurfuenf=W(9,0)-.12,geizig=W(10,0)-.10,fehlalarm=W(11,0)-.10,muenze=W(13,0)-.10,warten=W(14,0)-.10,keiner=W(15,0)-.10,stille=WE(15)+.10,sonne=W(17,0)-.10,wolken=W(18,0)-.08,retter=W(19,0)-.10,ruege=W(20,0)-.08,protokoll=W(21,0)-.10,ausrede=W(22,0)-.10,aus=E-AUS)
wh=lambda t,g=-20:put(sweep(.4,300,2600),t-.2,g)
def sirene(a,b,g,dumpf=2600):       # heult auf und ab, gedaempft durch dumpf
    d=b-a;x=np.arange(int(d*SR))/SR+a;p=((x-.3)%1.15)/1.15;f=430+210*np.where(p<.55,np.sin(p/.55*np.pi/2),np.cos((p-.55)/.45*np.pi/2));w=2*np.pi*np.cumsum(f)/SR
    y=norm(np.sin(w)+.55*np.sin(2*w+.3)+.36*np.sin(3*w)+.2*np.sin(5*w));y=flt(y,180,dumpf,1);put(room(fade(y,.03,.06),1.0,.28,dumpf),a,g)
def herz(a,b,g,p=.72):
    for t in np.arange(a,b,p): put(thump(54,.22,.05),t,g);put(thump(47,.22,.05),t+.17,g-4)
def piep(f,d=.09): x=T(d);return fade(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x),.004,.03)
def brumm(a,b,g,f=50): x=T(b-a);put(fade(flt(sum(np.sin(2*np.pi*f*k*x+k)/k for k in(1,2,3,4,6)),40,500),.06,.06),a,g)
def stempel(t,g): put(thump(70,.45,.35),t,g);put(click(850,.08,.9),t,g-5);put(paper(.12),t+.02,g-12)
def metall(t,g,f=(310,520,890,1430)):
    for i,q in enumerate(f): put(room(ting(q,3.2+i,1.4),1.4,.4),t,g-3*i)
# Anfang: Klick, Licht an, Sirene, Teeglas
put(rumble(.3,40,160)*np.linspace(.3,1,int(.3*SR)),0,-26);put(click(1700,.07,1),.27,-7);put(thump(92,.2,.6),.285,-9);put(thump(52,.6,.3),.31,-9)
sirene(.30,.95,-17);sirene(.95,s['petrow'],-25,1800);sirene(s['petrow'],s['bunker'],-27,1300);put(ting(2500,14,.4),.52,-19,.3);put(ting(1900,9,.5),.73,-17,.35);put(thump(130,.2,.8),.74,-14,.3);put(flt(nz(.5),300,2400)*np.exp(-T(.5)*7),.80,-26,.4)
put(swish(.22,500,2200),.34,-20,-.2);put(thump(75,.3,.5),.42,-15);herz(s['petrow']+.1,s['bunker']-.2,-15)
# Draussen: Regen, Wind, ferner Donner
wh(s['bunker'],-19);d=s['frei']-s['bunker'];put(fade(np.stack([flt(nz(d),1800,9000),flt(nz(d),1800,9000)],1)*.6,.08,.1),s['bunker'],-31);put(wind(d),s['bunker'],-29);put(fade(flt(nz(1.7),30,190)*np.exp(-T(1.7)*1.6)*(1+.6*np.sin(T(1.7)*21)),.05,.3),s['bunker']+.25,-13);put(pop(900,.05),s['bunker']+.92,-32,-.5)
# Dienstplan: Schild rutscht und klackt
a=W(3,1)-.05;put(swish(.2,400,1500),s['frei']+.05,-24);put(fade(flt(nz(.42),700,3200)*np.linspace(.4,1,int(.42*SR)),.05,.02),a,-23,.1);put(click(1300,.07,1),a+.44,-9,.3);put(thump(120,.16,.8),a+.44,-14,.3)
# Karte: Radar, Bahn steigt an
wh(s['anflug'],-19);sirene(s['anflug'],s['zwei'],-30,900)
for i in range(4): put(room(piep(1180,.11),1.0,.35),s['anflug']+.18+.55*i,-20,-.3+.2*i)
x=T(1.7);put(fade(flt(np.sin(2*np.pi*np.cumsum(180+260*(x/1.7)**2)/SR)+.4*nz(1.7)*(x/1.7),150,2600),.1,.1)*(.3+.7*x/1.7),s['anflug']+.25,-26)
# Mannschaft springt auf
for i in range(3): put(fade(flt(nz(.16),250,1400)*(1+.8*np.sin(T(.16)*2*np.pi*95)),.01,.03),s['zwei']+.02+.04*i,-17,(-.6,.6,0)[i]);put(thump(95,.22,.7),s['zwei']+.12+.05*i,-15,(-.6,.6,0)[i])
put(crowd(.5,10,300,2600)*np.interp(T(.5),[0,.08,.3,.5],[0,1,.4,0])[:,None],s['zwei']+.03,-25);put(piep(1180,.12),WE(5)+.02,-19)
# Fuenf Punkte
for i,q in enumerate((.02,.16,.44,.72)): put(room(piep((1180,1330,1500,1780)[i],.10),.5,.2),s['fuenf']+q,-22);put(thump(60,.25,.1),s['fuenf']+q,-17)
# Computer: Spulen, Drucker, Glocke
d=s['anruf']-s['sicher'];put(fade(flt(nz(d),200,900)*(.6+.4*np.sin(2*np.pi*7*T(d))),.05,.05),s['sicher'],-28);brumm(s['sicher'],s['anruf'],-30,60)
for i in range(26): put(click(2300+300*(i%3),.022,.9),s['sicher']+.08+.029*i,-21-2*(i%2),.1)
put(ting(2350,6,.8),s['sicher']+.92,-17,.2)
# Hand am Hoerer, Herzschlag
sirene(s['anruf'],s['silo'],-31,800);herz(s['anruf']+.08,s['silo']-.1,-11,.52)
for i in range(11): put(click(3000,.03,.6),s['anruf']+.55+.045*i+.01*rg.random(),-29,-.2)
# Silo: Deckel, Dampf, Grollen
d=s['nurfuenf']-s['silo'];metall(s['silo']+.02,-17,(120,205,340,610));put(fade(flt(nz(d),700,7000),.12,.12)*np.linspace(1,.6,int(d*SR)),s['silo']+.05,-25);put(fade(rumble(d,28,170),.05,.15),s['silo'],-12);x=T(.8);put(fade(flt(np.sign(np.sin(2*np.pi*np.cumsum(70+40*x)/SR)),90,900),.05,.2),s['silo'],-24)
# Finger zaehlen
wh(s['nurfuenf'],-21)
for i,q in enumerate((.15,.23,.31,.39,.49)): put(pop(430+70*i,.08),s['nurfuenf']+q,-17,.35)
# Lieferschein, Stempel
put(paper(.24),s['geizig']+.05,-15);put(thump(110,.15,.8),s['geizig']+.28,-18);t=W(10,6)+.02;put(swish(.2,300,1200),t-.2,-22);stempel(t,-6);put(swish(.2,900,400),t+.1,-27)
# Meldung: Leitung knistert
brumm(s['fehlalarm'],s['muenze'],-33);sirene(s['fehlalarm'],W(12,0)-.05,-33,700)
for i in range(16): put(click(2000+1800*rg.random(),.012,.8),s['fehlalarm']+.1+2.0*rg.random(),-33,-.4)
put(click(700,.05,.9),s['fehlalarm']+.02,-20,-.4)
# Muenze dreht sich
t=s['muenze']+.03;i=0
while t<s['warten']-.03: put(ting(3100+220*(i%2),16,.22),t,-22+1.5*np.sin(i),.2*(-1)**i);t+=.075+.012*i*.2;i+=1
put(fade(flt(nz(1.1),2500,8000)*(.5+.5*np.sin(2*np.pi*13*T(1.1))),.05,.1),s['muenze'],-34)
# Uhr tickt
for i,t in enumerate(np.arange(s['warten'],s['keiner']-.05,.28)): put(room(click(1700 if i%2 else 1250,.05,.8),.5,.3),t,-10);put(thump(160,.08,.5),t,-20)
# Schalter: Wind, Lampe summt, Glocke ganz allein
d=s['stille']-s['keiner'];put(wind(d),s['keiner'],-25);x=T(d);put(fade(np.sign(np.sin(2*np.pi*100*x))*(np.sin(2*np.pi*5.3*x)>.2),.05,.05),s['keiner'],-41,.3);put(room(ting(2650,2.6,1.6),1.6,.5),s['keiner']+.02,-25,.35)
# Stille: Sirene faellt in sich zusammen, dann nichts
q=WE(15)+.62;sirene(s['stille'],q,-19);x=T(.55);put(room(fade(norm(np.sin(2*np.pi*np.cumsum(520*np.exp(-x*3.6))/SR)+.4*np.sin(4*np.pi*np.cumsum(520*np.exp(-x*3.6))/SR)),.01,.2),.8,.25,1800),q,-19);put(click(900,.08,.9),q,-10);put(thump(60,.4,.2),q,-13)
put(pop(1500,.05),W(16,0)+.02,-31);put(room(ting(1500,20,.2),.9,.4),q+.38,-34,-.5)
# Sonne geht auf
x=T(1.5);put(strings([62,66,69,74,78],1.35,att=.5)*np.linspace(.25,1,len(strings([62,66,69,74,78],1.35,att=.5)))[:,None],s['sonne'],-21);put(sweep(1.0,200,3200),s['sonne']-.1,-23);put(thump(48,.9,.1),s['sonne']+.05,-13)
# Wolken glitzern, Satellit blinzelt
d=s['retter']-s['wolken'];put(wind(d),s['wolken'],-32)
for i in range(5): put(room(ting(2700+420*i,7,.6),1.2,.5),s['wolken']+.12+.21*i,-23,-.6+.3*i)
put(fade(flt(np.sign(np.sin(2*np.pi*np.cumsum(230+60*np.sin(2*np.pi*3*T(.5)))/SR)),300,2400),.03,.05),s['wolken']+.08,-34);put(click(1900,.05,.9),s['wolken']+.56,-18);put(click(1500,.05,.9),s['wolken']+.68,-20)
# Trommelwirbel fuer den Orden, der Stempel macht Schluss
wh(s['retter'],-20);T0=W(20,2)+.02;t=s['retter']+.10
while t<T0-.17: k=(t-s['retter'])/(T0-s['retter']);put(fade(flt(nz(.05),500,6500)*np.exp(-T(.05)*70),.001,.01),t,-31+9*k,.1*(-1)**int(t*40));t+=.034
put(swish(.18,300,1200),T0-.18,-20);stempel(T0,-4);put(ting(700,12,.3),T0+.01,-22)
# Protokoll flattert
put(paper(.26),s['protokoll']+.06,-14);put(swish(.2,500,2000),s['protokoll'],-22);t=W(21,4)
for i in range(5): put(paper(.1),t+.02+.095*i,-19,.15*(-1)**i)
brumm(s['retter'],s['ausrede']+3,-37)
# Beide Haende hoch: Hoerer und Mikrofon
t=W(22,1)+.10;put(swish(.25,350,1700),t-.05,-18);put(click(1000,.07,1),t+.16,-13,-.5);put(thump(140,.15,.8),t+.17,-16,-.5);put(click(1400,.06,1),t+.22,-14,.5)
for i in range(6): put(click(2600,.02,.6),t+.30+.05*i,-28,-.5)
# Festes Ende: Schnur, Klick, Augen blinzeln
a=s['aus'];put(sweep(.25,900,300),a-.03,-22);put(click(1500,.08,1),a+.28,-3);put(thump(82,.28,.5),a+.285,-6)
for q in(.36,.57,.78,.99): put(pop(1200,.035),a+q,-30)
speichern('geraeusche.wav',O.y[:N])
