# Münzen fallen auf den Zeitungsstapel (echte Starrkörper-Physik von Blender). muenzen.py -> muenzen.pkl: Lage jeder Münze je Bild
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HE, HE + '/../../027_radium/echt', HE + '/../../../drei_d']
from rollen import *; HE = os.path.dirname(os.path.abspath(__file__))
from stapel import HOEHE, ZB, ZT, N_ZT, SEK_Z, OBEN
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.fps = 24; s.gravity = (0, 0, -98.1 * .8); s.frame_start, s.frame_end = 1, int(SEK_Z * 24) + 4; bpy.ops.rigidbody.world_add(); s.rigidbody_world.substeps_per_frame = 60; s.rigidbody_world.solver_iterations = 40; s.rigidbody_world.point_cache.frame_end = 200
def koerper(o, art, form, masse=1., reib=.5, feder=.25): bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type=art); r = o.rigid_body; r.collision_shape = form; r.mass = masse; r.friction = reib; r.restitution = feder; r.use_margin = True; r.collision_margin = .004; o.select_set(False); return r
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -.5)); b = bpy.context.object; b.scale = (30, 30, 1); koerper(b, 'PASSIVE', 'BOX', reib=.6)
for i in range(N_ZT): bpy.ops.mesh.primitive_cube_add(size=1, location=(ZB[i][0], ZB[i][1], (i + .5) * HOEHE)); q = bpy.context.object; q.scale = (3.0, 2.16, HOEHE); q.rotation_euler = (0, 0, ZB[i][2]); koerper(q, 'PASSIVE', 'BOX', reib=.75, feder=.15)
r = np.random.default_rng(12); M = []; N = 13
for i in range(N):
    bpy.ops.mesh.primitive_cylinder_add(radius=.154, depth=.026, vertices=40, location=(r.uniform(-1.0, .9), r.uniform(-.85, -.1), OBEN + 5.2 + i * 1.55 + (8 if i > 6 else 0) * 0), rotation=(r.uniform(-1.2, 1.2), r.uniform(-1.2, 1.2), r.uniform(0, 6))); m = bpy.context.object; koerper(m, 'ACTIVE', 'CYLINDER', .01, .45, .38); m.rigid_body.angular_damping = .15; M.append(m)
AB = 1.55; n0 = int(AB * 24); O = []
for f in range(1, int(SEK_Z * 24) - n0 + 3): s.frame_set(f); O.append([np.array(m.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world) for m in M])
O = np.array(O); O = np.concatenate([np.repeat(O[:1], n0, 0), O]); pickle.dump(O, open(HE + '/muenzen.pkl', 'wb')); z = O[-1][:, 2, 3]; print('Münzen', O.shape, 'Ende Höhe', z.round(2).tolist(), 'Stapel oben', OBEN)
