# mischt Stimme, Geraeusche und Melodie auf -14 LUFS, Spitze unter -1 dB, und misst die Verstaendlichkeit jedes Wortes
import subprocess,re,json
from klang import *
from scipy.ndimage import maximum_filter1d,uniform_filter1d
p=FILM+'/ton/';v=sf.read(p+'stimme.wav')[0] if os.path.exists(p+'stimme.wav') else None;ohne=v is None
if ohne: print('Hinweis: noch keine stimme.wav, mische nur Geraeusche und Melodie');v=1e-4*rg.standard_normal(N)
s,_=sf.read(p+'geraeusche.wav');m,_=sf.read(p+'melodie.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N]
def lufs(p):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rindex('Summary'):]
    return float(re.search(r'I:\s+(-?[\d.]+) LUFS',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',o)[1])
def save(p,x): sf.write(p,x,SR,subtype='FLOAT')
V=np.stack([v,v],1)
save(p+'_t.wav',V);lv,_=lufs(p+'_t.wav');V=V*(0 if ohne else db(-15-lv))                 # voice to -15
save(p+'_t.wav',m);lm,_=lufs(p+'_t.wav');os.remove(p+'_t.wav');m=m*db(float(os.environ.get('MELODIE',-22))-lm)                  # melody 15 dB below, and lower still while someone speaks
e=np.sqrt(np.maximum(0,uniform_filter1d(V[:,0]**2,int(.05*SR))));act=np.clip((20*np.log10(e+1e-9)+40)/12,0,1);act=uniform_filter1d(maximum_filter1d(act,int(.16*SR)),int(.12*SR))
hl=float(os.environ.get('SENKEN_HALTEN',0))                 # Sekunden: kurze Sprechpausen bleiben leise, sonst pumpen Musik und Geraeusche in jeder Pause hoch (klingt wie Stottern)
if hl: from scipy.ndimage import minimum_filter1d; n=int(hl*SR);q=np.pad(act,(n,n));q=minimum_filter1d(maximum_filter1d(q,n),n)[n:-n];act=uniform_filter1d(maximum_filter1d(q,int(.30*SR)),int(.40*SR))
s=s*db(-1.0)*db(-float(os.environ.get('GERAEUSCHE_LEISER',4.5))*act)[:,None];m=m*db(-float(os.environ.get('MELODIE_LEISER',4.5))*act)[:,None]
pl=float(os.environ.get('MELODIE_PLATZ',0))                 # nimmt der Melodie beim Sprechen nur den Bereich der Stimme weg (dB), Bass und Hoehen bleiben
if pl: from scipy.signal import sosfiltfilt; mi=sosfiltfilt(butter(1,[450,3200],'band',fs=SR,output='sos'),m,axis=0);m=m-mi*((1-db(-pl))*act)[:,None]
def limit(x,c=db(-1.6)):
    pk=np.abs(x).max(1);g=np.minimum(1,c/(maximum_filter1d(pk,int(.006*SR))+1e-9));g=uniform_filter1d(g,int(.004*SR));return np.clip(x*g[:,None],-c,c)
out={}
for n,x in(('mit',V+s+m),('ohne',V+s)):
    g=0
    for _ in range(3):
        y=limit(x*db(g));save(p+f'fertig_{n}.wav',y);l,pk=lufs(p+f'fertig_{n}.wav');g+=-14-l
    print(n,'Melodie: Lautheit',l,'Spitze',pk,'Laenge',len(y)/SR)
if ohne: sys.exit()
sp=act>.6;bp=lambda x:flt(x,250,5000)
r=lambda x,k:20*np.log10(np.sqrt((x[k]**2).mean())+1e-9)
print('beim Sprechen: Stimme',r(bp(V),sp).round(1),'Geraeusche',r(bp(s),sp).round(1),'Melodie',r(bp(m),sp).round(1),'| in Pausen: Geraeusche',r(bp(s),~sp).round(1),'Melodie',r(bp(m),~sp).round(1))
lo=[]
bv,bs,bm=bp(V),bp(s),bp(m)
for L in tl['lines']:
    for w,a,b in L['w']:
        k=slice(int(a*SR),int(b*SR));d=r(bv,k)-10*np.log10(10**(r(bs,k)/10)+10**(r(bm,k)/10));lo.append((round(float(d),1),w,round(a,2)))
print('Woerter mit dem kleinsten Abstand (sollte ueber 5 sein)',sorted(lo)[:10])
