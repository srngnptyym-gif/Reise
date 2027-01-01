# Schnittplan von Hand gesetzt (kein Erzähler): plan.py -> plan.json (Szenen, Wortzeiten) und schnitt.json (für die Tonmischung)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
A = [('tor', 0), ('zurueck', 3.25), ('chef1', 5.75), ('druck', 8.5), ('chef2', 11.25), ('stempel', 13.75), ('wahl', 16.5), ('auf', 18.25), ('strom', 20.75), ('ende', 24.5), ('aus', 28.25)]; E = 29.5
# (wer, Quelle, von, bis, ab, Wörter mit Anfang in der Quelle). M = Menge, C = Chef am Telefon
S = [('M', 'menge', .03, .65, .22, 'Tor .03|auf! .33'), ('M', 'menge', 1.03, 1.72, 2.20, 'Tor 1.03|auf! 1.36'), ('C', 'chef', .02, .73, 7.25, 'Abwarten! .02'), ('M', 'menge', .03, .65, 8.75, 'Tor .03|auf! .33'), ('M', 'menge', 2.11, 3.34, 9.62, 'Macht 2.11|das 2.39|Tor 2.72|auf! 3.05'), ('C', 'chef', 1.08, 2.41, 12.0, 'Abwarten, 1.08|hab 1.74|ich 1.84|gesagt! 1.94'), ('C', 'chef', 2.81, 3.19, 25.75, 'Hallo? 2.81'), ('C', 'chef', 3.73, 4.15, 27.0, 'Hallo? 3.73')]
b = lambda t: round(t * 24) / 24; Z = [b(t) for _, t in A] + [E]; st, wo = [], []
for wer, q, von, bis, ab, w in S:
    L = [(x.rsplit(' ', 1)[0], float(x.rsplit(' ', 1)[1])) for x in w.split('|')]; L = [[n, round(ab + a - von, 3), round(ab + (L[i + 1][1] - .02 if i + 1 < len(L) else bis) - von, 3)] for i, (n, a) in enumerate(L)]; wo.append(dict(wer=wer, worte=L)); st.append(dict(wer=wer, quelle=q, von=von, bis=bis, ab=ab, tempo=1., text=' '.join(x[0] for x in L)))
json.dump(dict(stimme=st, worte=wo, dauer=E, heben=[]), open(H + '/schnitt.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(schnitt=[[n, Z[i], Z[i + 1]] for i, (n, _) in enumerate(A)], worte=wo, dauer=E), open(H + '/plan.json', 'w'), ensure_ascii=False)
