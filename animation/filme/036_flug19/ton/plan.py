# Schnittplan: Erzähler (erzaehler.mp3) und Funk (funk.mp3: Anführer und ein Kamerad) mit Pausen aneinandersetzen -> schnitt.json (Ton) und plan.json (Szenen, Wortzeiten)
import json,os,subprocess,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__));SR=16000;TN=1.10
WN="Das .08 .24|war .32 .4|dein .44 .56|Anführer. .64 1.4|Du 1.56 1.6|fliegst 1.68 1.92|ihm 1.96 2.027|hinterher. 2.053 2.84|Bermudadreieck. 3.12 4.36|Fünf 4.44 4.64|Flugzeuge, 4.68 5.52|unter 5.64 5.76|euch 5.8 6|nur 6.08 6.24|Meer. 6.32 6.9|Sprit 7 7.28|für 7.36 7.52|vier 7.6 7.76|Stunden. 7.8 8.5|Dein 8.66 8.8|Kompass 8.88 9.2|geht 9.24 9.36|noch. 9.44 9.9|Er 10 10.08|zeigt 10.2 10.32|nach 10.373 10.48|Hause: 10.52 11.12|nach 11.173 11.28|Westen. 11.36 12.1|Eigentlich 12.2 12.64|nur 12.667 12.72|eine 12.8 12.96|Übung. 13 13.66|Thema: 13.72 14.24|Orientierung. 14.28 15.34|Also 15.44 15.68|weg 15.76 15.84|vom 15.92 16|Land. 16.08 16.56|Noch 16.64 16.8|drei 16.84 17.04|Stunden. 17.12 17.9|Das 18.08 18.16|hat 18.24 18.32|wirklich 18.4 18.72|einer 18.76 18.96|gefunkt. 19.04 19.68|Und 19.76 19.84|ihr 19.92 20|dreht 20.08 20.32|um! 20.44 20.94|Noch 21 21.2|zwei 21.24 21.36|Stunden. 21.52 22.2|Raus 22.28 22.56|in 22.6 22.64|die 22.72 22.8|Nacht. 22.907 23.42|Noch 23.48 23.68|eine 23.76 23.92|Stunde. 24 24.8|A: 24.92 25.36|Du 25.4 25.44|bleibst 25.52 25.84|bei 25.92 26|ihm. 26.08 26.64|B: 26.76 27.2|Du 27.24 27.28|drehst 27.32 27.6|allein 27.68 27.92|ab. 28 28.7|Dann 28.76 28.96|Stille. 29.04 29.68|Ob 29.92 30.08|einer 30.133 30.24|abgedreht 30.32 30.8|ist? 30.92 31.3|Weiß 31.44 31.68|keiner. 31.76 32.3|Bis 32.46 32.64|heute 32.72 32.96|fehlt 33.04 33.28|jede 33.32 33.52|Spur. 33.6 34.3|Nur 34.36 34.48|dein 34.52 34.64|Kompass 34.72 35.04|hatte 35.12 35.28|recht. 35.44 35.9|Im 36 36.08|Westen 36.16 36.48|lag 36.56 36.72|Florida. 36.8 37.56"
les=lambda s:[(a.rsplit(' ',2)[0],float(a.rsplit(' ',2)[1]),float(a.rsplit(' ',2)[2])) for a in s.split('|')]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/erzaehler.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32);k=160;e=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same'));hu=20*np.log10(e+1e-6)-20*np.log10(np.percentile(e,95));SN=[];L=[]
for w in les(WN):
    L.append(w)
    if w[0][-1] in '.?!' : SN.append(L);L=[]
FREMD=dict(f1=('A','funk',.03,1.60,'Meine .03|Kompasse .32|sind .80|kaputt! 1.06'),f2=('A','funk',1.84,2.74,'Alle 1.84|nach 2.08|Osten! 2.24'),k1=('K','funk',3.10,4.62,'Verdammt, 3.10|nach 3.86|Westen! 4.06'),f3=('A','funk',4.92,6.56,'Umdrehen! 4.92|Nach 5.74|Osten! 5.98'),f4=('A','funk',7.04,9.50,'Geht 7.04|einem 7.24|der 7.50|Sprit 7.64|aus, 8.06|gehen 8.38|wir 8.64|alle 8.88|runter. 9.12'))
# (Satz oder Funkstimme, Pause davor[, Szene, die kurz davor beginnt, Vorlauf])
PL=[('funk1',0,.20),('f1',.0),(0,.20),(1,.14),('meer',.24),(2,.16),(3,.12),(4,.18),('kompass',.24),(5,.18),(6,.16),('f2',.34),('uebung',.52),(7,.24),(8,.18),('weg',.30),(9,.20),(10,.14),('kamerad',.14),('k1',.34),('dreht',.16),(11,.14),(12,.20),(13,.30),('umkehr',.26),('f3',.26),(14,.26),(15,.16),('sprit',.20),('f4',.30),('wahl',.34),(16,.10),(17,.42),('stille',.84),(18,.24),(19,.60),(20,.24),('spur',.34),(21,.20),('karte',.30),(22,.28),(23,.42)]
t=0.;st=[];wo=[];A=[]
for q in PL:
    n,p=q[0],q[1]
    if isinstance(n,str) and n not in FREMD:
        t+=p;A.append((n,t));t+=q[2] if len(q)>2 else 0;continue
    t+=p
    if isinstance(n,int):
        s=SN[n];vor=(SN[n-1][-1][2]+s[0][1])/2 if n else 0;nach=(s[-1][2]+SN[n+1][0][1])/2 if n+1<len(SN) else 99;a,b=max(vor,s[0][1]-.12),min(nach,s[-1][2]+.25);i=np.arange(int(a*SR),min(len(hu),int(b*SR)));l=i[hu[i]>-34];a,b=l[0]/SR,l[-1]/SR;T=TN;L=[]
        for j,(w,u,v) in enumerate(s): u=max(u,a) if j else a;v=min(b,s[j+1][1]-.03) if j+1<len(s) else b;L.append([w,round(t+(u-a)/T,3),round(t+(max(v,u+.05)-a)/T,3)])
        st.append(dict(wer='N',quelle='erzaehler',von=round(a,3),bis=round(b,3),ab=round(t,3),tempo=T,text=' '.join(w[0] for w in s)));wo.append(dict(wer='N',worte=L));t+=(b-a)/T
    else:
        wer,qu,a,b,w=FREMD[n];L=[(z.rsplit(' ',1)[0],float(z.rsplit(' ',1)[1])) for z in w.split('|')];wo.append(dict(wer=wer,worte=[[z,round(t+u-a,3),round(t+(L[j+1][1]-.02 if j+1<len(L) else b)-a,3)] for j,(z,u) in enumerate(L)]));st.append(dict(wer=wer,quelle=qu,von=a,bis=b,ab=round(t,3),tempo=1.,text=' '.join(z for z,_ in L)));t+=b-a
t+=.95;A.append(('aus',t));bi=lambda v:round(v*24)/24;E=bi(t+1.25);Z=[bi(v) for _,v in A]+[E]
json.dump(dict(stimme=st,worte=wo,dauer=E,heben=[]),open(H+'/schnitt.json','w'),ensure_ascii=False,indent=1);json.dump(dict(schnitt=[[n,Z[i],Z[i+1]] for i,(n,_) in enumerate(A)],worte=wo,dauer=E),open(H+'/plan.json','w'),ensure_ascii=False)
for i,(n,_) in enumerate(A): print(f'{n:10}{Z[i]:6.2f}{Z[i+1]-Z[i]:6.2f}  ',' | '.join(f"{s['ab']-Z[i]:.2f} {s['text']}" for s in st if Z[i]-.001<=s['ab']<Z[i+1]))
