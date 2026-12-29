# Zeichnet den Brief und die Zeitung als Bilder (eigene Handschrift aus Hershey-Linien, erfundene Zeitung). papier.py -> bilder/brief.png, bilder/zeitung.png ; schrift_wege(text, breite) gibt die Federwege für die Schreibszenen
import numpy as np, os; from HersheyFonts import HersheyFonts
HE_ = os.path.dirname(os.path.abspath(__file__)); r = np.random.default_rng(5)
def roh(text, schrift='scripts'):       # Striche als Punktfolgen, Schrifthöhe 1
    h = HersheyFonts(); h.load_default_font(schrift); h.normalize_rendering(1.); return [np.array(q, float) for q in h.strokes_for_text(text) if len(q) > 1]
def rund(q, n=6):       # Ecken der Linien rund machen
    q = np.asarray(q, float); q = q[np.r_[True, np.linalg.norm(np.diff(q, axis=0), axis=1) > 1e-6]]
    if len(q) < 3: return q
    P = np.vstack([2 * q[0] - q[1], q, 2 * q[-1] - q[-2]]); O = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for u in np.linspace(0, 1, n, endpoint=False): O.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(O + [q[-1]])
def schrift_wege(text, breite):       # Federwege, Breite in dm, Mitte bei 0; leicht unruhig und schräg wie von Hand
    S = [rund(q) for q in roh(text)]; A = np.vstack(S); g = breite / (A[:, 0].max() - A[:, 0].min()); m = (A[:, 0].max() + A[:, 0].min()) / 2; y0 = np.median(A[:, 1]); O = []
    for q in S: p = (q - [m, y0]) * g; p[:, 0] += .10 * p[:, 1]; p[:, 1] += .012 * breite * np.sin(p[:, 0] / breite * 9 + 1) + .02 * p[:, 0]; O.append(p)
    return O
def male_text(d, text, x, y, gr, farbe, dick):       # eine Zeile Handschrift auf ein PIL-Bild
    lw = 0
    for q in roh(text):
        p = rund(q) * gr; p[:, 0] += .10 * p[:, 1]; p[:, 1] += 1.6 * np.sin(p[:, 0] / 90 + y); P = [(x + a, y - b) for a, b in p]; lw = max(lw, p[:, 0].max())
        for i in range(len(P) - 1): w = dick * (.75 + .5 * abs(P[i + 1][1] - P[i][1]) / (abs(P[i + 1][1] - P[i][1]) + abs(P[i + 1][0] - P[i][0]) + 1e-6)); d.line([P[i], P[i + 1]], fill=farbe, width=max(1, int(round(w)))); d.ellipse([P[i][0] - w / 2, P[i][1] - w / 2, P[i][0] + w / 2, P[i][1] + w / 2], fill=farbe)
    return lw
if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont, ImageFilter; os.makedirs(HE_ + '/bilder', exist_ok=True)
    def papier(b, h, c, fleck=.10):
        a = np.zeros((h, b)); 
        for s, g in ((6, .5), (20, .3), (80, .2)): k = Image.fromarray((r.random((h // (h // s), max(2, s * b // h))) * 255).astype(np.uint8)).resize((b, h), Image.BICUBIC); a += np.asarray(k) / 255. * g
        a = (a - .5) * fleck * 2 + r.normal(0, .010, (h, b)); return Image.fromarray(np.clip((np.array(c)[None, None] * (1 + a[..., None])) * 255, 0, 255).astype(np.uint8))
    B, H = 1300, 1700; im = papier(B, H, (.80, .72, .56)); T = im.copy(); d = ImageDraw.Draw(T); rot_ = (150, 12, 10); y = 150
    male_text(d, '25 Sept: 1888', 760, y, 74, rot_, 5); y += 150; male_text(d, 'Dear Boss,', 90, y, 118, rot_, 8); y += 130
    for z in ('I keep on hearing the police', 'have caught me but they wont', 'fix me just yet. I have laughed', 'when they look so clever and talk', 'about being on the right track.'): male_text(d, z, 90 + r.normal(0, 8), y, 80, rot_, 5); y += 112
    y += 60; male_text(d, 'Good luck. Yours truly', 330, y, 80, rot_, 5); y += 165; male_text(d, 'Jack the Ripper', 330, y, 150, rot_, 10)
    im = Image.blend(im, T, .93); im = im.filter(ImageFilter.GaussianBlur(.7)); im.save(HE_ + '/bilder/brief.png'); papier(B, H, (.80, .72, .56)).save(HE_ + '/bilder/leer.png')
    B, H = 1500, 1080; z = papier(B, H, (.70, .67, .59), .06); d = ImageDraw.Draw(z); L = '/usr/share/fonts/truetype/liberation/LiberationSerif-'; f = lambda g, s='Bold': ImageFont.truetype(L + s + '.ttf', g); sw_ = (22, 20, 18)
    def mitte(t, y, g, s='Bold', b=None):
        while b and d.textlength(t, font=f(g, s)) > b: g -= 2
        d.text(((B - d.textlength(t, font=f(g, s))) / 2, y), t, font=f(g, s), fill=sw_)
    mitte('The Evening Lantern', 26, 92); d.line([(50, 138), (B - 50, 138)], fill=sw_, width=5); d.line([(50, 148), (B - 50, 148)], fill=sw_, width=2); mitte('LONDON,  OCTOBER  1888.                                                              ONE  PENNY.', 156, 32, 'Regular'); d.line([(50, 198), (B - 50, 198)], fill=sw_, width=2)
    mitte('JACK THE RIPPER', 202, 300, 'Bold', B - 110); mitte('LONDON  IN  FEAR', 384, 150, 'Bold', B - 420); d.line([(50, 548), (B - 50, 548)], fill=sw_, width=3)
    W = 'the police of the city have questioned more than two thousand persons without result and the streets of the east end remain empty after dark the letter written in red ink was received by post and is now shown to the public in the hope that the hand may be known by any reader many believe it to be the work of a joker with a pen'.split(); n = 5; bw = (B - 100 - (n - 1) * 24) / n
    for s in range(n):
        x0 = 50 + s * (bw + 24); y = 566
        if s: d.line([(x0 - 12, 560), (x0 - 12, H - 20)], fill=sw_, width=1)
        while y < H - 30:
            if s == 2 and y < 860: y = 866
            t = ''; 
            while True:
                w = W[r.integers(len(W))]
                if d.textlength(t + ' ' + w, font=f(21, 'Regular')) > bw: break
                t = (t + ' ' + w).strip()
            d.text((x0, y), t, font=f(21, 'Regular'), fill=(48, 45, 40)); y += 24
    x0 = 50 + 2 * (bw + 24); d.rectangle([x0, 566, x0 + bw, 856], fill=(60, 57, 50)); c = x0 + bw / 2; d.ellipse([c - 78, 590, c + 78, 746], fill=(150, 144, 126)); s_ = (14, 13, 12); d.ellipse([c - 34, 668, c + 34, 752], fill=s_); d.rectangle([c - 34, 600, c + 34, 682], fill=s_); d.ellipse([c - 66, 672, c + 66, 694], fill=s_); d.polygon([(c - 96, 856), (c - 78, 770), (c - 24, 738), (c + 24, 738), (c + 78, 770), (c + 96, 856)], fill=s_)
    z.filter(ImageFilter.GaussianBlur(.8)).save(HE_ + '/bilder/zeitung.png'); print('fertig')
