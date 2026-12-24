"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Aufbau wie bei der Bäckerei: Spruch, Chef, Satz der Aufzugstimme | Lied: 2 Takte Satz (im zweiten springen schon alle) + 12 Takte Bass, darin läuft
die Geschichte stumm weiter | Schlussschlag. Der Bass soll genau bei Sekunde 10,00 einsetzen: Dafür werden vorn 2 Bilder (VOR) weggelassen."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 2
E = 18; D = E+8; A = D+48; ENDE = A+4
ST = {'n01': .3, 'n02': 9.35, 'a01': 14.05}; w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; e = lambda i: ST[i]+SAT[i]['d']/BT
M = {'start': 0, 'montage': round(w('n01', 5)-.1, 2), 'bottrop': round(w('n01', 8)-.2, 2), 'lift': 9.15, 'ding': 12.55, 'satz': E, 'los': E+4, 'drop': D,
 'nase': D+4, 'meine': D+8, 'dingdong': D+11, 'meeting': D+13, 'haus': D+17, 'paket': D+20, 'dach': D+23, 'taube': D+26, 'guenther': D+30, 'urlaub': D+34, 'hier': D+37, 'noe': D+40, 'leber': D+42, 'zu': D+47, 'schluss': A, 'ende': ENDE}
print({i: (ST[i], round(e(i), 2)) for i in ST}); assert e('n01') <= ST['n02'] and e('n02') <= M['ding']+.1 and e('a01') <= E and list(M.values()) == sorted(M.values())
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({k: (v, s(v)) for k, v in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| alle springen ab', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
