# Schnittplan aus den Wortzeiten (schnitt.json): plan.py -> plan.json. Schnitte liegen auf ganzen Bildern (24 je Sekunde)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(H + '/schnitt.json')); T = L['worte']; W = lambda l, w=0: T[l]['worte'][w][1]; WE = lambda l, w=-1: T[l]['worte'][w][2]
A = [('ofen', 0), ('berg', WE(1) + .06), ('strasse', W(4) - .10), ('steine', W(6) - .08), ('kissen', W(7) - .09), ('brot', W(9) - .17), ('zahl', W(11) - .14), ('nacht', W(12) - .12), ('wahl', W(13) - .12), ('zu', W(15) - .08), ('rennen', W(16) - .08), ('weg', W(18) - .14), ('finden', W(19) - .30), ('brote', W(20) - .12), ('durch', W(21) - .36), ('aus', L['dauer'] - 1.25)]
b = lambda t: round(t * 24) / 24; E = round(L['dauer'] * 24) / 24; Z = [b(t) for _, t in A] + [E]
json.dump(dict(schnitt=[[n, Z[i], Z[i + 1]] for i, (n, _) in enumerate(A)], worte=[dict(wer=q['wer'], worte=q['worte']) for q in T], dauer=E), open(H + '/plan.json', 'w'), ensure_ascii=False)
[print(f'{n:10} {Z[i]:6.2f} {Z[i + 1] - Z[i]:5.2f}') for i, (n, _) in enumerate(A)]
