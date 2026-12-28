# Schnelle Bewegungsskizze ohne Rechnerbild: zeigt die Haltungen als graue Figur. skizze(k, posen, zeiten, datei, blick=(Drehung, Neigung), mitte, hoehe)
from leute import *
from PIL import Image, ImageDraw
def skizze(k, posen, zeiten, datei, dreh=20., neig=8., mitte=(0, 10, 0), hoehe=18., b=230, h=330, zusatz=None):
    F = np.array([[a for a, _ in q] for q in k.f['body']]); vb = k.v[:k.nk]; W = k.W[:k.nk]; A = rot((1, 0, 0), neig) @ rot((0, 1, 0), -dreh); li = ein((.4, .7, .8)); L = []
    for t in zeiten:
        P = k.beuge(k.pose(posen[min(int(round(t * FPS)), len(posen) - 1)]), vb, W); Q = (P - mitte) @ A.T; m = h / hoehe; q = Q[F]; n = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; hl = np.clip(n @ li, 0, 1); vo = n[:, 2] > 0; im = Image.new('L', (b, h), 235); d = ImageDraw.Draw(im); z = q[:, :, 2].mean(1)
        for i in np.argsort(z):
            if vo[i]: d.polygon([(b / 2 + x * m, h / 2 - y * m) for x, y, _ in q[i]], fill=int(40 + 170 * hl[i]))
        for p in (zusatz(t) if zusatz else []): x, y, _ = (np.asarray(p, float) - mitte) @ A.T; d.ellipse([b / 2 + x * m - 3, h / 2 - y * m - 3, b / 2 + x * m + 3, h / 2 - y * m + 3], fill=0)
        d.text((4, 3), f'{t:.2f}', fill=0); L.append(im)
    sp_ = min(len(L), 10); o = Image.new('L', (b * sp_, h * -(-len(L) // sp_)), 255); [o.paste(im, (i % sp_ * b, i // sp_ * h)) for i, im in enumerate(L)]; o.save(datei)
