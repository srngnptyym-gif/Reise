"""Rendert ein Video: Stimme vorbereiten, Bilder parallel zeichnen, Ton mischen, zusammenfügen."""
import hashlib
import json
import multiprocessing as mp
import os
import subprocess
import time

import cv2
import numpy as np
import soundfile as sf

from . import marke, sprache, ton
from .film import Film

NACHLAUF = 0.9


def vorbereiten(k):
    """Stimme schneiden und Wortzeiten bestimmen. Wird zwischengespeichert, solange sich nichts ändert."""
    aus = k["ausgabe"]
    aus.mkdir(exist_ok=True)
    quelle = "".join(p.read_text(encoding="utf-8") for p in (marke.WURZEL / "schnitt").glob("[tsk]*.py"))
    h = hashlib.sha1(k["stimme_pfad"].read_bytes() + k["skript"].encode() + quelle.encode()
                     + repr((k["ton"]["bpm"], k["ton"]["takt_start"], ton.beat_ziele(k))).encode()).hexdigest()
    zf, wf = aus / "zeiten.json", aus / "stimme.wav"
    if zf.exists() and wf.exists():
        z = json.loads(zf.read_text(encoding="utf-8"))
        if z["hash"] == h:
            return sf.read(wf, dtype="float32")[0], [tuple(x) for x in z["zeiten"]], z["info"]
    st, zeiten, info = ton.stimme(k)
    sf.write(wf, st, ton.SR, subtype="FLOAT")
    zf.write_text(json.dumps(dict(hash=h, zeiten=zeiten, info=info, woerter=[w["text"] for w in k["woerter"]]),
                             ensure_ascii=False, indent=1), encoding="utf-8")
    return st, zeiten, info


def _teil(arg):
    k, zeiten, dauer, a, b, ziel = arg
    cv2.setNumThreads(1)
    film = Film(k, zeiten, dauer)
    p = subprocess.Popen(
        [marke.ffmpeg(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{marke.B}x{marke.H}",
         "-r", str(marke.FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "fast", "-crf", "21", "-maxrate", "12M", "-bufsize", "12M", "-threads", "1",
         "-g", "60", "-profile:v", "high", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(ziel)],
        stdin=subprocess.PIPE)
    for n in range(a, b):
        p.stdin.write(film.zeichne(n).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("FFmpeg konnte das Video nicht schreiben")
    return ziel


def dauer_von(k, st):
    return round((len(st) / ton.SR + NACHLAUF) * marke.FPS) / marke.FPS


def rendern(k, nur_ton=False):
    """nur_ton: Bilder des letzten Renderns behalten und nur die Tonspur neu mischen."""
    t0 = time.time()
    st, zeiten, info = vorbereiten(k)
    dauer = dauer_von(k, st)
    print(f"Stimme: {info['treffer']:.0%} der Wörter erkannt, Endlänge {dauer:.1f} s")
    if info["weggeschnitten"]:
        print(f"Vor dem Skript weggeschnitten: „{info['weggeschnitten']}“")
    if info["treffer"] < 0.8:
        print("ACHTUNG: Voiceover und Skript weichen stark voneinander ab. Bitte Skript prüfen.")
    if not k["testclip"]:
        lo, hi = marke.LAENGE_ZIEL
        if dauer < marke.LAENGE_MIN:
            raise SystemExit(f"Zu kurz: {dauer:.1f} s. Es fehlen etwa {int((lo - dauer) * len(zeiten) / dauer) + 1} Wörter.")
        if not lo <= dauer <= hi:
            print(f"ACHTUNG: Endlänge {dauer:.1f} s liegt außerhalb von {lo:.0f}-{hi:.0f} s.")
    film = Film(k, zeiten, dauer)
    aus = k["ausgabe"]
    mix = ton.mische(k, st, dauer, film.ereignisse(), aus / "ton.wav", film.pausen)
    ziel = aus / f"akte_{film.nummer()}.mp4"
    if nur_ton:
        if not ziel.exists():
            raise SystemExit("Es gibt noch kein Video, dessen Ton getauscht werden kann. Bitte zuerst rendern.")
        alt = ziel.replace(aus / "alt.mp4")
        subprocess.run([marke.ffmpeg(), "-v", "error", "-y", "-i", str(alt), "-i", str(aus / "ton.wav"), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", str(ziel)], check=True)
        alt.unlink()
        print(f"Ton neu gemischt in {time.time() - t0:.0f} s: {ziel}")
        return ziel, film, dict(info, **mix)
    n, kerne = film.bilder_n, max(1, os.cpu_count() or 1)
    grenzen = np.linspace(0, n, min(kerne, max(1, n // 30)) + 1).astype(int)
    k2 = {**k, "szenen": k["szenen"]}
    auftraege = [(k2, zeiten, dauer, int(a), int(b), aus / f"teil_{i:02d}.mkv")
                 for i, (a, b) in enumerate(zip(grenzen, grenzen[1:]))]
    with mp.get_context("spawn").Pool(len(auftraege)) as pool:
        teile = pool.map(_teil, auftraege)
    liste = aus / "teile.txt"
    liste.write_text("".join(f"file '{t.name}'\n" for t in teile), encoding="utf-8")
    subprocess.run([marke.ffmpeg(), "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste), "-i", str(aus / "ton.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-video_track_timescale", "15360", "-movflags", "+faststart", "-shortest", str(ziel)], check=True)
    for t in teile:
        t.unlink()
    liste.unlink()
    print(f"Fertig in {time.time() - t0:.0f} s: {ziel}")
    return ziel, film, dict(info, **mix)
