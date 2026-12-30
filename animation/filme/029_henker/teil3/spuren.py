# Bildpunkte (1080x1920) von Stellen im Raum für jedes Bild, damit Schilder und Stempel mit der Kamera mitwandern: spuren.py -> spuren.js. Es wird nichts gerechnet, nur die Kamera abgefragt
from szenen3 import *; from bpy_extras.object_utils import world_to_camera_view as wk
ST = dict(arzt=dict(franz=(-3.4, -.3, 15.5)), schande=dict(franz=(1.0, -1.7, 9.2), kind=(-2.9, -2.2, 8.0)), rein=dict(franz=(1.0, -13.7, 9.2), kind=(-2.9, -14.2, 8.0)), wartet=dict(kerze=(2.6, -5.2, 12.6)), haus=dict(haus=(19, -2, 37.)), kinder=dict(hut=(0, 0, 14.)))
Puppe.zeit = lambda s, t: None; A = {}       # Figuren müssen dafür nicht bewegt werden
for n, L in ST.items():
    f = SZ[n](360, 1); s = bpy.context.scene; A[n] = {k: [] for k in L}
    for i in range(round(DA[n] * FPS)):
        f(i / FPS); bpy.context.view_layer.update()
        for k, p in L.items(): v = wk(s, s.camera, Vector(p)); A[n][k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)])
    print(n, {k: (v[0], v[len(v) // 2], v[-1]) for k, v in A[n].items()}, flush=True)
open(T3 + '/spuren.js', 'w').write('// erzeugt von spuren.py: [x, y] je Bild\nconst SPUR = ' + json.dumps(A) + ';\n')
