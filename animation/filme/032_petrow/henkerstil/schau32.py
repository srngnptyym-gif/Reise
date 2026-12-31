# schau32.py <Ordner> <Bild.png>: Figur Petrow groß von vorn, seitlich, hinten (nur zum Prüfen)
from bau32 import *
z = sys.argv[1]; b = 420
s = bereit(b, 1); s.render.resolution_x, s.render.resolution_y = 1300, 900; rasch(); s.render.engine = 'CYCLES'; s.cycles.samples = 8; k = kamera((0, -30, 12), (0, 0, 12), 45, None); himmelsbild(); netz('b', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], glatt('bo', (.5, .6, .6))); sonne((-10, -20, 22))
L = [Mann(a, lambda t, x=x, d=d: steht(t, x, 0, d), 0) for a, x, d in (('petrow', -13, 0), ('petrow', -7.5, 60), ('petrow', -2, 180), ('chef', 4, 0), ('tech1', 9.5, 0), ('tech2', 14, 30))]
[q.zeit(0) for q in L]; kam(k, (0, -48, 13), (0, 0, 8.8), 36); s.render.filepath = z + '/figuren.png'; bpy.ops.render.render(write_still=True)
s.render.resolution_x, s.render.resolution_y = 1300, 700; kam(k, (-10, -20, 15.5), (-7.8, 0, 14.6), 36); s.render.filepath = z + '/figuren2.png'; bpy.ops.render.render(write_still=True)
