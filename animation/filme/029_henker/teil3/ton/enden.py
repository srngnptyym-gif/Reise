# misst, wo jeder Satz wirklich beginnt und endet, und die Stimmhöhe je Satz -> enden.json
import json, subprocess, numpy as np
SR = 16000; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'stimme.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); W = json.load(open('stimme_worte.json'))
S, a = [], 0
for i, w in enumerate(W):
    if w[0][-1] in '.?:!': S.append((a, i)); a = i + 1
h = 160; e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]); R = []
for n, (a, b) in enumerate(S):
    t0 = W[a][1]; t1 = W[S[n + 1][0]][1] if n + 1 < len(S) else len(x) / SR; i0, i1 = int(t0 * 100), min(int(t1 * 100), len(e)); v0 = int(W[b][1] * 100) + 6; V = [k for k in range(v0, i1) if e[k] > .022]; g = next((V[j] for j in range(len(V) - 1) if V[j + 1] - V[j] > 9 and V[j] > v0 + 12), V[-1] if V else i1 - 1); L = [max(0, i0 - 3), g]; q = x[int(t0 * SR):int(t1 * SR)]; F = []
    for i in range(0, len(q) - 800, 320):
        w = q[i:i + 800] - q[i:i + 800].mean()
        if np.sqrt((w ** 2).mean()) < .02: continue
        c = np.correlate(w, w, 'full')[799:]; lo, hi = SR // 260, SR // 65; k = lo + int(np.argmax(c[lo:hi])); F += [SR / k] if c[k] > .45 * c[0] else []
    R.append([a, b, round(L[0] / 100, 2), round((L[-1] + 1) / 100, 2)]); print(n, R[-1][2:], 'Hz', round(float(np.median(F))) if F else 0, ' '.join(w[0] for w in W[a:b + 1]))
json.dump(R, open('enden.json', 'w'))
