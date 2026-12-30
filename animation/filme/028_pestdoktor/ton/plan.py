# Schneidet beide Stimmen in Sätze und legt sie auf die Filmzeit. plan.py -> plan.json (Sätze, Wörter, Schnitte)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(H + '/stimme_worte.json')); D = json.load(open(H + '/doktor_worte.json')); TEMPO = 1.07
def saetze(W):
    O, a = [], 0
    for i, w in enumerate(W):
        if w[0][-1] in '.?:!': O.append(W[a:i + 1]); a = i + 1
    if a < len(W): O.append(W[a:])
    return O
N, P = saetze(S), saetze(D)
# (Szene, Vorlauf bis zum ersten Wort, [(Sprecher, Satznummer, Pause danach)], Nachlauf)
A = [('klopf', .14, [('N', 0, 0)], .34), ('rom', .10, [('N', 1, .10), ('N', 2, 0)], .22), ('doktor', .12, [('N', 3, .20), ('N', 4, 0)], .55),
     ('schnabel', .12, [('N', 5, .16), ('N', 6, .20), ('N', 7, 0)], .16), ('atmen', .16, [('D', 0, 0)], .22), ('stock', .08, [('N', 8, .30), ('N', 9, .28), ('N', 10, 0)], .30),
     ('ratte', .12, [('N', 11, .34), ('N', 12, 0)], .16), ('floh', .06, [('N', 13, 0)], .34), ('spaeter', .10, [('N', 14, 0)], .16),
     ('wachs', .10, [('N', 15, .22), ('N', 16, .12), ('N', 17, 0)], .20), ('geht', .16, [('N', 18, .26), ('N', 19, 0)], .20), ('bitte', .30, [('D', 1, 0)], .60)]
bild = lambda x: round(x * 24) / 24
t, SCH, ST, WO = 0., [], [], []
for sz, vor, L, nach in A:
    a = t; t += vor
    for wer_, i, pa in L:
        q = {'N': N, 'D': P}[wer_][i]; tp = TEMPO if wer_ == 'N' else 1.; u, v = q[0][1], q[-1][2]; ST.append(dict(quelle='stimme' if wer_ == 'N' else 'doktor', von=u, bis=v, ab=round(t, 3), tempo=tp, text=' '.join(w[0] for w in q)))
        WO.append(dict(wer=wer_, worte=[[w[0], round(t + (w[1] - u) / tp, 3), round(t + (w[2] - u) / tp, 3)] for w in q])); t += (v - u) / tp + pa
    t = bild(t + nach); SCH.append([sz, bild(a), t])
# zwei lange Szenen in je zwei Einstellungen teilen: (Szene, neuer Name, Teil 1 oder 2 heißt neu, Wort, Vorlauf)
for sz, neu, wo, wort, vor in (('schnabel', 'gestank', 2, 'damals', .10), ('wachs', 'mantel', 1, 'Mantel', .20)):
    i = [x[0] for x in SCH].index(sz); a, e = SCH[i][1:]; m = bild([w[1] for q in WO for w in q['worte'] if a <= w[1] < e and w[0].strip('.,:') == wort][0] - vor); SCH[i:i + 1] = [[sz if wo == 2 else neu, a, m], [neu if wo == 2 else sz, m, e]]
json.dump(dict(schnitt=SCH, stimme=ST, worte=WO, dauer=t), open(H + '/plan.json', 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    for x in SCH:
        print(x[0], round(x[1], 2), round(x[2], 2), 'Dauer', round(x[2] - x[1], 2), 'Bilder', round((x[2] - x[1]) * 24)); print('    ', [(w[0], round(w[1] - x[1], 2)) for q in WO for w in q['worte'] if x[1] <= w[1] < x[2]])
    print('Film', round(t, 2), 's')
