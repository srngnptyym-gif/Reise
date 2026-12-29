# Untertitel für Teil 3 aus ton/plan.json: worte.py -> worte.js und film.json.  *G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel, _ = zwei Wörter zusammen
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]; ZEIG = {'Sechzehnhundertsiebzehn': '1617', 'Fünfzehntausend': '15.000', 'siebzig': '70', 'Dreizehn': '13', 'sechzehnhundertvierundzwanzig.': '1624'}
T = """Dieser Arzt*G / hat früher | Köpfe*G / abgeschlagen.*G | Eine / ruhige_Hand*G | hatte er also. | Franz_Schmidt*G / war der | Henker*G / von Nürnberg. | Sechzehnhundertsiebzehn*G | legt er / das Schwert weg.*G | Ab jetzt sollen / seine Kunden | überleben.*G | Fünfzehntausend*G / Patienten, | sagt er / selbst.*G | Nur die Schande*G / bleibt. | An ihm*G | und an / seinen Kindern.*G | Mit siebzig*G / schreibt er | deshalb / einen Brief.*G | Dreizehn_Seiten.*G | Über den / Vater,*G | die / Kinder,*G | die / Schande.*G | Empfänger: | der Kaiser.*G | Dann / wartet er.*G | September / sechzehnhundertvierundzwanzig.*G | Die Antwort*G / ist da. | Der Kaiser*G / gibt ihm | die Ehre*G / zurück. | Ihm*G | und seinen / Kindern.*G | Zehn Jahre / später | wird er prächtig / begraben.*G | Seine Kinder*G / durften werden, | was sie / wollten.*G | Er*G / durfte das | nie.*G"""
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
HOCH = {'wird er': 30, 'Köpfe': 40}       # hier läge die Schrift sonst genau auf dem Wichtigsten im Bild
for o in O:
    o['o'] = next((v for a, v in HOCH.items() if ' '.join(x[0] for x in o['w']).startswith(a)), 0)
    if o['r']: o['w'][0][0] = '„' + o['w'][0][0]; o['w'][-1][0] += '“'
open(H + '/worte.js', 'w').write('// Untertitel des ganzen Films: r = der Markgraf spricht, w = [Wort, Zeit im Film, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n' + '// Wortzeiten je Szene (Filmzeit) und Szenenanfänge\nconst ZEIT = ' + json.dumps({x[0]: {w[1].strip('.,:?'): w[2] for w in reversed(W) if x[1] - 1e-6 <= w[2] < x[2]} for x in P['schnitt']}, ensure_ascii=False) + ', ANF = ' + json.dumps({x[0]: x[1] for x in P['schnitt']}) + ', ENDE = ' + json.dumps({x[0]: x[2] for x in P['schnitt']}) + ';\n')
json.dump(dict(schnitt=[[*x, 0, 0] for x in P['schnitt']], teile=[[0, 0, 99]], dauer=P['dauer'], stoss=sorted([x[1] for x in P['schnitt']])), open(H + '/film.json', 'w')); print(len(O), 'Untertitel'); [print(round(o['w'][0][1], 2), round(o['e'], 2), ' '.join(x[0] + ('*' if x[2] == 'gross' else '') for x in o['w'])) for o in O]
