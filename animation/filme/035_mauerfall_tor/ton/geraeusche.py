# Geraeusche zum Mauerfall mit Tor. Zeiten aus dem Schnittplan und aus szenen35.py
import os,sys,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../werkzeuge'))
from klang import *
import subprocess
O=Bus();put=O.put;E=tl['total'];s={n:a for n,a,b in json.load(open(FILM+'/ton/plan.json'))['schnitt']}
_r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',FILM+'/ton/menge.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);_r=np.concatenate([_r[int(a*SR):int(b*SR)] for a,b in((.05,.62),(1.05,1.68),(2.12,3.3))])[::-1]
def masse(d,n=60,lo=160,hi=2600):       # Gemurmel einer großen Menge: rückwärts, versetzt, kein Wort zu verstehen
    L=int(d*SR);y=np.zeros((L+SR,2))
    for i in range(int(n*max(d,.5)/1.2)):
        r=rg.uniform(.72,1.35);p=rg.integers(0,len(_r)-9000);q=_r[p:p+int(rg.uniform(.25,.6)*SR)];k=int(len(q)/r);q=np.interp(np.arange(k)*r,np.arange(len(q)),q)*np.hanning(k);j=rg.integers(-k//2,L);a=max(0,-j);j=max(0,j);y[j:j+k-a]+=pan2(q[a:],rg.uniform(-.95,.95))[:len(y)-j]*rg.uniform(.4,1)
    y=flt(y[:L],lo,hi,1);return fade(y/np.sqrt((y**2).mean()),.06,.08)
def juchzer(d,f0,f1,f2):       # ein Freudenschrei: Ton mit Mundformen, steigt und fällt
    t=T(d);f=np.interp(t/d,(0,.25,.6,1),(f0,f1,f1*.97,f2))*(1+.012*np.sin(2*np.pi*rg.uniform(5,7)*t+rg.random()*6)+.006*np.cumsum(rg.standard_normal(len(t)))/np.sqrt(len(t)));p=2*np.pi*np.cumsum(f)/SR;u=np.clip(t/d*1.6,0,1);x=np.zeros(len(t))
    for n in range(1,15):
        h=n*f;a=sum(g*np.exp(-((h-c)/w)**2) for g,c,w in((1,450+330*u,170),(.7,900+350*u,200),(.28,2600,380)))+.02;x+=a*np.sin(n*p)/n**.35
    return fade((x+.10*flt(nz(d)[:len(t)],900,4000))*np.minimum(1,t/.07)*np.exp(-np.maximum(0,t-.6*d)*4),.01,.06)
def jubel(a,d,g,dichte=26,hi=5200,auf=.35):       # viele Freudenschreie, Klatschen, Pfiffe
    L=int((d+1)*SR);y=np.zeros((L,2))
    for i in range(int(dichte*d)):
        b=rg.uniform(160,390);l=rg.uniform(.45,1.2);q=juchzer(l,b*.8,b*rg.uniform(1.2,1.5),b*.9);q=q/np.abs(q).max()*rg.uniform(.25,1);j=int(rg.uniform(-.05,max(.1,d-.35))*SR);j=max(0,j);e=min(len(q),L-j);y[j:j+e]+=pan2(q[:e],rg.uniform(-.95,.95))
    for i in range(int(1.6*d)): l=rg.uniform(.2,.45);t=T(l);c=rg.uniform(1900,2700);q=np.sin(2*np.pi*np.cumsum(c*(1+.35*np.sin(np.pi*t/l)))/SR)*np.hanning(len(t))*.28;j=int(rg.uniform(.2,max(.3,d-.5))*SR);y[j:j+len(q)]+=pan2(q,rg.uniform(-.9,.9))
    y=y/np.sqrt((y[:int(d*SR)]**2).mean());c=clap(d+.9,150);c=c/np.sqrt((c**2).mean());n=min(len(c),L);y[:n]+=.55*c[:n];y+=.9*np.pad(masse(d,70,200,3400),((0,L-int(d*SR)),(0,0)));y=flt(y,150,hi,1);y=y[:int(d*SR)]*np.clip(T(d)/auf,0,1)[:int(d*SR),None];put(fade(y/np.sqrt((y**2).mean()),.01,.10),a,g)
def knarz(t,d,g,f=210,p=0.):       # Holz und Scharnier unter Spannung
    x=np.zeros(int(d*SR));z=0.
    while z<d-.02: q=click(f*rg.uniform(1.6,3.2),.03,.8)*rg.uniform(.3,1);j=int(z*SR);x[j:j+len(q)]+=q[:len(x)-j];z+=rg.uniform(.005,.010)       # dicht, sonst klingt es wie ein stotternder Ton
    put(room(fade(flt(x,f,2200),.12,.20),.35,.35),t,g-5,p)
def krach(t,g): put(click(950,.10,1),t,g);put(click(2100,.06,1),t+.018,g-3,.2);put(thump(72,.55,.9),t,g-1);put(fade(flt(nz(.5),700,6500)*np.exp(-T(.5)*11),.001,.1),t+.01,g-9);[put(click(1500+2200*rg.random(),.03,1),t+.06+.30*rg.random(),g-13-6*rg.random(),rg.uniform(-.6,.6)) for _ in range(10)]
def wusch(t,g=-15,d=.30): put(swish(d,300,2100),t,g)
def herz(t,g): put(thump(56,.26,.08),t,g);put(thump(112,.16,.2),t,g-7);put(thump(48,.26,.06),t+.17,g-4)
def schritte(a,b,g,f,p=0.): [(put(thump(95,.11,.9),t,g,p),put(flt(nz(.05),900,5000)*np.exp(-T(.05)*60),t+.01,g-8,p)) for t in np.arange(a+.3*rg.random()/f,b,1/f)]
wo=lambda sz,w:next(x[1] for l in tl['lines'] for x in l['w'] if x[0].startswith(w) and x[1]>=s[sz]);S1,S2,S3=wo('schraube1','fliegt')+.12,wo('bricht','bricht')+.15,wo('schraube2','Schraube')+.10;ZIEH=wo('riegel','machst')+.10;EA=s['aus']
def tor(t,g,p=0.,f=1.):       # das Gitter scheppert
    for i,q in enumerate((118,187,263,402,655,1130)): put(room(ting(q*f*rg.uniform(.97,1.03),5+1.5*i,.9),.8,.3),t+.004*i,g-2.5*i,p)
    put(thump(70,.4,.6),t,g+1,p);put(click(1400,.05,1),t,g-5,p)
def schraube(t):       # Schraube platzt ab, pfeift vorbei und klimpert auf den Boden
    put(click(1900,.07,1),t,-2);put(ting(1480,5,1.0),t,-9);put(thump(90,.4,.8),t,-4);put(swish(.28,900,5200),t+.05,-13,.4)
    for i,(d,f) in enumerate(((.52,2300),(.66,2650),(.75,2480),(.81,2800))): put(room(ting(f,9,.4),.5,.35),t+d,-15-3*i,(.5,.3,.4,.2)[i])
ch,_=sf.read(FILM+'/ton/chor.wav');put(ch,0,-9)
# Regen über allem, nach dem Öffnen leiser
d=EA;x=np.stack([flt(nz(d),1400,9000,1)+.5*flt(nz(d),300,900,1) for _ in(0,1)],1);x/=np.sqrt((x**2).mean());put(fade(x,.05,.2),0,-35)
aussen=dict(tor=-17,warten=-20,schraube1=-20,druck=-16,bricht=-15,schraube2=-19,wahl=-20)
for n,g in aussen.items(): e=next(b for m,a,b in json.load(open(FILM+'/ton/plan.json'))['schnitt'] if m==n);put(masse(e-s[n]+.1,90,160,2600),s[n],g-2)
for n,g in dict(blick=-28,fern=-31,anruf1=-28,anruf2=-26,anruf3=-25).items(): e=next(b for m,a,b in json.load(open(FILM+'/ton/plan.json'))['schnitt'] if m==n);put(masse(e-s[n]+.05,60,130,900),s[n],g)
for n in('blick','fern','anruf1','warten','anruf2','druck'): wusch(s[n]-.03,-17)
# Scheppern: wird immer dichter
z=.1;G_=[(0,4.4,.62,-15),(s['warten'],s['schraube1'],.8,-19),(s['schraube1'],s['anruf2'],.5,-15),(s['druck'],s['anruf3'],.42,-13),(s['bricht'],s['schraube2'],.30,-11),(s['schraube2'],s['wahl'],.36,-13),(s['wahl'],s['riegel'],.5,-16)]
for a,b,d,g in G_:
    t=a+.08
    while t<b-.1: tor(t,g-4*rg.random(),rg.uniform(-.5,.5),rg.uniform(.9,1.15));t+=d*rg.uniform(.7,1.3)
for t,g in((.02,-7),(1.95,-4),(3.45,-7),(s['druck']+1.15,-5),(S2+.9,-3)): tor(t,g);put(thump(52,.8,.5),t,g+1)
for a,b,g,f in((.3,4.2,-22,190),(s['druck']+.3,s['anruf3'],-16,170),(s['bricht']+.1,s['schraube2'],-13,150),(s['wahl']+.1,s['riegel'],-20,160)):
    t=a
    while t<b-.4: d=rg.uniform(.5,.9);knarz(t,d,g,f*rg.uniform(.9,1.2));t+=d+rg.uniform(.1,.5)
[schraube(t) for t in(S1,S2,S3)];[knarz(t-.85,.8,-12,420) for t in(S1,S3)]
# Fernseher: Gemurmel aus kleinem Lautsprecher, dann das stumme Telefon
a,b=s['fern'],wo('fern','Nur');x=flt(masse(b-a,26,500,2400).mean(1),600,2300);put(fade(x/np.sqrt((x**2).mean()),.1,.2),a+.1,-31);put(fade(flt(nz(b-a),3000,9000),.05,.1),a+.05,-44);[put(click(1700,.03,1),b+.95+.16*i,-20,.2) for i in range(5)]
for n,t0 in(('anruf1',.58),('anruf2',.40),('anruf3',.22)): a=s[n];put(click(1500,.05,1),a+t0,-12);put(ting(1250,7,.5),a+t0+.01,-21);put(ting(1660,7,.5),a+t0+.03,-23);put(thump(150,.08,.8),a+t0+.05,-17)
for i,t in enumerate((wo('anruf3','Ja')-.1,wo('anruf3','Ja')+.55)): herz(t,-8)
# die Hand am Riegel: fast still, nur das Herz und der Regen
a=s['riegel'];put(masse(ZIEH-a,40,120,420),a,-33)
for i,t in enumerate(np.arange(a+.25,ZIEH-.2,.58)): herz(t,-6+.5*i)
put(click(1300,.05,1),a+.95,-15);put(room(click(700,.10,1),.5,.4),ZIEH,-6);put(fade(flt(nz(.32),400,3200)*(1+.7*np.sin(T(.32)*2*np.pi*58)),.01,.03),ZIEH,-13);put(room(ting(310,5,1.2),1.,.4),ZIEH+.30,-5);put(thump(64,.6,.8),ZIEH+.30,-2)
# das Tor gleitet auf
a=s['auf'];x=T(.8);put(fade(flt(nz(.8),90,900)*(1+.6*np.sin(2*np.pi*38*x)),.02,.05),a,-9);put(sweep(.8,140,2200,.9),a,-15);tor(a+.68,-4);put(thump(46,.9,.5),a+.68,-2);jubel(a+.10,s['strom']-a+.1,-14.5,34,auf=.4)
# alle strömen vorbei
a,b=s['strom'],s['ende'];jubel(a-.05,b-a+.1,-17,26,auf=.05);[schritte(a,b,-21-3*rg.random(),3.4+.4*rg.random(),rg.uniform(-.8,.8)) for _ in range(9)];z=wo('strom','Er')-.25;put(thump(88,.3,.6),z,-8);put(fade(flt(nz(.35),200,1400)*np.exp(-T(.35)*9),.004,.1),z,-16)
# der Hörer baumelt
a,b=s['ende'],s['aus'];jubel(a,b-a,-28,20,1100,auf=.03)
for t in np.arange(a+.2,b-.1,.683): x=T(.22);put(fade(np.sin(2*np.pi*np.cumsum(900+260*np.sin(np.pi*x/.22))/SR)*np.hanning(len(x))*(.5+.5*np.sin(2*np.pi*70*x)),.01,.03),t,-30,.15)
# Festes Ende: Schnur, Klick, Augen blinzeln
a=s['aus'];put(sweep(.25,900,300),a-.03,-22);put(click(1500,.08,1),a+.28,-3);put(thump(82,.28,.5),a+.285,-6)
for q in(.36,.57,.78,.99): put(pop(1200,.035),a+q,-30)
speichern('geraeusche.wav',O.y[:N])
