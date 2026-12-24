"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 150 Schläge/min = 0,4 s = 12 Bilder je Schlag).
PLAN: ('M', Marke) merkt sich den Zeitpunkt, (Satz, Pause davor), ('+', Schläge) Pause, ('^', n) rundet auf ein Vielfaches von n auf."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BT = .4; z = 0; ST = {}; M = {}
PLAN = [('M', 'start'), ('n01', .12), ('+', .35), ('M', 'laterne'), ('n02', .05), ('+', .1), ('M', 'luege'), ('n03', .1), ('+', .15), ('M', 'tuer'), ('n04', .1), ('^', 1), ('M', 'tanz'), ('+', 12), ('M', 'stille'),
 ('n05', 1.3), ('+', .5), ('M', 'papa'), ('n06', .5), ('+', .6), ('M', 'normal'), ('n07', .2), ('d01', .5), ('+', .6), ('M', 'wo'), ('p01', .2), ('d02', .7), ('+', .5), ('M', 'uhr'), ('p02', .2), ('d03', .5), ('+', .4), ('M', 'ruecken'), ('p03', .2), ('d04', .6), ('+', .3), ('M', 'schild'), ('n08', .15), ('+', .1), ('M', 'unser'), ('p04', .2), ('d05', .4), ('+', .4),
 ('M', 'wer'), ('p05', .2), ('+', .3), ('M', 'busmann'), ('b01', .5), ('+', .2), ('M', 'wobus'), ('p06', .15), ('+', .15), ('M', 'vorg'), ('b02', .3), ('+', .1), ('M', 'bus'), ('+', 3), ('M', 'latsche'), ('n09', .2), ('+', .3), ('M', 'mist'), ('f01', .1), ('^', 2),
 ('M', 'renn'), ('n10', 1.2), ('M', 'zaun'), ('n11', .1), ('+', .1), ('M', 'wohn'), ('n12', .1), ('d06', .3), ('+', .3), ('M', 'gruss'), ('o01', .3), ('+', .2), ('^', 2), ('M', 'refrain'), ('+', 8), ('M', 'knie'), ('n13', .1), ('+', .1), ('M', 'holt'), ('n14', .1), ('M', 'schnell'), ('f02', .2), ('+', .1), ('M', 'ueber'), ('n15', .1), ('+', .8), ('^', 1),
 ('M', 'leise'), ('d07', 1.0), ('+', .3), ('M', 'auch'), ('p07', .2), ('+', 1.4), ('M', 'dreh'), ('n16', .1), ('+', .2), ('M', 'mama'), ('n17', .3), ('n18', .5), ('+', .3), ('M', 'morgen'), ('m01', .3), ('+', .3), ('^', 2), ('M', 'flucht'), ('+', 6), ('M', 'sack'), ('+', 4), ('M', 'wurf'), ('+', 7), ('M', 'ende')]
for a, b in PLAN:
    if a == 'M': M[b] = round(z, 2)
    elif a == '+': z += b
    elif a == '^': z = math.ceil(z/b-1e-6)*b
    else: ST[a] = round(z+b, 2); z = ST[a]+SAT[a]['d']/BT
t, r, f = M['tanz'], M['refrain'], M['flucht']
P = {'bpm': 150, 'ende': math.ceil(M['ende']), 'stimme': ST, 'marken': M, 'chor': [[t+2, 'h01', 0], [t+3, 'h01', 1], [t+4, 'h02', 2], [t+8, 'h01', 0], [t+9, 'h01', 1], [t+10, 'h02', 2], [r, 'h03', 3], [r+1, 'h03', 4], [r+2, 'h04', 5], [r+4, 'h03', 3], [r+5, 'h03', 4], [r+6, 'h04', 5], [f, 'h03', 3], [f+1, 'h03', 4], [f+2, 'h04', 5]]}
json.dump(P, open(H+'ablauf.json', 'w'), ensure_ascii=False); print({k: (v, round(v*BT, 1)) for k, v in M.items()}, 'Länge', P['ende']*BT)
