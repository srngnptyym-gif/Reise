# Schlichte Bühne: Boden und Wand als eine weiche Hohlkehle, ein warmes Hauptlicht, eine Lichtkante, wenig Fülllicht. Dazu die wenigen Dinge, die der Film braucht.
from figuren import *; from orte_echt import *; import orte_echt; from szenen28 import z01, nur_in, ohne_licht, schleier, wehen
KANTE = (.52, .74, 1.); FEUER = (1, .62, .30); WARM = (1, .80, .56); KUEHL = (.36, .56, .80)
def rasch(): c = bpy.context.scene.cycles; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'
GRUND = dict(franz=(.050, .085, .098), hof=(.088, .112, .086), dunkel=(.044, .044, .046), rot=(.16, .012, .010), brot=(.190, .105, .046))
from orte29 import *
def buehne(b, p, grund='franz', bel=1., tief=9., haupt=(-17, -21, 25), auf=(0, 0, 9), watt=95000, grad=40, kante=KANTE, kwatt=9000, fuell=900, **raum):       # grund = Ort: hof (Marktplatz am Tag), franz (Platz vor der Stadtmauer am Abend), henker / dunkel (Stube), brot (Backstube)
    s = bereit(b, p, bel=bel - .62); rasch(); k = kamera((0, -30, 12), (0, 0, 12), 45, 5.6)
    if grund in ('hof', 'franz'): O = markt(grund, versatz=raum.get('versatz', (0, 0, 0))); ka = licht((13, 9, 22), (0, 0, 13), kwatt * .8, kante, 3); return dict(s=s, k=k, w=O['w'], haupt=O['sonne'], kante=ka, fuell=ka)
    O = stube('baecker' if grund == 'brot' else 'henker', **{**dict(tief=max(tief, 9.) + 6), **raum}); h = spot(haupt, auf, watt * .55, (1, .86, .66), grad + 25, .8, .8); ka = licht((13, 6, 22), (0, 0, 13), kwatt * .5, kante, 3); f = licht((10, -24, 14), (0, 0, 10), fuell * 2.5, (.72, .82, 1.), 9); return dict(s=s, k=k, w=O['w'], haupt=h, kante=ka, fuell=f)
