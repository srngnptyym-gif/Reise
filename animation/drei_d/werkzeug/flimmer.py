# Wo flackert es? flimmer.py film <mp4> | flimmer.py szene <Ordner> …  : misst je Bild, wie stark Helligkeit hin- und herspringt (Bild gegen Mittel der Nachbarn), ganz und in Feldern
import sys, subprocess, glob, numpy as np
from PIL import Image
def werte(A, name, schnitte=()):
    A = A.astype(np.float32); n = len(A); g = A.mean((1, 2)); d = np.abs(np.diff(A, axis=0)).mean((1, 2)); cut = {i + 1 for i in range(n - 1) if d[i] > 14}; Z = A[1:-1] - (A[:-2] + A[2:]) / 2; ok = np.array([not ({i, i + 1, i + 2} & (cut | {c + 1 for c in cut})) for i in range(n - 2)])
    gz = np.abs(g[1:-1] - (g[:-2] + g[2:]) / 2) * ok; f = np.abs(Z) * ok[:, None, None]; feld = f.mean(0)
    top = np.argsort(gz)[::-1][:6]; print(f'{name:10} Bilder {n}  ganzes Bild: Mittel {gz.mean():.2f} größte ' + ' '.join(f'{i+1}:{gz[i]:.1f}' for i in top), flush=True)
    y, x = np.unravel_index(np.argsort(feld.ravel())[::-1][:6], feld.shape); print(f'{"":10} Felder: Mittel {feld.mean():.2f} stärkste (x%,y%:Wert) ' + ' '.join(f'({100*b//A.shape[2]},{100*a//A.shape[1]}:{feld[a,b]:.1f})' for a, b in zip(y, x)), flush=True); return gz, cut
if sys.argv[1] == 'film':
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[2], '-vf', 'scale=36:64:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout; A = np.frombuffer(r, np.uint8).reshape(-1, 64, 36); gz, cut = werte(A, 'film'); fps = 24
    s = [(round(gz[i], 1), round((i + 1) / fps, 2)) for i in np.argsort(gz)[::-1][:25]]; print('stärkste Stellen (Sek):', sorted((b, a) for a, b in s)); print('Schnitte', sorted(round(c / fps, 2) for c in cut))
else:
    for o in sys.argv[2:]: L = sorted(glob.glob(f'{o}/*.png')); werte(np.stack([np.asarray(Image.open(q).convert('L').resize((36, 64), Image.BOX)) for q in L]), o.split('/')[-1])
