"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ und freibad/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten springst du los) + 12 Takte Bass, darin läuft die Geschichte stumm weiter |
Schlussschlag: Papa zieht den Stecker. Danach wird geschimpft, ohne Musik, und am Ende hat Oma den Brautstrauß. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
v = reihe(0, ('n01', .25), ('n02', .16), ('m01', .20), ('b01', .16), ('m02', .18), ('n03', .16)); assert v <= E+.12, v
n = reihe(A, ('m03', 2.0), ('b02', .55), ('m04', .45), ('b03', .60), ('p01', .80), ('n04', .60), ('o01', .45)); ENDE = round(n+5.6, 1)
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2)
M = {'start': 0, 'drauf': vor('n02'), 'kaust': vor('m01'), 'freude': vor('b01'), 'verbot': vor('m02'), 'torte': round(w('m02', 4)-.1, 2), 'dj': vor('n03'), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'nah': D+4, 'rast': D+8, 'rede': D+14, 'paar': D+20, 'braut': D+26, 'oma': D+32, 'flug': D+36, 'zeitlupe': D+38, 'platsch': D+42,
 'schluss': A, 'schimpf': vor('m03'), 'nix': vor('b02'), 'wo': vor('m04'), 'doch': vor('b03'), 'kuchen': vor('p01'), 'tanke': round(w('p01', 4)-.15, 2), 'undoma': vor('n04'), 'strauss': round(w('n04', 2)-.15, 2), 'ich': vor('o01'), 'blick': round(n+.1, 2), 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| du springst', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
