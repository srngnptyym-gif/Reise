# Schneidet die Stimme in Sätze und legt sie auf die Filmzeit. plan.py -> plan.json (Sätze, Wörter, Schnitte)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(H + '/stimme_worte.json')); EN = json.load(open(H + '/enden.json')); TEMPO = 1.14
N = []; GENAU = {13: 30.40}       # Satzenden, die die Messung nicht sauber trifft
for n, (a, b, t0, t1) in enumerate(EN): t1 = GENAU.get(n, t1); q = [list(w) for w in W[a:b + 1]]; q[-1][2] = t1; N.append(q)
# (Szene, Vorlauf bis zum ersten Wort, [(Satznummer, Pause danach)], Nachlauf)
A = [('arzt', .10, [(0, 0)], .14), ('hand', .08, [(1, 0)], .26), ('henker', .10, [(2, 0)], .12), ('weg', .06, [(3, 0)], .16), ('kunden', .08, [(4, 0)], .12), ('schlange', .08, [(5, 0)], .16), ('schande', .10, [(6, .12), (7, 0)], .24),
     ('brief', .08, [(8, 0)], .10), ('seiten', .06, [(9, 0)], .08), ('zeilen', .06, [(10, 0)], .12), ('adresse', .08, [(11, .10), (12, 0)], .24), ('wartet', .16, [(13, 0)], .90), ('haus', .10, [(14, 0)], .10), ('antwort', .22, [(15, 0)], .30),
     ('kaiser', .16, [(16, 0)], .14), ('rein', .12, [(17, 0)], .62), ('grab', .08, [(18, 0)], .20), ('kinder', .08, [(19, 0)], .16), ('nie', .14, [(20, 0)], .95)]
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
