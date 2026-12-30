# Leise Melodie für Teil 2: gleiche Instrumente und gleiches Motiv wie in Teil 1 (melodie29.py), neu auf die Einstellungen gelegt
import os
_q = open(os.path.dirname(os.path.abspath(__file__)) + '/../echt/melodie29.py').read(); _a, _b = _q.index("    a = S['hieb']"), _q.index("    n = int(1.9 * SR); k = np.arange(n) / SR; H = ")
_N = '''    W = S['_wort']
    a = S['tisch']; bass(a, S['leer'], 'D2', .5, .8); leier(a, S['leer'], 'D3', .45); rh(a + .10, [(0, 'D4', .9), (.5, 'A3', .6), (1, 'D4', .7), (1.5, 'E4', .7), (2, 'F4', .9), (3, 'E4', .8)], .9)
    a = S['leer']; hack(a, 'D3', 1.2); hack(a, 'Ab3', .9); trom(a, 1.4); bass(a + .5, S['dienst'], 'A1', .2, .9); hack(W('leer', 'hingerichtet'), 'Db4', .8)
    a = S['dienst']; hack(W('dienst', 'Dienstlich'), 'D3', 1.1); hack(W('dienst', 'Dienstlich'), 'D4', .8); trom(W('dienst', 'Dienstlich'), 1.2)
    a = S['stadt']; bass(a, S['bank'], 'D2', .8, .7); leier(a, S['bank'], 'D3', .65); leier(a, S['bank'], 'A3', .35); rh(a, A1); rh(a + 4 * T_, A2, .9); rh(a + 8 * T_, B1, .9); [trom(a + i * T_, (1., .4, .75, .4)[i % 4]) for i in range(11)]
    a = S['bank']; [hack(a + .02 + i * .22, n, .55) for i, n in enumerate(('F4', 'E4', 'D4'))]; hack(a + 1.12, 'Db4', .7); hack(a + 1.12, 'A3', .5)       # alle rücken weg, fast Stille
    a = S['kerker']; bass(a, S['rad'], 'Bb1', .5, 1.); leier(a, S['rad'], 'D3', .4); rh(a + .05, [(0, 'F4', .7), (1, 'D4', .7), (2, 'E4', .7), (3, 'F4', .7)], .8); q = W('kerker', 'Gefesselt') - .1; hack(q, 'D3', 1.1); hack(q, 'Eb4', .8); trom(q, 1.3)
    a = W('striche', 'Drei') + .05; [(hack(a + .13 * i, n, .9), trom(a + .13 * i, .7)) for i, n in enumerate(('D4', 'F4', 'A4'))]; a = W('striche', 'Zwölf') + .02; [hack(a + .055 * i, n, .45 + .03 * i) for i, n in enumerate(('A3', 'Bb3', 'Db4', 'D4', 'E4', 'F4', 'G4', 'A4', 'Bb4', 'Db5', 'D5', 'E5'))]
    a = S['rad']; q = W('rad', 'einunddreißig'); bass(a, q, 'A1', .3, 1.2); hack(q, 'D3', 1.3); hack(q, 'Ab3', .9); trom(q, 1.5); [trom(q + .5 * i, .6) for i in (1, 2)]
    a = S['buch']; leier(a, S['huete'], 'D3', .4); bass(a, S['huete'], 'D2', .5, .8); rh(a + .05, A1[:5], .75); [(hack(W('buch', x), n, .9), trom(W('buch', x), .7)) for x, n in (('Name', 'F4'), ('Tat', 'E4'), ('Strafe', 'Db4'))]
    a = S['huete']; [hack(a + .02 + i * .125, n, .55) for i, n in enumerate(('D4', 'E4', 'F4', 'A4', 'D5', 'A4', 'F4', 'E4', 'D4', 'E4', 'F4', 'A4'))]; bass(a, W('huete', 'nie'), 'F2', .5, .6); q = W('huete', 'nie') + .17; hack(q, 'D3', 1.1); hack(q, 'F4', .8); trom(q, 1.2)
    a = S['zu']; q = W('zu', 'Tagebuch') + .04; bass(a, q, 'A1', .4, 1.2); hack(q, 'D3', 1.3); hack(q, 'Ab3', .9); trom(q, 1.5)
    a = S['bewerbung']; bass(a, S['ehrlos'], 'D2', .5, .9); leier(a, S['ehrlos'], 'F3', .45); rh(a, B1[:4], .85); q = W('bewerbung', 'Bewerbung'); hack(q, 'D4', .9); hack(q, 'A4', .9); hack(q, 'F5', .6)
    a = S['ehrlos']; bass(a, S['ehre'], 'Bb1', .7, .9); leier(a, S['ehre'], 'D3', .5); rh(a, A1, .85); hack(a + 2.0, 'Bb3', .7); hack(W('ehrlos', 'Kinder'), 'Db4', .9)
    a = S['ehre']; bass(a, S['tor'], 'D2', .8, 1.); leier(a, S['tor'], 'D3', .6); leier(a, S['tor'], 'A3', .4); rh(a, B1, .9); [trom(a + i * T_, (1., .4, .75, .4)[i % 4]) for i in range(4)]
    a = S['tor']; q = W('tor', 'wer') - .1; bass(a, q + 1.9, 'A1', .4, 1.2); leier(q, q + 1.9, 'E4', .35); [hack(q + i * .22, n, .5 + .06 * i) for i, n in enumerate(('A3', 'Db4', 'E4', 'G4', 'Bb4', 'A4', 'Db5'))]; [trom(q + i * .22, .3 + .1 * i) for i in range(7)]       # bleibt auf dem Leitton stehen
    q = W('tor', 'Teil'); hack(q, 'D3', 1.2); hack(q, 'D4', .8); hack(q, 'Ab3', .6); trom(q, 1.3)       # Schlag auf „Teil drei“
'''
exec(compile(_q[:_a] + _N + _q[_b:], 'melodie2', 'exec'))
