# Schließt die Stufen der fünf Zwischenbilder in der schnellen Fahrt an der Hutwand: glatte_fahrt.py <Bilderordner huete> <Ziel>
import cv2, sys, os, json, numpy as np
a, z = sys.argv[1:3]; os.makedirs(z, exist_ok=True); P = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/ton/plan.json')); A, E = [(x[1], x[2]) for x in P['schnitt'] if x[0] == 'huete'][0]; w = [v[1] for q in P['worte'] for v in q['worte'] if v[0] == 'nie' and A <= v[1] < E][0] - A
def x(t): u = np.clip((t + .30) / (w + .30), 0, 1); return -1 + 49.2 * u * u * (3 - 2 * u)
for i in range(round((E - A) * 24)):
    b = cv2.imread(f'{a}/{i:04d}.png'); t = i / 24; k = abs(x(t + .01) - x(t - .01)) / .02 / 24 * .5 / 4 * 75
    if t <= w - .25 and k > 1.2: n = int(np.ceil(k)) | 1; K = np.zeros((1, n + 2), np.float32); K[0, 1:-1] = 1; r = (n - k) / 2; K[0, 1] = K[0, -2] = 1 - r; b = np.uint8(np.round(cv2.filter2D(b.astype(np.float32), -1, K / K.sum()).clip(0, 255)))
    cv2.imwrite(f'{z}/{i:04d}.png', b)
print('fertig', z)
