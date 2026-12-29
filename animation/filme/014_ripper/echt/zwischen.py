# Füllt die nicht gerechneten Zwischenbilder aus der Bewegung der Nachbarn. zwischen.py <Ordner> <Bilderzahl>
import cv2, sys, os, numpy as np
o, n = sys.argv[1], int(sys.argv[2]); cv2.setNumThreads(1); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); D.setFinestScale(0); da = lambda i: os.path.exists(f'{o}/{i:04d}.png'); lade = lambda i: cv2.imread(f'{o}/{i:04d}.png'); z = 0; U = []
grau = lambda b: cv2.createCLAHE(3., (6, 10)).apply(cv2.cvtColor(np.clip(255 * (b / 255.) ** .6, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY))
for i in range(1, n):
    if da(i) or not (da(i - 1) and da(i + 1)): continue
    a, b = lade(i - 1), lade(i + 1); ga, gb = grau(a), grau(b); h, w = ga.shape; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); f, r = D.calc(ga, gb, None), D.calc(gb, ga, None); s = lambda im, g: cv2.remap(im, X + g[..., 0], Y + g[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    fm, rm = f.copy(), r.copy()
    for _ in range(3): fm = cv2.remap(f, X - .5 * fm[..., 0], Y - .5 * fm[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); rm = cv2.remap(r, X - .5 * rm[..., 0], Y - .5 * rm[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)       # Bewegung am Ort des Zwischenbilds
    A, B = s(a, -.5 * fm).astype(np.float32), s(b, -.5 * rm).astype(np.float32); ea = np.linalg.norm(fm + rm, axis=2); g = np.exp(-(ea / 3.) ** 2)[..., None]; e = np.abs(cv2.GaussianBlur(A - B, (0, 0), 1.5)).max(2)[..., None]; mi = .5 * (A + B); aus = mi * g + (1 - g) * np.where(e > 40, A, mi); cv2.imwrite(f'{o}/{i:04d}.png', np.clip(aus + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2]); z += 1; k = np.abs(cv2.GaussianBlur(A - B, (0, 0), 2)).max(2); U.append((i, round(float((k > 45).mean() * 1000), 1)))       # Anteil unsicherer Fläche in Promille
print(os.path.basename(o), 'Zwischenbilder', z, 'fehlen noch', [i for i in range(n) if not da(i)][:12])
print('RECHNEN', os.path.basename(o), ','.join(str(i) for i, x in U if x > .3))
