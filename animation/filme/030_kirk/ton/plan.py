# Schneidet die Stimme in Sätze und legt sie auf die Filmzeit. plan.py -> plan.json (Sätze, Wörter, Schnitte)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(H + '/stimme_worte.json')); EN = json.load(open(H + '/enden.json')); TEMPO = 1.14
N = []
for n, (a, b, t0, t1) in enumerate(EN): q = [list(w) for w in W[a:b + 1]]; q[-1][2] = t1; N.append(q)
STRAFE = len(N); N.append([list(w) for w in json.load(open(H + '/strafe_worte.json'))])       # nachträglich aufgenommener Satz
# (Szene, Vorlauf bis zum ersten Wort, [(Satznummer, Pause danach)], Nachlauf). Satz 12 („Er ist zweiundzwanzig“) steht nur als Schild im Bild
A = [('schuss', .95, [(0, 0)], .16), ('rennen', .08, [(1, 0)], .22), ('zurueck', .08, [(2, 0)], .16), ('zelt', .08, [(3, 0)], .14), ('person', .08, [(4, 0)], .16), ('frage', .08, [(5, 0)], .10), ('stuhl', .34, [(6, 0)], .62),
     ('dach', .08, [(7, 0)], .16), ('flucht', .06, [(8, 0)], .14), ('foto', .08, [(9, 0)], .14), ('eltern', .10, [(10, 0)], .24), ('haft', .08, [(11, 0)], .16), ('gericht', .08, [(13, .10), (14, 0)], .24), ('strafe', .08, [(STRAFE, 0)], .22),
     ('stadion', .08, [(15, 0)], .14), ('witwe', .08, [(16, .22), (17, 0)], .40), ('urteil', .08, [(18, 0)], .14), ('ende', .08, [(19, 0)], .95)]
bild = lambda x: round(x * 24) / 24
t, SCH, ST, WO = 0., [], [], []
for sz, vor, L, nach in A:
    a = t; t += vor
    for i, pa in L:
        q = N[i]; u, v = q[0][1], q[-1][2]; ST.append(dict(quelle='strafe' if i == STRAFE else 'stimme', von=u, bis=v, ab=round(t, 3), tempo=TEMPO, text=' '.join(w[0] for w in q))); WO.append(dict(wer='N', worte=[[w[0], round(t + (w[1] - u) / TEMPO, 3), round(t + (w[2] - u) / TEMPO, 3)] for w in q])); t += (v - u) / TEMPO + pa
    t = bild(t + nach); SCH.append([sz, bild(a), t])
json.dump(dict(schnitt=SCH, stimme=ST, worte=WO, dauer=t), open(H + '/plan.json', 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    for x in SCH: print(f'{x[0]:10s}', round(x[1], 2), 'Dauer', round(x[2] - x[1], 2), 'Bilder', round((x[2] - x[1]) * 24), [(w[0], round(w[1] - x[1], 2)) for q in WO for w in q['worte'] if x[1] <= w[1] < x[2]])
    print('Film', round(t, 2), 's', round(t * 24), 'Bilder')
