# Geräusche zu Flug 19: Motor, Wind, Funk, Kurven, Donner, Regen, dann Stille, Meer und Kartentisch. Zeiten aus dem Schnittplan und aus szenen36.py
import os,sys,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
O=Bus();put=O.put;SZ_=json.load(open(FILM+'/ton/plan.json'))['schnitt'];s={n:a for n,a,b in SZ_};en={n:b for n,a,b in SZ_}
wo=lambda sz,w,k=0:[x[1] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and s[sz]-1e-6<=x[1]<en[sz]][k]
n_=N+SR;t=np.arange(n_)/SR
def kurve(*p): a,b=zip(*p);return np.interp(t,a,b)
# ---- Motor: Propellerschlag mit Obertönen und etwas Luft. Tonhöhe steigt in Kurven, Lautstärke je Szene; nie abgehackt
K_=s['kompass'];F2=wo('kompass','Alle');TU=wo('dreht','Und')-.1;UM=s['umkehr']+.55;RA=wo('umkehr','Raus');GE=wo('sprit','gehen')-.1;ST=s['stille']
hoehe=kurve((0,1.10),(1.4,1.0),(2.9,1.07),(4.3,1.),(F2,1.),(F2+.6,1.10),(s['uebung'],1.05),(s['weg'],1.),(TU,1.),(TU+.6,1.10),(TU+1.8,1.),(UM,1.),(UM+.6,1.12),(UM+1.9,1.0),(s['sprit'],.97),(GE,.96),(GE+.5,1.12),(GE+1.3,.98),(ST,.96),(ST+3.4,.90),(99,.9))
ph=2*np.pi*np.cumsum(58*hoehe*(1+.006*np.sin(t*5.1)+.004*np.sin(t*11.3)))/SR;mo=sum(a*np.sin(k*ph+k*k*.7) for k,a in ((1,1.),(2,.85),(3,.6),(4,.55),(5,.30),(6,.34),(8,.18),(10,.10)));mo=np.tanh(mo*.8);luft=flt(rg.standard_normal(n_),140,1100,1)*(.75+.25*np.sin(ph));luft/=np.sqrt((luft**2).mean());wind=flt(rg.standard_normal(n_),500,5200,1);wind/=np.sqrt((wind**2).mean())
def huelle(w,au=.05): y=np.zeros(n_);[y.__setitem__(slice(int(s[k]*SR),int(en[k]*SR)),g) for k,g in w.items()];k_=int(au*SR);return np.convolve(y,np.ones(k_)/k_,'same')
G=dict(funk1=1.,meer=.85,kompass=.72,weg=.9,kamerad=1.05,dreht=.9,umkehr=1.,sprit=.95,wahl=.66,stille=.60);mg=huelle(G);mg*=kurve((0,1),(ST+.3,1),(ST+3.3,.12),(en['stille'],.05),(99,0));wg=huelle(dict(funk1=.9,meer=1.,kompass=.45,weg=.9,kamerad=1.6,dreht=.8,umkehr=1.1,sprit=1.3,wahl=1.,stille=.9));wg*=kurve((0,1),(ST+2.6,.8),(en['stille'],.25),(99,0))
q=(mo/np.sqrt((mo**2).mean())*1.+luft*.5)*mg;put(np.stack([q,np.roll(q,int(.004*SR))],1),0,-25);w2=np.roll(wind,7001);put(np.stack([wind*wg,w2*wg],1),0,-38)
fr,_=sf.read(FILM+'/ton/funkrauschen.wav');put(fr,0,-33)
for L in tl['lines']:       # Funktaste: Klick vorher, Klick nachher
    if L['who']!='N': a,b=L['w'][0][1],L['w'][-1][2];put(click(1900,.04,1),a-.17,-17);put(click(1300,.05,1),b+.21,-16)
def wusch(a,g=-16,d=.34,p=0.): put(swish(d,260,1900),a,g,p)
def donner(a,g): x=flt(nz(2.6),30,240,1)*np.exp(-T(2.6)*1.5)*(1+.6*np.sin(T(2.6)*13+1)*np.exp(-T(2.6)*2));put(fade(x/np.abs(x).max(),.004,.5),a,g);put(thump(44,1.2,.5),a,g+1);put(fade(flt(nz(.30),900,7000)*np.exp(-T(.30)*16),.001,.1),a,g-13)
def herz(a,g): put(thump(56,.26,.08),a,g);put(thump(112,.16,.2),a,g-7);put(thump(48,.26,.06),a+.17,g-4)
def knarren(a,g,d=.6): x=flt(nz(d),180,900,1)*(.5+.5*np.sin(2*np.pi*np.cumsum(np.linspace(46,30,int(d*SR)))/SR))**3;put(room(fade(x/np.abs(x).max(),.08,.2),.3,.3),a,g)
# ---- 1: Schräglage, der Anführer kippt weg
put(thump(60,.5,.6),.02,-6);knarren(.05,-19,.9);put(sweep(1.3,1400,260,.7),2.15,-17,.35);knarren(2.4,-22,.7);wusch(s['meer']-.02,-17,.4,-.3)
a=s['meer'];wusch(wo('meer','Sprit')-.14,-17,.34,.2);x=flt(nz(3.2),120,900,1)*(.6+.4*np.sin(2*np.pi*.45*T(3.2)));put(fade(x/np.sqrt((x**2).mean()),.3,.3),a+.3,-34)
# ---- 3: Finger tippt auf das Glas, dann die Rechtskurve
g0=wo('kompass','geht');[put(room(ting(3100,26,.25),.15,.15),g0+d,-14+e) for d,e in((-.22,0),(.02,-2),(.26,-3))];[put(click(2200,.03,1),g0+d,-17) for d in(-.22,.02,.26)];put(sweep(1.1,300,1500,.9),F2+.08,-17,.3);knarren(F2+.2,-19,.9)
# ---- 4: Mittag auf dem Flugplatz: warmer Wind, Möwen, Schritte
a,b=s['uebung'],en['uebung'];x=flt(nz(b-a+.05),200,1500,1);put(fade(x/np.sqrt((x**2).mean()),.05,.05),a,-37);wusch(a-.05,-15,.30)
def moewe(a,g,p): 
    for i,(d,f) in enumerate(((0,1750),(.24,1900),(.46,1800),(.66,1650))): l=.17;u=T(l);put(fade(np.sin(2*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*u/l)))/SR)*np.hanning(len(u))+.3*np.sin(4*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*u/l)))/SR)*np.hanning(len(u)),.01,.04),a+d,g-i,p)
moewe(a+.25,-25,-.6);moewe(a+1.9,-28,.5);[put(thump(100,.10,.9),a+.35*i+.1,-24) for i in range(9)];put(paper(.18),a+.5,-24,-.3)
# ---- 5 bis 7
wusch(s['weg']-.03,-16);wusch(wo('weg','Noch')-.26,-15,.38,.2);wusch(s['kamerad']-.03,-15,.34,.4);put(sweep(1.9,500,1700,.85),TU-.15,-15,-.3);knarren(TU+.1,-18,1.1);put(thump(50,.8,.4),TU+1.45,-9)
x=strings([62,69,74],1.6,att=.5);put(x,TU+1.35,-27)       # Sonne: kurzer heller Schimmer
# ---- 8: Umdrehen, Donner, Regen
put(sweep(1.7,1700,380,.8),UM-.15,-14,.3);knarren(UM+.05,-16,1.2);put(sweep(1.0,1000,120,.8),RA-.35,-15);[donner(RA+d,g) for d,g in((.94,-10),(2.35,-12))];donner(GE+.62,-8)       # Donner kommt nach dem Blitz und fällt in die Sprechpausen
def regen(a,b,g): d=b-a;x=np.stack([flt(nz(d),1700,9000,1) for _ in(0,1)],1);tr=np.zeros((int(d*SR),2));[tr.__setitem__((slice(j,j+220),c),tr[j:j+220,c]+rg.uniform(.3,1)*np.exp(-np.arange(220)/38.)*rg.standard_normal(220)) for c in(0,1) for j in rg.integers(0,int(d*SR)-230,int(75*d))];x=x/np.sqrt((x**2).mean())+1.6*tr;put(fade(x,.35,.35),a,g)
regen(RA-.2,en['wahl']+.3,-37)
# ---- 9: die Wellen kommen näher
x=flt(nz(2.3),70,700,1)*np.interp(T(2.3),(0,.5,1.2,2.3),(.1,.7,1,.5));put(fade(x/np.abs(x).max(),.1,.3),GE-.1,-13);put(sweep(.9,900,180,.8),GE-.05,-15);put(click(700,.08,1),s['sprit']+.5,-22)
# ---- 10: Herz, zwei Blicke
B_=wo('wahl','B')-.12;wusch(B_-.02,-15,.44,-.5);wusch(B_+1.23,-16,.40,-.2);[herz(a,-11+.2*i) for i,a in enumerate(np.arange(s['wahl']+.1,en['wahl']-.15,.62))]
# ---- 11: jedes Licht, das verschwindet, ein leiser tiefer Ton; das Rauschen im Funk reißt ab
for i,d in enumerate((.45,1.25,2.05,2.85)): u=T(.9);put(fade(np.sin(2*np.pi*(220-24*i)*u)*np.exp(-u*4)+.4*np.sin(2*np.pi*(110-12*i)*u)*np.exp(-u*3),.02,.2),ST+d-.05,-19);put(click(1500,.03,1),ST+d-.05,-24)
x=flt(nz(2.9),700,3800,2)*(.8+.2*np.sin(2*np.pi*1.7*T(2.9)));put(fade(x/np.sqrt((x**2).mean()),.25,.015),ST+.02,-40)
# ---- 12: ruhiges Meer, der Stempel
a,b=s['spur'],en['spur'];x=np.stack([flt(nz(b-a+.6),160,1300,1) for _ in(0,1)],1)*(.55+.45*np.sin(2*np.pi*.42*T(b-a+.6)-1))[:,None];put(fade(x/np.sqrt((x**2).mean()),.35,.5),a,-29);put(stamp(),wo('spur','fehlt')-.03,-2);put(click(900,.07,1),wo('spur','fehlt')-.03,-9)
# ---- 13: der Kompass kommt auf den Tisch, die Scheibe pendelt aus, der Pfeil läuft nach Florida
a=s['karte'];TF=wo('karte','Im')-.05;put(room(thump(120,.22,.7),.25,.25),a+.40,-4);put(ting(2100,9,.5),a+.41,-17);[put(click(2600,.02,1),a+.5+d,-26-3*i) for i,d in enumerate((.0,.16,.34,.55))];put(paper(.20),a+.62,-21,.4);put(sweep(.55,500,2400,1.1),TF,-16,-.3);put(thump(70,.4,.5),TF+.54,-6);put(ting(1320,5,1.),TF+.54,-17,-.4)
# Festes Ende: Schnur, Klick, Augen blinzeln
a=s['aus'];put(sweep(.25,900,300),a-.03,-22);put(click(1500,.08,1),a+.28,-3);put(thump(82,.28,.5),a+.285,-6)
for q in(.36,.57,.78,.99): put(pop(1200,.035),a+q,-30)
speichern('geraeusche.wav',O.y[:N])
