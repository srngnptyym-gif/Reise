"""Legt die Sätze hintereinander und schreibt ablauf.json (alles in Schlägen, 155 Schläge/min = 0,387 s je Schlag, 4 Schläge = 1 Takt).
Das Tempo ist das von "Spring" (gemessen), damit die Figuren auch zu diesem Lied im Takt springen, wenn es über die Einspieler gelegt wird.
PLAN: ('M', Marke) merkt sich den Zeitpunkt, (Satz, Pause davor), ('+', Schläge) Pause, ('@', n) springt genau auf Schlag n (bricht ab, wenn der Text davor nicht passt).
Aufbau: 2 Schläge Auftakt + 8 Takte Aufbau | Einspieler 1: 2 Takte Satz + 8 Takte Bass | 1 Takt Stille + 8 Takte Aufbau | Einspieler 2: 2 + 8 Takte | Schluss 7 Takte"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; SAT = json.load(open(H+'ton/satz.json')); BPM = 155; BT = 60/BPM; z = 0; ST = {}; M = {}
E1 = 34; D1 = E1+8; A1 = D1+32; E2 = A1+36; D2 = E2+8; A2 = D2+32; ENDE = A2+28
PLAN = [('M', 'start'), ('n01', .1), ('+', .15), ('M', 'wink'), ('n02', .1), ('+', .2), ('M', 'schlange'), ('n03', .1), ('+', .35), ('M', 'baeck'), ('n04', .5), ('+', .2), ('M', 'liste'), ('d01', .25), ('+', .1), ('M', 'regel'), ('b01', .3), ('@', E1),
 ('M', 'satz1'), ('@', D1), ('M', 'drop1'), ('@', A1), ('M', 'aus1'), ('b02', 3.2), ('+', .3), ('M', 'garderobe'), ('d02', .4), ('+', .3), ('M', 'butter'), ('b03', .6), ('+', .8), ('M', 'opa'), ('o01', .2), ('o02', .3), ('+', .2), ('M', 'dreh'), ('n05', .2), ('+', .1), ('M', 'regel2'), ('d03', .4), ('@', E2),
 ('M', 'satz2'), ('@', D2), ('M', 'drop2'), ('@', A2), ('M', 'aus2'), ('b04', 2.4), ('+', .3), ('M', 'regal'), ('b05', .2), ('+', .6), ('M', 'wusste'), ('d04', .5), ('+', .5), ('M', 'zelle'), ('n06', .4), ('+', .5), ('M', 'rein'), ('b06', .3), ('+', .2), ('M', 'stempel'), ('@', ENDE), ('M', 'ende')]
for a, b in PLAN:
    if a == 'M': M[b] = round(z, 2)
    elif a == '+': z += b
    elif a == '@': assert z <= b+1e-6, f'Text zu lang: {z:.2f} > {b}'; print(f'Luft vor Schlag {b}: {b-z:.2f}'); z = b
    else: ST[a] = round(z+b, 2); z = ST[a]+SAT[a]['d']/BT
CH = [[E1, 'h01'], [D1, 'h02'], [D1+8, 'h02'], [D1+20, 'h03'], [D1+24, 'h02'], [E2, 'h01'], [D2, 'h02'], [D2+8, 'h03'], [D2+16, 'h02'], [D2+20, 'h02'], [D2+24, 'h03']]
json.dump({'bpm': BPM, 'ende': ENDE, 'stimme': ST, 'marken': M, 'chor': CH}, open(H+'ablauf.json', 'w'), ensure_ascii=False); print({k: (v, round(v*BT, 1)) for k, v in M.items()}, 'Länge', round(ENDE*BT, 2)); print('Einspieler (Sekunden):', *[(round(a*BT, 2), 'Bass', round(b*BT, 2), 'Ende', round(c*BT, 2)) for a, b, c in ((E1, D1, A1), (E2, D2, A2))])
