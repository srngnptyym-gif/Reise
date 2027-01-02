# Titelbild im Henker-Aufbau, ohne Kanalname: titelbild.py <Bild> <Teil> <zweite Zeile> [Verschiebung nach unten in Bildpunkten] -> titelbild-teil-<Teil>.png. „TEIL …“ steht nur hier, nicht im Film
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
T, Z = sys.argv[2], sys.argv[3]; ab = int(sys.argv[4]) if len(sys.argv) > 4 else 0; im = Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS)
if ab: q = Image.new('RGB', im.size); q.paste(im.crop((0, 0, 1080, 1)).resize((1080, max(ab, 1))), (0, 0)); q.paste(im, (0, ab)); im = q
b = np.asarray(im, np.float32) / 255; b = np.clip((b - .5) * 1.06 + .5, 0, 1); y = np.linspace(0, 1, 1920)[:, None, None]; b *= 1 - .80 * np.clip((y - .55) / .15, 0, 1); im = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)); f = lambda g: ImageFont.truetype(os.environ['SCHRIFT'], g)
def zeile(im, t, y, br, c, mx=300, rand=12):
    g = mx
    while f(g).getlength(t) > br: g -= 2
    ImageDraw.Draw(im).text((540, y), t, font=f(g), fill=c, anchor='mm', stroke_width=rand, stroke_fill=(14, 8, 8)); return im
im = zeile(im, 'DRACULA', 1175, 820, (255, 58, 38), 300); im = zeile(im, Z, 1362, 760, (255, 255, 255), 150); d = ImageDraw.Draw(im); t = f'TEIL {T}'; mx = 540; l = f(104).getlength(t); d.rounded_rectangle((mx - l / 2 - 44, 296, mx + l / 2 + 44, 432), 26, fill=(255, 58, 38), outline=(14, 8, 8), width=9); d.text((mx, 363), t, font=f(104), fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(14, 8, 8)); im.save(f'titelbild-teil-{T}.png')
