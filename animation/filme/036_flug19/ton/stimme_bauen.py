# Stimmen: Erzähler 1,10-mal schneller, grundfrequenztreu (Praat, overlap-add; atempo ließ die Stimme zittern). Funk: Anführer tiefer, Kamerad wie aufgenommen, beide durch ein enges Funkgerät mit Knacken. -> stimme.wav, funkrauschen.wav (für die Geräusche), ../tl.json
import json,subprocess,os,numpy as np,soundfile as sf,parselmouth
from parselmouth.praat import call
from scipy.signal import butter,sosfilt
H=os.path.dirname(os.path.abspath(__file__));P=json.load(open(H+'/schnitt.json'));SR=44100;N=int(P['dauer']*SR);y=np.zeros(N);ra=np.zeros(N+SR);rg=np.random.default_rng(5)
bp=lambda x,lo,hi,o=2: sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
roh={q:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{q}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float) for q in ('erzaehler','funk')}
TN=P['stimme'][1]['tempo'];schnell=call(parselmouth.Sound(roh['erzaehler'],SR),'Lengthen (overlap-add)',60,260,1/TN).values[0]
def fx(x,a=.008,b=.032): n=int(a*SR);m=int(b*SR);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
laut=lambda x,f=.02: np.sqrt((x[np.abs(x)>f*np.abs(x).max()]**2).mean())
for q in P['stimme']:
    i=int((q['ab']-.02)*SR)
    if q['wer']=='N':
        x=fx(schnell[int(max(0,q['von']-.035)/TN*SR):int((q['bis']+.025)/TN*SR)]);i=int((q['ab']-min(.035,q['von'])/TN)*SR);e=np.sqrt(np.convolve(x**2,np.ones(4400)/4400,'same'));x=x/np.maximum(e/np.percentile(e,80),.35)**.62;x*=.13/laut(x);x=x[:N-i];y[i:i+len(x)]+=x
    else:
        x=fx(roh['funk'][int(max(0,q['von']-.02)*SR):int((q['bis']+.06)*SR)])
        if q['wer']=='A': s=parselmouth.Sound(x/np.abs(x).max()*.7,SR);x=call(s,'Change gender',90,500,.90,152,.85,1.).values[0]       # älter, tiefer, ruhiger
        t=np.arange(len(x))/SR;z=bp(x,330,3200,3);e=np.sqrt(np.convolve(z**2,np.ones(1800)/1800,'same'));z=z/(e+.12*e.max())**.55;z=np.tanh(z/np.abs(z).max()*2.6);z=bp(z,330,3400,3);z*=.135/laut(z);z=fx(z);z=z[:N-i];y[i:i+len(z)]+=z
        a=i-int(.16*SR);b=i+len(z)+int(.20*SR);d=b-a;r=bp(rg.standard_normal(d),700,4200,2);r/=np.sqrt((r**2).mean());h=np.ones(d);n=int(.01*SR);h[:n]=np.linspace(0,1,n);h[-n:]=np.linspace(1,0,n);ra[max(a,0):max(a,0)+d-max(0,-a)]+=(r*h)[max(0,-a):][:len(ra)-max(a,0)]       # Rauschen, solange die Taste gedrückt ist
y=np.clip(y,-.95,.95);sf.write(H+'/stimme.wav',y,SR,subtype='PCM_16');sf.write(H+'/funkrauschen.wav',ra[:N],SR,subtype='FLOAT')
json.dump(dict(total=P['dauer'],lines=[dict(who=b['wer'],w=b['worte']) for b in P['worte']]),open(H+'/../tl.json','w'),ensure_ascii=False);print(P['dauer'],len(P['worte']))
