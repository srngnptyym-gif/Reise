import sys, time; sys.path.insert(0, '/home/user/Reise/animation/drei_d')
from mensch import *
S='/tmp/claude-0/s/943395051818/scratchpad/b3d/'
s = szene(540, 960, 32, (.02,.02,.025))
M = Mensch({'macrodetails/caucasian-female-young': 1, 'macrodetails/universal-female-young-averagemuscle-averageweight': 1}, {'smile': {'expression/units/caucasian/mouth-corner-puller': 1}})
haut = mat('haut', Base_Color=(.62, .36, .27, 1), Roughness=.45, Subsurface_Weight=1, Subsurface_Scale=.05)
haut.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value = (1, .35, .2)
k = M.teil('koerper', 'body', haut); sub(k, 2)
am = augenhaut()
for g in 'lr':
    e = B(M.v[M.gruppe_v(f'helper-{g}-eye')]); c = (e.min(0) + e.max(0)) / 2; r = (e.max(0) - e.min(0)).max() / 2; print(g, c, r); auge(c, r * .97, am, 'auge' + g)
z = B(np.array([0, 7.2, .8])); print('mitte', z)
licht((-6, -9, 10), z, 700, (1, .93, .85), 4); licht((7, -5, 8), z, 200, (.7, .8, 1), 5); licht((3, 8, 10), z, 500, (1, 1, 1), 3)
kamera((.4, -9, 7.4), (0, 0, 7.05), 70)
s.render.filepath = S + 'p1.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('ZEIT', time.time() - t)
