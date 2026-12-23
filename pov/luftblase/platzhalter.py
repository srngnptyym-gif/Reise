"""Geschätzte Satzlängen, solange es noch keine Aufnahme gibt (17,9 Zeichen je Sekunde wie im ersten Film): schreibt ton/satz.json und ton/huelle.json"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))+'/'; P = json.load(open(H+'ablauf.json')); BT = 60/P['bpm']; aus = {}
for z in json.load(open(H+'skript.json'))['saetze']:
    c = 0; w = []
    for x in z['t'].split(): w.append([x, round(c/17.9, 2)]); c += len(x)+1
    aus[z['id']] = {'d': round(max(.35, c/17.9), 3), 'w': w}
json.dump(aus, open(H+'ton/satz.json', 'w'), ensure_ascii=False, indent=0)
json.dump({'lippe': {}, 'kicks': [round(b*BT, 4) for b in range(P['ende'])], 'dauer': {}}, open(H+'ton/huelle.json', 'w'))
s = P['stimme']; o = sorted(s, key=s.get)
for a, b in zip(o, o[1:]):
    e = s[a]+aus[a]['d']/BT
    if e > s[b]: print('zu lang:', a, round(e-s[b], 2), 'Schläge')
