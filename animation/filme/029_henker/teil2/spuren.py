# Bildpunkte (1080x1920) von Stellen im Raum für jedes Bild, damit Schilder und Stempel mit der Kamera mitwandern: spuren.py -> spuren.js. Es wird nichts gerechnet, nur die Kamera abgefragt
from szenen2 import *; from bpy_extras.object_utils import world_to_camera_view as wk
ST = dict(tisch=dict(franz=(-3.4, -.3, 15.6), schwager=(3.4, -.3, 16.1)), leer=dict(stuhl=(3.4, 1.4, 14.0)), kerker=dict(schwager=(1.1, 0, 19.9)), ehrlos=dict(franz=(2.7, -1.6, 12.4), kind=(-2.6, -1.4, 7.6)), tor=dict(kaiser=(0, 26, 42.0)))
Puppe.zeit = lambda s, t: None; A = {}       # Figuren müssen dafür nicht bewegt werden
for n, L in ST.items():
    f = SZ[n](360, 1); s = bpy.context.scene; A[n] = {k: [] for k in L}
    for i in range(round(DA[n] * FPS)):
        f(i / FPS); bpy.context.view_layer.update()
        for k, p in L.items(): v = wk(s, s.camera, Vector(p)); A[n][k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)])
    print(n, {k: (v[0], v[len(v) // 2], v[-1]) for k, v in A[n].items()}, flush=True)
open(T2 + '/spuren.js', 'w').write('// erzeugt von spuren.py: [x, y] je Bild\nconst SPUR = ' + json.dumps(A) + ';\n')
