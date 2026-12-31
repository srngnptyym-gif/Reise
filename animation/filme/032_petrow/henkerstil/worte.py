# Untertitel aus ton/plan.json: worte.py -> worte.js und film.json.  *G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel, _ = zwei Wörter zusammen; Petrow spricht kursiv
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]; ZEIG = {'neunzehnhundertdreiundachtzig.': '1983', 'fünf.': '5', 'fünf': '5'}
T = """Der Computer*G / meldet den | Weltuntergang.*G | Und / Stanislaw_Petrow*G | hat / Nachtschicht.*G | Sowjetunion,*G | neunzehnhundertdreiundachtzig.*G | Eigentlich / hätte er | heute frei.*G | Eine amerikanische / Atomrakete*G | ist im / Anflug.*G | Dann / noch_eine.*G | Dann sind es / fünf.*G | Der Computer / ist sich | ganz / sicher.*G | Meldet Petrow / das weiter,*G | schießt / Moskau*G | vielleicht / zurück.*G | Doch nur / fünf*G / Raketen? | Für einen / Weltuntergang*G | ist das ziemlich / geizig.*G | Also / meldet er: | Fehlalarm.*G | Sicher ist er / sich nicht.*G | Entweder er / hat_recht.*G | Oder es / beschwert sich | keiner_mehr.*G | Nichts*G / passiert. | Der Angreifer*G | war die / Sonne.*G | Sie schien auf / ein paar | Wolken.*G | Und der / Retter*G / der Welt? | Bekommt eine / Rüge.*G | Er hat das / Protokoll*G | nicht / ausgefüllt.*G | Seine / Ausrede:*G | Ich hatte | keine_Hand*G / frei."""
i, O = 0, []
for gr in T.split('|'):
    w, neu, r = [], '', 0
    for k in gr.split():
        if k == '/': neu = 'neu'; continue
        k, g = (k[:-2], 'gross') if k.endswith('*G') else (k, neu); neu = ''; te = k.split('_'); a = W[i]
        for x in te: assert W[i][1].strip('.,:?') == x.strip('.,:?'), (W[i], x); e = W[i][3]; r = W[i][0] != 'N'; i += 1
        w.append([' '.join(ZEIG.get(x, x) for x in te), a[2], g])
    t = w[-1][0]; w[-1][0] = t if t[-1] in '?:' else t.rstrip('.,'); O.append(dict(r=int(r), e=e, w=w))
assert i == len(W), (i, len(W))
HOCH = {'Sicher ist er': 48}       # die Münze bleibt frei
for o in O:
    o['o'] = next((v for a, v in HOCH.items() if ' '.join(x[0] for x in o['w']).startswith(a)), 0)
    if o['r']: o['w'][0][0] = '„' + o['w'][0][0]; o['w'][-1][0] += '“'
open(H + '/worte.js', 'w').write('// Untertitel des ganzen Films: r = der Markgraf spricht, w = [Wort, Zeit im Film, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n' + '// Wortzeiten je Szene (Filmzeit) und Szenenanfänge\nconst ZEIT = ' + json.dumps({x[0]: {w[1].strip('.,:?'): w[2] for w in reversed(W) if x[1] - 1e-6 <= w[2] < x[2]} for x in P['schnitt']}, ensure_ascii=False) + ', ANF = ' + json.dumps({x[0]: x[1] for x in P['schnitt']}) + ', ENDE = ' + json.dumps({x[0]: x[2] for x in P['schnitt']}) + ';\n')
json.dump(dict(schnitt=[[*x, 0, 0] for x in P['schnitt']], teile=[[0, 0, 99]], dauer=P['dauer'], stoss=sorted([x[1] for x in P['schnitt']])), open(H + '/film.json', 'w')); print(len(O), 'Untertitel'); [print(round(o['w'][0][1], 2), round(o['e'], 2), ' '.join(x[0] + ('*' if x[2] == 'gross' else '') for x in o['w'])) for o in O]
