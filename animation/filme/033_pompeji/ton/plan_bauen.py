# Schnittplan: Saetze aus stimme.mp3 (Erzaehler) und gehilfe.mp3 (Gehilfe) mit Pausen aneinandersetzen -> schnitt.json
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__));SR=16000;TN,TG=1.17,1.06
WN="Du 0 .16|bist .24 .4|Bäcker .48 .72|in .8 .88|Pompeji. .92 1.72|Und 1.92 2.08|heute… 2.12 2.48|Jahr 3.12 3.36|neunundsiebzig. 3.44 4.32|Dass 4.8 4.96|das 5.04 5.12|ein 5.2 5.28|Vulkan 5.32 5.76|ist, 5.84 6.16|ahnt 6.2 6.4|hier 6.453 6.56|kaum 6.6 6.8|jemand. 6.84 7.48|Dann 7.76 8|regnet 8.16 8.48|es 8.52 8.56|Steine. 8.64 9.12|Die 9.52 9.6|Leute 9.68 9.92|binden 10.04 10.2|sich 10.24 10.4|Kissen 10.48 10.72|auf 10.8 10.88|den 10.96 11.04|Kopf. 11.12 11.44|Kein 11.76 12|Witz. 12.08 12.6|Gute 12.8 13.04|Frage. 13.12 13.6|Im 14 14.08|Ofen 14.16 14.4|liegen 14.48 14.72|einundachtzig 14.8 15.28|Stück. 15.36 15.88|Draußen 16.08 16.56|wird 16.6 16.72|der 16.8 16.88|Tag 16.96 17.2|zur 17.24 17.36|Nacht. 17.44 17.96|Bleiben? 18.16 18.88|Oder 18.92 19.04|rennen? 19.12 19.68|Du 19.92 20|machst 20.08 20.2|den 20.24 20.32|Ofen 20.4 20.64|zu. 20.72 21.12|Und 21.28 21.44|rennst. 21.52 22.08|Wer 22.24 22.4|jetzt 22.48 22.72|geht, 22.8 23.2|hat 23.28 23.36|eine 23.4 23.52|Chance. 23.6 24.28|Am 24.56 24.64|nächsten 24.72 25.04|Morgen 25.08 25.36|ist 25.44 25.6|Pompeji 25.64 26|verschwunden. 26.08 26.72|Erst 27.12 27.36|achtzehnhundertzweiundsechzig 27.44 28.64|öffnet 28.88 29.2|jemand 29.24 29.44|deinen 29.52 29.76|Ofen. 29.84 30.48|Alle 30.56 30.8|einundachtzig 30.88 31.44|Brote 31.6 31.92|sind 31.96 32.08|noch 32.2 32.32|da. 32.44 32.88"
WG="Chef? 0 .48|Der .72 1.067|Berg 1.12 1.44|ist 1.52 1.6|kaputt. 1.68 2.36|Und 2.56 2.64|das 2.72 2.88|Brot? 2.96 3.44|Chef? 3.92 4.52|Die 4.72 4.8|sind 4.88 5.12|durch. 5.16 6"
les=lambda s:[(a.rsplit(' ',2)[0],float(a.rsplit(' ',2)[1]),float(a.rsplit(' ',2)[2])) for a in s.split('|')]
Q=dict(stimme=les(WN),gehilfe=les(WG))
def ton(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
hu={}
for n in Q: x=ton(n);k=int(.01*SR);e=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same'));hu[n]=20*np.log10(e+1e-6)-20*np.log10(np.percentile(e,95))
def saetze(n):
    o=[];L=[]
    for w in Q[n]:
        L.append(w)
        if w[0][-1] in '.?:!…': o.append(L);L=[]
    return o
SN,SG=saetze('stimme'),saetze('gehilfe')
def grenzen(n,s,vor,nach):          # echte Kanten des Satzes im Ton (34 dB unter laut)
    h=hu[n];a,b=max(vor,s[0][1]-.2),min(nach,s[-1][2]+.3);i=np.arange(int(a*SR),min(len(h),int(b*SR)));l=i[h[i]>-34];return l[0]/SR,l[-1]/SR
# (Sprecher, Satz, Pause davor). Nach „Und heute …“ kommt der Knall
plan=[('N',0,0),('N',1,.14),('G',0,.92),('G',1,.12),('N',2,.42),('N',3,.22),('N',4,.28),('N',5,.18),('N',6,.20),('G',2,.42),('N',7,.46),('N',8,.28),('N',9,.20),('N',10,.40),('N',11,.26),('N',12,.34),('N',13,.14),('N',14,.52),('N',15,.44),('N',16,1.15),('N',17,.20),('G',3,.62),('G',4,.26)]
st,wo,t=[],[],.06
for wer,i,p in plan:
    n,S,T=('stimme',SN,TN) if wer=='N' else ('gehilfe',SG,TG);s=S[i];vor=(S[i-1][-1][2]+s[0][1])/2 if i else 0;nach=(s[-1][2]+S[i+1][0][1])/2 if i+1<len(S) else 1e9
    a,b=grenzen(n,s,vor,nach);t+=p;L=[]
    for j,(w,x,y) in enumerate(s): x=max(x,a) if j else a;y=min(b,s[j+1][1]-.03) if j+1<len(s) else b;L.append([w,round(t+(x-a)/T,3),round(t+(y-a)/T,3)])
    st.append(dict(quelle=n,von=round(a,3),bis=round(b-.03,3),ab=round(t,3),tempo=T,text=' '.join(w[0] for w in s)));wo.append(dict(wer=wer,worte=L));t+=(b-a)/T
AUS=1.25;D=round((t+.55+AUS)*24)/24
json.dump(dict(stimme=st,worte=wo,dauer=D,heben=[]),open(H+'/schnitt.json','w'),ensure_ascii=False,indent=1)
for i,s in enumerate(st): print(i,wo[i]['wer'],s['ab'],round(s['ab']+(s['bis']-s['von'])/s['tempo'],2),s['text'])
print('Laenge',D)
