# Titelbild ohne Kanalname: titelbild.py <Bild 1080x1920> -> titelbild.png
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
b = np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS), np.float32) / 255; b = np.clip((b - .5) * 1.06 + .5, 0, 1); y = np.linspace(0, 1, 1920)[:, None, None]; b *= 1 - .88 * np.clip((y - .54) / .16, 0, 1); im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); f = lambda g: ImageFont.truetype(os.environ['SCHRIFT'], g)
def zeile(im, t, y, br, c, mx=300, glut=0):
    g = mx
    while f(g).getlength(t) > br: g -= 2
    if glut: l = Image.new('RGB', im.size); ImageDraw.Draw(l).text((540, y), t, font=f(g), fill=c, anchor='mm'); l = l.filter(ImageFilter.GaussianBlur(26)); im = Image.fromarray((255 * (1 - (1 - np.asarray(im) / 255.) * (1 - glut * np.asarray(l) / 255.))).astype(np.uint8))
    ImageDraw.Draw(im).text((540, y), t, font=f(g), fill=c, anchor='mm', stroke_width=8, stroke_fill=(8, 5, 5)); return im
im = zeile(im, 'JACK THE RIPPER', 1215, 930, (255, 59, 48), 260, .9); im = zeile(im, 'NIEMAND KENNT SEIN GESICHT', 1375, 860, (255, 255, 255)); im.save('titelbild.png')
