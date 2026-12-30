# Schneidet beide Stimmen in Sätze und legt sie auf die Filmzeit. plan.py -> plan.json (Sätze, Wörter, Schnitte)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(H + '/stimme_worte.json')); D = json.load(open(H + '/markgraf_worte.json')); Z = json.load(open(H + '/teil2_worte.json')); TEMPO = 1.12
ENDE = {'dich.': 1.46, 'zusammen.': 3.84, 'Nürnberg.': 6.50, 'nie.': 8.14, '1553.': 12.55, 'hängen.': 14.58, 'Sofort.': 15.38, 'Henker.': 17.24, 'Nein.': 23.36, 'es.': 24.76, 'los.': 26.60, 'werden.': 33.88, 'Köpfen.': 37.60, 'auf.': 39.79, 'lang.': 41.48, 'Nur:': 42.32, 'Tagebuch?': 44.46, 'Du': .66, 'da.': 1.76, 'mit.': 4.02}       # gemessenes Ende der Stimme
def saetze(W):
    O, a = [], 0
    for i, w in enumerate(W):
        if w[0] in ENDE: w[2] = ENDE[w[0]]
        if w[0][-1] in '.?:!' or w[0] == 'Du': O.append(W[a:i + 1]); a = i + 1
    return O
N, P = saetze(S), saetze(D)
# (Szene, Vorlauf bis zum ersten Wort, [(Sprecher, Satznummer, Pause danach)], Nachlauf)
A = [('hieb', .10, [('N', 0, 0)], .14), ('flickt', .08, [('N', 1, 0)], .22), ('franz', .10, [('N', 2, 0)], .20), ('nie', .06, [('N', 3, 0)], .12), ('finger', .06, [('N', 4, 0)], .30),
     ('hof', .12, [('N', 5, .06), ('N', 6, 0)], .08), ('sofort', .06, [('N', 7, 0)], .22), ('keiner', .10, [('N', 8, 0)], .24), ('menge', .08, [('N', 9, 0)], .14), ('duda', .14, [('D', 0, .26), ('D', 1, 0)], .20),
     ('vater', .16, [('N', 10, 0)], .08), ('kaefig', .06, [('N', 11, 0)], .16), ('nein', .12, [('N', 12, 0)], .12), ('mit', .12, [('D', 2, 0)], .28), ('tut', .12, [('N', 13, 0)], .16), ('los', .12, [('N', 14, 0)], .26),
     ('hand', .12, [('N', 15, 0)], .14), ('ehrlos', .10, [('N', 16, 0)], .22), ('sohn', .10, [('N', 17, 0)], .16), ('baecker', .10, [('N', 18, 0)], .12), ('koepfen', .14, [('N', 19, 0)], .28),
     ('buch', .08, [('N', 20, 0)], .06), ('jahre', .06, [('N', 21, 0)], .24), ('frage', .14, [('N', 22, .16), ('N', 23, .34), ('T', 0, 0)], .44)]       # der letzte Satz (teil2.mp3) kam auf Wunsch des Nutzers dazu
bild = lambda x: round(x * 24) / 24
t, SCH, ST, WO = 0., [], [], []
for sz, vor, L, nach in A:
    a = t; t += vor
    for wer_, i, pa in L:
        q = {'N': N, 'D': P, 'T': [Z]}[wer_][i]; tp = TEMPO if wer_ != 'D' else 1.; u, v = q[0][1], q[-1][2]; ST.append(dict(quelle=dict(N='stimme', D='markgraf', T='teil2')[wer_], von=u, bis=v, ab=round(t, 3), tempo=tp, text=' '.join(w[0] for w in q)))
        WO.append(dict(wer='D' if wer_ == 'D' else 'N', worte=[[w[0], round(t + (w[1] - u) / tp, 3), round(t + (w[2] - u) / tp, 3)] for w in q])); t += (v - u) / tp + pa
    t = bild(t + nach); SCH.append([sz, bild(a), t])
# lange Szene in zwei Einstellungen teilen
i = [x[0] for x in SCH].index('hof'); a, e = SCH[i][1:]; m = bild([w[1] for q in WO for w in q['worte'] if a <= w[1] < e and w[0] == 'Ein'][0] - .08); SCH[i:i + 1] = [['hof', a, m], ['will', m, e]]
json.dump(dict(schnitt=SCH, stimme=ST, worte=WO, dauer=t), open(H + '/plan.json', 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    for x in SCH: print(f'{x[0]:8s}', round(x[1], 2), round(x[2], 2), 'Dauer', round(x[2] - x[1], 2), 'Bilder', round((x[2] - x[1]) * 24), [(w[0], round(w[1] - x[1], 2)) for q in WO for w in q['worte'] if x[1] <= w[1] < x[2]])
    print('Film', round(t, 2), 's')
