# Musik für beide Teile in einem Stück, sie läuft über die Naht weiter. 1. Thriller bis ins Zelt. 2. Stille. 3. Ein wachsender Klang über die Naht bis zum Schwertschlag. 4. Falsches Zelt: zwei freche Zupftöne, dann Jagd. 5. Marsch zur Hauptstadt, Stille am Tor. 6. Nebel: nur tiefe Töne. 7. Kurzer Triumph, der abreißt. 8. Das Lied der beiden Brüder, Schluss mit den vier Tönen
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
from zeiten37 import *
from melodien import spiele,bass,pauke,synth,zupf,singt
AU=A['aus'];STOP=A['still']+.06
spiele('thriller',0.,STOP,STOP+4.,DUR-4.,hiebe=[wo('schleich','Dracula')-.04,A['lager'],wo('plan','Nacht'),A['sultan'],A['heer'],A['koenig'],A['geisel']+.1,wo('groesstes','größte'),A['beben_'],A['reiter'],A['hundert'],A['fuenfzig'],A['zehn']])
f=FILM+'/ton/melodie.wav';m,_=sf.read(f);t=np.arange(len(m))/SR;pk=np.abs(m[t<STOP]).max();m*=(1-((t>STOP+.55)&(t<AU+.26)))[:,None]
u=np.clip((t-A['geisel']+.05)/.15,0,1)*np.clip((A['groesstes']+.05-t)/.15,0,1);d=flt(m,90,700,1);m=m*(1-u)[:,None]+d*u[:,None]*.95       # Erinnerung: die Musik klingt wie hinter einer Wand
S,B,K,L=Bus(),Bus(),Bus(),Bus();ein=lambda x,a,b:fade(x,a,b)
# ---- über die Naht: tiefer Grundton, darüber klettern zittrige Streicher, bis die Klinge steht
def schwell(a,z,ab=0.):       # ab: wie weit der Klang am Anfang schon gewachsen ist
    n=z-a;tt=T(n);g=ab+(1-ab)*(tt/n)
    for i,(p,von) in enumerate(((38,0.),(45,0.),(50,.0),(57,.25),(62,.42),(63,.55),(69,.68),(70,.80))):
        von=max(0.,(von-ab)/(1-ab));d0=n*(1-von);x=strings([p],d0,trem=9 if p>55 else 0,att=min(1.2 if ab==0 else .25,d0*.5));x=x[:int(d0*SR)];w=np.linspace(max(ab,.25 if p<55 else .15),1.,len(x))**1.5;x=x*w[:,None];x[-400:]*=np.linspace(1,0,400)[:,None];S.put(x,a+n*von,-13 if p<55 else -17)
    x=np.zeros(len(tt))
    for o in range(6): ph=(tt/n*1.3+o/6)%1;x+=np.sin(2*np.pi*np.cumsum(60*2**(ph*5))/SR)*np.sin(np.pi*ph)**2
    S.put(fade(x*g**1.8,.3 if ab==0 else .05,.006),a,-17)
schwell(A['bett']+.25,NAHT);k=bis('warte','2')+.03;K.put(pauke(49),k,-8);z=A['haelt']+.30;schwell(NAHT,z,.45);K.put(pauke(49),NAHT+.02,-12)       # einmal bis zum Ende von Teil 1, am Anfang von Teil 2 gleich wieder hoch gespannt
K.put(pauke(49),z,-6);K.put(thump(40,1.4,.4),z,-7);S.put(strings([38,44],1.6,att=.01),z,-16)
S.put(fade(np.sin(2*np.pi*2950*T(3.2))*np.exp(-T(3.2)*.9),.05,.4),z+.05,-36)       # Pfeifen im Ohr
# ---- Licht, grauer Bart: einzelne Zupftöne, dann „Falsches Zelt“
for w,p in((wo('licht_','Licht'),50),(wo('licht_','Grauer'),57),(bis('licht_','Bart')+.05,56)): L.put(pizz(p,1),w,-9);L.put(pizz(p+12,.8),w,-14,.3)
q=wo('dreissig','dreißig');S.put(strings([50,56,62],A['falsch']+.1-q,trem=12,att=.25),q,-19)
q=bis('falsch','Zelt')+.02
for d_,p in((0,45),(.17,38)): B.put(bass(p,.13,1),q+d_,-5);L.put(pizz(p+12,1),q+d_,-7);L.put(pizz(p+24,1),q+d_,-10);K.put(thump((82,62)[d_>0],.25,.5),q+d_,-9)
# ---- Jagd: schnelle Streicher, Trommeln
def spicc(mm,d,v=.6): fq=hz(mm);s=T(d+.08);x=sum(np.sin(2*np.pi*n*fq*(1+c)*s+n*(1+9*c))/n**.9*np.exp(-n*fq/2600) for n in range(1,14) if n*fq<6000 for c in(-.0022,.0025));return fade((x+.35*flt(rg.standard_normal(len(s)),700,4200,1)*np.exp(-s*55))*np.exp(-s*7)*np.minimum(1,s/.006)*np.where(s>d,np.exp(-(s-d)/.03),1)*v,.001,.02)
a=A['wach']-.02;z=A['zug'];nb=int(round((z-a)/.125));s_=(z-a)/nb;mu=(0,0,1,0,0,3,1,0,0,0,1,0,6,3,1,0)
for i in range(nb):
    gr=50+(0,1,3,4)[min(3,i*4//nb)];S.put(spicc(gr+mu[i%16],s_*.75,.8 if i%4==0 else .55),a+i*s_,-10,(-.35,.35)[i%2]);S.put(spicc(gr+12+mu[i%16],s_*.6,.45),a+i*s_,-15,(.5,-.5)[i%2])
    if i%2==0: K.put(click(2100 if i%4 else 1500,.035,.7),a+i*s_,-17,.4*(-1)**i)
    if i%4==0: K.put(thump(58,.3,.25),a+i*s_,-7);K.put(thump(96,.2,.5),a+(i+2)*s_,-12)
    if i%16==0: B.put(bass(gr-24,16*s_*.95,.95),a+i*s_,-11);B.put(bass(gr-12,16*s_*.95,.7),a+i*s_,-12)
K.put(pauke(55),a,-8)
# ---- Marsch im Morgenlicht, hört am offenen Tor auf
a=A['zug'];z=wo('tor_','Keiner')-.06;be=.50;i=0
while a+i*be<z: q=a+i*be;K.put(pauke(73 if i%2==0 else 55),q,-9);K.put(thump(150,.12,1.),q+be*.5,-19);K.put(thump(150,.1,1.),q+be*.75,-22);B.put(pizz((38,45)[i%2],1),q,-11);i%2==0 and S.put(strings([(50,57,62),(51,58,63)][(i//2)%2],be*1.9,att=.08),q,-16);i+=1
K.put(pauke(49),z,-9)
# ---- Nebel: nur tiefe Töne, kein Takt
a=A['wald'];z=A['kehrt'];S.put(strings([26,38,45],z-a,att=.9),a,-13);S.put(strings([50,51],E['pfaehle']-A['pfaehle'],trem=5,att=.8),A['pfaehle'],-21);K.put(pauke(49),wo('pfaehle','Pfähle'),-9);S.put(piano(38,2.4,.95),wo('pfaehle','Pfähle'),-10);S.put(piano(38,2.,.8),wo('wald','Wald'),-14)
S.put(strings([38,45,53],A['sieger']-z,att=.5),z,-15);S.put(piano(53,1.,.8),wo('kehrt','kehrt'),-13);S.put(piano(50,1.2,.8),wo('kehrt','kehrt')+.35,-13)
# ---- Triumph, der abreißt
a=A['sieger'];z=wo('sieger','Denkt')-.04
for d_,ch in((0,(50,57,62,66)),(.5,(55,59,62,67)),(1.0,(57,61,64,69))): 
    l=min(.48,z-a-d_)
    if l>.1: S.put(strings(list(ch)+[c+12 for c in ch[1:]],l,att=.02),a+d_,-9);K.put(pauke(hz(ch[0]-12)),a+d_,-8);B.put(bass(ch[0]-24,l,1),a+d_,-9);[L.put(piano(ch[3]+12+x,.2,.9),a+d_+.125*k,-13) for k,x in enumerate((0,0,0,0))]
for d_,p in((0,44),(.16,37)): L.put(pizz(p+12,1),z+.50+d_,-9);B.put(bass(p,.13,.9),z+.50+d_,-9)
# ---- das Lied der Brüder: zwei Stimmen gehen nebeneinander, Dm
a=A['bleibt']+.05;z=AU+.26;be=(wo('hand','ging')-a)/15.;ME=((0,1.5,69),(1.5,.5,67),(2,1,65),(3,1,64),(4,1.5,65),(5.5,.5,67),(6,2,62),(8,1.5,70),(9.5,.5,69),(10,1,67),(11,1,65),(12,1,64),(13,1,61),(14,1,64),(15,3.,62));AK=((0,(38,53,57)),(2,(43,55,58)),(4,(38,53,57)),(6,(46,53,58)),(8,(43,55,58)),(10,(36,55,60)),(12,(45,52,57)),(14,(45,55,57)),(15,(38,53,57)))
for b_,l,p in ME: k=min(1.,b_/10);L.put(piano(p,l*be*.95,.85),a+b_*be,-10,-.1);L.put(celesta(p+12,.55),a+b_*be,-18,.3);L.put(piano(p-12 if b_<12 else p-(8 if p==61 else 9 if p==64 else 12),l*be*.9,.6),a+b_*be+.02,-16,.25);b_>=6 and S.put(strings([p,p+12],l*be*.95,att=.12),a+b_*be,-24+5*k)
for j,(b_,ch) in enumerate(AK): e_=AK[j+1][0] if j+1<len(AK) else 18;l=min((e_-b_)*be,z-a-b_*be);S.put(strings(list(ch),l*.98,att=.25),a+b_*be,-19+4*min(1,b_/12));B.put(bass(ch[0]-12 if ch[0]>40 else ch[0],l*.9,.7),a+b_*be,-15)
ir=hall(rg,2.0,4200);y=(reverb(S.y,ir,.30)+reverb(L.y,ir,.35)+reverb(K.y,ir,.10)+B.y)[:N];y*=(t>STOP+.55)[:,None]*np.clip((AU+.28-t)/.04,0,1)[:,None];y/=np.abs(y).max();m+=y*pk*.92
speichern('melodie.wav',platz(m,leise(0)))
