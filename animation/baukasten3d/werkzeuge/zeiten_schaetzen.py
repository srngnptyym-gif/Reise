# python3 werkzeuge/zeiten_schaetzen.py <film> [gesamt=38]    schaetzt Wortzeiten aus filme/<film>/text.txt, damit man schon ohne Stimme bauen kann
# text.txt: je Zeile ein Satz,  "N: Text"  fuer den Erzaehler,  "F: Text"  fuer eine Figur
import json,re,sys,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../filme',sys.argv[1]);TOT=float(sys.argv[2]) if len(sys.argv)>2 else 38
L=[(z[0],z[2:].strip()) for z in open(D+'/text.txt',encoding='utf8').read().splitlines() if re.match(r'^[A-Z]:',z)]
def lauf(k,p=.27):
    t=.06;out=[]
    for who,s in L:
        w=[]
        for x in s.split():
            d=(.10+.046*len(re.sub(r'\W','',x)))*k;w.append([x,round(t,3),round(t+d,3)]);t+=d+.015;t+=p*k if x[-1] in '.?!' else p*.45*k if x[-1] in ',:' else 0
        out.append(dict(who=who,w=w))
    return t,out
k=1.
for _ in range(30): t,o=lauf(k);k*=(TOT-.9)/t
json.dump(dict(total=TOT,lines=o,env=[]),open(D+'/tl.json','w'),ensure_ascii=False);[print(i,l['who'],l['w'][0][1],l['w'][-1][2],' '.join(q[0] for q in l['w'])) for i,l in enumerate(o)]
if k<.75 or k>1.5: print('Achtung: Sprechtempo weicht stark ab, Text ist fuer',TOT,'s zu',('lang' if k<1 else 'kurz'))
