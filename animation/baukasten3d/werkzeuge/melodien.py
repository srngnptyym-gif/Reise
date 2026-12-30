# Weitere eigene Melodien (alles selbst komponiert und erzeugt). Aufbau immer gleich: Teil 1 ab start, harter Stopp bei stopp (Stille), Teil 2 ab neu, Klick am festen Ende, dann die vier Toene des Kanals.
#   from klang import *; from melodien import spiele; spiele('marsch'|'puls'|'walzer', start, stopp, neu, pointe)       pointe = Sekunde nach dem letzten Wort, dort kommt das trockene „dum-dum“
from klang import *
from signatur import singt,RUF,AUS,KLICK,TOENE
def _huelle(t,d,a,r): return np.minimum(1,t/a)*np.where(t>d,np.exp(-(t-d)/r),1)
def klar(m,d,v=.7):          # Klarinette: hohl, weich, mit etwas Luft
    f=hz(m);t=T(d+.16);vib=1+.0028*np.sin(2*np.pi*5.1*t)*np.clip((t-.18)/.25,0,1);p=2*np.pi*np.cumsum(f*vib)/SR
    x=sum(a*np.sin(n*p+n) for n,a in((1,1),(2,.07),(3,.52),(4,.05),(5,.30),(7,.15),(9,.07)) if n*f<9000)+.05*flt(rg.standard_normal(len(t)),900,4500,1);return fade(np.tanh(x*.9)*_huelle(t,d,.016,.035)*v,.002,.03)
def fagott(m,d,v=.7):
    f=hz(m);t=T(d+.12);p=2*np.pi*np.cumsum(f*(1+.002*np.sin(2*np.pi*5*t)))/SR;x=sum(np.sin(n*p+n*.7)*a for n,a in enumerate((.7,1,.85,.5,.32,.2,.13,.08),1));return fade(np.tanh(x*.6)*_huelle(t,d,.012,.03)*v,.002,.03)
def zupf(m,v=.7,k=5.):       # Balalaika: heller, kurzer Zupfton
    f=hz(m);t=T(.75);return fade(sum(n**-1.05*np.sin(2*np.pi*n*f*(1+.00012*n*n)*t+n)*np.exp(-t*(k+1.5*n)) for n in range(1,15) if n*f<9500)*v+.12*flt(rg.standard_normal(len(t)),1800,6000,1)*np.exp(-t*160),.001,.05)
def tremolo(m,d,v=.6,r=13.5):
    n=max(1,int(round(d*r)));y=np.zeros(int((d+.8)*SR))
    for i in range(n): z=zupf(m,v*(.75+.25*np.sin(np.pi*(i+.5)/n))*(1 if i%2 else .85),9);j=max(0,int((i/r+rg.normal(0,.002)+.002)*SR));y[j:j+len(z)]+=z[:len(y)-j]
    return y
def akkordeon(ms,d,v=.6):
    t=T(d+.12);y=np.zeros((len(t),2))
    for m in ms:
        for c,p in((-7,-.4),(6,.4)):
            f=hz(m)*2**(c/1200);w=2*np.pi*f*t+rg.random()*6;y+=pan2(sum(np.sin(n*w)/n**.85*np.exp(-n*f/3200) for n in range(1,14) if n*f<8000),p)
    return fade(y*(_huelle(t,d,.035,.04)*(1+.10*np.sin(2*np.pi*5.6*t)))[:,None]*v/len(ms),.003,.03)
def synth(m,d,v=.6,hell=1.):
    f=hz(m);t=T(d+.25);return fade(sum(np.sin(2*np.pi*n*f*t+n)/n*np.exp(-t*(3+1.7*n/hell)) for n in range(1,16) if n*f<7000)*_huelle(t,d,.003,.07)*v,.001,.05)
def bass(m,d,v=.8): f=hz(m);t=T(d+.1);return fade((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*2.2)*_huelle(t,d,.005,.05)*v,.001,.03)
besen=lambda v=1.,d=.12: flt(nz(d),1600,8000)*np.exp(-T(d)*38)*v
pauke=lambda f=73.4: thump(f,.9,.12)
def _schluss(y,rueck,name):         # Klick, dann die vier Toene des Kanals genau zu den Augen
    y=flt(y,38,None,1);y=y/np.abs(y).max()*.55;t0=DUR-AUS;y*=np.clip((t0+KLICK-np.arange(N)/SR)/.04,0,1)[:,None];R=Bus()
    for i,(d,m) in enumerate(zip(TOENE,RUF)): R.put(piano(m-12,.30,.95),t0+d,-6,(-.25,-.1,.1,.25)[i]);R.put(celesta(m,.8),t0+d,-10,.1);R.put(singt([(0,1.2 if i<3 else 1.6,m)],.17),t0+d,-15)
    r=reverb(R.y,hall(rg,1.2,3600),.30)[:N];r*=np.minimum(1,(N-np.arange(N))/(.10*SR))[:,None];speichern(name,y+r/np.abs(r).max()*.62)
def spiele(art,start,stopp,neu,pointe,name='melodie.wav'):
    L,B,A,S=Bus(),Bus(),Bus(),Bus();hu=lambda:rg.normal(0,.0035);ende=DUR-AUS+KLICK
    if art=='marsch':               # frecher, schleichender Marsch: „da-da-DAMM“, Moll, trocken
        M=[((0,1,62),(1,1,62),(2,2,65),(4,1,64),(5,1,62),(6,2,61)),((0,1,62),(1,1,62),(2,2,67),(4,1,65),(5,1,64),(6,2,62)),((0,1,64),(1,1,64),(2,2,70),(4,1,69),(5,1,67),(6,2,64)),((0,3,69),(3,1,67),(4,4,65)),
           ((0,1,67),(1,1,67),(2,2,70),(4,1,69),(5,1,67),(6,2,65)),((0,1,65),(1,1,65),(2,2,69),(4,1,67),(5,1,65),(6,2,62)),((0,1,64),(1,1,64),(2,1,67),(3,1,65),(4,1,64),(5,1,62),(6,2,61)),((0,3,62),(3,1,57),(4,4,62))]
        D=[((0,1,62),(1,1,62),(2,2,66),(4,1,64),(5,1,62),(6,2,69)),((0,1,67),(1,1,67),(2,2,71),(4,1,69),(5,1,67),(6,2,66))]
        AK=dict(dm=(38,45,(62,65,69)),gm=(43,38,(62,67,70)),c7=(36,43,(60,64,70)),f=(41,36,(60,65,69)),a7=(33,40,(61,64,67)),D=(38,45,(62,66,69)),G=(43,38,(62,67,71)));folge=['dm','gm','c7','f','gm','dm','a7','dm']
        nb=round((stopp-start)/2.0);T1=(stopp-start)/nb;teile=[(start+i*T1,T1,M[i%8],folge[i%8],0 if i<4 else 1 if i<8 else 2) for i in range(nb)];T2=2.0
        teile+=[(neu,T2,D[0],'D',3),(neu+T2,T2,D[1],'G',3),(neu+2*T2,T2,M[4],'gm',1),(neu+3*T2,T2,M[6],'a7',0),(neu+4*T2,T2,(),'',9)]
        for t0,Tb,no,ak,st in teile:
            e=Tb/8
            for a,l,m in no:
                t=t0+a*e+hu();kurz=l*e*(.62 if l<=1 else .86)
                L.put(fagott(m-12,kurz,.8),t,-12,-.15);L.put(klar(m,kurz,.8),t,-14 if st else -16,.15)
                if st>=2: L.put(tremolo(m+12,l*e*.95,.55),t,-17,.35)
                if st==3: L.put(celesta(m+12,.6),t,-17,-.3)
            if ak:
                b1,b2,ch=AK[ak]
                for q in range(4):
                    t=t0+q*2*e;B.put(bass(b1 if q%2==0 else b2,e*1.3,.9),t+hu(),-10);B.put(pizz((b1 if q%2==0 else b2)+12,.7),t+hu(),-15)
                    for c in ch: A.put(pizz(c,.5),t+e+hu(),-21,.25);st>=1 and A.put(zupf(c,.4),t+e+hu(),-25,-.35)
                    S.put(besen(.9),t+e,-24 if st else -28,.1)
                    if st>=2: S.put(besen(.7,.07),t+1.5*e,-29,-.1);S.put(besen(.7,.07),t+1.75*e,-29,-.1)
                if st>=2: A.put(strings([c for c in ch],Tb*.95,att=.12),t0,-24)
                S.put(pauke(),t0,-15 if st>=2 else -21)
    elif art=='puls':                # Thriller: laufender Puls, darueber wenige lange Toene
        folge=[((50,57,62,65),38),((50,57,62,65),38),((46,58,62,65),34),((46,58,62,65),34),((43,58,62,67),31),((43,58,62,67),31),((45,57,61,64),33),((45,57,61,67),33)]
        LI=[((0,6,69),(6,2,65)),((0,8,64),),((0,6,70),(6,2,65)),((0,8,62),),((0,4,67),(4,4,70)),((0,6,74),(6,2,72)),((0,4,73),(4,4,69)),((0,8,64),),((0,4,69),(4,4,74))]
        nb=round((stopp-start)/2.0);T1=(stopp-start)/nb;tl_=[(start+i*T1,T1,i%8,min(2,i//4)) for i in range(nb)]+[(neu+i*2.0,2.0,(8,3,4,6,-1)[i],(3,3,1,0,9)[i]) for i in range(5)]
        for t0,Tb,i,st in tl_:
            if i<0: continue
            ch,gr=folge[i] if i<8 else ((50,57,62,66),38);s=Tb/16;mu=(0,1,2,3,2,1,2,1,0,1,3,2,3,1,2,1)
            for q in range(16): m=ch[mu[q]]+(12 if q%4==3 and st>=1 else 0);A.put(synth(m,s*.8,.62 if q%4==0 else .45,(.55,.8,1.15,1.3)[st]),t0+q*s,-15,(-.4,.4)[q%2])
            for q in range(4): B.put(bass(gr if q%2==0 else gr+12,s*3,.9),t0+q*4*s,-10);S.put(thump(52,.24,.08),t0+q*4*s,-14 if st>=1 else -19);S.put(besen(.7,.06),t0+q*4*s+2*s,-27,.2)
            A.put(strings([c+12 for c in ch[1:]],Tb*.98,att=.4),t0,-24 if st<2 else -20)
            for a,l,m in LI[i]: t=t0+a*2*s;L.put(singt([(0,l*2*s/.17,m)],.17),t,-14);L.put(piano(m,l*2*s*.9,.85),t,-13,.1);st>=2 and L.put(strings([m+12],l*2*s*.95,att=.08),t,-19)
            if st>=1: S.put(pauke(),t0,-15)
    else:                            # Walzer: Akkordeon und Balalaika, wehmuetig und ein bisschen boese
        W_=[((0,4,69),(4,1,70),(5,1,69)),((0,2,65),(2,2,62),(4,2,65)),((0,4,64),(4,1,65),(5,1,64)),((0,2,61),(2,2,57),(4,2,61)),((0,4,62),(4,1,64),(5,1,65)),((0,2,67),(2,2,70),(4,2,74)),((0,3,73),(3,1,70),(4,2,67)),((0,6,69),),((0,4,72),(4,1,74),(5,1,72)),((0,2,70),(2,2,67),(4,2,70)),((0,4,70),(4,1,72),(5,1,70)),((0,2,69),(2,2,65),(4,2,69)),((0,2,67),(2,2,65),(4,2,64)),((0,2,65),(2,2,64),(4,2,62)),((0,2,61),(2,2,64),(4,2,67)),((0,4,65),(4,2,62)),((0,2,67),(2,2,70),(4,2,74)),((0,3,73),(3,3,76))]
        AK=['dm','dm','a7','a7','dm','gm','a7','dm','d7','gm','c7','f','gm','dm','a7','dm','gm','a7'];G_=dict(dm=(38,(57,62,65)),a7=(33,(57,61,67)),gm=(43,(58,62,67)),d7=(38,(60,62,66)),c7=(36,(58,64,67)),f=(41,(57,60,65)),F=(41,(57,60,65)),D=(38,(57,62,66)))
        nb=18;T1=(stopp-start)/nb;teile=[(start+i*T1,T1,W_[i],AK[i],0 if i<4 else 1 if i<10 else 2) for i in range(nb)];Dur=[((0,4,69),(4,1,71),(5,1,69)),((0,2,66),(2,2,69),(4,2,74))]
        T2=(ende-neu)/7.1;teile+=[(neu,T2,Dur[0],'D',3),(neu+T2,T2,Dur[1],'D',3),(neu+2*T2,T2,W_[12],'gm',1),(neu+3*T2,T2,W_[13],'dm',1),(neu+4*T2,T2,W_[14],'a7',0)]
        for t0,Tb,no,ak,st in teile:
            e=Tb/6
            for a,l,m in no:
                t=t0+a*e+hu();L.put(akkordeon([m] if st<2 else [m,m+12],l*e*.93,.8),t,-13);L.put(tremolo(m+(12 if st>=1 else 0),l*e*.95,.55),t,-16 if st else -20,.35)
            gr,ch=G_[ak];B.put(bass(gr,e*1.8,.95),t0+hu(),-9);B.put(pizz(gr+12,.8),t0,-14)
            for q in(1,2):
                for c in ch: A.put(pizz(c,.55),t0+q*2*e+hu(),-20,-.2)
                A.put(akkordeon(ch,e*1.1,.5),t0+q*2*e,-22);S.put(besen(.8),t0+q*2*e,-26,.1)
            if st>=2: S.put(pauke(),t0,-16);A.put(strings(ch,Tb*.97,att=.2),t0,-24)
    S.put(pauke(),stopp,-9);B.put(bass(26,.5,1),stopp,-8)                                                # harter Stopp
    for i,(d,m) in enumerate(((0,45),(.17,38))): B.put(bass(m,.13,1),pointe+d,-6);A.put(pizz(m+12,1),pointe+d,-9);A.put(pizz(m+24,1),pointe+d,-12);S.put(thump((82,62)[i],.25,.5),pointe+d,-11)      # „dum-dum“ nach der Pointe
    ir=hall(rg,1.5,4200);y=sum(reverb(b.y,ir,w) for b,w in((L,.28),(B,.08),(A,.26),(S,.16)))[:N]
    t=np.arange(N)/SR;y*=np.where((t>stopp+.32)&(t<neu-.02),np.exp(-(t-stopp-.32)*6),1)[:,None];_schluss(y,None,name)
