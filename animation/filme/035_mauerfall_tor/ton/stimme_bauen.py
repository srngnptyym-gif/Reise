# erzaehler_schnell.flac = erzaehler.mp3 mal 1.13 schneller, grundfrequenztreu (Praat, PSOLA); atempo ließ die Stimme zittern.
# Stimmen: aus einem Rufer wird eine Menge (viele Kopien mit anderer Tonhöhe, anderem Tempo, leicht versetzt), der Chef klingt wie aus dem Telefon. -> stimme.wav, chor.wav (breit, für die Geräusche), ../tl.json
import json,subprocess,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
H=os.path.dirname(os.path.abspath(__file__));P=json.load(open(H+'/schnitt.json'));SR=44100;N=int(P['dauer']*SR);y=np.zeros(N);chor=np.zeros((N+2*SR,2));rg=np.random.default_rng(5)
bp=lambda x,lo,hi,o=2: sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lade(q,a,b,tempo=1.): sch=f'{H}/{q}_schnell.flac';sch=tempo!=1 and os.path.exists(sch) and sch;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sch or f'{H}/{q}.mp3','-af','anull' if sch else f'atempo={tempo}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);rd=(.035,.025) if q=='erzaehler' else (.02,.10);x=x[int(max(0,a-rd[0])/tempo*SR):int((b+rd[1])/tempo*SR)].copy();n=int(.008*SR);x[:n]*=np.linspace(0,1,n);x[-4*n:]*=np.linspace(1,0,4*n);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())
def ton(x,r): n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x)
for q in P['stimme']:
    x=lade(q['quelle'],q['von'],q['bis'],q['tempo']);i=int((q['ab']-.02)*SR)
    if q['wer']=='C':       # Telefon: schmal, leicht übersteuert, etwas Rauschen
        t=np.arange(len(x))/SR;z=bp(x,420,3000,3);e=np.sqrt(np.convolve(z**2,np.ones(1800)/1800,'same'));z=z/(e+.12*e.max())**.55;z=np.tanh(z/np.abs(z).max()*3.2);z=bp(z+.02*rg.standard_normal(len(x)),380,3300,3);z*=.125/np.sqrt((z[np.abs(z)>.05]**2).mean());y[i:i+len(z)]+=z[:N-i]
    elif q['wer']=='N':       # Erzähler: leise Wörter etwas anheben
        e=np.sqrt(np.convolve(x**2,np.ones(4400)/4400,'same'));x=x/np.maximum(e/np.percentile(e,80),.35)**.62;x*=.13/np.sqrt((x[np.abs(x)>.02*np.abs(x).max()]**2).mean());x=x[:N-i];y[i:i+len(x)]+=x
    else:
        y[i:i+len(x)]+=.055*x[:N-i]       # ein Rufer vorn, damit man die Worte versteht
        for k in range(16): z=ton(x,rg.uniform(.90,1.14));j=i+int(rg.uniform(0,.045)*SR);e=min(len(z),N-j);y[j:j+e]+=.017*z[:e]
        for k in range(46):
            z=ton(x,rg.uniform(.80,1.28));z=bp(z,rg.uniform(150,300),rg.uniform(1800,4200),1);j=i+int(abs(rg.normal(.02,.07))*SR);p=rg.uniform(-1,1);g=rg.uniform(.3,1);chor[j:j+len(z)]+=g*np.stack([z*np.sqrt(.5*(1-p)),z*np.sqrt(.5*(1+p))],1)
ir=rg.standard_normal((int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*6.5)[:,None];ir/=np.sqrt((ir**2).sum(0));chor=chor[:N]+.45*np.stack([fftconvolve(chor[:N,c],ir[:,c])[:N] for c in (0,1)],1)
y=np.clip(y,-.95,.95);sf.write(H+'/stimme.wav',y,SR,subtype='PCM_16');sf.write(H+'/chor.wav',chor/np.abs(chor).max(),SR,subtype='FLOAT')
json.dump(dict(total=P['dauer'],lines=[dict(who=b['wer'],w=b['worte']) for b in P['worte']]),open(H+'/../tl.json','w'),ensure_ascii=False);print(P['dauer'],len(P['worte']))
