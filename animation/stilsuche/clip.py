# Bewegungstest zum Stil "Dingköpfe": clip.py <Ordner> <Breite> <Proben> <Einstellung> <Teil> <von wie vielen> [nur diese Sekunden]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from proben import *
E_ = dict(uhr1=(0, 1.3, 'uhr'), uhr2=(1.3, 2.6, 'uhr'), wasser=(2.6, 3.9, 'bullauge'), bild=(3.9, 5.2, 'rahmen'))
if __name__ == '__main__':
    o, b, p, n, te, vo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]); a, e, kopf = E_[n]; os.makedirs(o, exist_ok=True); F = buehne(b, p, kopf == 'uhr'); uhrkopf(F, kopf); g = gelenk(F); K = F.k; ze = sorted((x for x in F.kopfuhr.objects if x.name.startswith('zeiger')), key=lambda x: x.name) if kopf == 'uhr' else []
    L = [round(float(x) * 24) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else range(round(a * 24), round(e * 24))
    for i in list(L)[te::vo]:
        t = i / 24 - a; d = e - a; u = t / d
        if n in ('uhr1', 'uhr2'):       # Zeiger rasen auf zwölf zu und bleiben mit einem Schlag stehen
            T = i / 24; m = -.9 * (1 - min(1, T / 1.75)) ** 1.6 * 14 - .02 + .035 * stoss(T, 1.75); w = (m / 12, m / 12, m, m)
            for q, x in zip(ze, w): q.rotation_euler = (0, 0, -x)
        if n == 'uhr1': g.rotation_euler = (.03 * u, 0, -.06 + .05 * u); q = np.array([.30 - .10 * u, -4.6 - 1.6 * u ** 2, 7.0 - .08 * u]); kam(K, q, (.0, -.4, 6.92 - .06 * u), 74 - 16 * u); K.data.dof.aperture_fstop = 3.
        if n == 'uhr2': s_ = stoss(t, .45, 7.); g.rotation_euler = (.10 * rampe(t, .5, 1.1) + .02 * s_, .16 * rampe(t, .45, .95), .05 - .12 * rampe(t, .3, 1.)); kam(K, (1.5 - .5 * u, -10.4 + 1.5 * u, 5.5 + .12 * u), (.05 + .02 * s_, -1., 6.1 + .03 * s_), 58 + 6 * u, None); K.data.dof.focus_distance = 8.9 - 1.5 * u
        if n == 'wasser': s_ = math.sin(t * 5.2) * (1 - .25 * u); F.kipp.outputs[0].default_value = .55 * s_; g.rotation_euler = (0, -.15 * s_, .10 * math.sin(t * 2.6)); K.data.dof.aperture_fstop = 2.4; kam(K, (-1.5 + 1.5 * u, -9.0 + 1.6 * u, 6.2 + .3 * u), (.0, -.6, 6.72), 60 + 6 * u); K.rotation_euler.rotate_axis('Z', .07 * s_)
        if n == 'bild': v = u ** 2.1; g.rotation_euler = (.05, -.045, .16); kam(K, (.9 * (1 - rampe(u, 0, .62)) + .02, -9.6 + 10.1 * v, 6.7 + .24 * rampe(u, 0, .6)), (.02 - .8 * v, 6 + 9 * v, 6.95 + .5 * v), 52 - 14 * v, max(.8, 9.0 - 9 * v)); K.data.dof.aperture_fstop = 4.
        z = f'{o}/{i:04d}.png'
        if os.path.exists(z): continue
        t0 = time.time(); F.s.render.filepath = z[:-4] + '.t.png'; bpy.ops.render.render(write_still=True); os.rename(z[:-4] + '.t.png', z); print('BILD', n, i, round(time.time() - t0, 1), flush=True)
