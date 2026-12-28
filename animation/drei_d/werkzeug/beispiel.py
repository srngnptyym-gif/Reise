# Kleinstes Beispiel für den Look: beispiel.py <Bild.png> [Breite]   eine Figur vor einer Wand, Gesicht im Schatten, ein Hauptlicht. Beim ersten Mal wird ihre Kleidung nur für diesen Augenblick gerechnet.
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HE + '/../../filme/027_radium/echt', HE + '/..']; os.environ['PROBE'] = '1'; AUS_ = os.path.abspath(sys.argv[1]); breite = int(sys.argv[2]) if len(sys.argv) > 2 else 300
import rollen
if not os.path.exists(f'{rollen.LAGER}/steht_p.pkl') or os.environ.get('NEU'): rollen.rechne('steht', 2.4)
import szenen as S; from szenen import *
s = bereit(breite, 7, bel=1.7); himmel(.05); R = Rolle('steht', ganz=True); R.D.bild(0)
netz('wand', [(-30, 9, 0), (30, 9, 0), (30, 9, 40), (-30, 9, 40)], [(0, 1, 2, 3)], putz()); dielen(-20, 20, -14, 9, 1.8)
spot((-11, -13, 24), (0, 0, 10), 9000, WARM, 40, .5); licht((12, 4, 16), (0, 0, 11), 500, (.4, .6, 1), 3); k = kamera((0, -26, 13), (0, 0, 10.5), 50); kam(k, (3, -30, 11), (0, 0, 9.6), 62)
s.render.filepath = AUS_; bpy.ops.render.render(write_still=True); print('BEISPIEL', AUS_)
