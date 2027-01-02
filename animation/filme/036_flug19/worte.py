# Untertitel aus ton/plan.json: worte.py -> worte.js und film.json.  *G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel, _ = zwei Wörter zusammen; der Funk ist kursiv
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]; ZEIG = {}
T = """Meine / Kompasse*G / sind_kaputt!*G | Das war / dein_Anführer.*G | Du fliegst / ihm_hinterher.*G | Bermudadreieck.*G | Fünf / Flugzeuge,*G | unter euch / nur_Meer.*G | Sprit für / vier_Stunden.*G | Dein / Kompass*G / geht noch. | Er zeigt / nach_Hause:*G | nach / Westen.*G | Alle / nach_Osten!*G | Eigentlich / nur eine / Übung.*G | Thema: / Orientierung.*G | Also / weg_vom_Land.*G | Noch / drei_Stunden.*G | Verdammt,*G / nach_Westen!*G | Das hat / wirklich_einer*G / gefunkt. | Und ihr / dreht_um!*G | Noch / zwei_Stunden.*G | Umdrehen!*G / Nach_Osten!*G | Raus / in_die_Nacht.*G | Noch / eine_Stunde.*G | Geht einem / der_Sprit_aus,*G | gehen wir / alle_runter.*G | A:*G / Du bleibst / bei ihm. | B:*G / Du drehst / allein ab. | Dann / Stille.*G | Ob einer / abgedreht_ist?*G | Weiß / keiner.*G | Bis heute / fehlt_jede_Spur.*G | Nur dein / Kompass*G / hatte recht. | Im Westen / lag_Florida.*G"""; WA = W
i, O = 0, []
for gr in T.split('|'):
    w, neu, r = [], '', 0
    for k in gr.split():
        if k == '/': neu = 'neu'; continue
        k, g = (k[:-2], 'gross') if k.endswith('*G') else (k, neu); neu = ''; te = k.split('_'); a = W[i]
        for x in te: assert W[i][1].strip('.,:?!…') == x.strip('.,:?!…'), (W[i], x); e = W[i][3]; r = dict(N=0, A=1, K=1)[W[i][0]]; i += 1
        w.append([' '.join(ZEIG.get(x, x) for x in te), a[2], g])
    t = w[-1][0]; w[-1][0] = t if t[-1] in '?…' or t[-1] == ':' and w[-1][2] != 'gross' else t.rstrip('.,'); O.append(dict(r=int(r), e=e, w=w))
assert i == len(W), (i, len(W))
HOCH = {}
for o in O:
    o['o'] = next((v for a, v in HOCH.items() if ' '.join(x[0] for x in o['w']).startswith(a)), 0)
    if o['r']: o['w'][0][0] = '„' + o['w'][0][0]; o['w'][-1][0] += '“'
open(H + '/worte.js', 'w').write('// Untertitel des ganzen Films: r: 0 Erzähler, 1 Funk, w = [Wort, Zeit im Film, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n' + '// Wortzeiten je Szene (Filmzeit) und Szenenanfänge\nconst ZEIT = ' + json.dumps({x[0]: {w[1].strip('.,:?!…'): w[2] for w in reversed(WA) if x[1] - 1e-6 <= w[2] < x[2]} for x in P['schnitt']}, ensure_ascii=False) + ', ANF = ' + json.dumps({x[0]: x[1] for x in P['schnitt']}) + ', ENDE = ' + json.dumps({x[0]: x[2] for x in P['schnitt']}) + ';\n')
json.dump(dict(schnitt=[[*x, 0, 0] for x in P['schnitt']], teile=[[0, 0, 99]], dauer=P['dauer'], stoss=sorted([x[1] for x in P['schnitt']])), open(H + '/film.json', 'w')); print(len(O), 'Untertitel'); [print(round(o['w'][0][1], 2), round(o['e'], 2), ' '.join(x[0] + ('*' if x[2] == 'gross' else '') for x in o['w'])) for o in O]
