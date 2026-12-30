"""Findet jedes Skriptwort in der Aufnahme (lokale Spracherkennung) und schreibt ton/woerter.json.

Aufruf: python ../../bau/ausrichten.py <ordner mit sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8>
"""
import json, re, sys, subprocess
from difflib import SequenceMatcher
import numpy as np, sherpa_onnx

modell, quelle = sys.argv[1], "ton/stimme.mp3"
roh = subprocess.run(["ffmpeg", "-v", "error", "-i", quelle, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(roh, np.float32)
EINS = dict(null=0, ein=1, eins=1, eine=1, einen=1, einem=1, einer=1, zwei=2, drei=3, vier=4, fünf=5, sechs=6, sieben=7, acht=8, neun=9, zehn=10, elf=11, zwölf=12, sechzehn=16, siebzehn=17,
            zwanzig=20, dreißig=30, vierzig=40, fünfzig=50, sechzig=60, siebzig=70, achtzig=80, neunzig=90)
def zahl(w):                    # "neunzehnhundertelf" -> 1911; None, wenn das Wort keine Zahl ist
    for t, f in (("tausend", 1000), ("hundert", 100)):
        if t in w: a, b = w.split(t, 1); x, y = (1 if not a else zahl(a)), (0 if not b else zahl(b.removeprefix("und") or "null")); return None if None in (x, y) else x * f + y
    if w in EINS: return EINS[w]
    if w.endswith("zehn") and w[:-4] in EINS: return EINS[w[:-4]] + 10
    if "und" in w: a, b = w.split("und", 1); return EINS[a] + EINS[b] if a in EINS and b in EINS else None
norm = lambda s: re.sub(r"[^a-zäöüß0-9]", "", s.lower())
aehnlich = lambda a, b: 1.0 if zahl(a) is not None and str(zahl(a)) == b else SequenceMatcher(None, a, b).ratio()
r = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder=f"{modell}/encoder.int8.onnx", decoder=f"{modell}/decoder.int8.onnx", joiner=f"{modell}/joiner.int8.onnx",
    tokens=f"{modell}/tokens.txt", model_type="nemo_transducer", num_threads=4)
s = r.create_stream(); s.accept_waveform(16000, x); r.decode_stream(s)
hoer = []
for tok, t in zip(s.result.tokens, s.result.timestamps):
    if tok.startswith((" ", "▁")) or not hoer: hoer.append([tok.strip(" ▁"), t, t + .12])
    else:
        hoer[-1][0] += tok
        if norm(tok): hoer[-1][2] = t + .12
hoer = [h for h in hoer if norm(h[0])]
print(s.result.text)
saetze = json.load(open("skript.json"))
sk = [(i, w) for i, z in enumerate(saetze) for w in z["t"].split() if norm(w)]
n, m = len(sk), len(hoer)
d = np.zeros((n + 1, m + 1)); d[:, 0] = np.arange(n + 1) * .7; d[0] = np.arange(m + 1) * .7
weg = np.zeros((n + 1, m + 1), int); weg[1:, 0] = 1; weg[0, 1:] = 2
A = [[aehnlich(norm(w), norm(h[0])) for h in hoer] for _, w in sk]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        k = (d[i-1, j-1] + 1 - A[i-1][j-1], d[i-1, j] + .7, d[i, j-1] + .7)
        weg[i, j] = int(np.argmin(k)); d[i, j] = min(k)
zeit = [None] * n; i, j = n, m
while i > 0 or j > 0:
    if weg[i, j] == 0:
        if A[i-1][j-1] >= .5: zeit[i-1] = hoer[j-1][1:]
        i -= 1; j -= 1
    elif weg[i, j] == 1: i -= 1
    else: j -= 1
print("Treffer", sum(z is not None for z in zeit), "/", n, [sk[q][1] for q in range(n) if zeit[q] is None])
# Pegel, um Satzanfang/-ende sauber in die Stille zu legen
H = 160; e = np.array([np.sqrt(np.mean(x[k:k+H*2]**2)) for k in range(0, len(x) - H*2, H)])
db = 20 * np.log10(e + 1e-6); schw = max(-48, np.percentile(db, 95) - 34)
for q, z in enumerate(saetze):
    idx = [k for k in range(n) if sk[k][0] == q]
    z["w"] = [[sk[k][1], *(zeit[k] or [None, None])] for k in idx]
    ts = [zeit[k] for k in idx if zeit[k]]
    z["a"], z["b"] = ts[0][0], ts[-1][1]
for q, z in enumerate(saetze):  # geschnitten wird an der leisesten Stelle zwischen zwei Sätzen
    if q == 0: z["von"] = 0.0; continue
    p = int((saetze[q-1]["b"] - .1) * 100); r2 = max(p + 3, int(z["a"] * 100) + 1)
    glatt = np.convolve(e, np.ones(4) / 4, "same")
    z["von"] = saetze[q-1]["bis"] = float((p + int(np.argmin(glatt[p:r2]))) / 100 + .01)
saetze[-1]["bis"] = len(x) / 16000
for z in saetze:  # nicht erkannte Wörter gleichmäßig dazwischenlegen
    for k, w in enumerate(z["w"]):
        if w[1] is None:
            l = z["w"][k-1][2] if k else z["von"]; r3 = next((v[1] for v in z["w"][k+1:] if v[1] is not None), z["bis"])
            w[1], w[2] = l + .05, max(l + .15, r3 - .05)
    z["a"], z["b"] = z["w"][0][1], z["w"][-1][2]
json.dump(saetze, open("ton/woerter.json", "w"), ensure_ascii=False, indent=0)
for z in saetze:
    print(f'{z["id"]:10} Schnitt {z["von"]:6.2f}-{z["bis"]:6.2f}  Wort {z["a"]:6.2f}-{z["b"]:6.2f}  {db[int(z["von"]*100)]:5.0f} dB  {z["t"]}')
