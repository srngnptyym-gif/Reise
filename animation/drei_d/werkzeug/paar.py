# paar.py <aus.jpg> <Breite je Bild> <Helligkeit> <Bild> … : legt Bilder nebeneinander
import sys; from PIL import Image, ImageEnhance
L = [Image.open(p).convert('RGB') for p in sys.argv[4:]]; b = int(sys.argv[2]); L = [ImageEnhance.Brightness(i.resize((b, round(i.height * b / i.width)), Image.LANCZOS)).enhance(float(sys.argv[3])) for i in L]; o = Image.new('RGB', (b * len(L), max(i.height for i in L))); [o.paste(i, (n * b, 0)) for n, i in enumerate(L)]; o.save(sys.argv[1], quality=90)
