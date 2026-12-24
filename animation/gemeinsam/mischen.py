"""Stimme bearbeiten, Musik unter der Stimme absenken, zwei Mischungen schreiben. Wird von bau/ton.py geladen."""
# ---------- Stimme ----------
roh = subprocess.run(["ffmpeg", "-v", "error", "-i", "ton/stimme.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
q = np.frombuffer(roh, np.float32).astype(float); V = np.zeros(N + SR * 6)
for s in Z["saetze"]:
    x = q[int(s["von"] * SR):int(s["bis"] * SR)].copy()
    if s.get("tempo", 1) != 1: x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={s['tempo']}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
    r = int(.006 * SR); x[:r] *= np.linspace(0, 1, r); x[-r:] *= np.linspace(1, 0, r); i = int(s["film"] * SR); V[i:i+len(x)] += x
V = hp(V, 75); h = np.sqrt(np.convolve(V ** 2, np.ones(4800) / 4800, "same")); ziel = np.percentile(h[h > 1e-3], 85)
gain = np.clip((ziel / np.maximum(h, 1e-4)) ** .42, .7, 2.0); gain = tp(np.where(h > ziel * .05, gain, 1.0), 6, 1); V = V * gain; V += bp(V, 2400, 5200) * .22; V *= .16 / np.sqrt(np.mean(V[h > ziel * .3] ** 2))
# ---------- Hall, Absenken unter der Stimme, Summe ----------
def hallen(x, d=1.5, seed=0): r = np.random.default_rng(seed); n = int(d * SR); ir = hp(tp(r.standard_normal(n) * np.exp(-np.arange(n) / SR * 5.2 / d), 5200), 220); ir[:int(.012*SR)] = 0; return fftconvolve(x, ir / np.sqrt(np.sum(ir ** 2)))[:len(x)]
for s in (M, G, LEIT): s.l += hallen(s.h, 1.6, 1) * .8; s.r += hallen(s.h, 1.6, 2) * .8
def huelle(x, an=.05, ab=.35):
    b = 240; k = np.sqrt(np.mean(x[:len(x)//b*b].reshape(-1, b) ** 2, 1)); o = np.zeros_like(k); y = 0
    for i, v in enumerate(k): c = np.exp(-b / SR / (an if v > y else ab)); y = c * y + (1 - c) * v; o[i] = y
    return np.interp(np.arange(len(x)), np.arange(len(o)) * b, o)
hv = np.clip(huelle(V) / .10, 0, 1); mg, gg = 1 - (.66 if BPM else .58) * hv, 1 - .42 * hv; lg = 1 - .5 * hv       # lg: die Melodie der Erkennungsmusik liegt in der Tonlage der Stimme, sie macht beim Sprechen noch mehr Platz
if Z.get("stimme_db"):       # "stimme_db" in pausen.json: Stimme lauter und dichter, Musik und Absenkung bleiben gleich
    r0 = np.sqrt(np.mean(V[hv > .6] ** 2)); e = huelle(V, .002, .07); V = V * np.minimum(1, (r0 * .8 / np.maximum(e, 1e-5)) ** .6); V *= r0 * 10 ** (Z["stimme_db"] / 20) / np.sqrt(np.mean(V[hv > .6] ** 2))
teile = {"stimme": (V, V), "musik": ((M.l + LEIT.l * lg) * mg * .42, (M.r + LEIT.r * lg) * mg * .42), "effekte": (G.l * gg * .40, G.r * gg * .40)}
for a, b in Z.get("stille", []): x = np.arange(N + SR * 6) / SR; w = np.where(x < b, np.clip((a - x) / .05 + 1, 0, 1), 1.0); teile = {k: (l * w, r * w) for k, (l, r) in teile.items()}       # "stille" in pausen.json: hier ist wirklich nichts zu hören
rms = lambda p: 20 * np.log10(np.sqrt(np.mean((p[0][:N] ** 2 + p[1][:N] ** 2) / 2)) + 1e-9)
print({k: round(rms(v), 1) for k, v in teile.items()}); sp = hv > .6
print("Abstand der Stimme zu Musik+Effekten beim Sprechen: %.1f dB" % (20*np.log10(np.sqrt(np.mean(V[sp]**2)) / np.sqrt(np.mean((teile["musik"][0][sp] + teile["effekte"][0][sp]) ** 2)))))
import soundfile as sf; ziel = sys.argv[1] if len(sys.argv) > 1 else "ton/mischung.wav"
for name, spuren in ((ziel, ("stimme", "musik", "effekte")), (ziel.replace(".wav", "-ohne-musik.wav"), ("stimme", "effekte"))):
    x = np.stack([sum(teile[k][i] for k in spuren) for i in (0, 1)])[:, :N]; x[:, -int(.35*SR):] *= np.linspace(1, 0, int(.35*SR)); x = np.tanh(x * 1.25) / 1.25; sf.write(name, x.T, SR, subtype="PCM_24")
if len(sys.argv) > 2:       # Einzelspuren zum Prüfen
    for k, v in teile.items(): sf.write(f"{sys.argv[2]}/{k}.wav", np.stack(v)[:, :N].T, SR)
