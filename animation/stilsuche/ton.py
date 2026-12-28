# Geräusche zum Bewegungstest, selbst erzeugt. ton.py <aus.wav>
import sys, wave, numpy as np
R = 48000; D = 5.2; n = int(R * D); y = np.zeros((n, 2)); r = np.random.default_rng(4); t_ = lambda d: np.arange(int(R * d)) / R
def dazu(t, s, l=1., pan=0.): i = int(t * R); s = s[:max(0, n - i)]; y[i:i + len(s), 0] += s * l * (1 - max(0, pan)); y[i:i + len(s), 1] += s * l * (1 + min(0, pan))
def filt(x, a, b): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); return np.fft.irfft(F * np.exp(-(f / b) ** 4) * (1 - np.exp(-(f / a) ** 4)), len(x))
def tick(h): t = t_(.05); return np.exp(-t * 160) * (np.sin(2 * np.pi * h * t) + .6 * np.sin(2 * np.pi * h * 2.7 * t)) + filt(r.normal(0, 1, len(t)), 2500, 9000) * np.exp(-t * 300)
def bumm(d=1.6, f0=95, f1=38): t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 14); return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t * 3.2))
x = 0.; dt = .05
while x < 1.70: dazu(x, tick(2100 if int(x / .01) % 2 else 1650), .20 + .10 * x, .3 * np.sin(x * 9)); x += dt; dt *= 1.028
t = t_(1.75); dazu(0, np.sin(2 * np.pi * np.cumsum(70 + 150 * (t / 1.75) ** 2) / R) * (t / 1.75) ** 2 * .22 + filt(r.normal(0, 1, len(t)), 300, 2500) * (t / 1.75) ** 3 * .25)
dazu(1.75, bumm(), .85); g = t_(2.4); dazu(1.75, sum(a * np.sin(2 * np.pi * f * g) * np.exp(-g * k) for f, a, k in ((392, .30, 1.6), (587, .18, 2.2), (931, .12, 3.), (1244, .08, 4.))), .5)
w = t_(1.5); dazu(2.55, filt(r.normal(0, 1, len(w)), 120, 900) * (.35 + .65 * np.sin(w * 5.2 + .4) ** 2) * np.minimum(1, w * 8) * np.minimum(1, (1.5 - w) * 4), .9); dazu(2.6, bumm(1., 70, 32), .5)
dazu(3.9, bumm(.9, 80, 36), .5); w = t_(1.3); dazu(3.9, filt(r.normal(0, 1, len(w)), 200, 3500) * (w / 1.3) ** 3, .6)
b = np.arange(n) / R; y += (np.sin(2 * np.pi * 41 * b) * .10 + filt(r.normal(0, 1, n), 60, 220) * .10)[:, None]; y /= np.abs(y).max() / .82; y[-int(.05 * R):] *= np.linspace(1, 0, int(.05 * R))[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((y * 32767).astype('<i2').tobytes())
