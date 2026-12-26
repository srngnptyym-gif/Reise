"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ bis hochzeit/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten springst du los) + 12 Takte Bass, darin läuft die Geschichte stumm weiter |
Schlussschlag: die Tür geht auf, Polizei. Danach wird geredet, ohne Musik. Am Anfang redet niemand: Kopf auf dem Tisch, links nach rechts, hoch. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
FO = (('m01', 0), ('b01', .22), ('m02', .22), ('m03', .30)); lang = sum(d(i)+p for i, p in FO); v = reihe(E-.25-lang, *FO); assert v <= E+.12, v
n = reihe(A, ('s01', 2.2), ('b02', 2.0), ('p01', .60), ('m04', .60), ('o01', 3.4)); NIES = round(n+3.4, 1); ENDE = round(NIES+6.6, 1)
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2); hoch = round(vor('m01')-3.3, 2)
M = {'start': 0, 'hoch': hoch, 'nase': vor('m01'), 'zucker': vor('b01'), 'keine': vor('m02'), 'verbot': vor('m03'), 'mehl': round(w('m03', 4)-.1, 2), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'weiss': D+4, 'geist': D+8, 'backt': D+14, 'ofen': D+20, 'teig': D+26, 'nasen': D+32, 'alle': D+38, 'blau': D+44,
 'schluss': A, 'abend': vor('s01'), 'was': round(w('s01', 3)-.15, 2), 'reihe': round(ST['s01']+d('s01')+.2, 2), 'puder': vor('b02'), 'schuppen': vor('p01'), 'doch': vor('m04'), 'stille': round(ST['m04']+d('m04')+.25, 2), 'keks': vor('o01'), 'kekse': round(w('o01', 3)-.15, 2), 'riecht': round(n+.15, 2), 'hatschi': NIES, 'fertig': round(NIES+1.5, 1), 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| du springst', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
