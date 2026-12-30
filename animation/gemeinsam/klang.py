"""Instrumente, Geräusche und Musikbausteine. Wird von bau/ton.py geladen, nicht einzeln starten."""
import json, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; rnd = np.random.default_rng(7)
Z = json.load(open("ton/zeit.json")); D = Z["dauer"]; N = int(D * SR)
S = {s["id"]: s for s in Z["saetze"]}; A = lambda i: S[i]["a"]; E = lambda i: S[i]["b"]; WT = lambda i, k: S[i]["w"][k][1]
SZ = json.load(open("ton/szenen.json"))
f_ = lambda art, x, f, o=2: sosfilt(butter(o, f, art, fs=SR, output="sos"), x)
tp, hp, bp = (lambda x, f, o=2: f_("low", x, f, o)), (lambda x, f, o=2: f_("high", x, f, o)), (lambda x, a, b, o=2: f_("band", x, [a, b], o))
zt = lambda d: np.arange(int(d * SR)) / SR
rau = lambda d: rnd.standard_normal(int(d * SR))
midi = lambda m: 440 * 2 ** ((m - 69) / 12)
class Spur:
    def __init__(s): s.f = 1.0; s.l, s.r, s.h = np.zeros(N + SR * 6), np.zeros(N + SR * 6), np.zeros(N + SR * 6)
    def an(s, x, t, g=1.0, pan=0.0, hall=0.0):
        i = int(t * SR)
        if i < 0: x = x[-i:]; i = 0
        if i >= len(s.l): return       # liegt hinter dem Filmende (kurze Fassungen)
        x = x[:len(s.l) - i] * g * s.f; n = len(x); w = (pan + 1) * np.pi / 4
        s.l[i:i+n] += x * np.cos(w) * 1.414; s.r[i:i+n] += x * np.sin(w) * 1.414; s.h[i:i+n] += x * hall
M, G = Spur(), Spur()          # Musik, Geräusche
def aus(x, d=.01):
    n = min(len(x), int(d * SR)); x = x.copy(); x[-n:] *= np.linspace(1, 0, n); return x
# ---------- Instrumente ----------
def bass(m, d=.42, v=1):
    t = zt(d + .25); f = midi(m); x = sum(np.sin(2*np.pi*f*k*t + k) * np.exp(-t * (3.2 + k * 1.9)) / k ** 1.05 for k in range(1, 9)); x += bp(rau(d + .25), 500, 1800) * np.exp(-t * 90) * .5
    return aus(x * np.minimum(1, t / .004) * np.where(t > d, np.exp(-(t - d) * 26), 1)) * .42 * v
def vibes(m, d=1.3, v=1):
    t = zt(d); f = midi(m); return aus((np.sin(2*np.pi*f*t) * np.exp(-t*2.6) + .38*np.sin(2*np.pi*f*3.98*t) * np.exp(-t*11) + .12*np.sin(2*np.pi*f*9.1*t) * np.exp(-t*30)) * (1 + .22*np.sin(2*np.pi*5.4*t)) * np.minimum(1, t/.002)) * .26 * v
def pizz(m, d=.3, v=1):
    t = zt(d); f = midi(m); return aus(sum(np.sin(2*np.pi*f*k*t) * np.exp(-t*(13 + 5*k)) / k for k in range(1, 7)) * np.minimum(1, t/.002)) * .34 * v
def schnipp(v=1): t = zt(.16); return (bp(rau(.16), 1500, 3400) * np.exp(-t*55) + bp(rau(.16), 2200, 5200) * np.exp(-np.abs(t-.012)*160) * .8) * .5 * v
def hat(v=1, d=.05): t = zt(d * 3); return hp(rau(d * 3), 7500) * np.exp(-t/d*2) * .16 * v
def besen(v=1): t = zt(.22); return bp(rau(.22), 2600, 8500) * np.sin(np.pi * np.minimum(1, t/.22)) ** 2 * .16 * v
def kick(v=1): t = zt(.36); return aus(np.sin(2*np.pi*(46*t + 9.5*(1-np.exp(-t*34))/2.1)) * np.exp(-t*10)) * .85 * v
def snare(v=1): t = zt(.24); return (bp(rau(.24), 1100, 7800) * np.exp(-t*21) * .6 + np.sin(2*np.pi*188*t) * np.exp(-t*30) * .5) * .55 * v
def saege(f, t, n=14): return sum(np.sin(2*np.pi*f*k*t + k*.7) / k for k in range(1, n + 1) if f * k < 15000)
def blech(ms, d=.5, v=1):
    t = zt(d); x = sum(saege(midi(m) * q, t) for m in ms for q in (.997, 1.003)) / len(ms); h = tp(x, 2600) * np.exp(-t*5) + tp(x, 900) * .6; return aus(h * np.minimum(1, t/.012) * np.exp(-t * 2.4 / d), .06) * .3 * v
def flaeche(ms, d, v=1, hell=1100):
    t = zt(d); x = sum(saege(midi(m) * q, t, 9) for m in ms for q in (.996, 1.0, 1.0045)) / len(ms); return tp(x, hell) * np.minimum(1, t / min(1.2, d*.4)) * np.minimum(1, (d - t) / min(1.0, d*.4)) * .12 * v
def rhodes(m, d=2.2, v=1):
    t = zt(d); f = midi(m); return aus(np.sin(2*np.pi*f*t + 1.5*np.exp(-t*5)*np.sin(2*np.pi*f*t) + .5*np.exp(-t*18)*np.sin(2*np.pi*f*14*t)) * np.exp(-t*1.25) * np.minimum(1, t/.004) * (1+.15*np.sin(2*np.pi*4.3*t)), .15) * .24 * v
def boom(v=1, d=1.6): t = zt(d); return aus((np.sin(2*np.pi*(33*t + 5*(1-np.exp(-t*12)))) * np.exp(-t*2.6) + tp(rau(d), 240) * np.exp(-t*7) * 1.6), .1) * .8 * v
# ---------- Geräusche ----------
def wisch(d=.34, v=1): t = zt(d); x = rau(d); h = np.sin(np.pi*t/d) ** 1.6; return (bp(x, 500, 1700) * (1-t/d) + bp(x, 1600, 5200) * t/d) * h * .55 * v
def schlag(v=1): t = zt(.3); return aus(np.sin(2*np.pi*(58*t + 3*(1-np.exp(-t*40)))) * np.exp(-t*15) + tp(rau(.3), 900) * np.exp(-t*42) * .7) * .5 * v
def pling(f=1760, d=1.0, v=1): t = zt(d); return aus(sum(np.sin(2*np.pi*f*k*t) * np.exp(-t*(3.5+2.2*k)) * a for k, a in ((1, 1), (2.76, .5), (5.4, .25)))) * .3 * v
def funkeln(v=1, d=1.5, n=20, lo=1900, hi=5600):
    x = np.zeros(int((d+.6)*SR))
    for i in range(n): p = pling(rnd.uniform(lo, hi), .5, .33); q = int(rnd.uniform(0, d) * SR); x[q:q+len(p)] += p
    return x * v
def plopp(f=420, v=1): t = zt(.13); return np.sin(2*np.pi*(f*t + 950*t*t)) * np.exp(-t*32) * .5 * v
def klack(v=1): t = zt(.07); return (bp(rau(.07), 1800, 6500) * np.exp(-t*120) + np.sin(2*np.pi*1150*t) * np.exp(-t*95) * .5) * .7 * v
def sirene(d, v=1): t = zt(d); f = np.where((t % .9) < .45, 435., 580.); return tp(saege(1, np.cumsum(f) / SR, 7), 2400) * .16 * v * np.minimum(1, t/.05) * np.minimum(1, (d-t)/.25)
def alarmton(d, v=1): t = zt(d); f = 620 + 420 * np.abs((t*2.4) % 1); return tp(saege(1, np.cumsum(f) / SR, 6), 3000) * .16 * v * np.minimum(1, (d-t)/.05)
def rotor(d, v=1): t = zt(d); p = (np.sin(2*np.pi*11.5*t) * .5 + .5) ** 5; return (tp(rau(d), 380) * p * 2.6 + bp(rau(d), 700, 2200) * p * .22) * .5 * v * np.minimum(1, t/.15) * np.minimum(1, (d-t)/.3)
def regen(d, v=1): t = zt(d); return (hp(rau(d), 2500) * .11 + bp(rau(d), 500, 1500) * .05) * v * np.minimum(1, t/.4) * np.minimum(1, (d-t)/.3)
def motor(d, f=52, v=1): t = zt(d); return tp(saege(1, np.cumsum(f + 2*np.sin(t*2)) / SR, 9) + rau(d)*.3, 330) * .28 * v * np.minimum(1, t/.2) * np.minimum(1, (d-t)/.3)
def schnurren(d, v=1): t = zt(d); a = np.maximum(0, np.sin(2*np.pi*25*t)) ** 2 * (.65 + .35*np.sin(2*np.pi*.62*t)); return (bp(rau(d), 90, 420) * 1.9 + np.sin(2*np.pi*50*t)*.12) * a * .55 * v * np.minimum(1, t/.25) * np.minimum(1, (d-t)/.35)
def knarren(d=.7, v=1): t = zt(d); f = 95 + 70*np.sin(t*4.2) + 22*np.sin(t*31); return bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)) * np.sin(np.pi*t/d), 420, 1900) * .22 * v
def summen(d, v=1): t = zt(d); return bp(saege(110, t) + saege(165.4, t)*.5, 180, 2600) * (1+.4*np.sin(2*np.pi*8*t)) * .1 * v * np.minimum(1, t/.05) * np.minimum(1, (d-t)/.15)
def zapp(v=1, d=.13): t = zt(d); return np.sin(2*np.pi*(2600*t - 7200*t*t)) * np.exp(-t*20) * .3 * v + hp(rau(d), 4000) * np.exp(-t*45) * .16 * v
def knistern(d, v=1): x = hp(rau(d), 2500) * (rnd.random(int(d*SR)) > .993); return np.convolve(x, np.exp(-np.arange(90)/16), "same") * .5 * v
def piep(f=1400, d=.08, v=1): t = zt(d); return aus(np.sin(2*np.pi*f*t) * np.minimum(1, t/.004)) * .2 * v
def ansteig(d, v=1): t = zt(d); return (bp(rau(d), 700, 5000) * (t/d) ** 2.6 * .45 + np.sin(2*np.pi*(190*t + 260*t**3/d/d)) * (t/d) ** 3 * .16) * v
def futter(d, v=1):
    x = np.zeros(int((d+.2)*SR))
    for i in range(int(d*42)): k = bp(rau(.04), 900, 3800) * np.exp(-zt(.04)*130) * rnd.uniform(.3, 1); q = int(rnd.uniform(0, d)*SR); x[q:q+len(k)] += k
    return x * .7 * v
# ---------- Zusätzliche Instrumente und Geräusche für 1911 ----------
def akkordeon(m, d=.5, v=1):   # drei leicht verstimmte Zungen: Musette-Klang
    t = zt(d + .08); f = midi(m); x = sum(np.sin(2*np.pi*f*q*k*t + k*j) * g / k ** .85 for j, q in enumerate((.9945, 1.0, 1.0057)) for k, g in ((1, 1), (2, .55), (3, .8), (4, .3), (5, .5), (6, .16), (7, .25), (9, .12)) if f*k < 9000) / 3
    return tp(x, 4200) * np.minimum(1, t / .025) * np.minimum(1, (d + .08 - t) / .08) * (1 - .25 * np.minimum(1, t / .4)) * .2 * v
def mandoline(m, d=.5, v=1):   # schnelles Tremolo
    x = np.zeros(int((d + .3) * SR))
    for i in range(max(1, int(d / .068))): p = pizz(m, .16, .8 + .2 * (i % 2)) + pizz(m + 12, .16, .25); q = int(i * .068 * SR); n = min(len(p), len(x) - q); x[q:q+n] += p[:n]
    return x * v
def pfeifen(m, d=.3, v=1, zu=0): t = zt(d); f = midi(m + zu * t / d) * (1 + .006 * np.sin(2*np.pi*6*t)); return (np.sin(2*np.pi*np.cumsum(f)/SR) + .04 * bp(rau(d), 1500, 4500)) * np.minimum(1, t/.03) * np.minimum(1, (d-t)/.05) * .2 * v
def reissen(d=.4, v=1): t = zt(d); return bp(rau(d), 1400, 7500) * (.35 + (rnd.random(len(t)) > .96) * 1.6) * np.sin(np.pi * np.minimum(1, t/d)) ** .7 * .32 * v
def tritt(v=1, f=420): t = zt(.12); return (tp(rau(.12), f) * np.exp(-t*42) * 1.7 + np.sin(2*np.pi*82*t) * np.exp(-t*36) * .5) * .55 * v
def holz(v=1): t = zt(.4); return aus((np.sin(2*np.pi*(118*t + 2*(1-np.exp(-t*50)))) * np.exp(-t*13) + bp(rau(.4), 250, 1700) * np.exp(-t*30) * 1.2 + np.sin(2*np.pi*331*t) * np.exp(-t*26) * .4) * .7) * v
def metall(f=310, d=1.4, v=1): t = zt(d); return aus(sum(np.sin(2*np.pi*f*k*t + k) * np.exp(-t*(2.4 + k*1.1)) * g for k, g in ((1, 1), (1.51, .8), (2.27, .7), (3.41, .5), (4.9, .35), (6.7, .2))) * .2 + bp(rau(d), 1500, 6000) * np.exp(-t*40) * .4) * v
def blitz(v=1): t = zt(.5); return (bp(rau(.5), 500, 6500) * np.exp(-t*13) + tp(rau(.5), 300) * np.exp(-t*18)) * .4 * v
def murmeln(d, v=1):
    t = zt(d); x = np.zeros(len(t))
    for i, (a, b) in enumerate(((180, 420), (320, 780), (650, 1300), (240, 560))): h = np.interp(t, np.arange(0, d + .2, .11), rnd.random(len(np.arange(0, d + .2, .11))) ** 2); x += bp(rau(d), a, b) * h
    return x * .3 * v * np.minimum(1, t/.25) * np.minimum(1, (d-t)/.25)
def schnarchen(d=1.0, v=1): t = zt(d); a = np.maximum(0, np.sin(2*np.pi*34*t)) ** 3; return (bp(rau(d), 160, 900) * a * 1.5 + bp(rau(d), 700, 2000) * .12) * np.sin(np.pi*t/d) ** 1.3 * .5 * v
def kritzeln(d, v=1): t = zt(d); return bp(rau(d), 2500, 7000) * np.abs(np.sin(2*np.pi*7.3*t) * np.sin(2*np.pi*2.1*t + 1)) * .2 * v * np.minimum(1, (d-t)/.04)
def herz(v=1): t = zt(.5); return (np.sin(2*np.pi*52*t) * np.exp(-t*22) + np.where(t > .17, np.sin(2*np.pi*46*(t-.17)) * np.exp(-np.maximum(0, t-.17)*20), 0) * .75) * .8 * v
def glocke(f=392, d=3.2, v=1): t = zt(d); return aus(sum(np.sin(2*np.pi*f*k*t) * np.exp(-t*(1.1 + k*.6)) * g for k, g in ((.5, .6), (1, 1), (1.19, .6), (1.56, .4), (2, .5), (2.7, .25), (4.1, .15))) * .16, .2) * v
def seufzer(d=.6, v=1): t = zt(d); return bp(rau(d), 500, 1700) * np.sin(np.pi*t/d) ** .6 * np.exp(-t*2.5) * .4 * v
def vogel(v=1): t = zt(.16); return np.sin(2*np.pi*np.cumsum(3300 + 900*np.sin(2*np.pi*11*t))/SR) * np.sin(np.pi*t/.16) * .12 * v
def gaehnen(d=1.1, v=1): t = zt(d); f = 210 + 130*np.sin(np.pi*np.minimum(1, t/d*1.15)) - 70*t; x = saege(1, np.cumsum(f)/SR, 12); return (bp(x, 500, 1000) + bp(x, 200, 420) * .8) * np.sin(np.pi*t/d) * .34 * v
for i, z in enumerate(SZ):   # Schnitte
    if i == 0: continue
    if z["ein"] == "wisch": G.an(wisch(), z["von"] - .15, .62, 0, .12)
    elif z["ein"] in ("schlag", "blitz"): G.an(schlag(), z["von"], .5 if z["ein"] == "schlag" else .85)
sz = lambda k: SZ[k - 1]["von"]; ez = lambda k: SZ[k - 1]["bis"]
# ---------- Musikbausteine ----------
def lauf(t0, t1, bpm, teil):      # ruft teil(zeit, achtel) auf
    a = 30 / bpm; k = 0
    while t0 + k * a < t1 - .02: teil(t0 + k * a, k, a); k += 1
MEL = [(0, 76), (1, 81), (2, 80), (3, 81), (4, 84), (6, 83), (7, 81), (8, 80), (9, 81), (10, 77), (12, 76), (15, 74), (16, 76), (17, 77), (18, 74), (20, 72), (21, 71), (22, 72), (23, 68)]
HARM = [(45, (57, 60, 64)), (45, (57, 60, 64)), (38, (57, 62, 65)), (40, (56, 59, 62)), (45, (57, 60, 64)), (38, (57, 62, 65)), (40, (56, 59, 64)), (45, (57, 60, 64))]
def walzer(t0, t1, bpm=186, mel=True, v=1.0, trans=0, start=0):       # Schläge zu je einem Viertel, drei pro Takt
    a = 60 / bpm; k = 0; dic = dict(MEL); ton = sorted(dic)
    while t0 + k * a < t1 - .02:
        t = t0 + k * a; q = (k + start) % 24; g, ak = HARM[q // 3 % 8]
        if q % 3 == 0: M.an(bass(g - 12 + trans, a * 1.6, 1.0), t, .9 * v)
        else: [M.an(akkordeon(m + trans, a * .42, .55), t, .62 * v, -.35, .15) for m in ak]; M.an(besen(.8), t, .55 * v, .3)
        if q % 6 == 0: M.an(kick(.5), t, .6 * v)
        if mel and q in dic: nx = next((z for z in ton if z > q), 24); d = min((nx - q) * a, t1 - t); M.an(akkordeon(dic[q] + trans, d * .92, 1.0), t, .78 * v, .2, .28)
        k += 1
PZ = [57, None, 60, None, 63, None, 64, None, 57, None, 55, None, 56, None, 60, 59]
def zupf(v=1.0, trans=0, schn=True, tief=True):
    def f(t, k, a):
        if PZ[k % 16]: M.an(pizz(PZ[k % 16] + trans, .3), t, .72 * v, (-1) ** (k // 2) * .35, .3)
        if tief and k % 4 == 0: M.an(bass((33, 33, 32, 31)[k // 4 % 4] + trans, a * 1.8), t, .8 * v)
        if schn and k % 4 == 2: M.an(schnipp(.8), t, .55 * v, .2, .3)
    return f
RIFF = [33, None, 40, 39, None, 36, 38, None, 33, None, 31, 32, None, 33, 36, 35]; MO = {2: 72, 3: 71, 6: 69, 10: 67, 11: 68, 14: 69, 18: 76, 19: 75, 22: 72, 27: 71, 30: 69}
def schleich(motiv=True):
    def f(t, k, a):
        b = RIFF[k % 16]; t2 = t + (a * .16 if k % 2 else 0)
        if b: M.an(bass(b, a * 1.3), t2, .95)
        if k % 4 == 2: M.an(schnipp(), t2, .62, .25, .22)
        M.an(hat(.7 if k % 2 else 1), t2, .8, -.3)
        if k % 8 in (0, 5): M.an(kick(.6), t2, .8)
        if motiv and (k % 32) in MO: M.an(vibes(MO[k % 32]), t2, .75, .3, .3)
    return f
def feier(t, k, a):
    M.an(bass((36, 43, 48, 43, 41, 48, 43, 47)[k % 8], a, 1.1), t, .95); M.an(hat(1.2 if k % 2 else .8), t, 1, .3)
    if k % 4 == 0: M.an(kick(), t, .85)
    if k % 4 == 2: M.an(snare(), t, .75, 0, .15)
    if k % 8 in (0, 3): M.an(blech([60, 64, 67, 72], .24, 1.2), t, .85, -.2, .25)
    if k % 8 in (4, 6): M.an(blech([60, 65, 69, 72], .24, 1.2), t, .85, -.2, .25)
def finster(t0, t1, grund=33, bpm=76, v=1.0):       # für die dunklen Stellen: tiefer Klangteppich, Herzschlag, einzelne hohe Töne
    M.an(flaeche([grund, grund + 7, grund + 12, grund + 13], t1 - t0, 1.2 * v, 700), t0, 1, 0, .4); a = 60 / bpm; k = 0
    while t0 + k * a < t1 - .3:
        M.an(herz(.8), t0 + k * a, .8 * v)
        if k % 4 == 2: M.an(vibes(grund + (48, 47, 51, 48)[k // 4 % 4], 2.4), t0 + k * a + a / 2, .4 * v, (-1) ** (k // 4) * .4, .5)
        k += 1
def schreck(t, v=1.0): M.an(blech([44, 45, 50, 51, 56], 1.1, 1.3), t, .95 * v, 0, .45); G.an(boom(1.0), t, .8 * v, 0, .3)       # harter Akkord mit tiefem Schlag
# ---------- Techno (Musik aller Filme seit dem 23.12.2026). Braucht "bpm" in pausen.json; Raster ab 0,0 s, Schnitte und Sätze liegen darauf ----------
BPM = Z.get("bpm", 0); TB = 60 / BPM if BPM else 0; GRUND = 38; _vorrat = {}       # TB: Sekunden je Schlag, GRUND: Grundton (38 = D, 40 = E, 33 = A)
hart = lambda x, k: np.tanh(x * k) / np.tanh(k)
def fest(name, bau):       # jeden Klang nur einmal berechnen
    if name not in _vorrat: _vorrat[name] = bau()
    return _vorrat[name]
def tkick(v=1): t = zt(.34); return aus(hart(np.sin(2*np.pi*(47*t + 6.4*(1-np.exp(-t*40))/1.5)) * np.exp(-t*8.5) + bp(rau(.34), 1200, 5500) * np.exp(-t*210) * .6, 2.8), .05) * .76 * v
def tgroll(f=36.7): d = TB * .78; t = zt(d); return aus(tp(hart(np.sin(2*np.pi*f*t) * 1.2 + tp(rau(d), 150) * 1.1, 1.7), 150) * np.sin(np.pi*np.minimum(1, t/d)) ** .8, .02) * .6
def tklatsch(v=1): t = zt(.2); return bp(rau(.2), 1000, 5200) * (np.exp(-t*28) + .7*np.exp(-np.abs(t-.011)*300) + .6*np.exp(-np.abs(t-.022)*300)) * .32 * v
def tbass(m, d=.14, v=1): t = zt(d); x = tp(saege(midi(m), t, 18), 1000); return aus(hart(x * np.exp(-t*11), 1.6), .02) * np.minimum(1, t/.003) * .34 * v
def tsaeure(m, filt=900, d=.12, v=1): t = zt(d); x = saege(midi(m), t, 22); return aus(hart((bp(x, filt * .7, filt * 1.35, 1) * 1.8 + tp(x, filt * .5) * .6) * np.exp(-t*15), 2.0), .02) * .26 * v
def tstab(ms, v=1, hell=2400): t = zt(.4); x = sum(saege(midi(m) * q, t, 16) for m in ms for q in (.994, 1.006)) / len(ms); return aus(hart(tp(x, hell) * np.exp(-t*9.5), 1.6), .05) * .34 * v
def tton(m, d=.22, v=1): t = zt(d + .18); f = midi(m); x = np.sin(2*np.pi*f*t + 1.1*np.exp(-t*9)*np.sin(2*np.pi*f*2*t)) + .35*np.sin(2*np.pi*f*2.005*t); return aus(x * np.exp(-t*(1.6/d)) * np.minimum(1, t/.003), .05) * .2 * v       # klare Melodiestimme
TFIG = [0, 0, 12, 0, 1, 0, 0, 7, 0, 0, 12, 3, 1, 0, -2, 0]; TAKK = [(12, 19, 24, 27), (13, 20, 25, 29), (12, 19, 24, 27), (10, 17, 22, 26)]
schlag_ = lambda t: int(round(t / TB))       # Zeit -> Schlagnummer
def techno(t0, t1, v=1.0, kick_=1.0, groll=1.0, hats=1.0, klatsch=1.0, bass_=1.0, saeure=0.0, stab=1.0, grund=None):       # Groove von t0 bis t1, jede Stimme einzeln regelbar (0 = aus)
    v *= .74; g = GRUND if grund is None else grund; q0, q1 = int(np.ceil(t0 / TB * 4 - .05)), int(np.ceil(t1 / TB * 4 - .05))
    for q in range(q0, q1):
        t = q * TB / 4; b, r = q // 4, q % 4
        if r == 0:
            if kick_: M.an(fest("kick", tkick), t, .86 * v * kick_)
            if groll: M.an(fest(("groll", g), lambda: tgroll(midi(g - 12))), t + TB * .22, .5 * v * groll)
            if klatsch and b % 2: M.an(fest("klatsch", tklatsch), t, 1.35 * v * klatsch, 0, .2)
        if hats: M.an(fest("hc", lambda: hat(1.1, .03)), t, (.45, .7, 0, .7)[r] * v * hats, -.35); r == 2 and M.an(fest("ho", lambda: hat(1.4, .09)), t, 2.1 * v * hats, .25)
        if bass_ and r: M.an(fest(("bass", g + TFIG[q % 16]), lambda: tbass(g + TFIG[q % 16])), t, .8 * v * bass_, 0)
        if saeure and r: h = 420 + 850 * (.5 + .5*np.sin(b * .19)) + 150 * r; M.an(tsaeure(g + 12 + TFIG[q % 16], h), t, 1.5 * v * saeure, .15, .08)
        if stab and q % 32 in (0, 14, 22): a = TAKK[q // 32 % 4]; M.an(fest(("stab", g, a), lambda: tstab([g + x for x in a])), t, (1.7 if q % 32 == 0 else 1.15) * v * stab, (0, .3, -.3)[(0, 14, 22).index(q % 32)], .45)
def still(t0, t1, v=1.0, grund=None, akk=(0, 7, 12, 15), herzen=True):       # Trauer, Tod, Schweigen: kein Beat, nur weicher Klang und leiser Herzschlag auf jedem zweiten Schlag
    g = GRUND if grund is None else grund; M.an(flaeche([g + x for x in akk], t1 - t0 + .3, 1.5 * v, 800), t0, 1, 0, .6)
    if herzen: [M.an(fest("herz", lambda: herz(.8)), b * TB, .55 * v) for b in range(int(np.ceil(t0 / TB - .05)), int(np.ceil(t1 / TB - .3))) if b % 2 == 0]
def anlauf(t0, t1, v=1.0):       # Spannung vor dem Einsatz: Rauschen steigt, Klatschen wird dichter, endet genau bei t1
    M.an(ansteig(t1 - t0, 1.3), t0, .9 * v, 0, .2); n = int(round((t1 - t0) / TB * 4)); [M.an(fest("klatsch", tklatsch), t1 - (n - i) * TB / 4, (.12 + .45 * (i / n) ** 2) * v) for i in range(n)]
def einsatz(t, v=1.0, grund=None): g = GRUND if grund is None else grund; M.an(boom(1.0), t, .75 * v, 0, .3); M.an(tstab([g, g + 12, g + 19, g + 24, g + 27], 1.2, 3200), t, 1.0 * v, 0, .5)       # großer Schlag, zum Beispiel auf der Titelkarte
def melodie(t0, t1, noten, laenge, v=1.0, trans=0):       # noten: [(sechzehntel, ton, länge in sechzehnteln)], wiederholt sich nach laenge Sechzehnteln
    q0, q1 = int(np.ceil(t0 / TB * 4 - .05)), t1 / TB * 4 - .3; k = 0
    while q0 + k * laenge < q1:
        for q, m, d in noten:
            if q0 + k * laenge + q < q1: M.an(fest(("ton", m + trans, d), lambda: tton(m + trans, d * TB / 4)), (q0 + k * laenge + q) * TB / 4, v, .2 * (-1) ** q, .4)
        k += 1
