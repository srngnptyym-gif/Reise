"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ bis silvester/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten springst du los) + 12 Takte Bass, darin läuft die Geschichte stumm weiter.
Das Lied läuft bis zum Ende, danach redet niemand mehr (kurze Bauart wie sofa/). Mama ruft schon in der ersten Sekunde, weil viele Leute da wegwischen.
Er selbst will springen (er ist SO fit), erst dann verbietet Mama es. Warum: Auf dem Schirm steht „LAUFBAND, NICHT SPRINGEN“. Das letzte Bild ist das erste, der Film läuft als Schleife weiter. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
FO = (('m01', 0), ('b01', .22), ('m02', .24), ('b03', .60), ('m03', .30)); SCHLUSS = 1.0; lang = sum(d(i)+p for i, p in FO); v = reihe(E-SCHLUSS-lang, *FO); assert v <= E+.12, v
ENDE = A+8.0
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2); hoch = round(ST['m01']+1.15, 2)
M = {'start': 0, 'hoch': hoch, 'nase': round(w('m01', 4)-.25, 2), 'pulver': vor('b01'), 'haende': round(w('b01', 4)-.25, 2), 'an': vor('m02'), 'fit': vor('b03'), 'verbot': vor('m03'), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'tempo': D+4, 'beine': D+10, 'weg': D+15, 'mama': D+20, 'papa': D+24, 'oma': D+30, 'morgen': D+34, 'ziel': D+37, 'platz': D+40, 'nurmama': D+43, 'schluss': A, 'ruht': A+2.6, 'tisch': A+5.4, 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| du springst', s(E+4), '| Bass', s(D), '| letzte Szene', s(A), '| Filmende', s(ENDE))
