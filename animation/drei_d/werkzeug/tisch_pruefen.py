# Steckt Kleidung in der Tischplatte? tisch_pruefen.py <Vorderkante z> <Unterseite y> <Oberseite y> <Rolle…>   (Maße in dm, Stoffe aus $LAGER; vorher umgebung.sh laden)
# Meldet je Rolle die größte Tiefe in Millimetern, getrennt nach Armen (weiter als 1,9 dm von der Mitte) und Rumpf, dazu die Kante, ab der der Tisch frei vor dem Bauch steht. Gut: Arme unter 6 mm, Rumpf 0.
import os, pickle, sys; import numpy as np
ka, un, ob = map(float, sys.argv[1:4])
for n in sys.argv[4:]:
    V = pickle.load(open(f"{os.environ['LAGER']}/{n}.pkl", 'rb'))[1][0]; x, y, z = V[..., 0], V[..., 1], V[..., 2]; arm = np.abs(x) > 1.9
    d = np.where((y > un) & (y < ob) & (z > ka), np.minimum(ob - y, z - ka), 0) * 100; a, r = np.where(arm, d, 0).max(1), np.where(arm, 0, d).max(1); m = (np.abs(x) < 1.5) & (y > un - .3) & (y < ob + .1)
    print(f'{n:9} Arme {a.max():5.1f} mm ({int((a > 6).sum())} von {len(a)} Bildern über 6 mm)   Rumpf {r.max():5.1f} mm   Tisch frei ab z = {np.where(m, z, -9).max() + .12:.2f}', 'gut' if a.max() < 6 and r.max() < 1 else 'STECKT DRIN')
