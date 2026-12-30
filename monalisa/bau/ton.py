"""Mischt Stimme, selbst erzeugte Musik und Geräusche zu ton/mischung.wav und ton/mischung-ohne-musik.wav. Alles außer der Stimme entsteht hier rechnerisch."""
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
# 1-3 Diebstahl, Zeitraffer, Titel
for k in range(6): G.an(tritt(.8), .06 + k * .42, .6, (-1) ** k * .25, .3)
G.an(plopp(760, .8), WT("klaut", 4) - .06, .55, 0, .3); G.an(pling(1568, .7), WT("klaut", 4) - .03, .3, .1, .4)
for k in range(28): G.an(klack(.55), sz(2) + k * .1, .42, (-1) ** k * .4, .1)
for k, a in enumerate((.1, .55, 1.0, 1.5, 1.95)): G.an(wisch(.62, .9), sz(2) + a, .62, (-1) ** k * .6)
G.an(schnarchen(1.2), sz(2) + .2, .3, .5); G.an(schnarchen(1.1), sz(2) + 1.7, .3, .5); G.an(ansteig(1.0), sz(3) - 1.0, .55, 0, .2)
G.an(boom(1.2), sz(3), .9, 0, .3); [G.an(holz(.9 + k * .1), sz(3) + a + .1, .72, 0, .25) for k, a in enumerate((.02, .16, .3, .46))]; G.an(funkeln(1, .8, 14), sz(3) + .75, .4, 0, .4)
# 4-9 Paris, Kalender, Louvre, Peruggia, Kittel, Kasten
for k in range(7): G.an(vogel(), sz(4) + .15 + k * .27 + (k % 3) * .06, .6, rnd.uniform(-.7, .7), .3)
G.an(glocke(330, 3), sz(4) + .1, .3, -.3, .6); G.an(reissen(.42), sz(5) + .08, .9, .1); G.an(wisch(.4), sz(5) + .3, .4, .4)
w = WT("zu", 3); G.an(wisch(.2), w - .08, .6); G.an(holz(1.2), w + .13, .95, 0, .3); G.an(knarren(.6, .7), w + .22, .4, 0, .2)
G.an(plopp(300, 1.1), sz(7) + .05, .9); G.an(pizz(48), sz(7) + .15, .8); G.an(boom(.8, 1.0), sz(7) + .62, .7, 0, .2); G.an(wisch(.28), sz(7) + .58, .8, .4); G.an(pling(2637, .8), WT("drin", 4) + .03, .5, .3, .4)
for k in range(6): G.an(tritt(1.1, 520), sz(8) + .06 + k * .491, .62, 0, .15); G.an(tritt(.8, 520), sz(8) + .1 + k * .491, .4, .5, .15)
G.an(wisch(.4), A("arbeiter") - .12, .6); G.an(pling(1175, .6), A("arbeiter") + .42, .6, 0, .3); G.an(kritzeln(1.1, 1.2), sz(9) + .05, .8, -.4)
for k in range(1, 10):
    q = sz(9) + k / 2.6
    if q < ez(9) - .05: G.an(holz(.8), q, .6, .2, .15); G.an(pling(2100 + 90 * (k % 3), .18), q, .28, .2, .1)
# 10-16 Der Raub
G.an(bp(rau(1.5), 250, 800) * .03, sz(10), 1); G.an(plopp(520), sz(10) + .3, .5, -.5, .2); G.an(plopp(700), sz(10) + .42, .7, .4, .3)
u = WT("wand", 1); G.an(knarren(.4, .8), u - .05, .55, 0, .2); [G.an(metall(1250 + k * 170, .35, .5), u + .1 + k * .07, .5, (k - 1.5) * .3, .3) for k in range(4)]; G.an(plopp(820, .7), u + .15, .5, 0, .2); G.an(wisch(.4), WT("wand", 4) - .05, .6)
G.an(pfeifen(96, .4, .5, -26), sz(12) + .28, .7, .2, .1); G.an(holz(1.7), sz(12) + .7, 1.0, .3, .4); G.an(metall(420, .8, .6), sz(12) + .7, .6, .3, .3); G.an(holz(.9), sz(12) + .985, .6, .35, .3); G.an(holz(.6), sz(12) + 1.26, .5, .35, .3)
for k in range(5): G.an(tritt(1), sz(13) + .03 + k * .1, .6, -.3 + k * .1, .2)
for k in range(9): G.an(klack(1.2), sz(13) + .6 + k * .165, .62, (-1) ** k * .15, .25); G.an(holz(.5), sz(13) + .64 + k * .165, .5, 0, .25)
G.an(plopp(240, 1.5), sz(14) + .02, 1.0); G.an(metall(880, .7, .6), sz(14) + .05, .6, .3, .3); G.an(boom(.9, 1.1), sz(14), .7, 0, .3); G.an(plopp(1250, .7), sz(14) + .95, .5, -.3, .4)
for k in range(4): G.an(tritt(1.6, 300), sz(15) + .1 + k * .285, .85, -.6 + k * .15, .25); G.an(metall(1500, .15, .3), sz(15) + .12 + k * .285, .4, -.5, .1)
for k, (m, a) in enumerate(((79, 0), (83, .16), (86, .32), (83, .5), (88, .64))): G.an(pfeifen(m, .15 if k != 4 else .4, .8), sz(15) + .15 + a, .6, -.4, .3)
w = WT("auf", 1); G.an(klack(1.5), w - .16, .9, 0, .3); G.an(klack(1.7), w - .04, 1.0, 0, .3); G.an(knarren(.6, 1.1), w + .02, .75, 0, .3); G.an(funkeln(1, 1.1, 18), w + .3, .5, 0, .5); [G.an(tritt(.9), w + .6 + k * .26, .6, 0, .2) for k in range(5)]; [G.an(vogel(), w + .6 + k * .33, .7, .3, .3) for k in range(4)]
# 17-21 Dienstag
G.an(reissen(.42), sz(17) + .06, .9, .1); G.an(wisch(.4), sz(17) + .26, .4, .4); [G.an(tritt(.9), sz(18) + .1 + k * .3, .5, -.3, .3) for k in range(4)]; G.an(plopp(900, .9), WT("maler", 5) + .03, .7, -.2, .3); G.an(pizz(51), WT("maler", 5) + .05, .9, 0, .3); G.an(pizz(50), WT("maler", 5) + .25, .9, 0, .3)
k3 = WT("foto", 3) - .15; G.an(plopp(430), k3 - .12, .6, .1); G.an(plopp(540), k3 - .02, .7, .2); G.an(plopp(700), k3 + .08, .9, .3, .2)
for q in (1.111, 2.222, 3.05): 
    if sz(19) + q > k3 and sz(19) + q < ez(19): G.an(blitz(.8), sz(19) + q, .5, .5, .2)
G.an(blech([49, 50, 55, 56], .9, 1.3), sz(20), 1.0, 0, .35); G.an(boom(1.1), sz(20), .9, 0, .3)
G.an(wisch(.34, 1.3), sz(21), .8); [G.an(schlag(.8), sz(21) + .1 + k * .07, .55, (-1) ** k * .5) for k in range(5)]; G.an(holz(.8), sz(21) + .3, .7)
# 22-27 Falsche Spur
for k in range(5): G.an(tritt(1.3, 380), sz(22) + .1 + k * .39, .6, (-1) ** k * .4, .2)
G.an(metall(1700, .3, .7), sz(22) + .35, .7, 0, .2); G.an(metall(2100, .25, .6), sz(22) + .47, .7, 0, .2); G.an(murmeln(2.2), sz(22), .7)
G.an(summen(WT("picasso", 3) - sz(23)), sz(23), .35); [G.an(knarren(.3, .5), sz(23) + .2 + k * .6, .3, 0, .3) for k in range(3)]; w = WT("picasso", 3) - .05; G.an(boom(.8, .9), w, .7); t = zt(.9); G.an(np.sin(2*np.pi*(170*t + 16*np.sin(2*np.pi*9*t)/9)) * np.exp(-t*4.5) * .4, w, .9, 0, .2); G.an(metall(1400, .6, .6), w + .05, .5, .3, .4)
for a in (.12, .32): G.an(kritzeln(.13, 2.2), sz(24) + a, 1.0, -.2 + a, .1)
G.an(holz(1.8), sz(24) + .67, 1.0, 0, .3); G.an(boom(.6, .8), sz(24) + .67, .6)
G.an(wisch(.8, .6), sz(25) + .1, .4); G.an(pling(988, 1.3), sz(25) + .85, .6, 0, .5); G.an(funkeln(1, .7, 9), sz(25) + .85, .35, 0, .4)
for k in range(15): G.an(klack(.7), sz(26) + .03 + k * .052, .5, (-1) ** k * .3, .1)
G.an(wisch(.3), WT("kartei", 1) - .05, .8); G.an(pling(1319, .9), WT("kartei", 1) + .22, .55, 0, .4)
G.an(schnarchen(.9), sz(27) + .05, .9, .1, .2); G.an(schnarchen(.8), sz(27) + 1.0, .8, .1, .2)
# 28-35 Das Zimmer
for k in range(3): G.an(holz(1.1), sz(28) + .02 + k * .15, .8, -.5, .4)
for k in range(3): G.an(tritt(1.3, 360), sz(28) + .5 + k * .2, .7, -.4 + k * .1, .3)
G.an(plopp(1000, .8), sz(28) + .68, .55, .4, .2); [G.an(herz(), sz(28) + 1.0 + k * .7, .7) for k in range(2)]; G.an(plopp(500, .7), WT("polizist", 6), .6, 0, .3)
for k in range(3): G.an(plopp(480 + k * 110), sz(29) + .03 + k * .12, .75, (.5, -.5, .5)[k], .2)
G.an(kritzeln(.7, 1.4), sz(29) + .15, .8, .2)
G.an(flaeche([72, 76, 79, 84], 1.5, 1.6, 3200), sz(30), 1.0, 0, .6); [G.an(pling(midi(96 + m), .9), sz(30) + .05 + k * .06, .3, 0, .5) for k, m in enumerate((0, 4, 7, 12))]; G.an(pling(1760, .6), sz(30) + .36, .6, .4, .2)
for k in range(4): G.an(tritt(1.3, 360), sz(31) + .05 + k * .2, .65 - k * .06, -.3 - k * .15, .3)
G.an(holz(1.9), sz(31) + .74, .95, -.7, .4); G.an(seufzer(.6), sz(31) + .82, .8, .4)
[G.an(herz(), sz(32) + .15 + k * .78, .85) for k in range(3)]; G.an(ansteig(1.5), sz(32) + .6, .32, 0, .3); [G.an(plopp(620, .7), sz(32) + q, .6, k * .2 - .1, .3) for k, q in enumerate((1.02, 1.12))]
G.an(klack(1.5), sz(33) + .03, .9, 0, .2); G.an(knarren(.45, 1.1), sz(33) + .08, .8, 0, .3); G.an(holz(.9), sz(33) + .42, .7, 0, .2); [G.an(metall(1300 + k * 240, .25, .5), sz(33) + .5 + k * .09, .5, (k - 1) * .4, .2) for k in range(3)]
w = WT("boden", 1); G.an(knarren(.5, .9), w, .8, 0, .2); G.an(holz(.8), w + .5, .7, 0, .2); G.an(funkeln(1, .9, 16), w + .35, .5, 0, .5)
G.an(bp(rau(2.0), 250, 700) * .07 * np.sin(np.pi*zt(2.0)/2.0), sz(35), 1, 0, .3); [G.an(holz(1.0), sz(35) + q, .75, 0, .4) for q in (.12, .593, 1.144)]; [G.an(klack(.6), sz(35) + .2 + k * .25, .4, (-1) ** k * .3, .4) for k in range(7)]
# 36-41 Leere Wand, Florenz
G.an(murmeln(ez(37) - sz(36)), sz(36), 1.25, 0, .15); [G.an(tritt(.8, 500), sz(36) + .1 + k * .21, .45, rnd.uniform(-.7, .7), .1) for k in range(11)]
[G.an(blitz(.9), sz(37) + q, .6, p, .2) for q, p in ((.55, -.3), (1.35, .3), (2.15, 0))]; G.an(plopp(640), sz(37) + .38, .8, 0, .3)
[G.an(glocke(f, 3.4), sz(38) + a, .55, p, .6) for f, a, p in ((392, .05, -.3), (330, .55, .3), (392, 1.05, -.3), (262, 1.5, 0))]
G.an(pling(2093, .7), sz(39) + .05, .5, -.4, .4); G.an(pling(2637, .7), sz(39) + .15, .4, -.4, .4); w = WT("post", 4); G.an(wisch(.55, 1.1), w - .35, .75, -.2); G.an(schlag(1.1), w + .16, .9); G.an(plopp(760), w + .38, .6, 0, .2)
G.an(kritzeln(.62, 1.7), sz(40) + .08, .9, -.2); G.an(kritzeln(.62, 1.7), WT("ichhabe", 2) - .03, .9, .1); G.an(kritzeln(.35, 2.0), sz(40) + 1.15, .9, .3)
a = A("preis") + .35; [G.an(pling(rnd.uniform(2400, 4200), .16), a + k * .05, .3, rnd.uniform(-.6, .6), .1) for k in range(20)]; G.an(klack(1.4), a + .98, .9); G.an(pling(2349, 1.3), a + 1.03, .8, .1, .3); G.an(pling(3136, 1.3), a + 1.09, .6, .1, .3); [G.an(reissen(.1, .5), sz(41) + .2 + k * .3, .35, rnd.uniform(-.8, .8)) for k in range(8)]
# 42-45 Echt? Festnahme, Strafe
[G.an(klack(.9), sz(42) + .1 + k * .4, .6, (-1) ** k * .3, .3) for k in range(4)]; G.an(wisch(.5, .7), sz(42) + .1, .5, .3); G.an(ansteig(1.0), sz(43) - 1.0, .5, 0, .2)
G.an(funkeln(1, 1.0, 20), sz(43) + .05, .5, 0, .5); w = WT("echt", 2) + .1; G.an(holz(1.9), w, 1.0, 0, .3); G.an(boom(.6, .8), w, .6); G.an(pling(2637, .7), sz(43) + .57, .4, .2, .4)
G.an(holz(1.7), sz(44) + .1, .8, 0, .35); G.an(boom(.9), sz(44) + .1, .55, 0, .3); t = zt(.6); pf = np.sin(2*np.pi*np.cumsum(2550 + 130*np.sign(np.sin(2*np.pi*31*t)))/SR) * np.minimum(1, t/.02) * np.minimum(1, (.6-t)/.08) * .16; G.an(pf, sz(44) + .3, .7, .5, .3); G.an(pf[:int(.4*SR)], sz(44) + 1.05, .6, .5, .3); [G.an(tritt(1.4, 380), sz(44) + .22 + k * .13, .7, (-1) ** k * .5, .2) for k in range(5)]
G.an(metall(150, 1.8, 1.6), sz(45) + .42, .95, 0, .45); G.an(holz(1.3), sz(45) + .42, .8, 0, .4); G.an(knarren(.28, .6), sz(45) + .13, .5, -.4, .2); w = WT("sieben", 1) - .25; [G.an(kritzeln(.07, 2.8), w + (k + 1) * .1, 1.0, -.5, .3) for k in range(7)]
# 46-50 Weltberühmt, Akte
G.an(gaehnen(1.15), sz(46) + .15, .55, .2, .2); [G.an(tritt(.9), sz(46) + .1 + k * .314, .5, .4 - k * .15, .3) for k in range(5)]
[G.an(wisch(.24, .9), sz(47) + k * .06, .45, (-1) ** k * .6) for k in range(9)]; G.an(ansteig(1.2), sz(48) - 1.2, .6, 0, .2)
G.an(boom(1.0), sz(48), .8, 0, .3); G.an(murmeln(1.6, 1.2), sz(48), 1.2); [G.an(klack(1.1), sz(48) + .05 + k * .13, .55, rnd.uniform(-.8, .8), .15) for k in range(12)]; [G.an(blitz(.45), sz(48) + q, .5, p, .2) for q, p in ((.1, -.5), (.45, .5), (.9, -.1), (1.25, .3))]
[G.an(herz(.8), sz(49) + .2 + k * .85, .6) for k in range(3)]; G.an(pling(2637, 1.1), ez(49) - .43, .55, .2, .5)
G.an(wisch(.4), sz(50) + .15, .7); G.an(holz(1.0), sz(50) + .58, .8, 0, .25); w = WT("akte", 1) + .13; G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .9, 0, .4)
e = sz(50) + 1.9; G.an(knarren(.35, .7), e + .15, .5, 0, .2); G.an(pling(2637, 1.2), e + .97, .7, .3, .5); G.an(funkeln(1, .4, 6), e + .97, .35, .3, .4); G.an(schlag(1.3), e + 1.83, 1.0); G.an(holz(1.1), e + 1.83, .8, 0, .3)
# ---------- Musik: Pariser Musette in a-Moll, Mandoline in Florenz ----------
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
# Auftakt: auf Zehenspitzen
M.f = 1.5; lauf(.08, sz(2) - .05, 143, zupf(1.0)); lauf(sz(2), sz(3) - .1, 172, lambda t, k, a: (M.an(pizz(57 + (0, 3, 6, 7)[k % 4] + k // 4, .2), t, .55 + k * .012, (-1) ** k * .4, .2), M.an(bass(33 + k // 8, a), t, .6) if k % 4 == 0 else None))
M.f = 1.0; M.an(blech([33, 45, 52, 57, 60], 1.6, 1.4), sz(3), .95, 0, .4); [M.an(akkordeon(m, .16 if k < 5 else .7), sz(3) + .72 + k * .105, .8, .1, .3) for k, m in enumerate((69, 72, 76, 81, 80, 81))]
# Paris bis zum Schutzkasten: Walzer
M.f = 1.35; walzer(sz(4), sz(7) - .05); walzer(sz(7) + .62, sz(10) - .15, mel=True, start=12)
# Der Raub: nur Zupfen und Schnippen
M.f = 1.8; lauf(sz(10), sz(12) + .55, 112, zupf(1.0)); M.an(flaeche([45, 51, 57], sz(14) - sz(13), 1.0, 900), sz(13), 1, 0, .3); lauf(sz(13) + .5, sz(14) - .05, 182, lambda t, k, a: M.an(pizz((69, 70)[k % 2], .16), t, .6, 0, .2))
M.f = 1.2; M.an(blech([44, 45, 50, 51], 1.0, 1.1), sz(14), .8, 0, .4); [M.an(bass(m, .3), sz(14) + .45 + k * .28, .9) for k, m in enumerate((36, 35, 34))]
lauf(sz(15), WT("auf", 1) - .2, 126, lambda t, k, a: (M.an(bass((33, 40, 33, 39)[k // 2 % 4], a * 1.2), t, 1.0) if k % 2 == 0 else M.an(pizz(57 + (0, 3)[k // 2 % 2], .2), t, .7, .2, .2)))
w = WT("auf", 1); M.an(flaeche([57, 61, 64, 69, 76], 2.2, 1.6, 2400), w + .05, 1, 0, .5); [M.an(akkordeon(m, .3 if k < 3 else 1.1), w + .1 + k * .16, .8, .1, .4) for k, m in enumerate((69, 73, 76, 81))]
# Dienstag: Walzer, dann der Schreck
M.f = 1.4; walzer(sz(17), sz(20) - .1, bpm=170, start=0, v=.95)
# Falsche Spur: schleichender Kontrabass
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
M.f = 1.1; lauf(sz(22), sz(27) + .1, 122, schleich()); M.an(bass(33, .8), sz(27) + .15, 1.0); [M.an(vibes(m, 1.6), sz(27) + .5 + k * .3, .6, .2, .4) for k, m in enumerate((69, 68, 67))]
# Das Zimmer: fast still
M.f = 1.5; M.an(flaeche([33, 45, 51, 52], sz(30) - sz(28), 1.1, 700), sz(28), 1, 0, .4); lauf(sz(28) + .6, sz(30) - .1, 100, lambda t, k, a: M.an(pizz((57, 58)[k % 2], .25), t, .6, (-1) ** k * .3, .3))
[M.an(pizz(m), sz(31) + .9 + k * .1, .7, 0, .3) for k, m in enumerate((64, 60, 57))]; M.an(flaeche([33, 40, 46, 51], sz(33) - sz(32) + .2, 1.2, 800), sz(32), 1, 0, .4)
SP = [81, 84, 88, 84, 80, 83, 88, 83, 77, 81, 84, 81, 76, 80, 83, 80]; M.f = 1.3        # Spieluhr
lauf(sz(33) + .1, sz(36) - .3, 92, lambda t, k, a: (M.an(vibes(SP[k % 16], 1.4), t, .5, (-1) ** k * .3, .45), M.an(rhodes((45, 44, 41, 40)[k // 4 % 4], 2.4), t, .6, 0, .3) if k % 4 == 0 else None))
# Leere Wand
M.f = 1.3; walzer(sz(36), sz(38) - .1, bpm=192, start=0)
# Florenz: Mandoline in C-Dur
FL = [(0, 76, 1), (1, 77, 1), (2, 79, 2), (4, 84, 1.5), (5.5, 83, .5), (6, 81, 2), (8, 79, 1), (9, 77, 1), (10, 76, 2), (12, 74, 1), (13, 76, 1), (14, 72, 2)]; a = 60 / 142; t0 = sz(38) + .2; M.f = 1.25; n = 0
while t0 + n * a < sz(42) - .15:
    t = t0 + n * a; q = n % 16; M.an(bass((36, 43, 41, 43, 36, 43, 38, 43)[q // 2 % 8] if q % 2 == 0 else 48, a * .7), t, .7); [M.an(pizz(m, .2), t + a / 2, .4, -.3, .2) for m in ((60, 64, 67), (60, 65, 69), (59, 62, 67), (60, 64, 67))[q // 4]]
    for p, m, d in FL:
        if int(p) == q: M.an(mandoline(m, min(d * a, sz(42) - t)), t + (p - q) * a, .62, .25, .3)
    n += 1
# Prüfung, echt, Festnahme
M.f = 1.4; M.an(flaeche([45, 48, 51, 54], sz(43) - sz(42), 1.3, 1200), sz(42), 1, 0, .4); lauf(sz(42) + .1, sz(43) - .05, 150, lambda t, k, a: M.an(pizz(69 + k, .15), t, .5 + k * .03, (-1) ** k * .4, .2))
M.f = 1.1; M.an(blech([48, 60, 64, 67, 72], 1.1, 1.3), sz(43), .95, 0, .4); [M.an(mandoline(m, .2), sz(43) + .15 + k * .12, .7, .2, .3) for k, m in enumerate((72, 76, 79, 84))]
M.an(blech([45, 51, 57, 60, 63], .9, 1.4), sz(44) + .08, .95, 0, .35); lauf(sz(44) + .3, sz(45) - .1, 176, lambda t, k, a: (M.an(bass((33, 33, 45, 33, 36, 33, 38, 39)[k % 8], a, 1.1), t, .95), M.an(hat(1.1), t, 1, .3), M.an(kick(), t, .8) if k % 4 == 0 else None, M.an(snare(), t, .7, 0, .15) if k % 4 == 2 else None))
M.an(blech([33, 40, 45, 48], 1.8, 1.2), sz(45) + .42, .9, 0, .5); [M.an(bass(m, .6), sz(45) + 1.2 + k * .42, .9) for k, m in enumerate((33, 32, 31, 28))]
# Finale
M.f = 1.3; walzer(sz(46), sz(47) - .05, bpm=160, mel=False, v=.8); lauf(sz(47), sz(48) - .05, 176, lambda t, k, a: (M.an(bass(33 + k // 2, a), t, .9), M.an(snare(.4 + k * .05), t, .5, 0, .2), M.an(akkordeon(69 + k, a * .8), t, .6, .2, .2)))
def feier(t, k, a):
    M.an(bass((36, 43, 48, 43, 41, 48, 43, 47)[k % 8], a, 1.1), t, .95); M.an(hat(1.2 if k % 2 else .8), t, 1, .3)
    if k % 4 == 0: M.an(kick(), t, .85)
    if k % 4 == 2: M.an(snare(), t, .75, 0, .15)
    if k % 8 in (0, 3): M.an(blech([60, 64, 67, 72], .24, 1.2), t, .85, -.2, .25)
    if k % 8 in (4, 6): M.an(blech([60, 65, 69, 72], .24, 1.2), t, .85, -.2, .25)
lauf(sz(48), sz(49) - .1, 176, feier); M.f = 1.4
for q, ak in ((0, (45, 60, 64, 67, 71)), (1.27, (41, 60, 64, 69, 72))): [M.an(rhodes(m, 2.8), sz(49) + .05 + q + j * .04, .62, (j - 2) * .2, .4) for j, m in enumerate(ak)]
M.f = 1.0; w = WT("akte", 1) + .13; M.an(blech([33, 45, 52, 57, 60], 2.2, 1.5), w, 1.0, 0, .5); M.an(flaeche([33, 45, 52, 57, 60], 3.2, 1.3), w, 1, 0, .5)
e = sz(50) + 1.9; [M.an(akkordeon(m, d), e + .2 + a, .8, .1, .35) for m, a, d in ((76, 0, .16), (81, .17, .16), (80, .34, .16), (81, .51, .3), (84, .85, .7))]; M.an(pizz(57), e + 1.83, 1.0, 0, .3); M.an(bass(33, .6), e + 1.83, 1.1); M.an(schnipp(), e + 2.15, .9, .2, .4)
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
import soundfile as sf; ziel = sys.argv[1] if len(sys.argv) > 1 else "ton/mischung.wav"
for name, spuren in ((ziel, ("stimme", "musik", "effekte")), (ziel.replace(".wav", "-ohne-musik.wav"), ("stimme", "effekte"))):
    x = np.stack([sum(teile[k][i] for k in spuren) for i in (0, 1)])[:, :N]; x[:, -int(.35*SR):] *= np.linspace(1, 0, int(.35*SR)); x = np.tanh(x * 1.25) / 1.25; sf.write(name, x.T, SR, subtype="PCM_24")
if len(sys.argv) > 2:       # Einzelspuren zum Prüfen
    for k, v in teile.items(): sf.write(f"{sys.argv[2]}/{k}.wav", np.stack(v)[:, :N].T, SR)
