# Geraeusche zum Mauerfall. Zeiten aus dem Schnittplan und aus szenen34.py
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
    while z<d-.02: q=click(f*rg.uniform(1.6,3.2),.03,.8)*rg.uniform(.3,1);j=int(z*SR);x[j:j+len(q)]+=q[:len(x)-j];z+=rg.uniform(.010,.032)*(1+1.2*abs(np.sin(z*5)))
    put(room(fade(flt(x,f,3800),.03,.06),.35,.35),t,g,p)
def krach(t,g): put(click(950,.10,1),t,g);put(click(2100,.06,1),t+.018,g-3,.2);put(thump(72,.55,.9),t,g-1);put(fade(flt(nz(.5),700,6500)*np.exp(-T(.5)*11),.001,.1),t+.01,g-9);[put(click(1500+2200*rg.random(),.03,1),t+.06+.30*rg.random(),g-13-6*rg.random(),rg.uniform(-.6,.6)) for _ in range(10)]
def wusch(t,g=-15,d=.30): put(swish(d,300,2100),t,g)
def herz(t,g): put(thump(56,.26,.08),t,g);put(thump(112,.16,.2),t,g-7);put(thump(48,.26,.06),t+.17,g-4)
def schritte(a,b,g,f,p=0.): [(put(thump(95,.11,.9),t,g,p),put(flt(nz(.05),900,5000)*np.exp(-T(.05)*60),t+.01,g-8,p)) for t in np.arange(a+.3*rg.random()/f,b,1/f)]
ch,_=sf.read(FILM+'/ton/chor.wav');put(ch,0,-7)       # der breite Chor zu „Tor auf!“
# 1 Schlagbaum
a,b=s['tor'],s['zurueck'];put(masse(b-a+.1),a,-19);put(thump(66,.5,.7),.02,-7);krach(1.42,-3);[knarz(t,d,-19,220) for t,d in((.15,.5),(.8,.55),(2.0,.9))];[put(thump(84,.3,.5),t,-15,rg.uniform(-.4,.4)) for t in(.55,.98,1.9,2.45,2.9)]
# 2 Blick zurück: dumpf und peinlich leise, ein Räuspern, dann wieder der Lärm
a,b=s['zurueck'],s['chef1'];wusch(a-.02);z=a+1.28;put(masse(z-a-.1,60,120,500),a+.15,-28)
for t,d in((.62,.13),(.80,.20)): x=T(d);put(room(fade(flt(nz(d),300,1700)*np.exp(-x*9)+.5*np.sin(2*np.pi*120*x)*np.exp(-x*14),.006,.04),.5,.4),a+t,-19,.25)
wusch(a+1.2);put(masse(b-z+.1,90,180,3200),z,-15);knarz(z+.3,.7,-21)
# 3, 5 Telefon
for n,t0,t1 in(('chef1',.62,2.75),('chef2',.25,2.5)):
    a=s[n];wusch(a-.03);put(masse(t1-.05,60,150,1300),a+.05,-26);put(click(1500,.05,1),a+t0,-11);put(ting(1250,7,.5),a+t0+.01,-20);put(ting(1660,7,.5),a+t0+.03,-22);d=t1-t0-.45;x=T(d);put(fade((np.sin(2*np.pi*425*x)*.25+flt(nz(d),600,3000)*.3)[:len(x)],.02,.05),a+t0+.4,-36);put(thump(150,.08,.8),a+t0+.05,-16)
# 4 Druck
a,b=s['druck'],s['chef2'];wusch(a-.03);put(masse(b-a+.05,110,140,1500),a,-18);krach(a+1.15,-9);[knarz(a+t,d,-15,180) for t,d in((.25,.8),(1.35,1.3))];[put(thump(76,.34,.6),a+t,-12,rg.uniform(-.4,.4)) for t in(.35,.8,1.6,2.0,2.4)]
# 6 Stempel
a,b=s['stempel'],s['wahl'];wusch(a-.03,-18);put(masse(b-a,60,150,1500),a,-25);put(paper(.2),a+.25,-20);put(thump(66,.55,.9),a+1.0,-1);put(room(click(620,.10,1),.35,.3),a+1.0,-5);put(ting(300,16,.25),a+1.0,-16);put(thump(120,.1,.7),a+1.2,-18);put(paper(.25),a+1.62,-17);wusch(a+1.55,-20)
for i,(t,f) in enumerate(((1.78,210),(2.02,240))): q=juchzer(.62,f,f*1.45,f*1.2);put(room(q/np.abs(q).max(),.5,.25),a+t,-15,.15)
put(clap(.9,60),a+1.9,-22)
# 7 Wahl: fast still, nur das Herz
a,b=s['wahl'],s['auf'];wusch(a-.03,-22);put(masse(.8,40,120,420),a,-34);put(swish(.24,300,1700),a+.72,-19)
for i,t in enumerate((.10,.64,1.18)): herz(a+t,-6+i)
# 8 Hörer fällt, Stille, der Schlagbaum geht hoch
a=s['auf'];wusch(a-.02,-22,.2);herz(a+.02,-5);put(swish(.22,900,300),a+.24,-22);put(room(click(900,.06,1),.35,.35),a+.55,-9,-.4);put(thump(170,.12,.8),a+.55,-11,-.4);put(room(click(1100,.05,1),.3,.3),a+.74,-17,-.4);z=a+1.14;knarz(z,.34,-11,160);put(sweep(.75,160,2600,.9),z+.02,-13);put(thump(48,.9,.4),z+.10,-5);put(room(ting(240,8,1.2),.9,.4),z+.78,-10);put(thump(70,.5,.8),z+.78,-6);jubel(z+.12,s['strom']-z+.1,-14.5,34,auf=.45)
# 9 Strom
a,b=s['strom'],s['ende'];jubel(a-.05,b-a+.1,-15,26,auf=.05);[schritte(a,b,-20-3*rg.random(),3.4+.4*rg.random(),rg.uniform(-.8,.8)) for _ in range(9)];put(room(ting(620,1.6,1.4),1.6,.5),a+1.05,-24,-.4);put(thump(88,.3,.6),a+2.05,-6);put(fade(flt(nz(.35),200,1400)*np.exp(-T(.35)*9),.004,.1),a+2.05,-14);q=juchzer(.8,230,340,290);put(q/np.abs(q).max(),a+1.95,-15,.3)
# 10 der Hörer baumelt
a,b=s['ende'],s['aus'];jubel(a,b-a,-27,20,1100,auf=.03)
for t in np.arange(a+.2,b-.1,.683): x=T(.22);put(fade(np.sin(2*np.pi*np.cumsum(900+260*np.sin(np.pi*x/.22))/SR)*np.hanning(len(x))*(.5+.5*np.sin(2*np.pi*70*x)),.01,.03),t,-29,.15)
put(room(click(1300,.05,1),.3,.3),a+.12,-17,.1);d=b-a;put(fade(flt(nz(d),700,2600),.1,.05),a,-40)
# Festes Ende: Schnur, Klick, Augen blinzeln
a=s['aus'];put(sweep(.25,900,300),a-.03,-22);put(click(1500,.08,1),a+.28,-3);put(thump(82,.28,.5),a+.285,-6)
for q in(.36,.57,.78,.99): put(pop(1200,.035),a+q,-30)
speichern('geraeusche.wav',O.y[:N])
