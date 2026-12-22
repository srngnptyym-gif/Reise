"""Mischt Stimme, selbst erzeugte Musik und Geräusche zu ton/mischung.wav. Alles außer der Stimme entsteht hier rechnerisch."""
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
for i, z in enumerate(SZ):   # Schnitte
    if i == 0: continue
    if z["ein"] == "wisch": G.an(wisch(), z["von"] - .15, .62, 0, .12)
    elif z["ein"] in ("schlag", "blitz"): G.an(schlag(), z["von"], .5 if z["ein"] == "schlag" else .85)
sz = lambda k: SZ[k - 1]["von"]
# 1-2 Schatten, Waage
for k in range(5): G.an(schlag(.7), .15 + k * .42, .5, (-1) ** k * .3, .3)
G.an(ansteig(1.4), sz(2) - 1.4, .5, 0, .2); G.an(pling(1318, 1.6), sz(2) + .28, 1.0, .1, .3); G.an(plopp(210, 1.2), sz(2) + .28)
t = zt(.7); G.an(np.sin(2*np.pi*(190*t + 11*np.sin(2*np.pi*8*t)/8)) * np.exp(-t*6) * .3, sz(2) + .3, .9)
for k in range(12): G.an(plopp(360 + k * 34), sz(3) + .1 + k * .075, .85, (k % 3 - 1) * .5, .1)
for k in range(26): G.an(pling(rnd.uniform(2600, 5200), .3), sz(4) + rnd.uniform(0, 1.5), rnd.uniform(.12, .34), rnd.uniform(-.7, .7), .1)
G.an(pling(2093, 1.2), sz(4) + .9, .55, 0, .3); G.an(funkeln(1, .6, 7), sz(5) + .75, .5, .2, .3); G.an(pling(988, .7), sz(5) + .85, .5)
for k in range(5): G.an(klack(.8), sz(6) + .12 + k * .1, .5, (k - 2) * .3)
G.an(ansteig(.9), sz(7) - .85, .6, 0, .2); G.an(boom(1.2), WT("phantom", 1) + .02, .95, 0, .3); [G.an(wisch(.13, 1.1), WT("phantom", 1) + .33 + k * .05, .8, .3 + k * .1) for k in range(3)]
# 8-14 Museum
G.an(bp(rau(4), 250, 900) * .035, sz(8), 1); [G.an(pling(523 * r, 2.8), sz(8) + .5 + k * .85, .3, 0, .6) for k, r in enumerate((1, .84, .9))]
G.an(funkeln(1, 4.2, 34), sz(9) + .2, .48, 0, .5)
for k in range(24): G.an(piep(2300, .02), A("drei") + k * .023, .3)
for k in range(12): G.an(klack(), WT("kameras", 1) - .2 + k * .055, .5, (k % 3 - 1) * .6)
for k in range(20): G.an(zapp(), sz(11) + .04 + k * .034, .5, rnd.uniform(-.8, .8), .15)
G.an(summen(SZ[10]["bis"] - sz(11) + .1), sz(11), .8); G.an(boom(.8, 1.0), sz(12), .5)
for k in range(9): G.an(schlag(.7), sz(13) + .05 + k * .242, .42, (-1) ** k * .2)
for k in (1, 2): G.an(klack(1.2), sz(13) + .72 * k, .8, 0, .2)
G.an(summen(2.3), sz(14), .25)
# 15-19 Einbruch
for k in range(3): G.an(knarren(.24, .9), sz(15) + .1 + k * .22, .6, (k - 1) * .3); G.an(pling(3100 + k*220, .25), sz(15) + .95 + k * .13, .22, (k - 1) * .4, .3)
G.an(knarren(.4), sz(15) + .95, .7); G.an(pling(392, .5), sz(15) + 1.35, .4, 0, .3)
for k in range(4): G.an(tp(rau(.1), 500) * np.exp(-zt(.1)*45), sz(16) + .26 + k * .2, .8, (k - 1.5) * .3)
[G.an(piep(1200, .06), A("geraeusch") - .1 + k * .1, .4) for k in range(2)]
G.an(knistern(.3), sz(17), .7); [G.an(piep(1750, .05), sz(17) + .35 + k * .3, .4) for k in range(3)]; G.an(piep(2100, .07), A("menschen") + .15, .5); G.an(piep(2800, .1), A("menschen") + .24, .5)
G.an(summen(SZ[17]["bis"] - sz(18)), sz(18), .8); G.an(knistern(.45, 1.4), A("hoch") + 1.35 - .5, .9, -.3); G.an(plopp(900, .8), A("hoch") + 1.0, .5)
G.an(pling(2637, .5), A("klicken") + .4, .13, -.5, .4); kw = WT("klicken", 5); G.an(klack(1.3), kw - .04, 1.0, -.4, .35); G.an(funkeln(1, .6, 9), A("klicken") + 1.3, .35, -.4, .4)
# 20-26 Alarm
G.an(wisch(.5), sz(20) + .45, .7); G.an(boom(1.2), WT("weg", 3) - .02, .95, 0, .35); g0 = sz(21) + E("weg") - A("weg") + .3; G.an(blech([49, 50, 55, 56], .7), g0, .9, 0, .3); G.an(ansteig(.5), g0 - .1, .4)
G.an(alarmton(1.1), sz(22), .75, 0, .2); G.an(sirene(sz(26) - sz(22) + .8), sz(22) + .3, .5, .25, .25); G.an(motor(1.7, 88), sz(23), .8); [G.an(wisch(.5), sz(23) + .1 + k * .33, .6, (-1) ** k * .6) for k in range(4)]
G.an(rotor(1.5), sz(24) - .1, 1.0, .1); G.an(rotor(3.9), sz(26), .22, .5); n25 = sz(25) + WT("sucht", 5) - A("sucht") + .02
[G.an(piep(1500, .04), sz(25) + .1 + k * .16, .35) for k in range(7)]; G.an(klack(1.5), n25 + .15, 1.0, 0, .4); G.an(boom(.6, .8), n25 + .15, .6); G.an(bp(rau(.35), 1400, 3000) * np.exp(-zt(.35)*7), n25 + .62, .28, .4, .2)
for k in range(8): G.an(tp(rau(.07), 700) * np.exp(-zt(.07)*60), sz(26) + .2 + k * .21, .32)
G.an(pling(2637, 1.2), E("niemand") + .06, .6, .2, .4)
# 27-36 Zuhause
G.an(regen(SZ[27]["bis"] - sz(27)), sz(27), 1.0); G.an(motor(SZ[27]["bis"] - sz(27), 46), sz(27), .75); [G.an(bp(rau(.3), 300, 1100) * np.sin(np.pi*zt(.3)/.3), sz(28) + .2 + k * .87, .16, (-1) ** k * .4) for k in range(3)]
G.an(tp(rau(.9), 900) * np.sin(np.pi*zt(.9)/.9) ** 2, E("geschlagen") + .05, .2); G.an(klack(1.2), sz(29) + .15, .6, 0, .3); G.an(knarren(.75), sz(29) + .28, .75, -.2, .3)
G.an(schnurren(SZ[29]["bis"] - sz(30) + .6), sz(30) + .45, 1.0); G.an(pling(2350, .5), sz(30) + .1, .25)
for i, k in zip(("wkam", "wlas", "wtre"), (0, 4, 7)): G.an(plopp(430 + k * 45), A(i) - .05, .8); G.an(pling(midi(84 + k), .6), A(i) - .04, .3, 0, .3)
b = WT("hoert", 3); G.an(blech([36, 43, 48, 54], 1.1, 1.2), b, .95, 0, .4); G.an(boom(), b, .9, 0, .3); G.an(knistern(.35, 1.4), b, .8)
G.an(futter(.95), sz(34) + .05, .8, -.2); G.an(ansteig(.8), A("napf") - .8, .3); G.an(funkeln(1, 2.0, 40), A("napf"), .85, 0, .6); G.an(pling(1568, 2.4), A("napf") + .05, .55, 0, .6); G.an(pling(2349, 2.4), A("napf") + .2, .45, 0, .6)
G.an(blech([51, 57, 60, 63], .8), sz(35) + .36, .6, 0, .4); G.an(schlag(1.2), sz(35) + .36, .8); G.an(pling(2637, 1.4), sz(36) + .47, .7, .2, .4); G.an(schnurren(1.3), sz(36) + .1, .55)
e = sz(36) + 1.6; G.an(ansteig(.5), e - .5, .5); G.an(boom(1.2), e + .14, 1.0, 0, .4); [G.an(wisch(.13, 1.1), e + .47 + k * .05, .8, .3) for k in range(3)]
# ---------- Musik ----------
def lauf(t0, t1, bpm, teil):      # ruft teil(zeit, achtel) auf
    a = 30 / bpm; k = 0
    while t0 + k * a < t1 - .02: teil(t0 + k * a, k, a); k += 1
RIFF = [36, None, 43, 42, None, 39, 41, None, 36, None, 34, 35, None, 36, 39, 38]           # schleichender Kontrabass, c-Moll
MOTIV = {2: 75, 3: 74, 6: 72, 10: 70, 11: 71, 14: 72, 18: 79, 19: 78, 22: 75, 27: 74, 30: 72}
def schleich(dicht=1.0, motiv=True, trans=0):
    def f(t, k, a):
        b = RIFF[k % 16]; t2 = t + (a * .16 if k % 2 else 0)
        if b: M.an(bass(b + trans, a * 1.3), t2, .95)
        if k % 4 == 2: M.an(schnipp(), t2, .62, .25, .22)
        if dicht > .6: M.an(hat(.7 if k % 2 else 1), t2, .8, -.3)
        if dicht > .9 and k % 4 == 0: M.an(besen(), t2, .8, -.15)
        if dicht > 1.1 and k % 8 in (0, 5): M.an(kick(.6), t2, .8)
        if motiv and (k % 32) in MOTIV: M.an(vibes(MOTIV[k % 32] + trans), t2, .75, .3, .3)
    return f
# Anfang: Drohung, dann der Gag, dann rollt es los
M.an(flaeche([36, 43, 51, 54], sz(2) + .1, 1.2), 0, 1, 0, .3); [M.an(bass(36, .3), .12 + k * .42, .8) for k in range(5)]
for k, m in enumerate((72, 75, 79, 84)): M.an(pizz(m), sz(2) + .3 + k * .11, .8, 0, .2)
M.an(pizz(60), sz(2) + 1.3, .8, 0, .2); M.an(pizz(48), sz(2) + 1.55, .9, 0, .2)
lauf(sz(3), sz(7) - .25, 124, schleich(1.2, False))
M.an(blech([36, 48, 55, 60, 63], 2.2, 1.5), WT("phantom", 1), 1.0, 0, .5); M.an(flaeche([36, 43, 48, 51], 3.0, 1.5), WT("phantom", 1), 1, 0, .4)
for k, m in enumerate((84, 83, 79, 78, 75, 72)): M.an(vibes(m, 1.6), WT("phantom", 1) + 1.0 + k * .17, .55, .2, .4)
lauf(sz(8), sz(10), 116, schleich(.8, True)); lauf(sz(10), sz(13), 116, schleich(1.2, True, 0))
lauf(sz(13), sz(14), 124, lambda t, k, a: (M.an(bass(36 + (0, 7, 6, 7, 3, 7, 5, 7)[k % 8], a), t, .95), M.an(kick(.8), t, .7) if k % 2 == 0 else M.an(hat(1.2), t, 1), M.an(snare(.7), t, .6, 0, .15) if k % 4 == 2 else None))
lauf(sz(14), sz(15) - .2, 116, schleich(1.0, False))
# Einbruch: ganz leise, nur Zupfen und Schnippen
M.f = 1.9
PZ = [60, None, 63, None, 66, None, 67, None, 60, None, 58, None, 59, None, None, None]
lauf(sz(15), sz(19), 104, lambda t, k, a: (M.an(pizz(PZ[k % 16], .3), t, .62, (-1) ** (k // 2) * .35, .3) if PZ[k % 16] else None, M.an(bass(36 if k % 16 < 8 else 34, .5), t, .8) if k % 8 == 0 else None, M.an(schnipp(.8), t, .5, .2, .3) if k % 4 == 2 else None))
lauf(sz(19), kw - .25, 104, lambda t, k, a: (M.an(pizz((60, 61)[k // 2 % 2], .3), t, .6, 0, .3) if k % 2 == 0 else None, M.an(bass(36, .5), t, .7) if k % 4 == 0 else None))
[M.an(kick(.5), sz(20) + .1 + k * .55 + j, .8) for k in range(3) for j in (0, .16)]; M.an(flaeche([47, 48, 53, 54], sz(21) - sz(20) + .6, .9), sz(20), 1, 0, .4)
# Verfolgung
M.f = 1.0
CH = [36, 36, 48, 36, 39, 36, 41, 42, 43, 43, 55, 43, 41, 39, 38, 35]
def jagd(t, k, a):
    M.an(bass(CH[k % 16], a, 1.1), t, .95); M.an(hat(1.2 if k % 2 else .8), t, 1, .3)
    if k % 4 == 0 or k % 16 in (6, 11): M.an(kick(), t, .85)
    if k % 4 == 2: M.an(snare(), t, .75, 0, .15)
    if k % 16 in (0, 3, 6): M.an(blech([60, 63, 67], .22, 1.1), t, .7, -.2, .25)
    if k % 16 in (8, 11, 14): M.an(blech([59, 62, 67], .22, 1.1), t, .7, -.2, .25)
lauf(sz(22), n25 + .1, 168, jagd); [M.an(pizz(m), n25 + .75 + k * .2, .75, 0, .2) for k, m in enumerate((67, 66, 65, 64))]
lauf(sz(26), sz(27) - .7, 116, schleich(.8, True)); [M.an(vibes(m, 2), E("niemand") + .1 + k * .12, .7, .2, .4) for k, m in enumerate((72, 75, 79, 84))]
# Vier Uhr morgens: E-Piano
M.f = 1.45
AK = [[48, 60, 63, 67, 70], [44, 60, 63, 67, 72], [41, 56, 60, 63, 67], [43, 53, 59, 62, 65]]; t = sz(27) + .1; k = 0
while t < sz(33) - .6:
    warm = t > sz(30) - .2; ak = [[51, 58, 62, 65, 67], [48, 58, 63, 65, 67], [44, 55, 60, 63, 67], [46, 56, 60, 62, 65]][k % 4] if warm else AK[k % 4]
    for j, m in enumerate(ak): M.an(rhodes(m, 3.0), t + j * .035, .62, (j - 2) * .2, .35)
    if warm: [M.an(vibes(ak[(q * 2 + 1) % 5] + 12, 1.2), t + .55 + q * .55, .4, .3, .35) for q in range(3)]; [M.an(besen(), t + q * .55, .6, -.2) for q in range(4)]
    t += 2.2; k += 1
M.f = 1.15
M.an(flaeche([48, 54, 59, 60], b - sz(33), 1.0, 800), sz(33), 1, 0, .4); lauf(b + .75, sz(34), 104, lambda t, k, a: M.an(bass((36, 42, 41, 39)[k % 4], a * .9), t, .8))
M.an(flaeche([55, 60, 63, 67, 74], sz(35) - A("napf") + .5, 1.3, 1800), A("napf") - .1, 1, 0, .5); [M.an(pizz(60 + (k % 2)), sz(34) + .15 + k * .28, .5, 0, .3) for k in range(5)]
for k, (d, m) in enumerate(((0, 72), (.12, 75), (.24, 79), (.47, 84))): M.an(pizz(m), sz(36) + d, .85, 0, .3)
lauf(sz(36), sz(36) + 1.15, 124, schleich(1.0, False))
M.an(blech([36, 48, 55, 60, 63], 2.4, 1.5), e + .14, 1.0, 0, .5); M.an(flaeche([36, 43, 48, 51, 58], 3.0, 1.4), e + .14, 1, 0, .5)
for k, m in enumerate((84, 83, 79, 78, 75, 72)): M.an(vibes(m, 1.6), e + 1.0 + k * .17, .6, .2, .4)
M.an(bass(36, .5), e + 2.35, 1.0); M.an(schnipp(), e + 2.62, .8, .2, .4)
# ---------- Stimme ----------
roh = subprocess.run(["ffmpeg", "-v", "error", "-i", "ton/stimme.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
q = np.frombuffer(roh, np.float32).astype(float); V = np.zeros(N + SR * 6)
for s in Z["saetze"]:
    x = q[int(s["von"] * SR):int(s["bis"] * SR)].copy(); r = int(.006 * SR); x[:r] *= np.linspace(0, 1, r); x[-r:] *= np.linspace(1, 0, r); i = int(s["film"] * SR); V[i:i+len(x)] += x
V = hp(V, 75); h = np.sqrt(np.convolve(V ** 2, np.ones(4800) / 4800, "same")); ziel = np.percentile(h[h > 1e-3], 85)
gain = np.clip((ziel / np.maximum(h, 1e-4)) ** .42, .7, 2.0); gain = tp(np.where(h > ziel * .05, gain, 1.0), 6, 1); V = V * gain; V += bp(V, 2400, 5200) * .22; V *= .16 / np.sqrt(np.mean(V[h > ziel * .3] ** 2))
# ---------- Hall, Absenken unter der Stimme, Summe ----------
def hallen(x, d=1.5, seed=0): r = np.random.default_rng(seed); n = int(d * SR); ir = hp(tp(r.standard_normal(n) * np.exp(-np.arange(n) / SR * 5.2 / d), 5200), 220); ir[:int(.012*SR)] = 0; return fftconvolve(x, ir / np.sqrt(np.sum(ir ** 2)))[:len(x)]
for s in (M, G): s.l += hallen(s.h, 1.6, 1) * .8; s.r += hallen(s.h, 1.6, 2) * .8
def huelle(x, an=.05, ab=.35):
    b = 240; k = np.sqrt(np.mean(x[:len(x)//b*b].reshape(-1, b) ** 2, 1)); o = np.zeros_like(k); y = 0
    for i, v in enumerate(k): c = np.exp(-b / SR / (an if v > y else ab)); y = c * y + (1 - c) * v; o[i] = y
    return np.interp(np.arange(len(x)), np.arange(len(o)) * b, o)
hv = np.clip(huelle(V) / .10, 0, 1); mg, gg = 1 - .58 * hv, 1 - .42 * hv
teile = {"stimme": (V, V), "musik": (M.l * mg * .42, M.r * mg * .42), "effekte": (G.l * gg * .40, G.r * gg * .40)}
rms = lambda p: 20 * np.log10(np.sqrt(np.mean((p[0][:N] ** 2 + p[1][:N] ** 2) / 2)) + 1e-9)
print({k: round(rms(v), 1) for k, v in teile.items()}); sp = hv > .6
print("Abstand der Stimme zu Musik+Effekten beim Sprechen: %.1f dB" % (20*np.log10(np.sqrt(np.mean(V[sp]**2)) / np.sqrt(np.mean((teile["musik"][0][sp] + teile["effekte"][0][sp]) ** 2)))))
x = np.stack([sum(v[0] for v in teile.values()), sum(v[1] for v in teile.values())])[:, :N]; x[:, -int(.35*SR):] *= np.linspace(1, 0, int(.35*SR)); x = np.tanh(x * 1.25) / 1.25
import soundfile as sf; sf.write(sys.argv[1] if len(sys.argv) > 1 else "ton/mischung.wav", x.T, SR, subtype="PCM_24")
if len(sys.argv) > 2:       # Einzelspuren zum Prüfen
    for k, v in teile.items(): sf.write(f"{sys.argv[2]}/{k}.wav", np.stack(v)[:, :N].T, SR)
