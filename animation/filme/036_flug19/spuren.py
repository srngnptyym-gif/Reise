# Bildpunkte (1080x1920) von Stellen im Raum für jedes Bild, damit Schilder mit der Kamera mitwandern: spuren.py -> spuren.js. Es wird nichts gerechnet, nur die Kamera abgefragt
from szenen36 import *; from bpy_extras.object_utils import world_to_camera_view as wk
ST = dict(funk1=dict(chef=('flugzeug', (0, -60, 33))), kompass=dict(w=('wpfeil', (0, -.07, .80)))); Puppe.zeit = lambda s, t: None; A = {}
for n, L in ST.items():
    f = SZ[n](360, 1); s = bpy.context.scene; A[n] = {k: [] for k in L}; O = {k: bpy.data.objects[o] for k, (o, _) in L.items()}
    for i in range(round(DA[n] * FPS)):
        f(i / FPS); bpy.context.view_layer.update()
        for k, (_, p) in L.items(): v = wk(s, s.camera, O[k].matrix_world @ Vector(p)); A[n][k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)])
    print(n, {k: (v[0], v[len(v) // 2], v[-1]) for k, v in A[n].items()}, flush=True)
open(P36 + '/spuren.js', 'w').write('// erzeugt von spuren.py: [x, y] je Bild\nconst SPUR = ' + json.dumps(A) + ';\n')
