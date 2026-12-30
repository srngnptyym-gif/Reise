# baut aus schnitt.json (Saetze, Zeiten) die Datei stimme.wav und ../tl.json
import json,subprocess,os,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));P=json.load(open(H+'/schnitt.json'));SR=44100;N=int(P['dauer']*SR);y=np.zeros(N)
for q in P['stimme']:
    a=max(0,q['von']-.03);f=f"atrim={a}:{q['bis']+.12},asetpts=PTS-STARTPTS,aresample={SR},atempo={q['tempo']}"
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"{H}/{q['quelle']}.mp3",'-af',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);n=int(.01*SR);x[:n]*=np.linspace(0,1,n);x[-n*4:]*=np.linspace(1,0,n*4)
    g=.1/np.sqrt((x[np.abs(x)>.02]**2).mean());x=x*g;i=int((q['ab']-(q['von']-a)/q['tempo'])*SR);y[i:i+len(x)]+=x[:N-i]
# leise gesprochene Satzenden anheben (Sekunden im Film, dB), mit weichem Uebergang
for a,b,d in P.get('heben',[]): t=np.arange(N)/SR;y*=10**(d/20*np.clip(np.minimum((t-a)/.05,(b-t)/.05)+1,0,1))
# Woerter, die deutlich leiser sind als die anderen, automatisch anheben (hoechstens 7 dB)
wl=[(a,b,20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-6)) for q in P['worte'] for _,a,b in q['worte']];me=np.median([w[2] for w in wl]);kurve=np.zeros(N)
for a,b,l in wl:
    if l<me-3: kurve[int(max(0,a-.02)*SR):int((b+.02)*SR)]=np.maximum(kurve[int(max(0,a-.02)*SR):int((b+.02)*SR)],min(7,me-3-l))
k=np.ones(int(.05*SR))/int(.05*SR);y*=10**(np.convolve(kurve,k,'same')/20);y=np.clip(y,-.95,.95)
sf.write(H+'/stimme.wav',y,SR,subtype='PCM_16');e=[float(np.sqrt((y[int(i/30*SR):int((i+1)/30*SR)]**2).mean())) for i in range(int(P['dauer']*30))];m=max(e)
json.dump(dict(total=P['dauer'],lines=[dict(who=b['wer'],w=b['worte']) for b in P['worte']],env=[round(x/m,3) for x in e]),open(H+'/../tl.json','w'),ensure_ascii=False);print(P['dauer'],len(P['worte']))
