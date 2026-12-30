# Titelbild im Hausstil: titelbild6.py <Bild 1080x1920> -> titelbild-hausstil.png
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as gf
b = np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS), np.float32) / 255; h = np.clip(b.max(2, keepdims=True) - .55, 0, 1) / .45 * b; b = 1 - (1 - b) * (1 - np.clip(sum(g * gf(h, (s, s, 0)) for g, s in ((.5, 12), (.5, 40), (.7, 110))), 0, 1) * .5)
y = np.linspace(0, 1, 1920)[:, None, None]; b *= 1 - .80 * np.clip((y - .58) / .16, 0, 1); im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im); f = lambda g: ImageFont.truetype(os.environ['SCHRIFT'], g)
def zeile(t, y, br, c, mx=300):
    g = mx
    while f(g).getlength(t) > br: g -= 2
    d.text((540, y), t, font=f(g), fill=c, anchor='mm', stroke_width=12, stroke_fill=(6, 8, 8))
zeile('RADIUM GIRLS', 1330, 930, (120, 255, 175)); zeile('SIE LEUCHTETEN IM DUNKELN', 1470, 860, (255, 255, 255)); im.save('titelbild-hausstil.png')
