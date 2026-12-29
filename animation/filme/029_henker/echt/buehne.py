# Schlichte Bühne: Boden und Wand als eine weiche Hohlkehle, ein warmes Hauptlicht, eine Lichtkante, wenig Fülllicht. Dazu die wenigen Dinge, die der Film braucht.
from figuren import *; from orte_echt import *; import orte_echt; from szenen28 import z01, nur_in, ohne_licht, schleier, wehen
KANTE = (.52, .74, 1.); FEUER = (1, .62, .30); WARM = (1, .80, .56); KUEHL = (.36, .56, .80)
def rasch(): c = bpy.context.scene.cycles; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'
GRUND = dict(franz=(.050, .085, .098), hof=(.088, .112, .086), dunkel=(.044, .044, .046), rot=(.16, .012, .010), brot=(.190, .105, .046))
def kehle(farbe, tief=9.):
    n = 24; prof = [(-90, 0), (tief, 0)] + [(tief + 5 * math.sin(a), 5 - 5 * math.cos(a)) for a in np.linspace(0, math.pi / 2, n)] + [(tief + 5, 90)]; V = [(x, y, z) for y, z in prof for x in (-90, 90)]; return netz('hohlkehle', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)], putz(farbe, .92))
def buehne(b, p, grund='franz', bel=1., tief=9., haupt=(-17, -21, 25), auf=(0, 0, 9), watt=95000, grad=40, kante=KANTE, kwatt=9000, fuell=1500):
    s = bereit(b, p, bel=bel); rasch(); himmel(.24, 'night'); w = kehle(GRUND.get(grund, grund), tief); k = kamera((0, -30, 12), (0, 0, 12), 45, 5.6); h = spot(haupt, auf, watt, WARM, grad, .25, .5); ka = licht((13, min(tief - 1, 9), 22), (0, 0, 13), kwatt, kante, 3); f = licht((10, -22, 9), (0, 0, 10), fuell, KUEHL, 6); return dict(s=s, k=k, w=w, haupt=h, kante=ka, fuell=f)
