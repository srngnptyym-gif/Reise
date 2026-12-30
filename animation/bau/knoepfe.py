# Zeichnet auf Standbild-Bögen (bau/standbilder.js) türkis ein, wo in TikTok die Knöpfe rechts und die Beschreibung unten liegen (ungefähre Lage). Aufruf: python bau/knoepfe.py bogen0.jpg ... , Ergebnis: bogen0r.jpg
import sys
from PIL import Image, ImageDraw
# grobe TikTok-Knopffläche rechts und Beschreibung unten einzeichnen (432er Kacheln)
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGBA'); o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o)
    for y in range(0,im.size[1],768):
        for x in range(0,im.size[0],432):
            d.rectangle([x+int(925*.4),y+int(820*.4),x+431,y+int(1560*.4)],fill=(0,255,255,70)); d.rectangle([x,y+int(1480*.4),x+int(860*.4),y+767],fill=(0,255,255,50))
    Image.alpha_composite(im,o).convert('RGB').save(f.replace('.jpg','r.jpg'),quality=88)
