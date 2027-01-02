# Erzähler beider Teile, TN-mal schneller, grundfrequenztreu (Praat, overlap-add; atempo ließ die Stimme zittern). -> stimme.wav (beide Teile auf einer Zeitleiste), ../tl.json. Der Satz an der Naht ist EINE Aufnahme ohne Schnitt
import json,subprocess,os,numpy as np,soundfile as sf,parselmouth
from parselmouth.praat import call
H=os.path.dirname(os.path.abspath(__file__));P=json.load(open(H+'/schnitt.json'));SR=44100;N=int(P['dauer']*SR);y=np.zeros(N);TN=P['stimme'][0]['tempo']
fx=lambda x,a=.008,b=.032:(lambda n,m,z:(z.__setitem__(slice(0,n),z[:n]*np.linspace(0,1,n)),z.__setitem__(slice(-m,None),z[-m:]*np.linspace(1,0,m)),z)[2])(int(a*SR),int(b*SR),x.copy())
laut=lambda x,f=.02: np.sqrt((x[np.abs(x)>f*np.abs(x).max()]**2).mean());S={}
heller=lambda x:np.fft.irfft(np.fft.rfft(x)*10**(np.interp(np.fft.rfftfreq(len(x),1/SR),[0,600,1500,4000,9000,22050],[0,0,-1.5,-3,-3.5,-3.5])/20),len(x))       # der nachträglich aufgenommene Satz klingt etwas heller als die anderen, darum sanft dunkler
for q in('teil1','teil2','teil1b'): r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{q}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);r=heller(r) if q=='teil1b' else r;S[q]=call(parselmouth.Sound(r,SR),'Lengthen (overlap-add)',60,260,1/TN).values[0]
for q in P['stimme']:
    x=fx(S[q['quelle']][int(max(0,q['von']-.035)/TN*SR):int((q['bis']+.025)/TN*SR)]);i=int((q['ab']-min(.035,q['von'])/TN)*SR);e=np.sqrt(np.convolve(x**2,np.ones(4400)/4400,'same'));x=x/np.maximum(e/np.percentile(e,80),.35)**.62;x*=.13/laut(x);x=x[:N-i];y[i:i+len(x)]+=x
W_=[w for b in P['worte'] for w in b['worte']];lv=np.array([20*np.log10(np.sqrt((y[int(u*SR):int(v*SR)]**2).mean())+1e-9) for _,u,v in W_]);ziel=np.median(lv)-3.5;g=np.zeros(N)       # leise Satzenden sanft anheben, damit jedes Wort vor der Musik steht
for (w,u,v),l in zip(W_,lv): g[int(u*SR):int((v+.03)*SR)]=np.clip((ziel-l)*.75,0,5.5)
k=int(.07*SR);g=np.convolve(g,np.hanning(k)/np.hanning(k).sum(),'same');y*=10**(g/20);y=np.clip(y,-.95,.95);sf.write(H+'/stimme.wav',y,SR,subtype='PCM_16');json.dump(dict(total=P['dauer'],lines=[dict(who=b['wer'],w=b['worte']) for b in P['worte']]),open(H+'/../tl.json','w'),ensure_ascii=False);print(P['dauer'],len(P['worte']))
