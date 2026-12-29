# python3 werkzeuge/pruefen.py <ordner mit f_00000.jpg ...>    sucht Aufblitzen, Spruenge, stehende und schwarze Bilder
import sys,glob;from PIL import Image;import numpy as np;from multiprocessing import Pool
F=sorted(glob.glob(sys.argv[1]+'/f_*.jpg'))
def L(p):
    im=Image.open(p);im.draft('RGB',(270,480));return np.asarray(im.convert('RGB').resize((90,160),Image.BOX)).astype(float)
if __name__=='__main__':
    with Pool() as p:A=p.map(L,F,32)
    n=len(A);d=[0.]+[float(np.abs(A[i]-A[i-1]).mean()) for i in range(1,n)];s=lambda i:f'{i/30:.2f}s'
    o=sorted((float(min(d[i],d[i+1])-np.abs(A[i+1]-A[i-1]).mean()),i) for i in range(1,n-1))[-6:]
    print(n,'Bilder');print('Aufblitzen (ueber 6 genau ansehen, Stempel-Wackeln ist normal):',[(round(x,1),s(i)) for x,i in o])
    print('groesste Spruenge (sollten Schnitte sein):',sorted(s(i) for x,i in sorted((x,i) for i,x in enumerate(d))[-30:]))
    print('voellig gleiche Nachbarbilder:',[s(i) for i in range(1,n) if d[i]==0][:30]);print('fast schwarz:',[s(i) for i in range(n) if A[i].mean()<8][:40])
