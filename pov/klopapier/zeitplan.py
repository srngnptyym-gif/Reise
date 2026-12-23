"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 150 Schläge/min = 0,4 s = 12 Bilder je Schlag).
PLAN: Marke -> frühester Schlag oder None; Satz -> Pause davor in Schlägen. '=x' setzt den Zeiger auf Schlag x, '^n' rundet auf ein Vielfaches von n auf."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BT = .4; z = 0; ST = {}; M = {}
PLAN = [('M', 'start'), ('n01', .2), ('M', 'matte'), ('n02', .15), ('M', 'klingel'), ('n03', .2), ('M', 'normal'), ('n04', .2), ('M', 'thomas'), ('t01', .3), ('d01', .35), ('+', .7), ('^', 2), ('M', 'tanz'), ('n05', .25), ('+', .4), ('^', 1), ('M', 'refrain'), ('+', 5), ('^', 2), ('M', 'stille'),
 ('n06', .9), ('n06b', .8), ('+', .5), ('M', 'gang'), ('n07', .15), ('+', .2), ('M', 'spiegel'), ('n08', .15), ('d02', .5), ('+', .7), ('M', 'sitz'), ('n09', .2), ('f02', .5), ('n09b', .1), ('+', .2), ('M', 'handy'), ('n10', .2), ('+', .5), ('M', 'falsch'), ('f01', .1), ('n11', .15), ('+', .3), ('M', 'tippen'), ('n12', .2), ('+', 3.0), ('M', 'umschlag'), ('n13', .2), ('+', .2), ('M', 'spuelen'), ('n14', .2), ('+', .4), ('M', 'handtuch'), ('n15', .2), ('d03', .5), ('+', .4),
 ('M', 'steigt'), ('n16', .2), ('+', .2), ('M', 'fall'), ('+', 1.6), ('^', 1), ('M', 'garten'), ('n17', .35), ('+', .1), ('M', 'bad'), ('d04', .5), ('+', .8), ('M', 'opa'), ('n18', .1), ('o01', .4), ('+', .4), ('M', 'geld'), ('n19', .2), ('+', .5), ('M', 'rohr'), ('n20', .2), ('n21', .15), ('+', .3), ('^', 4), ('M', 'regen'), ('n22', 1.4), ('+', .3), ('^', 1), ('M', 'thomasruf'), ('+', 3), ('M', 'arm'), ('t02', .3), ('+', .5), ('^', 2), ('M', 'anruf'), ('n23', .7), ('+', .3), ('M', 'falschhaus'), ('n24', .9), ('+', .9), ('M', 'nebenan'), ('n25', .2), ('+', .9), ('^', 1), ('M', 'papier'), ('+', 7), ('M', 'ende')]
for a, b in PLAN:
    if a == 'M': M[b] = round(z, 2)
    elif a == '+': z += b
    elif a == '^': z = math.ceil(z/b-1e-6)*b
    else: ST[a] = round(z+b, 2); z = ST[a]+SAT[a]['d']/BT
r, t = M['refrain'], M['thomasruf']
P = {'bpm': 150, 'ende': math.ceil(M['ende']), 'stimme': ST, 'marken': M, 'chor': [[r, 'h01', 0], [r+1, 'h01', 1], [r+2, 'h02', 2], [t, 'h03', 3], [t+1, 'h03', 4], [t+2, 'h03', 5]]}
json.dump(P, open(H+'ablauf.json', 'w'), ensure_ascii=False); print({k: (v, round(v*BT, 1)) for k, v in M.items()}, 'Länge', P['ende']*BT)
