# Schneidet die Stimme in Sätze und legt sie auf die Filmzeit. plan.py -> plan.json (Sätze, Wörter, Schnitte)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(H + '/stimme_worte.json')); EN = json.load(open(H + '/enden.json')); TEMPO = 1.14
N = []; GENAU = {8: 18.36, 14: 26.55, 18: 30.26, 23: 39.50}       # Satzenden, die die Messung nicht sauber trifft
for n, (a, b, t0, t1) in enumerate(EN): t1 = GENAU.get(n, t1); q = [list(w) for w in W[a:b + 1]]; q[-1][2] = t1; N.append(q)
# (Szene, Vorlauf bis zum ersten Wort, [(Satznummer, Pause danach)], Nachlauf)
A = [('tisch', .10, [(0, 0)], .16), ('leer', .06, [(1, 0)], .30), ('dienst', .22, [(2, 0)], .40), ('stadt', .14, [(3, .06), (4, 0)], .10), ('geld', .06, [(5, 0)], .08), ('fluss', .06, [(6, 0)], .10), ('bank', .16, [(7, 0)], .42),
     ('kerker', .10, [(8, .08), (9, 0)], .14), ('striche', .06, [(10, .06), (11, 0)], .12), ('rad', .06, [(12, .10), (13, 0)], .34), ('buch', .08, [(14, .08), (15, .08), (16, .08), (17, 0)], .12), ('huete', .08, [(18, .26), (19, 0)], .42),
     ('zu', .08, [(20, 0)], .12), ('bewerbung', .08, [(21, 0)], .18), ('ehrlos', .08, [(22, .06), (23, 0)], .22), ('ehre', .08, [(24, 0)], .12), ('tor', .10, [(25, .34), (26, 0)], .52)]
bild = lambda x: round(x * 24) / 24
t, SCH, ST, WO = 0., [], [], []
for sz, vor, L, nach in A:
    a = t; t += vor
    for i, pa in L:
        q = N[i]; u, v = q[0][1], q[-1][2]; ST.append(dict(quelle='stimme', von=u, bis=v, ab=round(t, 3), tempo=TEMPO, text=' '.join(w[0] for w in q))); WO.append(dict(wer='N', worte=[[w[0], round(t + (w[1] - u) / TEMPO, 3), round(t + (w[2] - u) / TEMPO, 3)] for w in q])); t += (v - u) / TEMPO + pa
    t = bild(t + nach); SCH.append([sz, bild(a), t])
json.dump(dict(schnitt=SCH, stimme=ST, worte=WO, dauer=t), open(H + '/plan.json', 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    for x in SCH: print(f'{x[0]:10s}', round(x[1], 2), 'Dauer', round(x[2] - x[1], 2), 'Bilder', round((x[2] - x[1]) * 24), [(w[0], round(w[1] - x[1], 2)) for q in WO for w in q['worte'] if x[1] <= w[1] < x[2]])
    print('Film', round(t, 2), 's', round(t * 24), 'Bilder')
