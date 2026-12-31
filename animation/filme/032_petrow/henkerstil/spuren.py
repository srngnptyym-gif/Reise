# Bildpunkte (1080x1920) von Stellen im Raum für jedes Bild, damit Schilder und Stempel mit der Kamera mitwandern: spuren.py -> spuren.js. Es wird nichts gerechnet, nur die Kamera abgefragt
from szenen32 import *; from bpy_extras.object_utils import world_to_camera_view as wk
ST = dict(nurfuenf=dict(hand=lambda t: (3.6, -2.9, 14.3)), sonne=dict(sonne=lambda t: (9, 120, -7 + 21 * float(weich((t + .25) / (DA['sonne'] * .8))) + 18)), wolken=dict(schatten=lambda t: (-17.2, 14, 17.4)), protokoll=dict(blatt=lambda t: (.4, -3.8, 10.9)))
Puppe.zeit = lambda s, t: None; A = {}       # Figuren müssen dafür nicht bewegt werden
for n, L in ST.items():
    f = SZ[n](360, 1); s = bpy.context.scene; A[n] = {k: [] for k in L}
    for i in range(round(DA[n] * FPS)):
        f(i / FPS); bpy.context.view_layer.update()
        for k, p in L.items(): v = wk(s, s.camera, Vector(p(i / FPS))); A[n][k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)])
    print(n, {k: (v[0], v[len(v) // 2], v[-1]) for k, v in A[n].items()}, flush=True)
open(P32 + '/spuren.js', 'w').write('// erzeugt von spuren.py: [x, y] je Bild\nconst SPUR = ' + json.dumps(A) + ';\n')
