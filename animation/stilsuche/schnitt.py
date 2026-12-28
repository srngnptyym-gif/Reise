# Bilder -> Clip und Vergleichsblätter. schnitt.py <Bilderordner> <Standbilder> <ton.wav> <Zielordner>
import sys, glob, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A, B, T, Z = sys.argv[1:5]; F = '/tmp/claude-0/s/943395051818/scratchpad/b3d/b800.ttf'
def schein(im):       # weiches Leuchten um helle Stellen, leichte Kontrastkurve, Rand dunkler
    a = np.asarray(im.convert('RGB'), np.float32) / 255; k = im.width / 1080; h = np.clip(a - .62, 0, 1); g = sum(np.asarray(Image.fromarray((h * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(q * k)), np.float32) / 255 * w for q, w in ((14, .55), (48, .8)))
    a = 1 - (1 - a) * (1 - np.clip(g, 0, 1)); a = np.clip(a + .10 * (a - .5) * (1 - np.abs(2 * a - 1)), 0, 1); m = a.mean(2, keepdims=True); a = np.clip(m + (a - m) * 1.12, 0, 1); y, x = np.mgrid[-1:1:im.height * 1j, -1:1:im.width * 1j]; return Image.fromarray((a * (1 - .28 * np.clip(x * x + y * y - .7, 0, 1))[..., None] * 255).astype(np.uint8))
def blatt(namen, datei, titel):
    b, h = 640, 1138; W = Image.new('RGB', (len(namen) // titel[0] * (b + 16) + 16, titel[0] * (h + 100) + 16), (10, 10, 12)); d = ImageDraw.Draw(W); sp = len(namen) // titel[0]
    for i, (n, t) in enumerate(namen): x, y = 16 + i % sp * (b + 16), 16 + i // sp * (h + 100); W.paste(schein(Image.open(f'{B}/{n}.png')).resize((b, h), 3), (x, y)); d.text((x + b / 2, y + h + 42), t, font=ImageFont.truetype(F, 46), fill=(255, 255, 255), anchor='mm')
    W.save(datei, quality=91)
if 'bilder' in sys.argv[5:] or len(sys.argv) == 5:
    blatt([('uhrkopf', '1  DINGKÖPFE'), ('schatten', '2  SCHATTENMENSCHEN'), ('statue', '3  STATUEN MIT RISSEN'), ('staub', '4  GEISTER AUS LICHT')], f'{Z}/stile.jpg', (2,)); blatt([('uhrkopf', 'RADIUM GIRLS'), ('bullauge', 'TITANIC'), ('rahmen', 'MONA LISA')], f'{Z}/dingkoepfe.jpg', (1,))
if 'clip' in sys.argv[5:] or len(sys.argv) == 5:
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '24', '-i', '-', '-i', T, '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', f'{Z}/bewegungstest.mp4'], stdin=subprocess.PIPE)
    for q in sorted(glob.glob(f'{A}/[0-9][0-9][0-9][0-9].png')): p.stdin.write(schein(Image.open(q).resize((1080, 1920), 3)).tobytes())
    p.stdin.close(); p.wait()
