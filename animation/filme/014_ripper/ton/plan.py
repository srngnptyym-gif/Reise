# Schneidet beide Stimmen in Sätze und legt sie auf die Filmzeit. plan.py -> plan.json (Sätze, Wörter, Schnitte)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(H + '/stimme_worte.json')); R = json.load(open(H + '/ripper_worte.json')); TEMPO = 1.07
def saetze(W):
    O, a = [], 0
    for i, w in enumerate(W):
        if w[0][-1] in '.?:!': O.append(W[a:i + 1]); a = i + 1
    if a < len(W): O.append(W[a:])
    return O
N, P = saetze(S), saetze(R)

# (Szene, Vorlauf bis zum ersten Wort, [(Sprecher, Satznummer, Pause danach)], Nachlauf)
A = [('gasse', .14, [('N', 0, .36), ('N', 1, 0)], .80), ('lampen', .14, [('N', 2, .28), ('N', 3, .16), ('N', 4, 0)], .10), ('wache', .10, [('N', 5, .28), ('N', 6, 0)], .10),
     ('brief', .14, [('N', 7, .14), ('N', 8, 0)], .12), ('boss', .14, [('R', 0, 0)], .16), ('spricht', .10, [('R', 1, .06), ('L', 0, .04), ('R', 2, 0)], .12), ('name', .10, [('R', 3, 0)], .12),
     ('zeitung', .10, [('N', 10, .10), ('N', 11, 0)], .10), ('hand', .10, [('N', 12, .12), ('N', 13, 0)], .10), ('rep', .10, [('N', 14, .16), ('N', 15, 0)], .12), ('leer', .10, [('N', 16, .14), ('N', 17, .20), ('F', 0, .16), ('F', 1, 0)], .42)]
F_ = [P[4][:2], P[4][2:]]; bild = lambda x: round(x * 24) / 24
t, SCH, ST, WO = 0., [], [], []
for sz, vor, L, nach in A:
    a = t; t += vor
    for wer_, i, pa in L:
        q = {'N': N, 'R': P, 'F': F_}[wer_][i] if wer_ != 'L' else [['', 4.62, 5.40]]; tp = TEMPO if wer_ == 'N' else 1.; u, v = q[0][1], q[-1][2]; ST.append(dict(quelle='stimme' if wer_ == 'N' else 'ripper', von=u, bis=v, ab=round(t, 3), tempo=tp, text=' '.join(w[0] for w in q)))
        if wer_ != 'L': WO.append(dict(wer='N' if wer_ == 'N' else 'R', worte=[[w[0], round(t + (w[1] - u) / tp, 3), round(t + (w[2] - u) / tp, 3)] for w in q]))
        t += (v - u) / tp + pa
    t = bild(t + nach); SCH.append([sz, bild(a), t])
json.dump(dict(schnitt=SCH, stimme=ST, worte=WO, dauer=t), open(H + '/plan.json', 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    for x in SCH: print(x[0], round(x[1], 2), round(x[2], 2), 'Dauer', round(x[2] - x[1], 2), 'Bilder', round((x[2] - x[1]) * 24)); 
    for x in ST: print('  ', round(x['ab'], 2), x['text'])
    print('Film', round(t, 2), 's')
