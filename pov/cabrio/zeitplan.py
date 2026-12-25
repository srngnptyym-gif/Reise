"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Finn stellt dich, dein Cabrio und Papa vor, Mama verbietet das Springen, Papa droht mit "Radio weg" | Lied: 2 Takte Satz (im zweiten hüpft das Auto los) + 12 Takte Bass,
darin läuft die Geschichte stumm weiter (die Eltern rennen schimpfend hinterher), jede Station liegt auf ganzen Schlägen | Schlussschlag: Papa schaltet das Radio aus.
Danach wird geschimpft, ohne Musik. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 30; D = E+8; A = D+48; d = lambda i: SAT[i]['d']/BT; ST = {}
def reihe(b, *folge):
    """Sätze hintereinander: (id, Pause davor in Schlägen)"""
    for i, p in folge: ST[i] = round(b+p, 2); b = ST[i]+d(i)
    return b
v = reihe(0, ('n01', .32), ('n02', .12), ('n03', .18), ('m01', .24), ('m02', .08), ('p01', .13), ('k01', .20), ('n04', .16)); assert v <= E+.05, v
n = reihe(A, ('m04', 2.3), ('p02', .25), ('p03', .35), ('p04', .45), ('k02', .20)); ENDE = round(n+3.6, 1)
w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; vor = lambda i, q=.1: round(ST[i]-q, 2)
M = {'start': 0, 'cabrio': vor('n02', .05), 'liege': vor('n03'), 'ruf': vor('m01'), 'verbot': vor('m02', .06), 'sonst': vor('p01'), 'brav': vor('k01', .15), 'rein': vor('n04', .12), 'radio': round(w('n04', 4)-.1, 2), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'jagd': D+4, 'polizei': D+8, 'seepferd': D+12, 'gilt': D+16, 'hunger': D+20, 'pierogi': D+23, 'isst': D+28, 'kita': D+32, 'heim': D+36, 'nie': D+40, 'hand': D+44,
 'schluss': A, 'gesagt': vor('m04'), 'radioweg': vor('p02'), 'autoweg': vor('p03'), 'essenweg': vor('p04'), 'nein': vor('k02'), 'mampf': round(n+.35, 2), 'ende': ENDE}
assert list(M.values()) == sorted(M.values()), M
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({i: (ST[i], round(ST[i]+d(i), 2)) for i in ST}); print({k: (q, s(q)) for k, q in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| das Auto hüpft', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
