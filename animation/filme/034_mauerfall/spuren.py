# Bildpunkte (1080x1920) von Stellen im Raum für jedes Bild, damit Schilder und Stempel mit der Kamera mitwandern: spuren.py -> spuren.js. Es wird nichts gerechnet, nur die Kamera abgefragt
from szenen34 import *; import bau34; from bpy_extras.object_utils import world_to_camera_view as wk
H_ = {}       # der Hörer folgt der Hand, deshalb müssen sich unsere Hände bewegen, alle anderen Leute nicht
ST = dict(chef1=dict(ohr='hoerer'), chef2=dict(ohr='hoerer'), stempel=dict(karte='ausweis'), ende=dict(oben='hoerer', unten='hoerer'))
LO = dict(ohr=(.2, 0, 1.2), karte=(0, 0, .1), oben=(0, 0, -1.5), unten=(.3, 0, 1.3))
_z = Puppe.zeit; Puppe.zeit = lambda s, t: _z(s, t) if isinstance(s, Ich) else None; A = {}
for n, L in ST.items():
    f = SZ[n](360, 1); s = bpy.context.scene; A[n] = {k: [] for k in L}
    for i in range(round(DA[n] * FPS)):
        f(i / FPS); bpy.context.view_layer.update()
        for k, p in L.items(): o = next(o for o in bpy.data.objects if o.name.startswith(p) and o.type == 'EMPTY'); v = wk(s, s.camera, o.matrix_world @ Vector(LO[k])); A[n][k].append([round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)])
    print(n, {k: (v[0], v[len(v) // 2], v[-1]) for k, v in A[n].items()}, flush=True)
open(P34 + '/spuren.js', 'w').write('// erzeugt von spuren.py: [x, y] je Bild\nconst SPUR = ' + json.dumps(A) + ';\n')
