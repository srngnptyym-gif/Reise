"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ bis bett/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten springst du los) + 12 Takte Bass, darin läuft die Geschichte stumm weiter.
Neu: Das Lied läuft bis zum Ende, danach redet niemand mehr (Wunsch vom 28.12.2026: 30 bis 40 Sekunden, Stimmen nur bis zum Lied). Mama ruft schon nach 0,8 s, weil viele Leute in der ersten Sekunde wegwischen.
Er selbst will springen (den Staub herausspringen), erst dann verbietet Mama es: Da ist noch Folie drauf. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
FO = (('m01', 0), ('b01', .16), ('m02', .16), ('b03', .18), ('m03', .20)); lang = sum(d(i)+p for i, p in FO); v = reihe(E-.15-lang, *FO); assert v <= E+.12, v
ENDE = A+8.0
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2); hoch = round(ST['m01']+1.15, 2)
M = {'start': 0, 'hoch': hoch, 'nase': round(w('m01', 4)-.25, 2), 'staub': vor('b01'), 'aus': round(w('b01', 4)-.15, 2), 'sofa': vor('m02'), 'fit': vor('b03'), 'raus': round(w('b03', 4)-.12, 2), 'verbot': vor('m03'), 'folie': round(w('m03', 2)-.2, 2), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'wolke': D+4, 'spuckt': D+10, 'papa': D+16, 'saugt': D+22, 'beutel': D+28, 'bumm': D+34, 'oma': D+36, 'alle': D+42, 'schluss': A, 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| du springst', s(E+4), '| Bass', s(D), '| letzte Szene', s(A), '| Filmende', s(ENDE))
