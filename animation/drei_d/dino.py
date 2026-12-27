# T-Rex-Kopf aus Formeln (Abstandsfeld -> Netz) mit Schuppenhaut. Maße in Metern, Schnauze nach -y, z hoch. Kopf etwa 1,4 m lang.
from mensch import *
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
AUGE = np.array([.205, .02, .33]); AR = .052       # rechtes Auge (x > 0), Radius
def kapsel(P, a, b, ra, rb, q=(1, 1, 1)):       # Abstand zu einem Kegelstumpf mit runden Enden, q staucht die Achsen
    q = np.array(q, float); a, b = np.array(a) / q, np.array(b) / q; p = P / q; d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0, 1); return (np.linalg.norm(p - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)) * q.min()
def weich(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)       # weiche Vereinigung
def ohne(a, b, k): return -weich(-a, b, k)
def schaedel(P):
    X = np.abs(P[..., 0]); S = np.stack([X, P[..., 1], P[..., 2]], -1)
    d = kapsel(P, (0, .30, .20), (0, -.72, .13), .24, .135, (.92, 1, 1.05)); d = weich(d, kapsel(P, (0, -.35, .19), (0, -.78, .10), .17, .125, (.86, 1, 1)), .10)       # Hirnkasten und Schnauze
    d = weich(d, kapsel(S, (.17, .22, .10), (.20, .40, -.05), .13, .12), .12)                                      # Kaumuskel
    d = weich(d, kapsel(S, (.10, -.12, .335), (.155, .10, .425), .045, .05), .05); d = weich(d, kapsel(S, (.17, .02, .42), (.215, .10, .40), .035, .035), .035)        # Wulst und Höcker über dem Auge
    d = weich(d, kapsel(S, (.045, -.70, .245), (.085, -.18, .335), .022, .035), .05)                             # Nasenrücken-Kanten
    d = weich(d, kapsel(S, (.15, .02, .215), (.10, -.55, .10), .055, .05), .07)                                  # Wange über der Lippe
    d = ohne(d, kapsel(S, (.235, -.17, .245), (.20, -.38, .215), .045, .05), .06)                                # Mulde vor dem Auge
    d = ohne(d, kapsel(S, (.235, .19, .27), (.235, .26, .20), .035, .045), .06)                                  # Mulde hinter dem Auge
    d = ohne(d, kapsel(S, (.095, -.80, .195), (.075, -.76, .185), .018, .02), .025)                              # Nasenloch
    d = ohne(d, kapsel(P, (0, .15, -.10), (0, -.95, -.035), .125, .10, (1.05, 1, .85)), .03)                     # Gaumen
    d = weich(d, kapsel(S, (.215, .02, .325), (.17, .02, .32), .062, .07), .03)                                  # Augenlider als Kugel
    d = weich(d, kapsel(P, (0, .25, .15), (0, 1.1, .30), .26, .36), .15)                                         # Hals
    return d
def kiefer(P):       # Drehpunkt hinten bei (0, .30, -.02); hier geschlossen
    X = np.abs(P[..., 0]); S = np.stack([X, P[..., 1], P[..., 2]], -1); d = kapsel(S, (.17, .30, -.06), (.055, -.66, -.075), .075, .062, (1, 1, 1.25)); d = weich(d, kapsel(P, (0, .25, -.13), (0, -.60, -.105), .10, .07), .10)
    d = ohne(d, kapsel(P, (0, .20, .03), (0, -.62, .0), .105, .055, (1, 1, .9)), .03); return weich(d, kapsel(P, (0, .35, -.13), (0, .9, -.02), .17, .28), .12)
def netz_aus(f, lo, hi, h):
    ax = [np.arange(a, b, h) for a, b in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32); D = np.concatenate([f(x) for x in np.array_split(G, 12)]); D = gaussian_filter(D, .8); v, t, _, _ = marching_cubes(D, 0); return v * h + np.array(lo), t[:, ::-1]
