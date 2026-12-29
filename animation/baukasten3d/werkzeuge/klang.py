# Grundlagen fuer Ton: Zeiten, Filter, Hall, Sammelspur (Bus). put(klang, sekunde, lautstaerke_dB, links_rechts)
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
import os,sys,json
SR=44100
FILM=os.environ.get('FILM') or os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0])))   # Filmordner
tl=json.load(open(FILM+'/tl.json')); DUR=float(tl['total']); N=int(DUR*SR)
W=lambda l,w=0:tl['lines'][l]['w'][w][1]      # Anfang von Satz l, Wort w (Sekunden)
WE=lambda l,w=-1:tl['lines'][l]['w'][w][2]    # Ende
rg=np.random.default_rng(11)
db=lambda x:10**(x/20)
def flt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR
norm=lambda x:x/(np.max(np.abs(x))+1e-9)
def fade(x,a=.005,b=.02):
    n=len(x);A=max(1,min(n,int(a*SR)));B=max(1,min(n,int(b*SR)));e=np.ones(n);e[:A]=np.linspace(0,1,A);e[-B:]*=np.linspace(1,0,B);return x*(e if x.ndim==1 else e[:,None])
def pan2(x,p): return np.stack([x*np.sqrt(.5*(1-p))*1.414,x*np.sqrt(.5*(1+p))*1.414],1)
class Bus:
    def __init__(s): s.y=np.zeros((N+SR*4,2))
    def put(s,x,t,g=-18,pan=0.):
        x=np.asarray(x); i=int(round(t*SR)); x=pan2(x,pan) if x.ndim==1 else x
        if i<0: x=x[-i:];i=0
        n=min(len(x),len(s.y)-i)
        if n>0: s.y[i:i+n]+=x[:n]*db(g)
def hall(rg,d=1.8,hi=3800,pre=.012):
    n=int(d*SR);ir=flt(rg.standard_normal((n,2)),180,hi,1)*np.exp(-np.arange(n)/SR*6.9/d)[:,None];ir=np.vstack([np.zeros((int(pre*SR),2)),ir]);return ir/np.sqrt((ir**2).sum(0))
def reverb(y,ir,wet): return y+wet*np.stack([fftconvolve(y[:,c],ir[:,c])[:len(y)] for c in(0,1)],1)

# ---------- Instrumente (m = MIDI-Note, 60 = c1; d = Dauer in s; v = Staerke)
hz=lambda m:440*2**((m-69)/12)
def piano(m,d,v=.7):
    f=hz(m);L=min(3.2,d+1.1);t=T(L);x=np.zeros(len(t));Bn=.00035
    for n in range(1,13):
        fn=n*f*np.sqrt(1+Bn*n*n)
        if fn>5200: break
        a=n**-1.35*np.exp(-n*(1.0-v)*.55)*np.exp(-fn/2600);k=1.1+f/420+.55*n
        x+=a*(np.sin(2*np.pi*fn*t+n)+.35*np.sin(2*np.pi*fn*1.0007*t+2*n))*(.8*np.exp(-k*t*1.6)+.2*np.exp(-k*t*.35))
    h=flt(rg.standard_normal(len(t)),120,700,1)*np.exp(-t*70)*.05
    e=np.minimum(1,t/.006)*np.where(t>d,np.exp(-(t-d)*7),1);return fade((x+h)*e*v,.001,.05)
def celesta(m,v=.6):
    f=hz(m);t=T(2.0);x=np.sin(2*np.pi*f*t)*np.exp(-t*3)+.28*np.sin(2*np.pi*3.98*f*t)*np.exp(-t*8)+.1*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*22)*(9.2*f<16000);return fade(x*v,.002,.2)
def pizz(m,v=.7):
    f=hz(m);t=T(.7);x=sum(n**-1.5*np.sin(2*np.pi*n*f*t*(1+.004*np.exp(-t*60)))*np.exp(-t*(6+2.6*n+f/200)) for n in range(1,9) if n*f<6000);b=flt(rg.standard_normal(len(t)),300,1500,1)*np.exp(-t*90)*.25;return fade((x+b)*v,.0015,.05)
def strings(ms,d,trem=0,att=.35):
    t=T(d+.5);y=np.zeros((len(t),2))
    for m in ms:
        for k in range(4):
            f=hz(m)*2**((k-1.5)*4.5/1200);vib=1+.0022*np.sin(2*np.pi*(4.7+.3*k)*t+k*2+m);ph=2*np.pi*np.cumsum(f*vib)/SR+rg.random()*6
            x=sum(np.sin(n*ph)/n*np.exp(-n*f/1500) for n in range(1,10) if n*f<5000);y+=pan2(x,(k-1.5)/2.2)
    e=np.minimum(1,t/att)*np.where(t>d,np.exp(-(t-d)*8),1);e=e*e*(3-2*e)
    if trem: e=e*(.55+.45*np.sin(2*np.pi*trem*t))
    return fade(y*e[:,None]/len(ms),.01,.08)

# ---------- Geraeusche
def _stimme():
    p=FILM+"/ton/stimme.wav"
    if os.path.exists(p): return sf.read(p)[0]
    t=T(12);return flt(rg.standard_normal(len(t)),200,1800)*(.5+.5*np.sin(2*np.pi*3.1*t))**2      # Ersatz, solange es keine Stimme gibt
nz=lambda d:rg.standard_normal(int(d*SR))
def sweep(d,f0,f1,p=.8):
    t=T(d);x=nz(d);r=np.zeros(len(t));c=np.geomspace(f0,f1,len(t))
    for f in np.geomspace(min(f0,f1)*.8,max(f0,f1)*1.25,16): r+=flt(x,f*.8,min(f*1.25,SR*.45),1)*np.exp(-(np.log2(c/f)/.42)**2)
    return norm(r)*np.sin(np.pi*(t/d)**p)**2
def room(x,d=.5,w=.2,hi=4500):
    ir=flt(nz(d),None,hi,1)*np.exp(-T(d)*6.9/d);ir/=np.sqrt((ir**2).sum());y=np.zeros(len(x)+len(ir)-1);y[:len(x)]=x;return y+w*fftconvolve(x,ir)
def thump(f=70,d=.32,br=.5):
    t=T(d);x=np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-t*38)))/SR)*np.exp(-t*13);return fade(norm(x+br*norm(flt(nz(d),700,5200)[:len(t)])*np.exp(-t*60)),.0008)
stamp=lambda:room(thump(82,.3,.6),.35,.2)
def click(f=2600,d=.05,n=1.): t=T(d);return fade(norm(n*flt(nz(d),900,7000)*np.exp(-t*150)+.5*np.sin(2*np.pi*f*t)*np.exp(-t*110)),.0005,.01)
def paper(d=.16): t=T(d);return fade(norm(flt(nz(d),1500,9000)*(np.exp(-t*28)+.5*np.exp(-((t-.07)/.02)**2))),.002)
def pop(f=420,d=.1): t=T(d);return fade(np.sin(2*np.pi*np.cumsum(f*(1+.9*t/d))/SR)*np.exp(-t*30),.002)
def ting(f=2300,k=9,d=.6): t=T(d);return fade(norm(sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*k*q) for i,(r,a,q) in enumerate([(1,1,1),(1.52,.5,1.5),(2.71,.35,2.2),(4.1,.15,4)]))+.15*flt(nz(d),2500,9000)*np.exp(-t*160)),.0005,.1)
def rumble(d,lo,hi): return norm(flt(nz(d),lo,hi))
def swish(d=.3,a=500,b=2000): return sweep(d,a,b,1)
def crowd(d,n=14,lo=250,hi=1700):      # murmur: many reversed, shifted slices, no word can be understood
    L=int(d*SR);y=np.zeros((L,2));v=_stimme();a=v[int(.075*len(v)):int(.9*len(v))][::-1]
    for i in range(n):
        k=[7,8,9,11,12,13][i%6];p=rg.integers(0,max(1,len(a)-int(L*1.6)-SR));x=resample_poly(a[p:p+int(L*1.6)+400],10,k)[:L];x=x/(np.sqrt((x**2).mean())+1e-9);x=np.pad(x,(0,L-len(x)));y+=pan2(x,rg.uniform(-.9,.9))
    y=flt(y,lo,hi,2);return fade(y/np.sqrt((y**2).mean()),.15,.15)
def clap(d,rate=70):
    L=int(d*SR);y=np.zeros((L,2))
    for i in range(int(rate*d)):
        p=rg.integers(0,max(1,L-2000));q=flt(rg.standard_normal(1600),700+900*rg.random(),4200)*np.exp(-np.arange(1600)/SR*110);y[p:p+1600]+=pan2(q,rg.uniform(-.8,.8))*rg.uniform(.4,1)
    return fade(y/np.abs(y).max(),.12,.4)
def wind(d):
    t=T(d);y=[]
    for c in(0,1): x=nz(d)[:len(t)];y.append(flt(x,250,700,1)*(.55+.45*np.sin(2*np.pi*.45*t+c))+.4*flt(x,900,1500,2)*(.5+.5*np.sin(2*np.pi*.7*t+1+c))**2)
    y=np.stack(y,1);return fade(y/np.sqrt((y**2).mean()),.15,.2)
def projector(d):
    t=T(d);x=np.zeros(len(t));k=flt(rg.standard_normal(500),1200,6000)*np.exp(-np.arange(500)/70)
    for i,s in enumerate(np.arange(0,d-.03,1/18)): p=int(s*SR);x[p:p+500]+=k*(1 if i%2 else .65)
    return fade(norm(x+.05*flt(nz(d)[:len(t)],100,900,1)),.08,.08)
def raum(bus,a,b,lo,hi,g): bus.put(fade(np.stack([rumble(b-a,lo,hi) for _ in(0,1)],1),.1,.1),a,g)   # leises Raumrauschen
def speichern(name,y): sf.write(FILM+"/ton/"+name,y,SR,subtype="FLOAT")
