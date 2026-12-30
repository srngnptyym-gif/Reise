# Schnittplan: Saetze aus stimme.mp3 (Erzaehler) und petrow.mp3 (Petrow, russischer Akzent) mit Pausen aneinandersetzen -> schnitt.json
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__));SR=16000;TN,TP=1.17,1.02
WN="Der .0 .16|Computer .44 .72|meldet .8 1.04|den 1.12 1.2|Weltuntergang. 1.28 2.32|Und 2.56 2.72|Stanislaw 2.84 3.28|Petrow 3.4 3.84|hat 3.92 4.08|Nachtschicht. 4.16 5|Sowjetunion, 5.28 6.16|neunzehnhundertdreiundachtzig. 6.2 8.08|Eigentlich 8.16 8.64|hätte 8.68 8.88|er 8.92 8.96|heute 9.04 9.28|frei. 9.36 9.96|Eine 10.24 10.4|amerikanische 10.48 11.12|Atomrakete 11.32 11.92|ist 12 12.08|im 12.16 12.24|Anflug. 12.32 12.96|Dann 13.2 13.36|noch 13.44 13.52|eine. 13.6 14.08|Dann 14.32 14.48|sind 14.72 14.8|es 14.88 14.96|fünf. 15.04 15.44|Der 15.92 16|Computer 16.08 16.48|ist 16.56 16.64|sich 16.693 16.8|ganz 16.88 17.12|sicher. 17.227 17.52|Meldet 17.92 18.24|Petrow 18.36 18.64|das 18.72 18.88|weiter, 18.96 19.44|schießt 19.48 19.76|Moskau 19.84 20.08|vielleicht 20.16 20.48|zurück. 20.52 20.88|Doch 21.36 21.52|nur 21.6 21.76|fünf 21.84 22.16|Raketen? 22.24 22.96|Für 23.2 23.28|einen 23.36 23.52|Weltuntergang 23.6 24.32|ist 24.36 24.4|das 24.48 24.64|ziemlich 24.72 25.04|geizig. 25.12 25.84|Also 26.08 26.32|meldet 26.44 26.64|er: 26.72 26.96|Fehlalarm. 27.28 28.24|Sicher 28.56 28.88|ist 28.96 29.12|er 29.16 29.2|sich 29.24 29.44|nicht. 29.48 29.84|Entweder 30.24 30.64|er 30.72 30.8|hat 30.88 30.96|recht. 31.04 31.44|Oder 31.76 32|es 32.08 32.24|beschwert 32.36 32.64|sich 32.68 32.8|keiner 32.88 33.12|mehr. 33.2 33.64|Nichts 33.92 34.24|passiert. 34.36 34.8|Der 35.2 35.28|Angreifer 35.36 35.92|war 36.08 36.16|die 36.24 36.32|Sonne. 36.4 36.92|Sie 37.12 37.28|schien 37.32 37.52|auf 37.6 37.68|ein 37.76 37.84|paar 37.88 38|Wolken. 38.04 38.48|Und 38.96 39.04|der 39.12 39.2|Retter 39.28 39.44|der 39.52 39.6|Welt? 39.68 40|Bekommt 40.32 40.64|eine 40.68 40.88|Rüge. 40.96 41.48|Er 41.68 41.76|hat 41.84 41.92|das 41.96 42|Protokoll 42.08 42.56|nicht 42.6 42.72|ausgefüllt. 42.8 43.6|Seine 43.84 44|Ausrede: 44.08 44.64|Er 45.04 45.12|hatte 45.2 45.36|keine 45.4 45.6|Hand 45.68 45.84|frei. 45.92 46.56"
WP="Fehlalarm. .16 .96|Ich 1.707 1.76|hatte 1.8 2|keine 2.04 2.24|Hand 2.36 2.48|frei. 2.64 3.12"
les=lambda s:[(a.rsplit(' ',2)[0],float(a.rsplit(' ',2)[1]),float(a.rsplit(' ',2)[2])) for a in s.split('|')]
Q=dict(stimme=les(WN),petrow=les(WP))
def ton(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
hu={}
for n in Q: x=ton(n);k=int(.01*SR);e=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same'));hu[n]=20*np.log10(e+1e-6)-20*np.log10(np.percentile(e,95))
def saetze(n):
    o=[];L=[]
    for w in Q[n]:
        L.append(w)
        if w[0][-1] in '.?:!': o.append(L);L=[]
    return o
SN,SP=saetze('stimme'),saetze('petrow')
def grenzen(n,s,vor,nach):          # echte Kanten des Satzes im Ton (38 dB unter laut)
    h=hu[n];a,b=max(vor,s[0][1]-.2),min(nach,s[-1][2]+.3);i=np.arange(int(a*SR),min(len(h),int(b*SR)));l=i[h[i]>-34];return l[0]/SR,l[-1]/SR
plan=[('N',0,0),('N',1,.12),('N',2,.20),('N',3,.12),('N',4,.24),('N',5,.16),('N',6,.28),('N',7,.26),('N',8,.16),('N',9,.26),('N',10,.14),('N',11,.24),('P',0,.20),('N',13,.30),('N',14,.20),('N',15,.24),('N',16,1.15),('N',17,.34),('N',18,.12),('N',19,.30),('N',20,.14),('N',21,.18),('N',22,.24),('P',1,.42)]
st,wo,t=[],[],.06
for wer,i,p in plan:
    n,S,T=('stimme',SN,TN) if wer=='N' else ('petrow',SP,TP);s=S[i];vor=(S[i-1][-1][2]+s[0][1])/2 if i else 0;nach=(s[-1][2]+S[i+1][0][1])/2 if i+1<len(S) else 1e9
    if wer=='P': vor,nach=((0,1.3),(1.4,9))[i]
    a,b=grenzen(n,s,vor,nach);t+=p;L=[]
    for j,(w,x,y) in enumerate(s): x=max(x,a) if j else a;y=min(b,s[j+1][1]-.03) if j+1<len(s) else b;L.append([w,round(t+(x-a)/T,3),round(t+(y-a)/T,3)])
    st.append(dict(quelle=n,von=round(a,3),bis=round(b-.03,3),ab=round(t,3),tempo=T,text=' '.join(w[0] for w in s)));wo.append(dict(wer=wer,worte=L));t+=(b-a)/T
AUS=1.25;D=round((t+.78+AUS)*30)/30
json.dump(dict(stimme=st,worte=wo,dauer=D,heben=[]),open(H+'/schnitt.json','w'),ensure_ascii=False,indent=1)
for i,s in enumerate(st): print(i,wo[i]['wer'],s['ab'],round(s['ab']+(s['bis']-s['von'])/s['tempo'],2),s['text'])
print('Laenge',D)
