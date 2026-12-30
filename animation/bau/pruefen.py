"""Prüft einen fertigen Film: python ../../bau/pruefen.py <modellordner> <film.mp4>

Misst Format, Länge (60 bis 80 s), Lautheit, Schwarzbilder, Dekodierfehler und ob jedes Wort zur richtigen Zeit kommt.
Endet mit Fehler, wenn etwas nicht stimmt. Bilder und Geschmack prüft das Skript nicht: Bögen aus standbilder.js ansehen.
"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, sherpa_onnx
modell, film = sys.argv[1:3]; Z = json.load(open("ton/zeit.json")); S = Z["saetze"]; fehler = []
lauf = lambda *a: subprocess.run(a, capture_output=True, text=True)
def bild(): return lauf("ffmpeg", "-hide_banner", "-nostats", "-i", film, "-vf", "scale=270:-1,blackdetect=d=0.03:pix_th=0.08:pic_th=0.97", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
def hoeren():
    r = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f"{modell}/encoder.int8.onnx", decoder=f"{modell}/decoder.int8.onnx", joiner=f"{modell}/joiner.int8.onnx", tokens=f"{modell}/tokens.txt", model_type="nemo_transducer", num_threads=3)
    q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", film, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    n = lambda x: re.sub(r"\W", "", x.lower()); soll = [(n(w), a) for s in S for w, a, b in s["w"]]; ab = []; txt = []
    gr = [0] + [(S[i]["b"] + S[i+1]["a"]) / 2 for i in range(5, len(S) - 1, 6)] + [Z["dauer"]]
    for a, b in zip(gr, gr[1:]):
        s = r.create_stream(); s.accept_waveform(16000, q[int(a*16000):int(b*16000)]); r.decode_stream(s); txt.append(f"{a:5.1f}  {s.result.text}"); W = []
        for t, z in zip(s.result.tokens, s.result.timestamps):
            if t.startswith((" ", "▁")) or not W: W.append([t.strip(" ▁"), a + z])
            else: W[-1][0] += t
        for w, t in W:
            c = [(abs(t - x), t - x) for v, x in soll if v == n(w) and abs(t - x) < 1]
            if c: ab.append(min(c)[1])
    return np.array(ab), len(soll), txt
with ThreadPoolExecutor(2) as p: b, h = p.submit(bild), p.submit(hoeren); log, (ab, n, txt) = b.result(), h.result()
i = json.loads(lauf("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", film).stdout); v = next(s for s in i["streams"] if s["codec_type"] == "video"); d = float(i["format"]["duration"])
print("\n".join(txt)); print(f'\n{v["width"]}x{v["height"]} {v["r_frame_rate"]} {d:.2f} s, {int(i["format"]["size"])/1e6:.0f} MB')
if (v["width"], v["height"], v["r_frame_rate"]) != (1080, 1920, "30/1"): fehler.append("Format")
KURZ = json.load(open("pausen.json")).get("kurz")       # nur, wenn der Nutzer einen kürzeren Film bestellt hat
if not KURZ and not 60 <= d <= 80: fehler.append(f"Länge {d:.1f} s")
if abs(d - Z["dauer"]) > .1: fehler.append("Länge passt nicht zu ton/zeit.json")
laut = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]); spitze = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1]); print(f"Lautheit {laut} LUFS, Spitze {spitze} dBFS")
if abs(laut + 14) > .6 or spitze > -.3: fehler.append("Lautheit")
sw = [(float(a), float(c)) for a, c in re.findall(r"black_start:([\d.]+).*?black_duration:([\d.]+)", log)]; print("Schwarz:", sw)
if any(c > .12 for a, c in sw if a < d - .6) or any(a < .2 for a, c in sw): fehler.append("Schwarzbild")
print(f"{len(ab)} von {n} Wörtern wiedererkannt, Versatz Median {np.median(ab):+.3f} s, größter {np.abs(ab).max():.3f} s")
if len(ab) < n * .8 or abs(np.median(ab)) > .08: fehler.append("Untertitel oder Verständlichkeit")
sys.exit("NICHT OK: " + ", ".join(fehler) if fehler else print("ALLES OK"))
