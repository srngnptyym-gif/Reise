# Untertitel aus ton/plan.json: worte.py -> worte.js und film.json.  G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/../ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]
T = """Wenn er bei dir klopft,*G | ist es oft schon zu_spät.*G | Rom, 1656.*G | Die Pest tobt.*G | Und er soll helfen: | der Pestdoktor.*G | Sein Schnabel steckt | voller Kräuter.*G | Denn damals glaubt man: | Gestank*G / macht krank. | Nicht~… atmen.*G | Anfassen? | Lieber nicht.*G | Dafür hat er den Stock.*G | Doch den wahren Täter*G | übersieht er. | Direkt vor seinen Füßen:*G | der Floh*G / im Rattenfell. | Das versteht man erst | 240*G / Jahre später. | Und das Verrückte:*G | Sein Mantel ist / voller Wachs.*G | Da kommt kaum / ein Floh durch. | Das hat ihn wohl geschützt.*G | Aus dem völlig | falschen*G / Grund. | Der Nächste,*G | bitte."""
i, O = 0, []
for gr in T.split('|'):
    w, neu, r = [], '', 0
    for k in gr.split():
        if k == '/': neu = 'neu'; continue
        k, g = (k[:-2], 'gross') if k.endswith('*G') else (k, neu); neu = ''; te = [y.replace('~', ' ') for y in k.split('_')]; a = W[i]
        for x in te: assert W[i][1].strip('.,:?') == x.strip('.,:?'), (W[i], x); e = W[i][3]; r = W[i][0] == 'D'; i += 1
        w.append([' '.join(te), a[2], g])
    t = w[-1][0]; w[-1][0] = t if t[-1] in '?:' else t.rstrip('.,'); O.append(dict(r=int(r), e=e, w=w))
assert i == len(W), (i, len(W))
D = [o for o in O if o['r']]       # Anführungszeichen beim Doktor: auf beim ersten, zu beim letzten Stück eines Satzes
for a, b in ((0, 0), (1, 2)): D[a]['w'][0][0] = '„' + D[a]['w'][0][0]; D[b]['w'][-1][0] += '“'
open(H + '/worte.js', 'w').write('// Untertitel des ganzen Films: r = der Doktor spricht, w = [Wort, Zeit im Film, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n'); EX = {'klopf': 30, 'stock': 36}
json.dump(dict(schnitt=[[*x, 0, 0] for x in P['schnitt']], teile=[[0, 0, 99]], dauer=P['dauer'], stoss=sorted([x[1] for x in P['schnitt']] + [x[1] + EX[x[0]] / 24 for x in P['schnitt'] if x[0] in EX])), open(H + '/film.json', 'w')); print(len(O), 'Untertitel'); [print(round(o['w'][0][1], 2), round(o['e'], 2), ' '.join(x[0] + ('*' if x[2] == 'gross' else '') for x in o['w'])) for o in O]
