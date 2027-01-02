# Untertitel aus ton/plan.json: worte.py -> worte.js und film.json.  *G = groß in Signalfarbe, / = neue Zeile, | = nächster Untertitel, _ = zwei Wörter zusammen
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/ton/plan.json')); W = [(b['wer'], *w) for b in P['worte'] for w in b['worte']]; ZEIG = {}
T = """Das ist / der echte / Dracula.*G | Verkleidet.*G | Mitten_im / Lager*G / seines_Todfeinds. | Fangzähne*G / hat er keine. | Aber einen / Plan:*G | Heute Nacht / stirbt / der_Sultan.*G | Der hat / Konstantinopel*G / erobert. | Jetzt will er / Draculas_Land.*G | Und er hat / alle*G / mitgebracht. | Zu_viele*G / für eine / Schlacht. | Aber / ohne_Sultan*G / kein Krieg. | Also spaziert er / an_den_Wachen*G / vorbei. | Er spricht ja / Türkisch.*G | Als Kind / war er / Geisel*G / beim Sultan. | Mit seinem / kleinen_Bruder.*G | Merk dir / den.*G | Da: / das größte / Zelt.*G | Das merkt / er sich. | Nachts / bebt*G / der Boden. | Tausende / Reiter.*G | Dracula / vorneweg.*G | Er will nur / dieses_eine*G / Zelt. | Hundert*G / Schritte. | Fünfzig.*G | Zehn.*G | Er schlitzt / die_Plane*G / auf. | Stille.*G | Im Bett / richtet sich / jemand_auf.*G | Das Schwert / ist_oben.*G | Ein einziger / Schlag.*G | Ob er / zuschlägt,*G | erfährst du / in_Teil_2.*G | Ein einziger / Schlag.*G | Und der Sultan / ist_tot.*G | So hat es / der echte / Dracula*G / geplant. | Dann fällt Licht / aufs_Bett.*G | Grauer / Bart.*G | Der Sultan / ist erst / dreißig.*G | Falsches / Zelt.*G | Hier schläft / ein_Minister.*G | Und jetzt / sind_alle / wach.*G | Dracula / entkommt.*G | Gerade so. | Der Sultan / zieht zur / Hauptstadt.*G | Das Tor / ist_offen.*G | Keiner_da.*G | Dann / der_Wald.*G | Nur sind das / keine_Bäume.*G | Es sind / Pfähle.*G | Tausende*G / sollen hier / gestorben sein. | Der Eroberer / von Konstantinopel / kehrt_um.*G | Dracula / hat / gewonnen.*G | Denkt er. | Doch der Sultan / lässt / jemanden_da.*G | Draculas / kleinen_Bruder.*G | Er verspricht / Frieden.*G | Draculas / Leute / gehen.*G | Einer / nach_dem_anderen.*G | Kein_Heer*G / hat ihn / besiegt. | Sondern / der_Junge,*G | der früher / an_seiner_Hand*G / ging."""; WA = W
i, O = 0, []
for gr in T.split('|'):
    w, neu = [], ''
    for k in gr.split():
        if k == '/': neu = 'neu'; continue
        k, g = (k[:-2], 'gross') if k.endswith('*G') else (k, neu); neu = ''; te = k.split('_'); a = W[i]
        for x in te: assert W[i][1].strip('.,:?!…') == x.strip('.,:?!…'), (W[i], x); e = W[i][3]; i += 1
        w.append([' '.join(te), a[2], g])
    t = w[-1][0]; w[-1][0] = t if t[-1] in '?…' or t[-1] == ':' and w[-1][2] != 'gross' else t.rstrip('.,'); O.append(dict(r=0, e=e, w=w))
assert i == len(W), (i, len(W))
for o in O: o['r'] = 2 if o['w'][0][0] in ('Ob er', 'Ob', 'erfährst') else 0       # große Wörter weiß, weil dahinter der rote Umhang ist
HOCH = {}
for o in O: o['o'] = next((v for a, v in HOCH.items() if ' '.join(x[0] for x in o['w']).startswith(a)), 0)
open(H + '/worte.js', 'w').write('// Untertitel beider Teile auf einer Zeitleiste: w = [Wort, Zeit, gross/neue Zeile]. Erzeugt von worte.py\nconst WORTE = ' + json.dumps(O, ensure_ascii=False) + ';\n' + '// Wortzeiten je Szene, Szenenanfänge, Naht zwischen den Teilen\nconst ZEIT = ' + json.dumps({x[0]: {w[1].strip('.,:?!…'): w[2] for w in reversed(WA) if x[1] - 1e-6 <= w[2] < x[2]} for x in P['schnitt']}, ensure_ascii=False) + ', ANF = ' + json.dumps({x[0]: x[1] for x in P['schnitt']}) + ', ENDE = ' + json.dumps({x[0]: x[2] for x in P['schnitt']}) + ', NAHT = ' + json.dumps(P['naht']) + ';\n')
S = [[*x, 0, 0] for x in P['schnitt']]; st = sorted([x[1] for x in P['schnitt']] + [round((next(w[2] for w in WA if w[1] == 'Heute') - .1) * 24) / 24])       # dazu der Schnitt mitten in „plan“
json.dump(dict(schnitt=S, teile=[[0, 0, 199]], dauer=P['dauer'], stoss=st, naht=P['naht']), open(H + '/film.json', 'w')); print(len(O), 'Untertitel')
