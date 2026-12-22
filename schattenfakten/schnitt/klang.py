"""Alle Sounds werden hier selbst berechnet. Dadurch gibt es keine Lizenzprobleme."""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000


def _filter(x, art, f, ordnung=2):
    return sosfilt(butter(ordnung, f, art, fs=SR, output="sos"), x, axis=0)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _norm(x, spitze=0.9):
    return x * (spitze / (np.abs(x).max() + 1e-9))


def kick():
    t = _t(0.32)
    phase = 2 * np.pi * np.cumsum(46 + 110 * np.exp(-t * 32)) / SR
    x = np.sin(phase) * np.exp(-t * 11)
    return _norm(np.tanh(1.8 * x))


def hat(rng):
    t = _t(0.06)
    return _norm(_filter(rng.standard_normal(len(t)), "highpass", 7500) * np.exp(-t * 70))


def bett(dauer, bpm, beat, rng):
    """Dunkles Musikbett: Drone, Bass im Offbeat, Kick, leise Hats. Stereo."""
    n = int(dauer * SR)
    t = np.arange(n) / SR
    schweb = 0.6 + 0.4 * np.sin(2 * np.pi * t / 11)
    drone = sum(np.sin(2 * np.pi * f * t + p) * g for f, p, g in
                ((55, 0, 1), (55.3, 1, .8), (82.5, 2, .45), (110.2, .5, .25), (130.8, 1.5, .16))) * schweb
    aus = np.stack([drone, np.roll(drone, 400)], 1) * 0.16
    if beat:
        schlag = 60 / bpm
        spur = np.zeros(n)
        k, h = kick(), hat(rng)
        tb = _t(schlag * 0.45)
        bass = np.tanh(2 * np.sin(2 * np.pi * 55 * tb)) * np.exp(-tb * 9) * np.minimum(1, tb * 200)
        for i in range(int(dauer / schlag) + 1):
            for klang, versatz, g in ((k, 0, .85), (bass, .5, .38), (h, .5, .12), (h, .25, .04), (h, .75, .05)):
                a = int((i + versatz) * schlag * SR)
                e = min(n, a + len(klang))
                if a < n:
                    spur[a:e] += klang[:e - a] * g
        aus += spur[:, None]
    return aus


def herzbett(dauer, bpm, takt_start, ab, rng):
    """Leiser Herzschlag mit dunkler Fläche ab Sekunde `ab`, im Takt des Songs. Füllt die Zeit, wenn der TikTok-Sound zu Ende ist."""
    n = int(dauer * SR)
    aus = bett(dauer, bpm, False, rng)[:n] * 1.6
    t = _t(0.3)
    pochen = _norm(kick()[:len(t)] + 0.5 * np.sin(2 * np.pi * 150 * t) * np.exp(-t * 34)
                   + 0.25 * _filter(rng.standard_normal(len(t)), "lowpass", 900) * np.exp(-t * 60))
    schlag, spur = 60 / bpm, np.zeros(n)
    nr = int(np.ceil((ab - takt_start) / schlag - 1e-3))
    while takt_start + nr * schlag < dauer:
        for versatz, g in (((0, 1.0), (0.4, 0.55)) if nr % 2 == 0 else ()):
            a = int((takt_start + (nr + versatz) * schlag) * SR)
            e = min(n, a + len(pochen))
            if 0 <= a < n:
                spur[a:e] += pochen[:e - a] * g
        nr += 1
    aus = aus * np.clip((np.arange(n) / SR - ab + 0.4) / 0.4, 0, 1)[:, None]   # Fläche blendet ein, während der Song endet
    return aus + spur[:, None] * 0.7


def atmo(art, dauer, rng):
    n = int(dauer * SR)
    r = rng.standard_normal((n, 2))
    t = np.arange(n) / SR
    if art == "regen":
        x = _filter(r, "bandpass", (900, 9000)) * 0.8 + _filter(r, "lowpass", 300) * 2
    elif art == "fabrik":
        takt = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 1.1 * t)) * np.exp(-((t * 1.1) % 1) * 5)
        x = _filter(r, "bandpass", (60, 420)) * (0.5 + takt[:, None]) + 0.05 * np.sin(2 * np.pi * 100 * t)[:, None]
    elif art == "raum":
        x = _filter(r, "lowpass", 220)
    else:  # wind
        boe = 0.55 + 0.45 * np.sin(2 * np.pi * t / 7.3) * np.sin(2 * np.pi * t / 3.1 + 1)
        x = _filter(r, "bandpass", (180, 900)) * boe[:, None]
    return _norm(x, 0.7)


def effekt(name, rng):
    if name in ("whip", "zoom", "blende"):
        d = 0.42 if name != "blende" else 0.7
        t = _t(d)
        x = rng.standard_normal(len(t))
        huelle = np.sin(np.pi * t / d) ** 2
        tief, hoch = _filter(x, "bandpass", (250, 1200)), _filter(x, "bandpass", (1500, 6500))
        lauf = t / d
        return _norm((tief * (1 - lauf) + hoch * lauf) * huelle)
    if name == "glitch":
        t = _t(0.22)
        x = np.sign(np.sin(2 * np.pi * np.repeat(rng.uniform(90, 1900, 12), len(t) // 12 + 1)[:len(t)] * t))
        tor = np.repeat(rng.random(12) > 0.35, len(t) // 12 + 1)[:len(t)]
        return _norm(_filter(x * tor, "lowpass", 5200) * np.exp(-t * 7))
    if name == "blitz":
        t = _t(0.6)
        x = _filter(rng.standard_normal(len(t)), "highpass", 2500) * np.exp(-t * 14)
        return _norm(x + 0.7 * np.sin(2 * np.pi * 62 * t) * np.exp(-t * 7))
    if name == "punch":
        t = _t(0.35)
        return _norm(np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t * 26)) / SR) * np.exp(-t * 10))
    if name == "stempel":
        t = _t(0.5)
        tuck = _filter(rng.standard_normal(len(t)), "lowpass", 1700) * np.exp(-t * 48)
        tief = np.sin(2 * np.pi * np.cumsum(58 + 130 * np.exp(-t * 38)) / SR) * np.exp(-t * 10)
        return _norm(tuck * 1.6 + tief)
    if name == "herz":  # doppelter Herzschlag für Spannungspausen
        t = _t(0.5)
        schlag = lambda v: np.where(t >= v, np.sin(2 * np.pi * 52 * (t - v)) * np.exp(-np.maximum(0, t - v) * 20), 0)
        return _norm(schlag(0.0) + 0.75 * schlag(0.19))
    if name == "sog":  # anschwellendes Rauschen, reißt beim Schlüsselwort ab
        t = _t(0.45)
        return _norm(_filter(rng.standard_normal(len(t)), "bandpass", (500, 5000)) * (t / t[-1]) ** 3)
    if name == "wucht":  # tiefer Einschlag auf dem Schlüsselwort
        t = _t(1.1)
        tief = np.sin(2 * np.pi * np.cumsum(38 + 110 * np.exp(-t * 20)) / SR) * np.exp(-t * 4)
        return _norm(tief + 0.35 * _filter(rng.standard_normal(len(t)), "lowpass", 900) * np.exp(-t * 22))
    if name == "tick":
        t = _t(0.03)
        return _norm(_filter(rng.standard_normal(len(t)), "highpass", 1800) * np.exp(-t * 180))
    raise ValueError(name)
