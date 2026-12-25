"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Spruch mit Bier, Aufzug mit Chef, Satz der Aufzugstimme | Lied: 2 Takte Satz (im zweiten springen schon alle) + 12 Takte Bass, darin läuft
die Geschichte stumm weiter | Schlussschlag. Der Bass setzt genau bei Sekunde 12,00 ein (Schlag 31). VOR = Bilder, die vorn weggelassen werden (hier keine)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 0
E = 23; D = E+8; A = D+48; ENDE = A+4
ST = {'n01': .25, 'n02': 10.35, 'a01': 19.08}; w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; e = lambda i: ST[i]+SAT[i]['d']/BT
M = {'start': 0, 'raus': round(w('n01', 5)-.1, 2), 'montage': round(w('n01', 9)-.1, 2), 'lift': 10.2, 'hicks': 12.2, 'chef': round(w('n02', 6)-.15, 2), 'ding': 18.45, 'satz': E, 'los': E+4, 'drop': D,
 'nase': D+4, 'meine': D+8, 'dingdong': D+11, 'meeting': D+14, 'haus': D+18, 'dach': D+21, 'taube': D+24, 'guenther': D+28, 'urlaub': D+32, 'hier': D+35, 'noe': D+38, 'leber': D+41, 'zu': D+47, 'schluss': A, 'ende': ENDE}
print({i: (ST[i], round(e(i), 2)) for i in ST}); assert e('n01') <= ST['n02'] and e('n02') <= M['ding']+.25 and e('a01') <= E and list(M.values()) == sorted(M.values())
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({k: (v, s(v)) for k, v in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| alle springen ab', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
