# Schnittplan für beide Teile auf EINER Zeitleiste: teil1.mp3 und teil2.mp3 mit Pausen aneinandersetzen -> schnitt.json (Ton) und plan.json (Szenen, Wortzeiten, Naht).
# Die Naht liegt in der Lautlücke zwischen „Und“ und „der Sultan ist tot“ (teil2.mp3, 1,89 s) und genau auf einer Bildgrenze. Gerechnet und gemischt wird alles zusammen, erst der fertige Film wird dort getrennt.
import json,os,subprocess,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);from worte_roh import T1,T2,T1B,les
SR=16000;TN=1.08;NAHT_ROH=1.89;hu={}
for q in('teil1','teil2','teil1b'):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{q}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32);k=160;e=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same'));hu[q]=20*np.log10(e+1e-6)-20*np.log10(np.percentile(e,95))
SN=[]
for q,T in(('teil1',T1),('teil2',T2)):
    L=[]
    for w in les(T):
        L.append(w)
        if w[0][-1] in '.?!': SN.append((q,L));L=[]
# Pause (Sekunden) vor jedem Satz; 29 ist „Und der Sultan ist tot.“
PA=dict(enumerate([.06,.14,.18, .22,.22, .28,.16,.18, .28,.24, .28,.18, .26,.12,.24, .40,.16, .44,.14,.10, .16,.12,.18,.20, .36,.24, 1.15,.24, .36,.18,.26, .30,.18,.26, .44,.34,.22, .36,.14, .40,.18,.22, .36,.22,.34,.24, .46, .34,.34, .36,.20, .30,.24,.12, .42,.30]))
t=0.;st=[];wo=[];W={};NAHT=None
for n,(qu,s) in enumerate(SN):
    h=hu[qu];vor=(SN[n-1][1][-1][2]+s[0][1])/2 if n and SN[n-1][0]==qu else 0;nach=(s[-1][2]+SN[n+1][1][0][1])/2 if n+1<len(SN) and SN[n+1][0]==qu else 99;a,b=max(vor,s[0][1]-.12),min(nach,s[-1][2]+.25);i=np.arange(int(a*SR),min(len(h),int(b*SR)));l=i[h[i]>-34];a,b=l[0]/SR,l[-1]/SR;t+=PA[n]
    if qu=='teil2' and s[0][0]=='Und' and NAHT is None: z=t+(NAHT_ROH-a)/TN;r=np.ceil(z*24)/24;t+=r-z;NAHT=round(r*24)/24
    L=[]
    for j,(w,u,v) in enumerate(s): u=max(u,a) if j else a;v=min(b,s[j+1][1]-.03) if j+1<len(s) else b;L.append([w,round(t+(u-a)/TN,3),round(t+(max(v,u+.05)-a)/TN,3)])
    st.append(dict(wer='N',quelle=qu,von=round(a,4),bis=round(b,4),ab=round(t,4),tempo=TN,text=' '.join(w[0] for w in s)));wo.append(dict(wer='N',worte=L));W[n]=L;t+=(b-a)/TN
w_=lambda n,wort=None,d=0.: (W[n][0][1] if wort is None else next(x[1] for x in W[n] if x[0].strip('.,:')==wort))+d
e_=lambda n,d=0.: W[n][-1][2]+d
# ---- Szenen: (Name, Anfang)
A=[('schleich',0.),('turban',w_(1,None,-.06)),('lager',w_(2,None,-.06)),('zaehne',w_(3,None,-.10)),('plan',w_(4,None,-.08)),('sultan',w_(5,None,-.10)),('land',w_(6,None,-.06)),('heer',w_(7,None,-.08)),
 ('huegel',w_(8,None,-.12)),('koenig',w_(9,None,-.10)),('wachen',w_(10,None,-.12)),('tuerkisch',w_(11,None,-.08)),('geisel',w_(12,None,-.12)),('bruder',w_(14,None,-.10)),('groesstes',w_(15,None,-.12)),
 ('beben_',w_(17,None,-.22)),('reiter',w_(18,None,-.08)),('vorneweg',w_(19,None,-.08)),('ritt',w_(20,None,-.06)),('hundert',w_(21,None,-.06)),('fuenfzig',w_(22,None,-.06)),('zehn',w_(23,None,-.06)),
 ('schlitz',w_(24,None,-.10)),('still',w_(25,None,-.14)),('bett',w_(26,None,-.10)),('naht',w_(27,None,-.10)),
 ('haelt',w_(30,None,-.06)),('licht_',w_(31,None,-.08)),('dreissig',w_(33,None,-.08)),('falsch',w_(34,None,-.12)),('minister',w_(35,None,-.06)),('wach',w_(36,None,-.10)),('flucht',w_(37,None,-.12)),
 ('zug',w_(39,None,-.14)),('tor_',w_(40,None,-.08)),('wald',w_(42,None,-.14)),('pfaehle',w_(44,None,-.08)),('kehrt',w_(46,None,-.18)),('sieger',w_(47,None,-.12)),
 ('bleibt',w_(49,None,-.12)),('radu',w_(50,None,-.06)),('frieden',w_(51,None,-.10)),('gehen_',w_(52,None,-.10)),('leer_',w_(54,None,-.14)),('hand',w_(55,None,-.06)),('aus',t+1.25)]
bi=lambda v:round(v*24)/24;E=bi(t+1.25+1.25);Z=[bi(v) for _,v in A]+[E]
# ---- Nachtrag (Wunsch des Nutzers, 02.01.): Teil 1 endet mit dem Hinweis auf Teil 2, Teil 2 beginnt noch einmal mit „Ein einziger Schlag.“ und läuft dann wie bisher. Alles ab diesem Satz rückt um ganze Bilder nach hinten
SZ_=[[n,Z[i],Z[i+1]] for i,(n,_) in enumerate(A)];nr=next(i for i,x in enumerate(st) if x['text']=='Ein einziger Schlag.');F0=np.floor((st[nr]['ab']-.06)*24)/24;L=les(T1B);h=hu['teil1b'];l=np.where(h>-34)[0];a,b=l[0]/SR,min(l[-1]/SR,2.72);t=wo[nr]['worte'][-1][2]+.34;ab=t
NEU=[[w,round(t+(max(u,a)-a)/TN,3),round(t+(min(max(v,u+.05),b)-a)/TN,3)] for w,u,v in L];E1=np.ceil((t+(b-a)/TN+.50)*24)/24;V=E1-F0;ZW=bi(ab-.08);ve=lambda x:dict(x,ab=round(x['ab']+V,4));vw=lambda x:dict(x,worte=[[w,round(u+V,3),round(v+V,3)] for w,u,v in x['worte']])
st=st[:nr+1]+[dict(wer='N',quelle='teil1b',von=round(a,4),bis=round(b,4),ab=round(ab,4),tempo=TN,text=' '.join(w[0] for w in L))]+[ve(x) for x in st[nr:]];wo=wo[:nr+1]+[dict(wer='N',worte=NEU)]+[vw(x) for x in wo[nr:]]
k=[x[0] for x in SZ_].index('naht');z0,z1=SZ_[k][1:];SZ_=SZ_[:k]+[['naht',z0,ZW],['warte',ZW,E1],['naht2',E1,z1+V]]+[[n,u+V,v+V] for n,u,v in SZ_[k+1:]];NAHT=float(E1);E=float(E+V);VERSATZ=float(V);print('Teil 2 beginnt mit Bild',round((F0-z0)*24),'von naht, Länge naht2',round((z1-F0)*24),'Bilder, Versatz',V)
json.dump(dict(stimme=st,worte=wo,dauer=E,heben=[],naht=NAHT),open(H+'/schnitt.json','w'),ensure_ascii=False,indent=1);json.dump(dict(schnitt=[[n,float(u),float(v)] for n,u,v in SZ_],worte=wo,dauer=E,naht=NAHT,versatz=VERSATZ),open(H+'/plan.json','w'),ensure_ascii=False)
print('Naht',NAHT,NAHT*24,'| Teil 1',NAHT,'s | Teil 2',E-NAHT,'s')
for n,u,v in SZ_: print(f'{n:10}{u:6.2f}{v-u:6.2f}  ',' | '.join(f"{s['ab']-u:.2f} {s['text']}" for s in st if u-.001<=s['ab']<v))
