# alle Geraeusche, selbst erzeugt. Der Schuss ist nachgebaut, keine echte Aufnahme
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put;amb=lambda a,b,lo,hi,g:raum(O,a,b,lo,hi,g);E=tl['total']
s=dict(rennen=W(1,0)-.08,zurueck=W(2,0)-.1,zelt=W(3,0)-.1,person=W(4,0)-.1,hoerer=W(4,7)-.08,frage=W(5,0)-.1,dach=W(6,0)-.1,stuhl=W(7,0)-.55,flucht=W(8,0)-.08,foto=W(9,0)-.1,eltern=W(10,0)-.12,erkennen=W(10,7)-.1,haft=W(11,0)-.1,gericht=W(12,0)-.1,strafe=W(14,0)-.1,stadion=W(15,0)-.1,witwe=W(16,0)-.1,urteil=W(18,0)-.1,ende=W(19,0)-.1)
def knall(t,g,nah=1.):       # trockener Knall, dumpfer Schlag, Echo von den Gebaeuden
    d=1.7;x=T(d);k=flt(nz(d),900,9000)*np.exp(-x*85)+.8*flt(nz(d),120,1400)*np.exp(-x*22)+.9*np.sin(2*np.pi*62*x*(1+.6*np.exp(-x*30)))*np.exp(-x*9);k[:int(.0008*SR)]*=np.linspace(0,1,int(.0008*SR));y=k*nah
    for dt,a,hi in((.115,.34,3800),(.24,.24,2600),(.41,.16,1800),(.66,.10,1200)): i=int(dt*SR);y[i:]+=a*flt(k,None,hi)[:len(y)-i]
    put(room(fade(norm(y),.0004,.3),1.4,.28,2600),t,g)
def schritte(a,b,rate,g):
    t=a
    while t<b: put(thump(rg.uniform(85,150),.10,.9)*rg.uniform(.5,1),t,g,rg.uniform(-.8,.8));t+=rg.uniform(.4,1.6)/rate
def rufe(a,d,g):       # aufgeregtes Stimmengewirr ohne Worte
    x=crowd(d,18,350,2600);put(fade(x,.08,.35),a,g)
KN=2/3;amb(0,KN,200,1500,-36);put(fade(crowd(KN,12,300,1500),.02,.02),0,-31);knall(KN,-1.5);rufe(KN+.14,s['rennen']-KN+.3,-21);put(flt(nz(1.0),900,6000)*np.exp(-T(1.0)*3)*(.5+.5*np.sin(2*np.pi*17*T(1.0))),KN+.1,-27,.2);put(thump(140,.2,.7),KN+.62,-15,.3);put(ting(1700,14,.3),KN+.63,-26,.3)
schritte(s['rennen']-.2,s['zurueck'],19,-24);rufe(s['rennen'],s['zurueck']-s['rennen'],-26)
x=crowd(1.4,18,300,2400);put(fade((x*np.linspace(.2,1,len(x))[:,None])[::-1],.05,.1),s['zurueck'],-21);put(sweep(1.25,2600,240,1),s['zurueck'],-16);put(thump(64,.5,.2),s['zurueck']+1.2,-16)
h=W(5,7)-.02;amb(s['zelt'],h,200,1400,-42);put(fade(crowd(h-s['zelt'],12),.05,.04),s['zelt'],-41);put(wind(h-s['zelt']),s['zelt'],-42)
for i in range(2): put(click(2900,.05,.6),s['hoerer']+.42+.3*i,-25,.5-i)
# die Zeit bleibt stehen: ein Sog, dann fast Stille mit Herzschlag
put(fade(rumble(.5,150,900)*np.linspace(0,1,int(.5*SR))**2,.02,.01),h-.55,-37);put(flt(thump(50,.5,.02),None,120),h+.02,-17);put(flt(thump(46,.4,.02),None,120),h+.62,-18)
# Dach, Schuss, Kugel in Zeitlupe, Weiss mit Pfeifen in den Ohren
KD=WE(6)+.14;ZW=s['stuhl'];put(wind(KD-s['dach']),s['dach'],-32);put(click(1900,.06,.8),s['dach']+.06,-21,.3);put(click(1300,.07,.8),s['dach']+.2,-20,.3)
knall(KD,-1.5)
d=ZW-KD-.12;x=T(d);put(fade(norm(np.sin(2*np.pi*np.cumsum(46+18*x/d)/SR)),.15,.03),KD+.12,-17)
y=flt(nz(d),300,2600)*(.55+.45*np.sin(2*np.pi*np.cumsum(13+11*x/d)/SR))*(x/d)**1.4;put(pan2(fade(norm(y),.1,.02),np.linspace(-.5,.1,len(y))),KD+.12,-14)
put(fade(sweep(.5,300,5200,1),.05,.01),ZW-.5,-13)
put(room(thump(38,1.1,.35),1.6,.3),ZW-.02,-6);d=2.0;x=T(d);put(fade(norm(np.sin(2*np.pi*4150*x)+.5*np.sin(2*np.pi*4163*x)+.3*np.sin(2*np.pi*6240*x))*np.exp(-x*1.7),.03,.3),ZW+.03,-25)
put(wind(s['flucht']-s['stuhl']),s['stuhl'],-30)
for i in(0,1,2): put(paper(.2),s['stuhl']+.3+.42*i,-33,(-.5,.2,.6)[i])
put(sweep(.4,300,2600),s['dach']-.2,-21)
schritte(s['flucht'],s['flucht']+.8,9,-14);put(swish(.35,300,1500),s['flucht']+.72,-20,.5);put(wind(1.1),s['flucht'],-35)
amb(s['foto'],s['eltern'],90,300,-38)
for i in range(6): put(room(thump(150,.09,.8),.9,.45,2200),s['foto']+.2+i*.37,-19,.2)
for i in range(2): put(click(1700,.06,.6),s['foto']+.02+1.05*i,-23)
amb(s['eltern'],s['haft'],120,900,-41);put(ting(8200,2,.4)*.2,s['eltern'],-40);t=W(10,8)+.05;put(thump(48,.9,.05),t-.1,-9);put(thump(48,.5,.05),t+.24,-14)
t=W(11,-1)-.02;put(room(fade(flt(nz(.5),200,1600)*np.linspace(.2,1,int(.5*SR))*(1+.4*np.sin(2*np.pi*38*T(.5))),.05,.02),.8,.3),t-.5,-19);put(room(thump(95,.5,.7),1.4,.5,2600),t,-14);put(room(ting(620,6,.9),1.4,.5),t+.01,-23);amb(s['haft'],s['gericht'],60,300,-39)
amb(s['gericht'],s['stadion'],60,420,-41);put(crowd(1.3,8),s['gericht'],-42);put(swish(.3,400,1500),W(14,2)-.12,-21);put(paper(.2),W(14,2)+.05,-18);put(thump(56,.8,.2),W(14,-1),-9);put(paper(.12),W(14,-1)-.05,-22)
d=s['urteil']-s['stadion'];put(crowd(d,22,200,1300),s['stadion'],-37);amb(s['stadion'],s['urteil'],50,260,-36)
amb(s['urteil'],E,60,420,-41);put(fade(flt(nz(.4),200,1200)*(1+.6*np.sin(2*np.pi*29*T(.4))),.05,.1),s['urteil']+.3,-33)
put(sweep(.4,300,2600),s['ende']-.2,-20);z=W(19,4)-.05
for i in range(7): a=.2+(z-s['ende']-.2)*((i+1)/7)**.85;put(paper(.16),s['ende']+a-.16,-16-.4*(i%3),rg.uniform(-.2,.2))
put(room(thump(70,.5,.3),1.,.3),z,-8);put(thump(44,1.2,.05),W(19,-1),-12)
speichern('geraeusche.wav',O.y[:N])
