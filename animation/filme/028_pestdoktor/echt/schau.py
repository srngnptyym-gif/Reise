# Figur im neutralen Licht: schau.py <Ziel.jpg> <Bewegung> <Winkel> <Sek,Sek…> [nah] ; OHNESTOFF=1 = ohne Stoffrechnung. schau.py mess = Hand am Stock, Stock im Körper
from doktor import *; from PIL import Image
if sys.argv[1] == 'mess':
    k = Koerper(MANN_); H = Hand(k, 'R'); r_ = np.where(k.v[:k.nk, 1] > 1)[0][::3]
    for n in sys.argv[2:]:
        P = BEW[n](); L = []
        for i in range(0, len(P), 6): M = k.pose(P[i]); g, d = stocklage(k, M); D = [('stab', g - d * UNTEN, g + d * OBEN, STOCK_R)]; t = H.tiefe(M=M, D=D); V = k.beuge(M, k.v[r_], k.W[r_]); ar = np.asarray(k.W[r_][:, [k.nr[b] for b in k.b if b.endswith('.R') and b.startswith(('finger', 'wrist', 'meta'))]].sum(1)).ravel() < .05; L.append((round(i / FPS, 2), max(t.values()), round(-100 * float(abstand(V[ar], D).min())), (g - d * UNTEN).round(2).tolist()))
        print(n, '(Zeit, Hand im Stock mm, Stock im Körper mm, Spitze)', L)
    sys.exit()
aus, n, w = sys.argv[1], sys.argv[2], float(sys.argv[3]); T = [float(x) for x in sys.argv[4].split(',')]; nah = len(sys.argv) > 5
s = bereit(int(os.environ.get("BR", 300)), 6, bel=.5); himmel(.35, 'interior'); m = Doktor(n); netz('bo', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], putz((.12, .12, .12))); licht((-9, -16, 24), (0, 0, 10), 6500, (1, .9, .8), 5); licht((12, 8, 22), (0, 0, 10), 6000, (.6, .75, 1), 4); licht((9, -16, 11), (0, 0, 10), 1800, (1, 1, 1), 5); k = kamera((0, -30, 10), (0, 0, 9), 40); L = []; w = math.radians(w)
for t in T:
    m.bild(t * FPS); z = -float(m.D.mi[m.k.nr['root']][2, 3]); q = m.kopf() if nah else np.array([0, z, 9.2]); a = float(sys.argv[5]) if nah else 36; kam(k, q + [a * math.sin(w), -a * math.cos(w), .8 if nah else 2], q + ([0, 0, 0]), 50 if nah else 38); s.render.filepath = aus + '_t.png'; bpy.ops.render.render(write_still=True); L.append(Image.open(s.render.filepath).convert('RGB'))
g = Image.new('RGB', (L[0].width * len(L), L[0].height)); [g.paste(b, (i * L[0].width, 0)) for i, b in enumerate(L)]; g.save(aus, quality=90)
