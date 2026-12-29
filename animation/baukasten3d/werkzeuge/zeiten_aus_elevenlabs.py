# python3 werkzeuge/zeiten_aus_elevenlabs.py <film> name=antwort.json [name2=antwort2.json ...]
# macht aus den Antworten von ElevenLabs die Datei filme/<film>/ton/zeiten.json  (name = Sprecher wie in plan.json)
# versteht beides:  Sprachausgabe mit Zeiten (alignment mit characters + character_start_times_seconds)  und  Spracherkennung (words mit text, start, end)
import sys,json,os,re
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../filme',sys.argv[1],'ton');os.makedirs(D,exist_ok=True)
def woerter(j):
    if 'words' in j: return [dict(wort=w['text'].strip(),von=round(w['start'],3),bis=round(w['end'],3)) for w in j['words'] if w.get('type','word')=='word' and w['text'].strip()]
    a=j.get('alignment') or j;out=[];tag=False;cur=None
    for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
        if c=='[': tag=True                                  # Regieanweisungen wie [leise] werden nicht gesprochen
        if tag or c.isspace():
            if c==']': tag=False
            cur=None;continue
        if cur is None: cur=dict(wort='',von=round(s,3),bis=0);out.append(cur)
        cur['wort']+=c;cur['bis']=round(e,3)
    ok=[];                                                   # einzelne Satzzeichen wie ... oder - gehoeren zum Wort davor
    for w in out:
        if ok and not re.search(r'\w',w['wort']): ok[-1]['bis']=w['bis']
        else: ok.append(w)
    return ok
z={'hinweis':'Sekunden bei Tempo 1.0'}
for x in sys.argv[2:]:
    n,p=x.split('=',1);z[n]=woerter(json.load(open(p,encoding='utf8')));print(n,len(z[n]),'Woerter:',' '.join(w['wort'] for w in z[n])[:150])
json.dump(z,open(D+'/zeiten.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
