# Titelbild ohne Kanalname: titelbild.py <Bild> <Ziel.png>. Aufbau wie beim Henker
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
b = np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS), np.float32) / 255; b = np.clip((b - .5) * 1.06 + .5, 0, 1); y = np.linspace(0, 1, 1920)[:, None, None]; b *= 1 - .80 * np.clip((y - .55) / .15, 0, 1); im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); f = lambda g: ImageFont.truetype(os.environ['SCHRIFT'], g)
def zeile(im, t, y, br, c, mx=300, rand=12):
    g = mx
    while f(g).getlength(t) > br: g -= 2
    ImageDraw.Draw(im).text((540, y), t, font=f(g), fill=c, anchor='mm', stroke_width=rand, stroke_fill=(14, 8, 8)); return im
im = zeile(im, 'FLUG 19', 1165, 880, (255, 58, 38), 300); im = zeile(im, 'SPURLOS VERSCHWUNDEN', 1356, 800, (255, 255, 255), 150); d = ImageDraw.Draw(im); t = 'BERMUDADREIECK'; mx = 540; l = f(100).getlength(t); d.rounded_rectangle((mx - l / 2 - 44, 905, mx + l / 2 + 44, 1027), 26, fill=(255, 58, 38), outline=(14, 8, 8), width=9); d.text((mx, 966), t, font=f(100), fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(14, 8, 8)); im.save(sys.argv[2])
