"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten hüpft Kuba am Beckenrand los) + 12 Takte Bass, darin läuft die Geschichte stumm
weiter, jede Station liegt auf ganzen Schlägen | Schlussschlag: Mama schaltet die Musikbox aus. Danach wird geschimpft, ohne Musik, und am Ende springt Papa.
VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
v = reihe(0, ('n01', .32), ('n02', .18), ('m01', .28), ('m02', .10), ('p01', .16), ('k01', .22), ('n03', .20)); assert v <= E+.05, v
n = reihe(A, ('m03', 1.9), ('p02', .35), ('p03', .35), ('k02', .60), ('p04', .60), ('m04', .35)); PL = round(n+3.0, 1); ENDE = round(PL+6.4, 1)
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2)
M = {'start': 0, 'liegen': vor('n02', .06), 'ruf': vor('m01'), 'verbot': vor('m02', .06), 'sonst': vor('p01'), 'brav': vor('k01', .15), 'schleich': vor('n03', .12), 'box': round(w('n03', 3)-.1, 2), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'jagd': D+4, 'pfiff': D+8, 'okay': D+12, 'turm': D+14, 'oben': D+16, 'flug': D+20, 'platsch': D+24, 'leer': D+28, 'omas': D+32, 'platz': D+36, 'regen': D+40, 'hand': D+44,
 'schluss': A, 'gesehen': vor('m03'), 'pommesweg': vor('p02'), 'enteweg': vor('p03'), 'wo': vor('k02'), 'gucken': vor('p04', .15), 'janusz': vor('m04'), 'sprung': round(n+.25, 2), 'platsch2': PL, 'leer2': round(PL+1.9, 2), 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| Kuba hüpft', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
