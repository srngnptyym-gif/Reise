# python3 werkzeuge/stimme.py <film>
# Schneidet die Sprachaufnahmen zu, kuerzt Pausen, macht Tempo 1,14, trifft die Gesamtlaenge genau.
# braucht  filme/<film>/ton/plan.json, zeiten.json und die Aufnahmen;  schreibt ton/stimme.wav und tl.json (daran haengt der ganze Film)
import sys,os,json,subprocess,numpy as np,soundfile as sf
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../filme',sys.argv[1]);A=D+'/ton/';SR=44100;FPS=30
P=json.load(open(A+'plan.json'));Z=json.load(open(A+'zeiten.json'));TEMPO=P.get('tempo',1.14);TOTAL=P['gesamt'];LEAD=P.get('vorlauf',.06)
def ff(src,af,dst): subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',af,'-ac','1','-ar',str(SR),'-c:a','pcm_f32le',dst],check=True)
def pegel(x): e=np.sqrt(np.convolve(x**2,np.ones(4410)/4410,'same'));v=e[e>e.max()*.15];return np.sqrt((v**2).mean())
src,reg={},{}
for n,o in P['sprecher'].items():
    ff(A+o['datei'],'highpass=f=65,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=1',A+'_a.wav');src[n],_=sf.read(A+'_a.wav')
ref=pegel(src[next(iter(src))])
for n,o in P['sprecher'].items():
    x=src[n]=src[n]*ref/pegel(src[n])*o.get('pegel',1);h=SR//100;m=len(x)//h;e=20*np.log10(np.sqrt((x[:m*h].reshape(m,h)**2).mean(1))+1e-9);on=e>np.percentile(e,95)-32
    R=[]                                                     # Stellen, an denen wirklich gesprochen wird
    for i in np.flatnonzero(on):
        if R and i-R[-1][1]<=P.get('luecke_ms',170)/10: R[-1][1]=i
        else: R.append([i,i])
    reg[n]=[[max(0,a*.01-.02),b*.01+.03] for a,b in R if b-a>=4]
stk=[];wort=[];pos={n:0 for n in src}                        # Stuecke: Sprecher, von, bis, Pause danach, fest?
for si,s in enumerate(P['saetze']):
    n,k=s[0],s[1];o=s[2] if len(s)>2 else {};ws=Z[n][pos[n]:pos[n]+k];assert len(ws)==k,f'Satz {si}: zu wenige Woerter in zeiten.json';pos[n]+=k;akt=None
    for w in ws:
        q=(w['von']+min(w['bis'],w['von']+.6))/2;g=min(reg[n],key=lambda g:0 if g[0]<=q<=g[1] else min(abs(q-g[0]),abs(q-g[1])))
        if akt!=g: stk.append([n,g[0],g[1],P.get('pause_innen',.12),0,g]);akt=g
        wort.append((si,w['wort'],len(stk)-1,w['von'],w['bis']))
    stk[-1][3]=o.get('pause',P.get('pause_satz',.15));stk[-1][4]=int('pause' in o)
for n in src: assert pos[n]==len(Z[n]),f'{n}: {len(Z[n])-pos[n]} Woerter bleiben uebrig, saetze in plan.json pruefen'
for i in range(1,len(stk)):                                  # ein Sprechstueck, zwei Saetze: an der Wortgrenze teilen
    a,b=stk[i-1],stk[i]
    if a[5] is b[5]: t=min(v for s,_,j,v,_ in wort if j==i)-.02;a[2]=b[1]=t;a[3]=min(a[3],.05) if not a[4] else a[3]
net=sum((s[2]-s[1])/TEMPO for s in stk);fest=sum(s[3] for s in stk if s[4])+LEAD;frei=sum(s[3] for s in stk if not s[4]);k=(TOTAL-net-fest)/frei
print(f'{len(stk)} Stuecke, reine Sprache {net:.2f} s, feste Pausen {fest:.2f} s, uebrige Pausen mal {k:.2f}')
if not .35<k<2.5: sys.exit('Passt nicht: gesamt, tempo oder pausen in plan.json aendern (oder den Text kuerzen)')
N=int(TOTAL*SR);out=np.zeros(N+SR);t=LEAD;T0=[]
for n,a,b,g,f,_ in stk:
    tail=.06;x=src[n][int(a*SR):int((b+tail)*SR)];sf.write(A+'_p.wav',x,SR,subtype='FLOAT');ff(A+'_p.wav',f'atempo={TEMPO}',A+'_q.wav');y,_=sf.read(A+'_q.wav');r=int(.006*SR);m=min(len(y)//3,int(tail/TEMPO*SR));y[:r]*=np.linspace(0,1,r);y[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2
    s=int(t*SR);y=y[:len(out)-s];out[s:s+len(y)]+=y;T0.append(t);t+=(b-a)/TEMPO+(g if f else g*k)
out=out[:N];L=[dict(who=P['sprecher'][s[0]].get('figur','N'),w=[]) for s in P['saetze']]
for si,w,j,v,b in wort:
    _,a,e=stk[j][:3];c=lambda x:T0[j]+(min(max(x,a),e)-a)/TEMPO;x=c(v);q=L[si]['w'];x=max(x,q[-1][1]+.03) if q else x;q.append([w,round(x,3),round(max(c(b),x+.08),3)])
h=SR//FPS;nf=int(TOTAL*FPS);r=np.array([np.sqrt((out[i*h:(i+1)*h]**2).mean()+1e-12) for i in range(nf)]);env=np.clip((20*np.log10(r)+40)/26,0,1)
json.dump(dict(total=TOTAL,lines=L,env=[round(float(e),3) for e in env]),open(D+'/tl.json','w'),ensure_ascii=False);sf.write(A+'stimme.wav',out,SR,subtype='FLOAT')
for f in('_a.wav','_p.wav','_q.wav'): os.path.exists(A+f) and os.remove(A+f)
for i,l in enumerate(L): print(f"{i:2d} {l['who']} {l['w'][0][1]:6.2f} bis {l['w'][-1][2]:6.2f}  {' '.join(q[0] for q in l['w'])}")
