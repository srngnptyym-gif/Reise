# Erkennungsmelodie von Schattenfakten, ruhige Fassung. In JEDEM Film dieselbe: die gesungene Melodie aus gemeinsam/erkennung.py,
# ihr Anfang D A Gis F liegt auf „Schat-ten-fak-ten“. Laeuft durchgehend vom ersten bis zum letzten Bild, am Schluss kommen die vier Toene noch einmal allein.
# Benutzen in ton/melodie.py:   from klang import *; from signatur import signatur; signatur(ruhig=[(von,bis),…], voll=[(von,bis),…])
from klang import *
from klang import _stimme  # noqa
LIED=(((0,3,74),(3,3,81),(6,4,80),(10,2,77),(12,2,76),(14,2,77),(16,3,74),(19,3,77),(22,6,81),(28,2,79),(30,2,77),(32,3,82),(35,3,81),(38,4,79),(42,2,77),(44,2,79),(46,2,77),(48,3,76),(51,3,77),(54,4,76),(58,6,73)),
      ((0,3,81),(3,3,84),(6,6,86),(12,2,84),(14,2,81),(16,3,80),(19,3,81),(22,6,77),(28,2,76),(30,2,77),(32,3,79),(35,3,82),(38,4,81),(42,2,79),(44,2,77),(46,2,76),(48,3,77),(51,3,76),(54,4,73),(58,6,69)))
GRUND=(38,38,34,33);AKK=((50,57,62,65),(50,57,62,65),(46,58,62,65),(45,57,61,64));RUF=(74,81,80,77)
def singt(noten,S):       # Leitstimme: hohl und warm, Toene gleiten ineinander
    n=int((max(a+l for a,l,_ in noten)*S+.6)*SR);t=np.arange(n)/SR;z=np.full(n,float(noten[0][2]));e=np.zeros(n);v=np.zeros(n)
    for i,(a,l,m) in enumerate(noten):
        x0=int(a*S*SR);x1=int(noten[i+1][0]*S*SR) if i+1<len(noten) else n;s=t[x0:x1]-t[x0];z[x0:x1]=m;e[x0:x1]=(1-.45*np.exp(-s*26))*np.exp(-np.maximum(0,s-l*S)*9)*(1.05-.25*np.minimum(1,s/.9));v[x0:x1]=.16*np.clip((s-.2)/.3,0,1)
    k=np.ones(int(.045*SR))/int(.045*SR);z=np.convolve(np.pad(z,(len(k),len(k)),'edge'),k,'same')[len(k):-len(k)];k=np.ones(int(.012*SR))/int(.012*SR);e=np.convolve(e,k,'same')
    p=2*np.pi*np.cumsum(hz(z-12+v*np.sin(2*np.pi*5.2*t)))/SR;return fade(sum(np.sin(p*k+k*.4)*g for k,g in enumerate((1,.45,.42,.16,.14,.06,.05),1))*e,.01,.2)
AUS,KLICK,TOENE=1.25,.28,(.36,.57,.78,.99)      # festes Ende mit dem Schattenmann, gleiche Zahlen wie in src/schattenmann.js
def signatur(bpm=90.,ruhig=(),voll=(),name='melodie.wav',licht_aus=False):       # licht_aus: Melodie bricht beim Klick ab, dann nur noch die vier Toene
    n4=max(1,round(DUR*bpm/60/16));S=DUR/n4/64;B=S*4;K,C,L,G,Z=Bus(),Bus(),Bus(),Bus(),Bus();drin=lambda t,X:any(a<=t<b for a,b in X);hu=lambda:rg.normal(0,.004)       # ganze Strophen, die genau in den Film passen
    for i in range(n4):
        t0=i*64*S;no=list(LIED[i%2])
        if i==n4-1: no=[x for x in no if x[0]<54]+[(54+2*j,2 if j<3 else 4,m) for j,m in enumerate(RUF)]       # Schluss: der Ruf noch einmal
        L.put(singt(no,S),t0,-19)
        for a,l,m in no: t=t0+a*S+hu();K.put(piano(m-12,l*S*1.1,.78),t,-13,.08);C.put(celesta(m,.55),t,-19,.25)
        for b in range(4):
            t=t0+b*16*S;ch=AKK[b];r=drin(t+.1,ruhig);w=drin(t+.1,voll);G.put(strings([c for c in ch],16*S*.99,att=.35),t,-20 if w else -23);K.put(piano(GRUND[b],15*S,.75),t,-13,-.1)
            if w: G.put(strings([c+12 for c in ch[1:]],16*S*.99,att=.5),t,-22)
            for q in range(16):
                u=t+q*S
                if q%2==0 and not drin(u,ruhig): Z.put(pizz((GRUND[b]+12,ch[1],ch[2],ch[3],ch[2],ch[1],ch[3],ch[2])[q//2],.62 if q%8==0 else .42),u+hu(),-15,(-.35,.35)[q//2%2])
                if q%4==0 and not drin(u,ruhig): Z.put(thump(58,.22,.12),u,-15 if q%8==0 else -20)
    ir=hall(rg,2.2,3600);y=sum(reverb(b.y,ir,w) for b,w in((K,.30),(C,.42),(L,.40),(G,.40),(Z,.20)))[:N]
    y=flt(flt(y,42,None,1),None,8500,1);e=np.minimum(1,np.arange(N)/(.01*SR))*np.minimum(1,(N-np.arange(N))/(.25*SR));y=y*e[:,None];y=y/np.abs(y).max()*.5
    if licht_aus:
        t0=DUR-AUS;y*=np.clip((t0+KLICK-np.arange(N)/SR)/.04,0,1)[:,None];R=Bus()
        for i,(d,m) in enumerate(zip(TOENE,RUF)): R.put(piano(m-12,.30,.95),t0+d,-6,(-.25,-.1,.1,.25)[i]);R.put(celesta(m,.8),t0+d,-10,.1);R.put(singt([(0,1.2 if i<3 else 1.6,m)],S),t0+d,-15)
        r=reverb(R.y,hall(rg,1.2,3600),.30)[:N];r*=np.minimum(1,(N-np.arange(N))/(.10*SR))[:,None];y=y+r/np.abs(r).max()*.62
    speichern(name,y);return S,n4
