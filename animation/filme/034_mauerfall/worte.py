# Untertitel aus ton/plan.json: worte.py -> worte.js und film.json.  *G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel, _ = zwei Wörter zusammen; der Chef am Telefon spricht kursiv
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]; ZEIG = {}
T = """Tor / auf!*G | Tor / auf!*G | Abwarten!*G | Tor / auf!*G | Macht das / Tor_auf!*G | Abwarten,*G | hab_ich / gesagt!*G"""; WA = W; W = [w for w in W if w[2] < next(a for n, a, _ in P['schnitt'] if n == 'ende')]       # „Hallo?“ steht als Sprechblase am Hörer (auflagen.js)
i, O = 0, []
for gr in T.split('|'):
    w, neu, r = [], '', 0
    for k in gr.split():
        if k == '/': neu = 'neu'; continue
        k, g = (k[:-2], 'gross') if k.endswith('*G') else (k, neu); neu = ''; te = k.split('_'); a = W[i]
        for x in te: assert W[i][1].strip('.,:?!') == x.strip('.,:?!'), (W[i], x); e = W[i][3]; r = W[i][0] == 'C'; i += 1
        w.append([' '.join(ZEIG.get(x, x) for x in te), a[2], g])
    t = w[-1][0]; w[-1][0] = t if t[-1] in '?:…' else t.rstrip('.,'); O.append(dict(r=int(r), e=e, w=w))
assert i == len(W), (i, len(W))
HOCH = {}
for o in O:
    o['o'] = next((v for a, v in HOCH.items() if ' '.join(x[0] for x in o['w']).startswith(a)), 0)
    o['w'][0][0] = '„' + o['w'][0][0]; o['w'][-1][0] += '“'
open(H + '/worte.js', 'w').write('// Untertitel des ganzen Films: r = der Chef spricht, w = [Wort, Zeit im Film, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n' + '// Wortzeiten je Szene (Filmzeit) und Szenenanfänge\nconst ZEIT = ' + json.dumps({x[0]: {w[1].strip('.,:?!'): w[2] for w in reversed(WA) if x[1] - 1e-6 <= w[2] < x[2]} for x in P['schnitt']}, ensure_ascii=False) + ', ANF = ' + json.dumps({x[0]: x[1] for x in P['schnitt']}) + ', ENDE = ' + json.dumps({x[0]: x[2] for x in P['schnitt']}) + ';\n')
json.dump(dict(schnitt=[[*x, 0, 0] for x in P['schnitt']], teile=[[0, 0, 99]], dauer=P['dauer'], stoss=sorted([x[1] for x in P['schnitt']])), open(H + '/film.json', 'w')); print(len(O), 'Untertitel'); [print(round(o['w'][0][1], 2), round(o['e'], 2), ' '.join(x[0] + ('*' if x[2] == 'gross' else '') for x in o['w'])) for o in O]
