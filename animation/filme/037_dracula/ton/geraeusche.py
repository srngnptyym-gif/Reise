# Geräusche für beide Teile. Zeiten aus dem Schnittplan und aus szenen37.py
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from zeiten37 import *
O=Bus();put=O.put
def wusch(a,g=-16,d=.34,p=0.): put(swish(d,260,1900),a,g,p)
def herz(a,g): put(thump(56,.26,.08),a,g);put(thump(112,.16,.2),a,g-7);put(thump(48,.26,.06),a+.17,g-4)
def schritt(a,g=-20,p=0.): put(thump(92,.12,.9),a,g,p);put(fade(flt(nz(.09),900,5000)*np.exp(-T(.09)*45),.002,.02),a+.01,g-8,p)
def stahl(a,g,d=1.2): put(room(ting(3300,4.5,d),.5,.25),a,g);put(ting(4700,7,d*.7),a,g-5,.2);put(fade(flt(nz(.10),2500,9000)*np.exp(-T(.10)*40),.001,.02),a,g-6)
def ziehen(a,d,g): x=flt(nz(d),2200,8000)*np.linspace(.3,1,int(d*SR))**1.5;s=T(d);put(fade(x*.5+.5*np.sin(2*np.pi*np.cumsum(2400+900*(s/d)**2)/SR)*np.linspace(0,1,len(s)),.03,.02),a,g)
def stoff(a,d,g,p=0.): x=flt(nz(d),500,3600,1)*(.6+.4*np.sin(2*np.pi*9*T(d)))*np.sin(np.pi*T(d)/d);put(fade(x/np.abs(x).max(),.02,.05),a,g,p)
def huf(a,g,p=0.): f=rg.uniform(150,210);put(room(thump(f,.11,.8),.18,.18),a,g,p);put(thump(62,.16,.2),a,g-4,p)
def galopp(a,b,g,dicht=1,tempo=.5,lauter=0.):       # viele Pferde: Dreischlag, leicht versetzt
    for r in range(dicht):
        o=rg.uniform(0,tempo) if r else 0;q=a+o
        while q<b: [huf(q+d+rg.normal(0,.008),g+lauter*(q-a)/(b-a)-(3 if r else 0)+rg.uniform(-2,1),rg.uniform(-.8,.8) if r else 0.) for d in (0,.11,.21) if q+d<b];q+=tempo
def donnern(a,b,g0,g1): d=b-a;x=np.stack([flt(nz(d),35,190,1) for _ in(0,1)],1);e=10**(np.linspace(g0,g1,len(x))/20)*(1+.35*np.sin(2*np.pi*6*T(d)));put(fade(x/np.sqrt((x**2).mean())*e[:,None],.08,.08),a,0)
def feuer(a,b,g,p=0.): d=b-a;x=flt(nz(d),300,2600,1)*.5;[x.__setitem__(slice(j,j+300),x[j:j+300]+rg.uniform(.5,2)*np.exp(-np.arange(300)/50.)*rg.standard_normal(300)) for j in rg.integers(0,max(1,len(x)-320),int(22*d))];put(fade(x/np.sqrt((x**2).mean()),.08,.08),a,g,p)
def luft(a,b,g): put(wind(b-a)[:int((b-a)*SR)],a,g)
def rufe(a,b,g): put(crowd(b-a,16,300,2400),a,g)
def horn(a,d,g,f=146.8):       # Warnhorn im Lager
    s=T(d);fr=f*(1-.04*np.exp(-s*9));x=sum(np.sin(2*np.pi*k*np.cumsum(fr)/SR)/k**.8 for k in range(1,12));put(room(fade(np.tanh(x*.7)*np.minimum(1,s/.07),.03,.12),1.2,.45,3000),a,g)
def eule(a,g): 
    for d,l,f in((0,.16,410),(.24,.10,400),(.40,.34,385)): s=T(l);put(room(fade(np.sin(2*np.pi*f*s)*np.hanning(len(s)),.01,.03),.9,.5),a+d,g,-.5)
raus=lambda a,b,g: put(crowd(b-a,12,220,1500),a,g)
# ================= Teil 1
a=0.;luft(0,A['sultan'],-39);raus(0,A['sultan'],-37);stoff(.05,.5,-19);[schritt(x,-19) for x in(.12,.78,1.42)];put(thump(60,.5,.5),.0,-7)
stoff(A['turban'],.35,-16);stoff(A['turban']+.35,.3,-19);wusch(A['lager']-.03,-15,.5);raus(A['lager'],A['zaehne'],-28);[schritt(A['lager']+.2+.5*i,-23) for i in range(3)]
k=wo('zaehne','keine');wusch(A['zaehne']-.03,-17);put(pop(900,.05),k-.06,-16);put(sweep(.30,1800,500),k-.02,-19);put(ting(2900,30,.2),k+.30,-15);put(ting(3300,30,.2),k+.38,-17);put(stamp(),k+.10,-3)
a=A['plan'];put(paper(.2),a+.12,-14);ziehen(a+.25,.70,-20);stahl(a+1.0,-17,1.5);put(paper(.12),a+.45,-19);put(paper(.12),a+.66,-19);wusch(wo('plan','Heute')-.12,-16);put(click(900,.05),a+.42,-19)
a=A['sultan'];k=wo('sultan','Konst')+.12;wusch(a-.02,-16);feuer(a,A['heer'],-40);put(room(thump(105,.28,.8),.4,.3),k,-2);put(ting(1500,7,1.),k,-15);put(thump(56,.6,.3),k,-6)
a=A['land'];put(fade(flt(nz(1.2),300,1400,1)*(.5+.5*np.sin(2*np.pi*5*T(1.2))),.1,.2),a+.1,-30);[put(click(700+rg.uniform(-120,160),.04,.6),a+.1+.045*i+rg.uniform(0,.02),-25+4*i/26,rg.uniform(-.5,.5)) for i in range(26)]
a=A['heer'];wusch(a-.04,-13,.8);donnern(a,E['heer'],-28,-20);rufe(a,E['heer'],-21);[put(thump(70,.2,.8),a+.1+.37*i,-12) for i in range(4)]
a=A['huegel'];luft(a,E['huegel'],-27);stoff(a+.1,.9,-20,.3);wusch(a-.02,-18)
a=A['koenig'];k=wo('koenig','kein')-.02;wusch(a-.02,-18);put(click(1700,.05,1),k-.02,-8);put(room(thump(140,.20,.9),.3,.25),k+.31,-4);[put(click(1100+rg.uniform(-250,350),.05,.8),k+.30+.012*i+rg.uniform(0,.03),-15-.15*i,rg.uniform(-.7,.7)) for i in range(34)]
a=A['wachen'];raus(a,A['geisel'],-29);luft(a,A['geisel'],-40);[schritt(a+.10+.49*i,-15) for i in range(4)];put(thump(120,.12,.6),a+.02,-16,-.6)
a=A['tuerkisch'];stoff(a+.02,.3,-18);put(pop(520,.07),wo('tuerkisch','spricht'),-14)
a=A['geisel'];luft(a,E['bruder'],-36);put(sweep(.75,300,1300,1.1),wo('geisel','Kind')-.05,-15);put(reverb(np.pad(pan2(celesta(81,.6),0),((0,SR),(0,0))),hall(rg,2.2),.6),wo('geisel','Kind')+.45,-19);put(reverb(np.pad(pan2(celesta(77,.6),0),((0,SR),(0,0))),hall(rg,2.2),.6),wo('geisel','Mit')+.1,-19);put(pop(620,.06),wo('geisel','kleinen')-.05,-16)
x=flt(nz(.34),1200,5200)*np.sin(np.pi*T(.34)/.34);put(x/np.abs(x).max(),A['bruder']+.22,-16)       # Stift kreist ein
a=A['groesstes'];wusch(a-.04,-14,.5);raus(a,E['groesstes'],-31);put(stamp(),wo('groesstes','merkt')+.02,-2);luft(a,E['groesstes'],-35)
# Nacht
a=A['beben_'];luft(a,E['beben_'],-36);feuer(a,E['beben_'],-32,.4);eule(a-.28,-24)
for i,d in enumerate((.10,.48,.86,1.16,1.38)): put(thump(38,.8,.25),a+d,-9+1.6*i);put(thump(76,.3,.4),a+d,-14+1.5*i);put(ting(1900,12,.5),a+d+.03,-25+i,.2);[put(click(2300+rg.uniform(-400,400),.03,.8),a+d+.20+rg.uniform(0,.05),-24+i,rg.uniform(-.5,.5)) for _ in range(4)]
donnern(a+.5,E['reiter'],-40,-17);a=A['reiter'];galopp(a,E['vorneweg'],-18,7);rufe(a,E['vorneweg'],-24);feuer(a,E['vorneweg'],-30);wusch(a-.03,-13,.5)
a=A['vorneweg'];donnern(a,E['vorneweg'],-18,-16);stahl(a+.18,-17,1.);stoff(a,.9,-17)
a=A['ritt'];galopp(a,A['fuenfzig'],-13,2);donnern(a,A['fuenfzig'],-22,-20);rufe(a,A['schlitz'],-22);horn(a+.05,.9,-23);[wusch(a+d,-19,.25,(-.7,.7)[i%2]) for i,d in enumerate((.25,.6,.95,1.3))];feuer(a,A['schlitz'],-32)
a=A['hundert'];[wusch(a+.1+.24*i,-17,.26,(.6,-.6)[i%2]) for i in range(4)];stoff(a,1.,-17)
a=A['fuenfzig'];[schritt(a+.06+.28*i,-9) for i in range(4)];horn(a+.1,.8,-24,164.8);stoff(a,1.,-18)
a=A['zehn'];[schritt(a+d,-10) for d in(.02,.26)];stahl(a+.22,-17,.8)
# im Zelt: draußen wird alles dumpf
a=A['schlitz'];x=crowd(2.2,14,120,520);put(x,a,-27);put(room(thump(95,.14,1.),.3,.3),a+.16,-7)
d=E['schlitz']-a-.48;s=T(d);x=flt(nz(d),900,6500)*(.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(60,95,len(s)))/SR)))*(.6+.4*s/d);put(fade(x/np.abs(x).max(),.02,.04),a+.30,-10)       # Stoff reißt
a=A['still'];put(thump(60,.5,.3),a+.02,-9);luft(a,E['still'],-41);[herz(a+d,g) for d,g in((.35,-13),(1.15,-11))];schritt(a+.80,-22)
a=A['bett'];[herz(a+d,g) for d,g in((.35,-11),(1.05,-10))];stoff(wo('bett','richtet')-.25,.55,-17);stoff(wo('bett','richtet')+.35,.7,-15);x=flt(nz(.6),150,700,1)*(.5+.5*np.sin(2*np.pi*38*T(.6)))**3;put(fade(x/np.abs(x).max(),.08,.2),wo('bett','richtet')-.1,-22)       # Bett knarrt
# ---- Naht: Herzschlag wird schneller und läuft über den Schnitt weiter
a=A['naht'];q=a+.12;dt=.66
while q<NAHT-.30: herz(q,-10+2.2*(q-a)/6);q+=dt;dt=max(.36,dt*.94)
k=bis('warte','2')+.03;put(room(thump(52,.5,.5),.5,.3),k,-3);stoff(A['warte'],.5,-20);put(sweep(.30,500,2900,1.6),NAHT-.31,-14);put(ting(4200,6,.5),A['warte']+.30,-25,.2)       # Teil 1 endet: ein Schlag nach „Teil 2“, dann saust die Klinge los und das Bild ist weg
q=NAHT+.04;dt=.50;put(room(thump(54,.5,.4),.5,.3),NAHT+.02,-7)
while q<A['haelt']+.22: herz(q,-9+1.5*(q-NAHT)/3);q+=dt;dt=max(.34,dt*.93)
a=A['naht']
ziehen(a+.05,.45,-24);stahl(a+.55,-19,1.2);stoff(a+.1,.9,-18);a=A['haelt'];put(sweep(.62,2400,420,1.5),a-.34,-12,-.2);put(room(ting(2700,5,1.4),.7,.3),a+.30,-11);x=ting(3900,3.2,1.5)*(.5+.5*np.sin(2*np.pi*27*T(1.5)));put(x,a+.30,-17,.2);put(thump(70,.5,.6),a+.30,-4)
# ================= Teil 2
a=A['licht_'];k=wo('licht_','Licht')-.1;put(sweep(.45,300,1500,1.3),k,-15);feuer(k,E['licht_'],-29);stoff(k+.05,.35,-17);put(pop(520,.06),wo('licht_','Grauer')+.05,-15);a=A['dreissig'];wusch(a-.02,-16);feuer(a,E['dreissig'],-40)
a=A['falsch'];wusch(a-.05,-12,.9);put(stamp(),wo('falsch','Zelt')-.02,-1);luft(a,E['falsch'],-34);raus(a,E['falsch'],-31);put(pop(600,.06),a+.55,-18)
a=A['minister'];stoff(a,.3,-18);feuer(a,E['minister'],-32)
a=A['wach'];horn(a+.02,.7,-18);horn(a+.62,.9,-18,164.8);rufe(a,E['flucht'],-20);[put(thump(90,.12,.8),a+.12*i,-15+i*.25,rg.uniform(-.8,.8)) for i in range(13)];[put(click(2200,.04,1),a+d,-14) for d in(.15,.50,.80,wo('wach','alle')-a)];feuer(a,E['flucht'],-26)
a=A['flucht'];galopp(a,E['flucht'],-13,2);stoff(a,1.4,-17);TG=wo('flucht','Gerade')-.12
for t0,p in((.20,.4),(.55,-.5),(.80,.6),(TG-a+.06,.1),(TG-a+.30,-.2),(TG-a+.52,.5),(1.0,-.6)): put(sweep(.26,3200,900,2.2),a+t0-.25,-15,p);put(room(thump(130,.13,1.),.2,.2),a+t0,-5,p);x=np.sin(2*np.pi*62*T(.22))*np.exp(-T(.22)*13);put(fade(x,.002,.05),a+t0+.01,-16,p)
a=A['zug'];luft(a,E['tor_'],-34);[schritt(a+.05+.265*i,-13,(-.3,.3)[i%2]) for i in range(int((wo('tor_','Keiner')-a)/.265))];[huf(a+.1+.33*i,-17) for i in range(4)]
a=A['tor_'];x=flt(nz(.9),200,1300,1)*(.5+.5*np.sin(2*np.pi*np.cumsum(np.linspace(34,22,int(.9*SR)))/SR))**4;put(room(fade(x/np.abs(x).max(),.1,.2),.8,.4),a+.35,-14,.3);x=x[::-1];put(room(fade(x/np.abs(x).max(),.1,.2),.8,.4),wo('tor_','Keiner')+.25,-15,.3);put(wind(E['tor_']-a)[:int((E['tor_']-a)*SR)],a,-27);put(click(2200,.04,1),wo('tor_','Keiner')-.02,-16)
a=A['wald'];put(wind(E['kehrt']-a),a,-25);[schritt(a+.2+.55*i,-20) for i in range(2)]
def kraehe(a,g,p): 
    for d in(0,.30): s=T(.20);x=np.sign(np.sin(2*np.pi*np.cumsum(520-160*s/.2)/SR))*.4+flt(nz(.20),700,2600,1);put(room(fade(x[:len(s)]*np.sin(np.pi*s/.2)**.6,.01,.04),1.4,.5),a+d,g,p)
kraehe(A['wald']+.55,-27,-.6);kraehe(A['pfaehle']+1.9,-29,.6)
a=A['kehrt'];k=wo('kehrt','kehrt')-.3;[schritt(a+d,-17) for d in(.35,.80)];stoff(k,.5,-16);[schritt(k+.6+.5*i,-17) for i in range(2)]
a=A['sieger'];put(stamp(),wo('sieger','gewonnen')+.05,-2);rufe(a,wo('sieger','Denkt')-.05,-24);put(ting(1250,5,.9),a+.28,-15);k=wo('sieger','Denkt')+.02;put(sweep(.40,1500,260),k,-15);put(room(thump(95,.2,.8),.4,.3),k+.62,-8)
a=A['bleibt'];luft(a,E['frieden'],-32);[schritt(a+.05+.53*i,-21-i*.9,(-.3,.3)[i%2]) for i in range(8)];k=wo('bleibt','lässt')-.2;stoff(k,.5,-17);put(pop(520,.06),wo('radu','Draculas')+.25,-17);stoff(A['frieden'],.4,-19)
a=A['gehen_'];
for i,d in enumerate((.10,.48,.86,1.28,1.70,2.10)): put(room(click(1500,.05,1),.5,.3),a+d+.12,-13);[put(room(thump(95,.13,.9),.7,.4),a+d+.25+.40*j,-17-j*1.5,(-.4,.4)[i%2]) for j in range(4) if a+d+.25+.4*j<E['leer_']+.3]
a=A['leer_'];put(room(thump(70,.5,.5),1.6,.6),a+.05,-10)       # eine Tür fällt zu
k=wo('hand','früher')-.25;put(sweep(.9,260,1100,1.1),k,-18);put(reverb(np.pad(pan2(celesta(81,.6),0),((0,SR),(0,0))),hall(rg,2.2),.6),k+.6,-20)
# Festes Ende: Schnur, Klick, Augen blinzeln
a=A['aus'];put(sweep(.25,900,300),a-.03,-22);put(click(1500,.08,1),a+.28,-3);put(thump(82,.28,.5),a+.285,-6)
for q in(.36,.57,.78,.99): put(pop(1200,.035),a+q,-30)
speichern('geraeusche.wav',platz(O.y[:N],leise(1)))
