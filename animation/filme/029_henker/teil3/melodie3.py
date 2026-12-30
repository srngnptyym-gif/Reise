# Leise Melodie für Teil 3: gleiche Instrumente und gleiches Motiv wie in Teil 1 (melodie29.py), neu auf die Einstellungen gelegt
import os
_q = open(os.path.dirname(os.path.abspath(__file__)) + '/../echt/melodie29.py').read(); _a, _b = _q.index("    a = S['hieb']"), _q.index("    n = int(1.9 * SR); k = np.arange(n) / SR; H = ")
_N = '''    W = S['_wort']
    a = S['arzt']; bass(a, S['hand'], 'D2', .5, .8); leier(a, S['hand'], 'D3', .45); rh(a + .05, [(0, 'D4', .9), (.5, 'A3', .6), (1, 'D4', .7), (1.5, 'E4', .7)], .9); q = W('arzt', 'abgeschlagen'); hack(q, 'D3', 1.2); hack(q, 'Ab3', .8); trom(q, 1.4)
    a = S['hand']; [hack(a + t + .42, n, .55) for t, n in ((.10, 'D5'), (.52, 'A4'), (.94, 'F4'), (1.30, 'E4'))]
    a = S['henker']; bass(a, S['kunden'], 'D2', .8, .8); leier(a, S['kunden'], 'D3', .6); leier(a, S['kunden'], 'A3', .35); rh(a, A1, .95); [trom(a + i * T_, (1., .4, .75, .4)[i % 4]) for i in range(7)]; q = W('weg', 'weg') - .06; hack(q, 'D3', 1.2); trom(q, 1.4)
    a = S['kunden']; [hack(a + .27 + i * .20, n, .65) for i, n in enumerate(('D4', 'E4', 'F4', 'A4', 'D5', 'E5', 'F5'))]; bass(a, S['schlange'], 'F2', .5, .7)
    a = S['schlange']; bass(a, S['schande'], 'D2', .7, .7); leier(a, S['schande'], 'D3', .55); rh(a, B1, .9); [trom(a + i * T_, (1., .4, .75, .4)[i % 4]) for i in range(5)]
    a = S['schande']; bass(a, S['brief'], 'Bb1', .5, 1.); leier(a, S['brief'], 'D3', .4); q = W('schande', 'Schande'); hack(q, 'D3', 1.1); hack(q, 'Eb4', .8); trom(q, 1.3); hack(W('schande', 'ihm'), 'F4', .7); hack(W('schande', 'Kindern'), 'Db4', .9)
    a = S['brief']; bass(a, S['adresse'], 'D2', .6, .8); leier(a, S['adresse'], 'D3', .45); rh(a, A1[:5], .8); rh(S['zeilen'], [(0, 'A3', .5)], .8); a = S['seiten']; [hack(a - .06 + i * .055, n, .35 + .03 * i) for i, n in enumerate(('A3', 'Bb3', 'Db4', 'D4', 'E4', 'F4', 'G4', 'A4', 'Bb4', 'Db5', 'D5', 'E5', 'F5'))]; [(hack(W('zeilen', x), n, .9), trom(W('zeilen', x), .7)) for x, n in (('Vater', 'F4'), ('Kinder', 'E4'), ('Schande', 'Db4'))]
    a = S['adresse']; q = W('adresse', 'Kaiser'); bass(a, q, 'A1', .4, 1.1); hack(q, 'D3', 1.3); hack(q, 'A3', .9); trom(q, 1.5)
    a = S['wartet']; bass(a, S['haus'], 'A1', .2, .8); [hack(a + .10 + .66 * i, n, .45) for i, n in enumerate(('E4', 'Db4', 'A3'))]       # fast Stille
    a = S['haus']; bass(a, S['kaiser'], 'Bb1', .5, 1.); leier(a, S['kaiser'], 'D3', .45); rh(a, [(0, 'F4', .7), (1, 'D4', .7), (2, 'E4', .7), (3, 'G4', .7)], .85); q = S['antwort'] + .30; hack(q, 'A3', 1.1); hack(q, 'E4', .9); trom(q, 1.4)
    a = S['kaiser']; bass(a, S['grab'], 'D2', .9, 1.1); [leier(a, S['grab'], n, g) for n, g in (('D3', .65), ('A3', .5), ('Gb4', .4))]; rh(a, [(0, 'D4', 1.), (.5, 'Gb4', .8), (1, 'A4', 1.), (2, 'D5', 1.), (3, 'A4', .8), (4, 'Gb4', .8), (5, 'A4', .9), (6, 'D5', 1.), (7, 'Gb5', .9)], .95); [trom(a + i * T_, (1., .4, .75, .4)[i % 4]) for i in range(5)]       # zum ersten Mal in Dur
    a = S['grab']; bass(a, S['kinder'], 'G1', .8, 1.); leier(a, S['kinder'], 'D3', .5); rh(a, [(0, 'G4', .8), (1, 'D4', .7), (2, 'B3', .7), (3, 'D4', .7)], .85)
    a = S['kinder']; bass(a, S['nie'], 'D2', .5, .7); leier(a, S['nie'], 'A3', .35); [hack(q, n, .8) for q, n in ((a + .10, 'D4'), (W('kinder', 'werden'), 'Gb4'), (W('kinder', 'was') + .05, 'A4'), (W('kinder', 'wollten') + .08, 'D5'))]
    a = S['nie']; q = W('nie', 'nie') + .06; bass(a, q, 'A1', .3, .8); hack(W('nie', 'Er'), 'F4', .7); hack(W('nie', 'durfte'), 'E4', .6); bass(q, E['nie'], 'D2', .8, .8); hack(q, 'D3', 1.3); hack(q, 'D4', .9); hack(q, 'F4', .6); trom(q, 1.4)       # und zurück nach Moll
'''
exec(compile(_q[:_a] + _N + _q[_b:], 'melodie3', 'exec'))
