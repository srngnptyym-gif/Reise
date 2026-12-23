"""Macht aus den Fotos (fotos.json) helle Graustufenbilder mit weichem Rand: python fotos.py <ordner mit den Originalen>

Weiß verschwindet im Film (Mischmodus multiply auf Rot), Schwarz bleibt schwarz. So entsteht der rot-schwarze Look.
"""
import json, sys, numpy as np
from PIL import Image, ImageFilter, ImageOps
from concurrent.futures import ProcessPoolExecutor
F = json.load(open("fotos.json"))
def mach(n):
    v = F[n]; im = Image.open(f'{sys.argv[1]}/{v["id"]}.jpg').convert("L")
    if v.get("dreh"): im = im.rotate(v["dreh"], expand=True)
    w, h = im.size; x0, y0, x1, y1 = v.get("aus", [0, 0, 1, 1]); im = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h)))
    B = v.get("breit", 1080); im = im.resize((B, round(B * im.height / im.width)), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=(v.get("tief", 1), v.get("hell", 1))).filter(ImageFilter.UnsharpMask(3, 90, 2))
    a = np.asarray(im, float) / 255; a = np.clip((a - .5) * v.get("kontrast", 1.25) + .5 + v.get("plus", 0), 0, 1) ** v.get("gamma", 1.0); h, w = a.shape
    if v.get("rand", "oval") != "voll":
        y, x = np.mgrid[0:h, 0:w]; x = np.abs(x / w * 2 - 1); y = np.abs(y / h * 2 - 1); r = (x ** 3.2 + y ** 3.2) ** (1 / 3.2); m = np.clip((1 - r) / v.get("weich", .3), 0, 1); m = m * m * (3 - 2 * m)
        if v["rand"] == "unten": m = np.clip((h - np.arange(h))[:, None] / h / .25, 0, 1) * np.ones((h, w)); m = m * m * (3 - 2 * m)
        if v["rand"] == "seiten": m = np.clip((1 - x) / .25, 0, 1); m = m * m * (3 - 2 * m)
        a = 1 - (1 - a) * m
    Image.fromarray((a * 255).astype("uint8")).save(f"fotos/{n}.jpg", quality=80)
if __name__ == "__main__":
    if len(sys.argv) > 1:      # ohne Ordner: nur js/fotos.js aus den fertigen Bildern in fotos/ neu schreiben
        with ProcessPoolExecutor(4) as p: list(p.map(mach, F))
    import base64      # als Text eingebettet, weil der Browser Bilder aus Dateien nicht in ein Video schreiben lässt
    open("js/fotos.js", "w").write("const FOTOS={};\n" + "".join(f'FOTOS["{n}"]=new Image();FOTOS["{n}"].src="data:image/jpeg;base64,{base64.b64encode(open(f"fotos/{n}.jpg","rb").read()).decode()}";\n' for n in F) + "const NACHWEIS=" + json.dumps({n: v["autor"] for n, v in F.items()}, ensure_ascii=False) + ";\n")
