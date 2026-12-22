"""Wortgenaues Timing: erkennt das Voiceover lokal und legt das Skript darüber.

Angezeigt wird immer der Text aus dem Skript, nie der erkannte Text. So stimmen Rechtschreibung und Umlaute.
"""
import tarfile
import urllib.request
from difflib import SequenceMatcher

import numpy as np

from . import marke
from .konfig import norm

NAME = "sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"
URL = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{NAME}.tar.bz2"
_erkenner = None


def modell():
    ziel = marke.MODELLE / NAME
    if not (ziel / "encoder.int8.onnx").exists():
        marke.MODELLE.mkdir(parents=True, exist_ok=True)
        print("Lade Spracherkennung (einmalig, ca. 490 MB) ...")
        archiv = marke.MODELLE / "modell.tar.bz2"
        urllib.request.urlretrieve(URL, archiv)
        with tarfile.open(archiv) as t:
            t.extractall(marke.MODELLE, filter="data")
        archiv.unlink()
    return ziel


def erkenne(ton, rate):
    """Liefert [(Wort, Startzeit, Endzeit)]."""
    global _erkenner
    if _erkenner is None:
        import sherpa_onnx
        m = modell()
        _erkenner = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=str(m / "encoder.int8.onnx"), decoder=str(m / "decoder.int8.onnx"),
            joiner=str(m / "joiner.int8.onnx"), tokens=str(m / "tokens.txt"),
            model_type="nemo_transducer", num_threads=4)
    s = _erkenner.create_stream()
    s.accept_waveform(rate, np.asarray(ton, np.float32))
    _erkenner.decode_stream(s)
    aus = []
    for tok, t in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith((" ", "▁")) or not aus:
            aus.append([tok.strip(" ▁"), t, t + 0.12])
        else:
            aus[-1][0] += tok
            if norm(tok):
                aus[-1][2] = t + 0.12
    return [tuple(w) for w in aus if norm(w[0])]


def lege_an(skript, gehoert):
    """Ordnet jedem Skriptwort eine Zeit zu. Rückgabe: Zeiten [(start, ende)], Trefferquote."""
    n, m = len(skript), len(gehoert)
    a, b = [w["norm"] for w in skript], [norm(g[0]) for g in gehoert]
    luecke = 0.7
    d = np.zeros((n + 1, m + 1))
    d[:, 0] = np.arange(n + 1) * luecke
    # Text vor dem Skript (Testsatz) kostet nichts, wird also übersprungen.
    weg = np.zeros((n + 1, m + 1), int)
    weg[1:, 0], weg[0, 1:] = 1, 2
    aehn = np.array([[SequenceMatcher(None, x, y).ratio() for y in b] for x in a]) if n and m else np.zeros((n, m))
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            w = (d[i - 1, j - 1] + 1 - aehn[i - 1, j - 1], d[i - 1, j] + luecke,
                 d[i, j - 1] + (0 if i == n else luecke))
            weg[i, j] = int(np.argmin(w))
            d[i, j] = w[weg[i, j]]
    start, ende, gut = [None] * n, [None] * n, 0
    i, j = n, m
    while i > 0:
        if j > 0 and weg[i, j] == 0:
            if aehn[i - 1, j - 1] >= 0.5 or a[i - 1].isdigit():
                start[i - 1], ende[i - 1] = gehoert[j - 1][1], gehoert[j - 1][2]
                gut += 1
            i, j = i - 1, j - 1
        elif j > 0 and weg[i, j] == 2:
            j -= 1
        else:
            i -= 1
    # Nicht erkannte Wörter nach Wortlänge zwischen den Nachbarn verteilen
    i = 0
    while i < n:
        if start[i] is not None:
            i += 1
            continue
        k = i
        while k < n and start[k] is None:
            k += 1
        t0 = ende[i - 1] if i else max(0.0, (start[k] if k < n else 0) - 0.3 * (k - i))
        t1 = start[k] if k < n else (gehoert[-1][2] if gehoert else t0 + 0.3 * (k - i))
        t1 = max(t1, t0 + 0.05 * (k - i))
        l = np.cumsum([0] + [len(x) + 1 for x in a[i:k]])
        for q in range(i, k):
            start[q] = t0 + (t1 - t0) * l[q - i] / l[-1]
            ende[q] = t0 + (t1 - t0) * l[q - i + 1] / l[-1]
        i = k
    return [(float(s), float(max(e, s + 0.05))) for s, e in zip(start, ende)], gut / max(1, n)
