"""Voiceover aufbereiten und mit Beat, Atmosphäre und Effekten mischen."""
import json
import subprocess

import numpy as np
from scipy.ndimage import uniform_filter1d

from . import klang, marke, sprache

SR = klang.SR


def lies(pfad, kanaele=1, filter_=None):
    cmd = [marke.ffmpeg(), "-v", "error", "-i", str(pfad)] + (["-af", filter_] if filter_ else [])
    r = subprocess.run(cmd + ["-f", "f32le", "-ac", str(kanaele), "-ar", str(SR), "-"], capture_output=True)
    if r.returncode:
        raise SystemExit(f"Ton konnte nicht gelesen werden: {pfad}\n{r.stderr.decode()[-500:]}")
    x = np.frombuffer(r.stdout, np.float32)
    return x if kanaele == 1 else x.reshape(-1, kanaele)


def filtere(x, filter_):
    kan = 1 if x.ndim == 1 else x.shape[1]
    r = subprocess.run([marke.ffmpeg(), "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(kan), "-i", "-",
                        "-af", filter_, "-f", "f32le", "-ar", str(SR), "-ac", str(kan), "-"],
                       input=np.asarray(x, np.float32).tobytes(), capture_output=True)
    if r.returncode:
        raise SystemExit("FFmpeg-Tonfilter fehlgeschlagen:\n" + r.stderr.decode()[-500:])
    y = np.frombuffer(r.stdout, np.float32)
    return y if kan == 1 else y.reshape(-1, kan)


def _hat_filter(name):
    r = subprocess.run([marke.ffmpeg(), "-hide_banner", "-filters"], capture_output=True, text=True)
    return f" {name} " in r.stdout


def tempo_filter():
    if _hat_filter("rubberband"):
        return f"rubberband=tempo={marke.TEMPO}:pitchq=quality:formant=preserved"
    return f"atempo={marke.TEMPO}"


def _stille(x):
    """Stille Abschnitte als [(start, ende)] in Sekunden."""
    p = np.sqrt(uniform_filter1d(x.astype(np.float64) ** 2, int(0.02 * SR)) + 1e-12)
    leise = p < np.percentile(p, 95) * 0.035
    k = np.flatnonzero(np.diff(np.r_[False, leise, False].astype(int)))
    return [(a / SR, b / SR) for a, b in zip(k[::2], k[1::2]) if b - a > 0.03 * SR]


def _schnittliste(x, woerter, zeiten, pause=0.25, pause_max=0.42):
    """Setzt Pausen vor Schlüsselwörter (Zeichen …) und kürzt zu lange Lücken. Werte gelten im fertigen Video."""
    pause, pause_max = pause * marke.TEMPO, pause_max * marke.TEMPO
    still, aend = _stille(x), []
    vergeben = set()
    for w, (t, _) in zip(woerter, zeiten):
        if not w["pause"]:
            continue
        nah = [(abs((a + b) / 2 - t), i) for i, (a, b) in enumerate(still) if a - 0.25 < t < b + 0.35]
        if nah:
            i = min(nah)[1]
            a, b = still[i]
            vergeben.add(i)
            aend.append(((a + b) / 2, pause - (b - a)))
        else:
            i0, i1 = max(0, int((t - 0.12) * SR)), int((t + 0.06) * SR)
            e = uniform_filter1d(x[i0:i1].astype(np.float64) ** 2, int(0.012 * SR))
            aend.append(((i0 + int(np.argmin(e))) / SR, pause))
    for i, (a, b) in enumerate(still):
        if i not in vergeben and b - a > pause_max and a > 0.05 and b < len(x) / SR - 0.05:
            aend.append(((a + b) / 2, pause_max - (b - a)))
    return sorted(aend)


def _anwenden(x, aend):
    teile, pos, karte = [], 0, []
    rampe = np.linspace(0, 1, int(0.008 * SR), dtype=np.float32)
    versatz = 0.0
    for t, d in aend:
        m = int(t * SR)
        halb = int(max(0.0, -d) / 2 * SR)
        a, b = m - halb, m + halb
        if a <= pos:
            continue
        s = x[pos:a].copy()
        s[-len(rampe):] *= rampe[::-1][-len(s):]
        teile.append(s)
        if d > 0:
            teile.append(np.zeros(int(d * SR), np.float32))
        pos = b
        versatz += d
        karte.append((t, versatz))
    teile.append(x[pos:].copy())
    return np.concatenate(teile), karte


def stimme(k):
    """Liest, schneidet und beschleunigt die Stimme. Rückgabe: Ton in Endgeschwindigkeit, Wortzeiten, Infos."""
    roh = lies(k["stimme_pfad"])
    gehoert = sprache.erkenne(roh, SR)
    zeiten, quote = sprache.lege_an(k["woerter"], gehoert)
    # Alles vor dem ersten und nach dem letzten Skriptwort fällt weg (Testsatz, Atmer, Rest)
    still = _stille(roh)
    anf = max([b for a, b in still if b <= zeiten[0][0] + 0.15] + [0.0])
    anf = max(0.0, max(anf, zeiten[0][0] - 0.25) - 0.03)
    end = min([a for a, b in still if a >= zeiten[-1][1] - 0.05] + [len(roh) / SR])
    x = roh[int(anf * SR):int(min(len(roh) / SR, end + 0.12) * SR)].copy()
    zeiten = [(max(0, a - anf), max(0.05, b - anf)) for a, b in zeiten]
    vorher = [g[0] for g in gehoert if g[2] < anf]
    x, karte = _anwenden(x, _schnittliste(x, k["woerter"], zeiten))

    def neu(t):
        return t + next((v for p, v in reversed(karte) if t >= p - 0.02), 0.0)
    x = filtere(x, "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,"
                   "loudnorm=I=-16:TP=-2:LRA=7," + tempo_filter())
    # Endgültige Zeiten direkt am fertigen Ton messen, dann sitzt jeder Untertitel
    zeiten2, quote2 = sprache.lege_an(k["woerter"], sprache.erkenne(x, SR))
    if quote2 < quote - 0.05:
        zeiten2 = [(neu(a) / marke.TEMPO, neu(b) / marke.TEMPO) for a, b in zeiten]
    # Wortanfänge an echte Einsätze nach Stille anpassen (die Erkennung rastert in 0,08 s)
    for a, b in _stille(x):
        for i, (s, e) in enumerate(zeiten2):
            if a - 0.05 < s < b or abs(s - b) < 0.09:
                zeiten2[i] = (b, max(e, b + 0.05))
                break
    zeiten2 = [(s, max(e, s + 0.05)) for s, e in zeiten2]
    for i in range(1, len(zeiten2)):
        if zeiten2[i][0] <= zeiten2[i - 1][0]:
            zeiten2[i] = (zeiten2[i - 1][0] + 0.04, max(zeiten2[i][1], zeiten2[i - 1][0] + 0.09))
    return x, zeiten2, dict(treffer=max(quote, quote2), weggeschnitten=" ".join(vorher), rohlaenge=len(roh) / SR)


def _db(d):
    return 10 ** (d / 20)


def mische(k, st, dauer, effekte, ziel):
    """effekte: [(zeit, name, lautstärke-faktor)]. Schreibt die fertige Tonspur."""
    rng = np.random.default_rng(int(k["akte"]) if str(k["akte"]).isdigit() else 7)
    n = int(dauer * SR)
    t = k["ton"]
    s = np.zeros(n, np.float64)
    s[:min(n, len(st))] = st[:n]
    if t["musik"]:
        pfad = k["ordner"] / t["musik"]
        if not pfad.exists():
            raise SystemExit(f"Musikdatei fehlt: {t['musik']}")
        m = lies(pfad, 2)[int(t["musik_start"] * SR):]
        m = np.tile(m, (n // max(1, len(m)) + 1, 1))[:n].astype(np.float64)
    else:
        m = klang.bett(dauer, t["bpm"], t["beat"], rng)[:n]
    m *= _db(t["musik_db"]) / (np.sqrt((m ** 2).mean()) + 1e-9)
    a = klang.atmo(t["atmo"], dauer, rng)[:n]
    a *= _db(t["atmo_db"]) / (np.sqrt((a ** 2).mean()) + 1e-9)
    # Musik weicht der Stimme aus
    h = np.sqrt(uniform_filter1d(s ** 2, int(0.12 * SR)) + 1e-12)
    duck = 1 - 0.55 * np.clip(h / (np.percentile(h, 90) + 1e-9), 0, 1)
    bett = (m + a) * uniform_filter1d(duck, int(0.08 * SR))[:, None]
    fx = np.zeros((n, 2))
    for zeit, name, g in effekte:
        kl = klang.effekt(name, rng) * _db(t["sfx_db"]) * g
        i = max(0, int(zeit * SR))
        e = min(n, i + len(kl))
        if i < n:
            fx[i:e] += kl[:e - i, None]
    aus = s[:, None] + bett + fx
    blende = int(0.35 * SR)
    aus[-blende:] *= np.linspace(1, 0, blende)[:, None]
    # Zweistufige Lautheitsanpassung: messen, dann linear anpassen und Spitzen begrenzen
    r = subprocess.run([marke.ffmpeg(), "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
                        "loudnorm=print_format=json", "-f", "null", "-"],
                       input=aus.astype(np.float32).tobytes(), capture_output=True)
    text = r.stderr.decode()
    lufs = float(json.loads(text[text.rindex("{"):text.rindex("}") + 1])["input_i"])
    aus *= _db(marke.LAUTHEIT - lufs)
    aus = filtere(aus, f"aresample=192000,alimiter=limit={_db(marke.SPITZE - 0.5):.4f}:attack=3:release=60:level=0,aresample={SR}")
    subprocess.run([marke.ffmpeg(), "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s16le", str(ziel)], input=aus.astype(np.float32).tobytes(), check=True)
    aktiv = h > np.percentile(h, 60) * 0.3
    pegel = lambda y: 20 * np.log10(np.sqrt((y[aktiv] ** 2).mean()) + 1e-9)
    return dict(abstand_db=float(pegel(s) - pegel((bett + fx).mean(1))))
