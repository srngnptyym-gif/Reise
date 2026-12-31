# Schnittplan aus den fertigen Wortzeiten (../../../baukasten3d/filme/petrow/tl.json). Schnitte liegen auf ganzen Bildern (24 je Sekunde): plan.py -> plan.json
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(H + '/../../../../baukasten3d/filme/petrow/tl.json')); T = L['lines']; W = lambda l, w=0: T[l]['w'][w][1]
A = [('alarm', 0), ('petrow', W(1) - .08), ('bunker', W(2) - .10), ('frei', W(3) - .08), ('anflug', W(4) - .10), ('zwei', W(5) - .08), ('fuenf', W(6) - .12), ('sicher', W(7) - .10), ('anruf', W(8) - .08), ('silo', W(8, 4) - .08), ('nurfuenf', W(9) - .10), ('geizig', W(10) - .06), ('meldet', W(11) - .10), ('fehlalarm', W(12) - .06), ('muenze', W(13) - .10), ('recht', W(14) - .08), ('keiner', W(15) - .08), ('stille', T[15]['w'][-1][2] + .10), ('nichts', W(16) - .10), ('sonne', W(17) - .10), ('wolken', W(18) - .06), ('retter', W(19) - .10), ('ruege', W(20) - .06), ('protokoll', W(21) - .08), ('ausrede', W(22) - .10), ('hand', W(23) - .14), ('aus', L['total'] - 1.25)]
b = lambda t: round(t * 24) / 24; E = round(L['total'] * 24) / 24; Z = [b(t) for _, t in A] + [E]
json.dump(dict(schnitt=[[n, Z[i], Z[i + 1]] for i, (n, _) in enumerate(A)], worte=[dict(wer=q['who'], worte=q['w']) for q in T], dauer=E), open(H + '/plan.json', 'w'), ensure_ascii=False)
[print(f'{n:10} {Z[i]:6.2f} {Z[i + 1] - Z[i]:5.2f}') for i, (n, _) in enumerate(A)]
