# Nimmt das Flimmern aus gerechneten Bildern: beruhigen.py <Ordner> <Zielordner> [Bild,Bild … der Schnitte in der Szene]
# Jedes Bild wird mit seinen Nachbarn gemittelt. Vorher werden die Nachbarn entlang der Bewegung verschoben; wo sie nicht passen (Neues, Leuchtendes, Schnitt), bleibt das Bild wie es ist.
import cv2, sys, os, glob, numpy as np
def fluss(a, b, D): return D.calc(a, b, None)
def schieben(img, f, X, Y): return cv2.remap(img, X + f[..., 0], Y + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def schnitte(G): d = [np.abs(cv2.resize(a, (36, 64), interpolation=cv2.INTER_AREA).astype(float) - cv2.resize(b, (36, 64), interpolation=cv2.INTER_AREA)).mean() for a, b in zip(G, G[1:])]; m = np.median(d) + .5; return {i + 1 for i, x in enumerate(d) if x > max(6., 5 * m)}
def grau(b): return cv2.createCLAHE(3., (6, 10)).apply(cv2.cvtColor(np.clip(255 * (b / 255.) ** .6, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY))       # dunkle Bilder aufhellen, damit die Bewegung gefunden wird
def ruhig(B, S, weit=2, sigma=9.):
    G = [grau(b) for b in B]; h, w = G[0].shape; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); aus = []; F = [b.astype(np.float32) for b in B]
    for i in range(len(B)):
        su, ge = F[i].copy(), np.ones((h, w), np.float32); glatt = cv2.GaussianBlur(F[i], (0, 0), 1.6)
        for r in (-1, 1):
            for d in range(1, weit + 1):
                j = i + r * d
                if j < 0 or j >= len(B) or any(min(i, j) < s <= max(i, j) for s in S): break
                f = fluss(G[i], G[j], D); q = schieben(F[j], f, X, Y); e = np.abs(cv2.GaussianBlur(q, (0, 0), 1.6) - glatt).max(2); g = np.exp(-(e / sigma) ** 2) * (1. if d == 1 else .7); su += q * g[..., None]; ge += g
        aus.append(np.clip(su / ge[..., None] + .5, 0, 255).astype(np.uint8))
    return aus
def flimmern(B, S):       # wie sehr ein Bild von seinen verschobenen Nachbarn abweicht (0 = ganz ruhig)
    G = [grau(b) for b in B]; h, w = G[0].shape; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); R = []
    for i in range(1, len(B) - 1):
        if i in S or i + 1 in S: R.append(0.); continue
        a, c = (schieben(B[j].astype(np.float32), fluss(G[i], G[j], D), X, Y) for j in (i - 1, i + 1)); R.append(float(np.abs(B[i] - (a + c) / 2).mean()))
    return np.array(R)
if __name__ == '__main__':
    cv2.setNumThreads(2); q, z = sys.argv[1:3]; L = sorted(glob.glob(q + '/*.png')); B = [cv2.imread(x) for x in L]; S = schnitte(B); S = {int(x) for x in sys.argv[3].split(',')} | S if len(sys.argv) > 3 else S
    A = ruhig(B, S); os.makedirs(z, exist_ok=True); [cv2.imwrite(f'{z}/{os.path.basename(x)}', a, [cv2.IMWRITE_PNG_COMPRESSION, 2]) for x, a in zip(L, A)]
    a, b = flimmern(B, S), flimmern(A, S); print(f'{os.path.basename(q):10} Schnitte {sorted(S)}  Flimmern vorher {a.mean():.2f} (größtes {a.max():.2f} bei {a.argmax() + 1})  nachher {b.mean():.2f} ({b.max():.2f} bei {b.argmax() + 1})', flush=True)
