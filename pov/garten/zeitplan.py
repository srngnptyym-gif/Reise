"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ bis backen/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten springst du los) + 12 Takte Bass, darin läuft die Geschichte stumm weiter |
Schlussschlag: das Gartentor geht auf, der Vorsitzende vom Gartenverein. Danach wird geredet, ohne Musik. Am Anfang redet niemand: Kopf auf dem Gartentisch, links nach rechts; Mama ruft, er schießt hoch. Er selbst will springen (so viel Energie), erst dann verbietet Mama es. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
FO = (('m01', 0), ('b01', .16), ('m02', .14), ('b03', .16), ('m03', .20)); lang = sum(d(i)+p for i, p in FO); v = reihe(E-.15-lang, *FO); assert v <= E+.12, v
n = reihe(A, ('s01', 2.0), ('b02', 1.0), ('s02', .60), ('p01', .75), ('s03', .70)); TI = round(n+.45, 2); AUF = round(TI+4.6, 2); n = reihe(AUF, ('s04', 3.5)); SP = round(n+.7, 2); n = reihe(SP, ('m04', 3.6)); ENDE = round(n+1.7, 1)
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2); hoch = round(ST['m01']+.12, 2)
M = {'start': 0, 'hoch': hoch, 'nase': round(w('m01', 1)-.2, 2), 'schnee': vor('b01'), 'juli': vor('m02'), 'energie': vor('b03'), 'muss': round(w('b03', 5)-.1, 2), 'verbot': vor('m03'), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'hoeher': D+4, 'wolke': D+8, 'schneit': D+14, 'mann': D+20, 'ski': D+26, 'nasen': D+32, 'alle': D+38, 'besuch': D+44,
 'schluss': A, 'tag': vor('s01'), 'was': round(w('s01', 3)-.15, 2), 'doch': vor('b02'), 'juli2': vor('s02'), 'klima': vor('p01'), 'pruef': vor('s03'), 'tisch': TI, 'auf': AUF, 'ja': vor('s04'), 'er': SP, 'nix': vor('m04'), 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| du springst', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
