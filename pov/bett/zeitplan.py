"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Lied genau an derselben Stelle wie in cabrio/ bis garten/ (gleicher Zuschnitt passt): 2 Takte Satz (im zweiten springst du los) + 12 Takte Bass, darin läuft die Geschichte stumm weiter |
Schlussschlag: die Tür geht auf, der Nachbar von unten. Danach wird geredet, ohne Musik. Am Anfang redet niemand: Kopf auf dem Tisch, links nach rechts; Mama ruft, er schießt hoch. Er selbst will springen (so wach), erst dann verbietet Mama es: Das Bett ist neu. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
FO = (('m01', 0), ('b01', .16), ('m02', .16), ('b03', .16), ('m03', .20)); lang = sum(d(i)+p for i, p in FO); v = reihe(E-.15-lang, *FO); assert v <= E+.12, v
n = reihe(A, ('n01', 1.8), ('b02', .55), ('n02', .60), ('p01', .65), ('n03', .55), ('p02', .75)); PF = round(n+1.9, 2); n = reihe(PF, ('n04', 4.6)); SP = round(n+.5, 2); KR = float(int(SP+4.4)); n = reihe(KR, ('m04', 3.4)); ENDE = round(n+1.6, 1)
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2); hoch = round(ST['m01']+.12, 2)
M = {'start': 0, 'hoch': hoch, 'nase': round(w('m01', 1)-.2, 2), 'puder': vor('b01'), 'baby': vor('m02'), 'wach': vor('b03'), 'muss': round(w('b03', 4)-.1, 2), 'verbot': vor('m03'), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'papa': D+4, 'kissen': D+10, 'omaoben': D+16, 'runter': D+22, 'huhn': D+28, 'unten': D+34, 'alle': D+40, 'klopf': D+44,
 'schluss': A, 'tag': vor('n01'), 'schlaf': round(w('n01', 5)-.15, 2), 'drei': vor('b02'), 'was': vor('n02'), 'papap': vor('p01'), 'keinbaby': vor('n03'), 'nochnicht': vor('p02'), 'schreck': round(ST['p02']+d('p02')+.1, 2), 'pfft': PF, 'er': vor('n04'), 'mit': SP, 'krach': KR, 'nix': vor('m04'), 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| du springst', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
