# Untertitel aus ton/plan.json: worte.py -> worte.js und film.json.  *G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel, _ = zwei Wörter zusammen
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/../ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]; ZEIG = {'neunzehn': '19', 'zwei.': '2'}
T = """Montag*G | köpft er dich. | Dienstag*G | flickt er deinen / Nachbarn zusammen. | Franz_Schmidt,*G | Henker*G / von Nürnberg. | Beworben hat / er sich nie.*G | Schuld ist ein / Zeigefinger.*G | Hof,_1553.*G | Ein Markgraf will | drei_Männer*G / hängen. | Sofort.*G | Nur hat die Stadt | keinen_Henker.*G | Also zeigt er | in die Menge.*G | Du_da.*G | Es trifft den Vater*G / von Franz. | Einen / Vogelfänger.*G | Er sagt Nein.*G | Dann hängst_du*G / mit. | Also tut_er_es.*G | Und wird es nie_wieder*G / los. | Keiner*G / gibt ihm | mehr die Hand.*G | Wer einen Henker / berührt,*G | gilt selbst als ehrlos.*G | Auch sein Sohn*G | darf fast nichts / anderes werden. | Andere lernen mit | neunzehn Bäcker.*G | Franz lernt | Köpfen.*G | Und er schreibt / jede_Hinrichtung*G / auf. | 45_Jahre*G / lang. | Nur: wozu*G | führt ein Henker / Tagebuch?*G | Das erfährst du in | Teil_zwei.*G"""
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
HOCH = {'Beworben hat': -330, 'Schuld ist': -370, 'Und wird': 50, 'Wer einen': -430, 'Andere lernen': 50, '19 Bäcker': 50, 'Franz lernt': -360, 'Köpfen': -360, 'Nur: wozu': -260, 'führt ein': -260, 'Das erfährst': -260, 'Teil 2': -260}       # hier läge die Schrift sonst genau auf dem Wichtigsten im Bild (Hand, Finger, Brot, Buch)
for o in O:
    o['o'] = next((v for a, v in HOCH.items() if ' '.join(x[0] for x in o['w']).startswith(a)), 0)
    if o['r']: o['w'][0][0] = '„' + o['w'][0][0]; o['w'][-1][0] += '“'
open(H + '/worte.js', 'w').write('// Untertitel des ganzen Films: r = der Markgraf spricht, w = [Wort, Zeit im Film, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n')
json.dump(dict(schnitt=[[*x, 0, 0] for x in P['schnitt']], teile=[[0, 0, 99]], dauer=P['dauer'], stoss=sorted([x[1] for x in P['schnitt']])), open(H + '/film.json', 'w')); print(len(O), 'Untertitel'); [print(round(o['w'][0][1], 2), round(o['e'], 2), ' '.join(x[0] + ('*' if x[2] == 'gross' else '') for x in o['w'])) for o in O]
