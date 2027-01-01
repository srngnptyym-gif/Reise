# Titelbild ohne Kanalname: titelbild.py <Bild> <Ziel.png>. Aufbau wie beim Henker
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
b = np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS), np.float32) / 255; b = np.clip((b - .5) * 1.06 + .5, 0, 1); y = np.linspace(0, 1, 1920)[:, None, None]; b *= 1 - .80 * np.clip((y - .55) / .15, 0, 1); im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); f = lambda g: ImageFont.truetype(os.environ['SCHRIFT'], g)
def zeile(im, t, y, br, c, mx=300, rand=12):
    g = mx
    while f(g).getlength(t) > br: g -= 2
    ImageDraw.Draw(im).text((540, y), t, font=f(g), fill=c, anchor='mm', stroke_width=rand, stroke_fill=(14, 8, 8)); return im
im = zeile(im, 'MAUERFALL', 1158, 880, (255, 58, 38), 300); im = zeile(im, 'DU BIST GRENZER', 1352, 780, (255, 255, 255), 150); d = ImageDraw.Draw(im); t = 'BERLIN 1989'; mx = 540; l = f(104).getlength(t); d.rounded_rectangle((mx - l / 2 - 44, 905, mx + l / 2 + 44, 1031), 26, fill=(255, 58, 38), outline=(14, 8, 8), width=9); d.text((mx, 968), t, font=f(104), fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(14, 8, 8)); im.save(sys.argv[2])
