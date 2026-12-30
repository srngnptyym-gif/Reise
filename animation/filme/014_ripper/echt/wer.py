# Jack the Ripper im echten Stil: Figur, Kleidung und Bewegung. wer.py rechnet den Stoff und legt ihn unter $LAGER ab (vorher drei_d/werkzeug/umgebung.sh laden).
import os, sys; HE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HE + '/../../027_radium/echt', HE + '/../../../drei_d']
from rollen import *
from greifen import Hand, fasse, abstand
from scipy.interpolate import PchipInterpolator
HE = os.path.dirname(os.path.abspath(__file__))       # rollen bringt sein eigenes HE mit
REIB_ = .1; MANN_ = CHEM; VOR, DAUER = .8, 5.0       # VOR: Anlauf, damit der Mantel schon schwingt, wenn der Film beginnt
S_, V_ = .58, 5.6; L_S = V_ * S_; Z_ENDE = 11.5; T_BREMS = 1.55       # Schrittdauer, Tempo (dm/s), Halteplatz
# ---- Hut: wo die Hand ihn an der Krempe fasst (Kopf-Achsen in Ruhe), gerechnet mit greifen.py
import json; _g = json.load(open(HE + '/griff.json')); GRIFF_W, GRIFF_FI, GRIFF_FL, GRIFF_DAUMEN, GRIFF_FAUST = np.array(_g['w']), np.array(_g['fi']), np.array(_g['fl']), tuple(_g['daumen']), {k: tuple(v) for k, v in _g['faust'].items()}
HUT_AB = 2.80       # ab hier hängt der Hut an der Hand
def huebe(t):       # Körperweg nach vorn: gehen, dann auslaufen
    if t < T_BREMS: return V_ * t
    z0 = V_ * T_BREMS; r = Z_ENDE - z0; d = 2 * r / V_; u = min((t - T_BREMS) / d, 1); return z0 + r * (2 * u - u * u)
def fussplan():       # je Fuß: (Beginn Stand, Ende Stand, Ort). Links landet bei geraden, rechts bei ungeraden Schritten; zuletzt stellt er den linken Fuß neben den rechten
    P = {'L': [], 'R': []}
    for k in range(-5, 4): P['L' if k % 2 == 0 else 'R'].append([k * S_, k * S_ + 1.2 * S_, V_ * k * S_ + .6 * L_S])
    P['R'][-1][2] = Z_ENDE + .30; P['R'][-1][1] = 99; P['L'][-1][1] = 2 * S_ + 1.25 * S_; P['L'].append([4 * S_ + .06, 99, Z_ENDE - .45]); return P
PLAN = fussplan()
def fuss(q, t):       # (z, Höhe, Fußneigung) in der Welt
    L = PLAN[q]
    for (a, b, z), n in zip(L, L[1:] + [None]):
        if t <= b: 
            ab = 0 if n is None else max(0, (t - (b - .30 * S_)) / (.30 * S_)); return z, .69 + .16 * ab ** 2, 14 * ab
        if n and t < n[0]: u = (t - b) / (n[0] - b); kl = min(1, abs(n[2] - z) / (2 * L_S)); return z + (n[2] - z) * float(weich(u)), .69 + .16 * (1 - u) ** 2 + .62 * kl * math.sin(math.pi * u) ** 1.2, 14 * (1 - u) - 12 * kl * math.sin(math.pi * u) * u
    return L[-1][2], .69, 0
HALT = lambda t: float(kv(t, (T_BREMS - .1, 0), (T_BREMS + .85, 1)))       # 0 geht, 1 steht
def fuesse(P, t):       # nach dem Federn: die Füße genau auf ihren Platz
    w = np.asarray(P['wurzel'], float); R = rot((0, 1, 0), w[3]); H = HALT(t); P = dict(P)
    for q, v in (('L', 1), ('R', -1)): z, y, n = fuss(q, t); P['bein' + q] = dict(ziel=tuple(R.T @ (np.array([v * (.86 + .16 * H), y, z]) - w[:3])), pol=(.10 * v, 0, 1), fuss=(n, (5 + 7 * H) * v - w[3], 0))
    return P
bogen = lambda t: float(kv(t, (3.26, 0), (3.88, 1), (4.06, 1), (4.62, .12)))       # Verbeugung
def h_mann(t):       # kommt aufrecht aus dem Nebel, bleibt stehen, sieht zu uns, zieht den Hut und verbeugt sich leicht
    ph = (t / (2 * S_)) % 1; H = HALT(t); g = 1 - H; wi = -math.cos(2 * math.pi * ph + .35) * g; bo = .10 * math.cos(4 * math.pi * ph) * g; B_ = bogen(t); dr = float(kv(t, (1.75, 0), (2.55, 1)))       # wi > 0: linker Fuß vorn
    k = kv(t, (1.6, (0, 0, 0)), (2.25, (4, 13, 0)), (2.62, (7, 14, -2)), (2.85, (-2, 15, 2)), (3.2, (-3, 16, 3)), (3.72, (9, 14, 2)), (3.98, (8, 14, 1)), (4.55, (-2, 17, 5)), (5., (-1, 18, 6)))
    P = dict(wurzel=(.12 * wi, (-.26 + bo) * g - .05 * H - .10 * B_, huebe(t), 3.0 * wi - 20 * dr), spine05=(1 + 5 * B_, 0, 0), spine04=(2 + sw(t, 2.7, .5) + 7 * B_, -2.5 * wi - 6 * dr, 1.4 * wi), spine02=(2 + sw(t, 2.7, .8) + 6 * B_, -4.5 * wi - 9 * dr, -1.5 * wi + sw(t, 4.1, .6)), neck01=(1 + k[0] * .4, 1.5 * wi - k[1] * .4, k[2] * .4), head=(1 * g + k[0] * .6, 1.5 * wi - k[1] * .6, k[2] * .6))
    def arm(v): s = -wi * v; return np.array([(2.62 + .10 * H) * v, 9.35 + .22 * abs(s) + .12 * H, .55 + 1.15 * s - .1 * H + .25 * B_ * (v > 0)]), np.array([-.05 * v, -.95, .22 + .16 * s]), np.array([-.93 * v, .02, -.12 + .1 * s])
    a, f, p = arm(1); P.update(armL=dict(ziel=a, pol=(.6, -.1, -1), finger=f, flaeche=p), faustL={'1': .30, '2': .22, '3': .30, '4': .36, '5': .40}, spreizL=2.5)
    a, f, p = arm(-1); P.update(armR=dict(ziel=a, pol=(-.6, -.1, -1), finger=f, flaeche=p), faustR={'1': .30, '2': .24, '3': .32, '4': .38, '5': .42}, spreizR=2.5); return P
def kopfpunkt(k, M, p, d=None): A = M[k.nr['head']]; return np.asarray(p) @ A[:, :3].T + A[:, 3] if d is None else np.asarray(d) @ A[:, :3].T
def hutarm(k, L):       # rechter Arm ab dem Halten: Bahn durch Stützpunkte, am Hut genau am Kopf festgemacht. L: fertige Haltungen je Bild ab -VOR
    T = np.arange(len(L)) / FPS - VOR; aus = [dict(p) for p in L]; a0 = 1.62; achse = eul((-7, 0, 3)) @ [0, 1, 0]
    def im_koerper(i, w, f, p): P = L[i]; wu = np.asarray(P['wurzel'], float); R = rot((0, 1, 0), wu[3]); M = k.pose(P); return R.T @ (kopfpunkt(k, M, w) - wu[:3]), R.T @ kopfpunkt(k, M, None, f), R.T @ kopfpunkt(k, M, None, p)
    i0 = int(round((a0 + VOR) * FPS)); st = L[i0]['armR']; vor_ = L[i0 - 2]['armR']; Kt, Kz, Kf, Kp = [T[i0 - 2], a0], [vor_['ziel'], st['ziel']], [vor_['finger'], st['finger']], [vor_['flaeche'], st['flaeche']]
    def dazu(t, z, f, p): Kt.append(t); Kz.append(z); Kf.append(f); Kp.append(p)
    dazu(2.02, (-2.95, 12.4, 2.6), (.34, .42, .84), (.80, -.60, -.02)); dazu(2.28, (-3.05, 15.2, 2.35), (.42, .88, .18), (.88, -.45, .15))
    for t in np.arange(2.50, 3.03, 1 / 24):       # von der Seite auf die Krempe schieben, dann mit dem Hut gerade nach oben
        i = int(round((t + VOR) * FPS)); an = float(kv(t, (2.44, 1), (2.70, 0))); hb = 1.55 * float(kv(t, (HUT_AB - .03, 0), (3.06, 1))); dazu(T[i], *im_koerper(i, GRIFF_W + np.array([-.55, -.05, 0]) * an + achse * hb, GRIFF_FI, GRIFF_FL))
    def halt(t, z, nick, dreh=0.): R = rot((0, 1, 0), dreh) @ rot((1, 0, 0), nick); dazu(t, z, R @ GRIFF_FI, R @ GRIFF_FL)       # Hut kippt nach vorn, die Öffnung zeigt dann zur Brust
    halt(3.24, (-3.35, 17.0, 3.1), 16, 8); halt(3.44, (-4.15, 15.6, 4.0), 36, 14); halt(3.62, (-3.95, 13.6, 4.7), 56, 12); halt(3.86, (-3.05, 11.9, 4.55), 72, 6); halt(4.30, (-2.55, 11.75, 3.75), 72, 2); halt(5.3, (-2.48, 11.85, 3.45), 70, 0)
    I = [PchipInterpolator(Kt, np.array(q, float)) for q in (Kz, Kf, Kp)]; w0 = np.array([.30, .24, .32, .38, .42]); zu = lambda q: GRIFF_FAUST[q] if not np.isscalar(GRIFF_FAUST[q]) else (GRIFF_FAUST[q],) * 3
    for i, t in enumerate(T):
        if t < a0: continue
        z, f, p = [q(t) for q in I]; o = float(kv(t, (a0, 0), (2.25, 1))); c = float(kv(t, (2.44, 0), (2.62, 1))); offen = {'1': (.05, .05, .1), '2': (.12, .18, .15), '3': (.14, .20, .18), '4': (.20, .28, .2), '5': (.26, .30, .25)}
        aus[i]['armR'] = dict(ziel=tuple(z), pol=tuple(kv(t, (a0, (-.6, -.1, -1)), (2.3, (-1, -.75, -.1)), (3.0, (-1, -.6, 0)), (3.8, (-1, -.7, -.5)))), finger=tuple(ein(f)), flaeche=tuple(ein(p))); aus[i]['faustR'] = {q: tuple((w0[j] * (1 - o) + np.array(offen[q]) * o) * (1 - c) + np.array(zu(q)) * c) for j, q in enumerate('12345')}; aus[i]['daumenR'] = tuple(np.array(GRIFF_DAUMEN) * float(kv(t, (2.1, 0), (2.5, 1)))); aus[i]['spreizR'] = 2.5 * (1 - c)
        for b, v in (('clavicle.R', -1),): h_ = float(weich((z[1] - 11.5) / 5.)) * 11; aus[i][b] = (0, 0, v * h_)
    return aus
def haltungen(k):       # alle Haltungen von -VOR bis DAUER
    P = lebendig(lambda t: h_mann(t - VOR), VOR + DAUER); P = [fuesse(p, i / FPS - VOR) for i, p in enumerate(P)]; return hutarm(k, P)
def hutbahn(k, M):       # Lage des Huts je Bild: auf dem Kopf, ab HUT_AB fest in der Hand
    voll = lambda A: np.vstack([A, [0, 0, 0, 1]]); i = int(round((HUT_AB + VOR) * FPS)); h, w = k.nr['head'], k.nr['wrist.R']; rel = np.linalg.inv(voll(M[i][w])) @ voll(M[i][h]); return np.stack([m[h] if j <= i else (voll(m[w]) @ rel)[:3] for j, m in enumerate(M)])
# ---- Kleidung
def saum(t, wo, achse, wert):       # ausgefransten Rand gerade ziehen: alle Randpunkte im Bereich wo(p) auf die Ebene achse·p = wert
    z = {}
    for q in t.F:
        for a, b in zip(q, np.roll(q, -1)): e = (min(a, b), max(a, b)); z[e] = z.get(e, 0) + 1
    r = np.unique([e for e, n in z.items() if n == 1]); r = r[wo(t.p[r])]; ax = ein(achse); t.p[r] += (wert - t.p[r] @ ax)[:, None] * ax; return r
def rockteil(k, unten=2.95):       # Schoß des Mantels: hängt an der Taille, vorn bis zur Hüfte zu, dann offen, hinten mit Schlitz
    y1 = k.v[[a for q in k.f['helper-skirt'] for a, _ in q], 1].max()
    def form(p): u = np.clip((y1 - p[:, 1]) / 7.5, 0, 1); a = np.arctan2(p[:, 0], p[:, 2]); f = 1 + .06 * u * np.sin(a * 9 + .6) * (np.abs(a) > .5) + .12 * u; return np.stack([p[:, 0] * f, p[:, 1], (p[:, 2] - .1) * f * (1 + .10 * u) + .1], -1)
    r = Kleid(k, 'helper-skirt', lambda c: c[1] > unten, lambda p: .06 + .14 * weich((y1 - .6 - p[:, 1]) / 1.6), 2, form, 'schoss'); a = np.arctan2(r.p[:, 0], r.p[:, 2] - .1); m = np.array([not ((abs(a[q].mean()) < .055 and r.p[q, 1].mean() < y1 - 4.4) or (abs(a[q].mean()) > math.pi - .055 and r.p[q, 1].mean() < y1 - 5.0)) for q in r.F]); ix = np.unique(r.F[m]); nr = np.full(len(r.p), -1); nr[ix] = np.arange(len(ix)); r.F = nr[r.F[m]]; r.p = r.p[ix]; r.W = r.W[ix]; r.halt = r.halt[ix]       # ausgeschnittene Teile ganz weglassen
    r.rand(lambda p: p[:, 1] > y1 - 1.05, 3); r.art = dict(masse=1.5, zug=34, scher=14, biege=1.5, guete=9, luft=.05); r.halt = np.maximum(r.halt, .25 * np.clip((9.5 - r.p[:, 1]) / 3., 0, 1)); return r       # schweres Tuch, unten leicht geführt: der Saum klettert beim Gehen nicht hoch
def oberteil(k):       # Mantel oben: Jacke, die an der Taille angenäht ist
    n1 = k.kopf('neck01')[1]; y0 = k.kopf('root')[1]; el, wr = (k.kopf(b) * [1, 1, 1] for b in ('lowerarm01.L', 'wrist.L')); ax = ein(wr - el); L = np.linalg.norm(wr - el); ab = lambda p: (np.abs(p[..., 0]) - el[0]) * ax[0] + (p[..., 1] - el[1]) * ax[1] + (p[..., 2] - el[2]) * ax[2]
    wahl = lambda c: ((c[1] > y0 + .5 and abs(c[0]) < 2.3) or abs(c[0]) > 2.3 and c[1] > y0 + .6) and ab(c) < L + .02 and not (c[1] > n1 + .12 + .25 * abs(c[0]) and abs(c[0]) < .9)
    t = Kleid(k, 'helper-tights', wahl, lambda p: .17 + .09 * weich((np.abs(p[:, 0]) - 2.0) / .8) - .02 * weich((y0 + 1.6 - p[:, 1]) / .8) * (np.abs(p[:, 0]) < 2.4), 2, name='jacke'); arm = np.abs(t.p[:, 0]) > 3.4
    for v in (1, -1): saum(t, lambda p: (p[:, 0] * v > 3.4) & (ab(p) > L - .6), ax * [v, 1, 1], el @ ax + L + .10)
    saum(t, lambda p: (np.abs(p[:, 0]) < 2.3) & (p[:, 1] < y0 + 1.6), [0, 1, 0], y0 + .52)
    t.rand(lambda p: (p[:, 1] < y0 + 1.5) & (np.abs(p[:, 0]) < 2.4), 2).rand(lambda p: (np.abs(p[:, 0]) > 3.4) & (ab(p) > L - .5), 1).fest(lambda p: (p[:, 1] > n1 - .45) & (np.abs(p[:, 0]) < 1.5), .8).fest(lambda p: (p[:, 1] < y0 + .80) & (np.abs(p[:, 0]) < 2.3), .95); t.art = dict(masse=.42, zug=40, scher=16, biege=5., guete=9, schrumpf=-.012); return t
def hose(k):       # Hosenbeine, gehen mit den Beinen mit (nur unter dem Mantel sichtbar)
    t = Kleid(k, 'helper-tights', lambda c: .75 < c[1] < 8.5 and abs(c[0]) < 3, lambda p: .05 + .15 * weich((4.6 - p[:, 1]) / 3.), 2, name='hose'); return t
def rechne_mann(nur=None):
    k = Koerper(MANN_); P = haltungen(k)
    if nur: P = P[int(nur[0] * FPS):int(nur[1] * FPS)]; M, E = simuliere(k, [oberteil(k), rockteil(k)], P, f'{LAGER}/ripper_tmpp', vor=30, ruhe=8, sprich=True, reibung=REIB_); pickle.dump((M, [e.astype(np.float32) for e in E]), open(f'{LAGER}/ripper_p.pkl', 'wb')); print('Probe fertig'); return
    M, E = simuliere(k, [oberteil(k), rockteil(k)], P, f'{LAGER}/ripper_tmp', vor=30, ruhe=10, sprich=True, reibung=REIB_); n = int(round(VOR * FPS)); pickle.dump((M[n:], [e[n:].astype(np.float32) for e in E]), open(f'{LAGER}/ripper.pkl', 'wb')); print('ripper fertig', [e.shape for e in E], flush=True)
if __name__ == '__main__': rechne_mann([float(x) for x in sys.argv[1:3]] if len(sys.argv) > 2 else None)
