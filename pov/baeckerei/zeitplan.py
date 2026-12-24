"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Das Tempo ist das von "Spring" (gemessen), damit alle auch zu diesem Lied im Takt springen, wenn es darübergelegt wird.
Aufbau: Spruch, Club/Bäckerei, Satz der Bäckerin | Lied: 2 Takte Satz (im zweiten springen schon alle) + 14 Takte Bass, darin läuft die Geschichte stumm weiter | Schlussschlag.
Es gibt nur zwei gesprochene Sätze (n01, b01); ab dem Lied spricht niemand mehr."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM
E = 14; D = E+8; A = D+56; ENDE = A+2
ST = {'n01': .1, 'b01': 8.5}; w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; e = lambda i: ST[i]+SAT[i]['d']/BT
M = {'start': 0, 'schlange': round(w('n01', 5)-.05, 2), 'baeck': round(w('n01', 6)+.05, 2), 'regel': 8.3, 'satz': E, 'los': E+4, 'drop': D, 'opa': D+4, 'brot': D+8, 'schuh': D+12, 'butter': D+15, 'du': D+18, 'hoeher': D+20, 'rolli': D+24, 'ohnein': D+28, 'frei': D+32,
 'regal': D+36, 'wusste': D+39, 'haus': D+42, 'zelle': D+44, 'rein': D+48, 'stempel': D+52, 'schluss': A, 'ende': ENDE}
assert e('n01') <= M['regel'] and e('b01') <= E and list(M.values()) == sorted(M.values())
json.dump({'bpm': BPM, 'ende': ENDE, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False)
print({k: (v, round(v*BT, 2)) for k, v in M.items()}); print('Lied (Sekunden): Beginn', round(E*BT, 2), '| alle springen ab', round((E+4)*BT, 2), '| Bass', round(D*BT, 2), '| Schlussschlag', round(A*BT, 2), '| Filmende', round(ENDE*BT, 2))
