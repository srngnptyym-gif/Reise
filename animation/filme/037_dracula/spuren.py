# Bildpunkte (1080x1920) von Stellen im Raum für jedes Bild, damit Schilder mit der Kamera mitwandern: spuren.py [Szenen] -> spuren.js. Es wird nichts gerechnet, nur die Kamera abgefragt
from szenen37 import *; from bpy_extras.object_utils import world_to_camera_view as wk
ST = dict(land=dict(burg=(BURG[0], BURG[1], TI['z'] + 5.4)), tuerkisch=dict(mund=(-1.2, -1.2, 14.6)), geisel=dict(klein=(7.2, 10.2, 14.2)), bruder=dict(klein=(7.2, 10.2, 11.0)), licht_=dict(bart=(BX + 2.9, BY + .9, 12.4)), falsch=dict(sultan=(48., 90., 36.)), radu=dict(kopf=(0, 24, 18.6))); A = json.loads(open(P37 + '/spuren.js').read().split('SPUR = ')[1].rstrip(';\n')) if sys.argv[1:] else {}
for n, L in ST.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    f = SZ[n](180, 1); s = bpy.context.scene; A[n] = {k: [] for k in L}
    for i in range(round(DA[n] * FPS)):
        f(i / FPS); bpy.context.view_layer.update()
        for k, p in L.items(): v = wk(s, s.camera, Vector(p)); A[n][k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)])
    print(n, {k: (v[0], v[len(v) // 2], v[-1]) for k, v in A[n].items()}, flush=True)
open(P37 + '/spuren.js', 'w').write('// erzeugt von spuren.py: [x, y] je Bild\nconst SPUR = ' + json.dumps(A) + ';\n')
