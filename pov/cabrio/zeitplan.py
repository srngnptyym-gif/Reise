"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Finn stellt dich vor, Mama verbietet das Springen, "Und dann geht das Radio an" | Lied: 2 Takte Satz (im zweiten hüpft das Auto los) + 12 Takte Bass,
darin läuft die Geschichte stumm weiter, jede Station liegt auf ganzen Takten | Schlussschlag. VOR = Bilder, die vorn weggelassen werden."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; VOR = 4
E = 27; D = E+8; A = D+48; ENDE = A+4
ST = {'n01': .42, 'n02': 3.52, 'm01': 7.45, 'm02': 11.65, 'm03': 17.62, 'k01': 19.42, 'n03': 22.30}; w = lambda i, k: ST[i]+SAT[i]['w'][k][1]/BT; e = lambda i: ST[i]+SAT[i]['d']/BT
M = {'start': 0, 'cabrio': round(ST['n02']-.05, 2), 'ruf': round(ST['m01']-.1, 2), 'verbot': round(ST['m02']-.1, 2), 'klar': round(ST['m03']-.1, 2), 'brav': round(ST['k01']-.15, 2), 'rein': round(ST['n03']-.12, 2), 'radio': round(w('n03', 4)-.1, 2), 'satz': E, 'grins': E+2, 'los': E+4,
 'drop': D, 'nachbarn': D+4, 'polizei': D+8, 'seepferd': D+12, 'gilt': D+16, 'hunger': D+20, 'pierogi': D+23, 'kita': D+28, 'voll': D+32, 'mama': D+36, 'nie': D+40, 'schlappen': D+43, 'egal': D+45, 'schluss': A, 'ende': ENDE}
print({i: (ST[i], round(e(i), 2)) for i in ST}); l = list(ST); assert all(e(a) <= ST[b]+.12 for a, b in zip(l, l[1:])) and e('n03') <= E+.05 and list(M.values()) == sorted(M.values())
json.dump({'bpm': BPM, 'ende': ENDE, 'vor': VOR, 'stimme': ST, 'marken': M, 'chor': [[E, 'h01']]}, open(H+'ablauf.json', 'w'), ensure_ascii=False); s = lambda b: round(b*BT-VOR/30, 2)
print({k: (v, s(v)) for k, v in M.items()}); print('Lied (Sekunden): Beginn', s(E), '| alle springen ab', s(E+4), '| Bass', s(D), '| Schlussschlag', s(A), '| Filmende', s(ENDE))
