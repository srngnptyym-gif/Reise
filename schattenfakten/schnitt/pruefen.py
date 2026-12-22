"""Qualitätskontrolle: technische Messungen plus Einzelbilder zum selbst Ansehen."""
import json
import re
import subprocess

import cv2
import numpy as np

from . import marke, sprache, ton
from .film import Film
from .marke import FPS


def _ff(*a):
    r = subprocess.run([marke.ffmpeg(), "-hide_banner", *map(str, a)], capture_output=True, text=True)
    return r.stderr


def _bogen(bilder, ziel, spalten=5, breite=270):
    hoehe = breite * marke.H // marke.B
    zeilen = -(-len(bilder) // spalten)
    bogen = np.zeros((zeilen * (hoehe + 34), spalten * breite, 3), np.uint8)
    for i, (txt, b) in enumerate(bilder):
        y, x = i // spalten * (hoehe + 34), i % spalten * breite
        bogen[y + 34:y + 34 + hoehe, x:x + breite] = cv2.resize(b, (breite, hoehe), interpolation=cv2.INTER_AREA)
        cv2.putText(bogen, txt, (x + 5, y + 23), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (90, 230, 255), 1, cv2.LINE_AA)
    cv2.imwrite(str(ziel), bogen)


def pruefen(k, zeiten, info, video, dauer):
    film = Film(k, zeiten, dauer)
    aus = k["ausgabe"] / "pruefung"
    aus.mkdir(exist_ok=True)
    for alt in aus.glob("*.png"):
        alt.unlink()
    p = json.loads(subprocess.run([marke.ffmpeg("ffprobe"), "-v", "error", "-count_packets", "-show_streams", "-show_format", "-of", "json", str(video)],
                                  capture_output=True, text=True).stdout)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    a = next(s for s in p["streams"] if s["codec_type"] == "audio")
    laenge = float(p["format"]["duration"])
    punkte = []

    def pruefe(name, gut, wert):
        punkte.append((name, bool(gut), wert))
    pruefe("Format", (v["width"], v["height"], v["codec_name"], a["codec_name"]) == (marke.B, marke.H, "h264", "aac")
           and v["r_frame_rate"] == f"{FPS}/1" and v["pix_fmt"] == "yuv420p",
           f"{v['width']}x{v['height']}, {v['r_frame_rate']} fps, {v['codec_name']}/{a['codec_name']}")
    if k["testclip"]:
        pruefe("Endlänge", True, f"{laenge:.1f} s (Testclip, keine Vorgabe)")
    else:
        pruefe("Endlänge 65-75 s", marke.LAENGE_ZIEL[0] <= laenge <= marke.LAENGE_ZIEL[1] + .05, f"{laenge:.1f} s")
    pruefe("Kein Bild fehlt", int(v["nb_read_packets"]) == film.bilder_n, f"{v['nb_read_packets']} von {film.bilder_n}")
    t = _ff("-i", video, "-vf", "blackdetect=d=0.03:pic_th=0.97:pix_th=0.06,freezedetect=n=-58dB:d=0.12", "-an", "-f", "null", "-")
    schwarz = re.findall(r"black_start:([\d.]+)", t)
    starr = re.findall(r"freeze_start: ([\d.]+)", t)
    pruefe("Keine Schwarzbilder", not schwarz, ", ".join(schwarz) or "keine")
    pruefe("Keine Standbilder", not starr, ", ".join(starr) or "keine")
    t = _ff("-i", video, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-")
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", t)[-1])
    spitze = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", t)[-1])
    pruefe("Lautheit", abs(lufs - marke.LAUTHEIT) <= 1.2 and spitze <= -0.5, f"{lufs:.1f} LUFS, Spitze {spitze:.1f} dBTP")
    pruefe("Stimme im Vordergrund", info["abstand_db"] >= 9, f"{info['abstand_db']:.1f} dB über Musik und Effekten")

    # Untertitel-Versatz: fertigen Mix noch einmal erkennen und vergleichen
    mix = ton.lies(video)
    neu, quote = sprache.lege_an(k["woerter"], sprache.erkenne(mix, ton.SR))
    diff = np.array([b[0] - a[0] for a, b in zip(zeiten, neu)])
    med, p90 = float(np.median(diff)), float(np.percentile(np.abs(diff - np.median(diff)), 90))
    pruefe("Untertitel sitzen", abs(med) <= 0.12 and p90 <= 0.2, f"mittlerer Versatz {med:+.2f} s, 90 % innerhalb {p90:.2f} s")
    pruefe("Stimme im Mix verständlich", quote >= 0.85, f"{quote:.0%} der Skriptwörter wiedererkannt")
    breit = []
    from . import grafik as g
    for u in film.untertitel:
        e = g.text(u["zeilen"], marke.UNTERTITEL_GROESSE, marke.WEISS, rand=11, breite=marke.UNTERTITEL_BREITE)
        ys, xs = np.nonzero(e[1] > 30)
        unten = marke.UNTERTITEL_Y - e[1].shape[0] / 2 + ys.max()
        if xs.max() - xs.min() > marke.B - 2 * marke.RAND_RECHTS + 30 or unten > marke.H - marke.RAND_UNTEN:
            breit.append(" ".join(u["zeilen"]))
    pruefe("Untertitel im sicheren Bereich", not breit, "; ".join(breit) or "alle")
    falsch = [w["text"] for i, w in enumerate(film.k["woerter"])
              if i and w["pause"] and film.zeiten[i][0] - film.zeiten[i - 1][1] < 0.55 * w["pause"]]
    pruefe("Pausen sitzen vor dem richtigen Wort", not falsch, "fehlt vor: " + ", ".join(falsch) if falsch else "alle")
    lang = []
    for s in film.k["szenen"]:
        gr = s["schuesse"] + [s["bis"]]
        if s["typ"] in ("bild", "dokument", "figur"):
            lang += [f"{x:.1f} s" for x, y in zip(gr, gr[1:]) if y - x > 4.0 and s["typ"] != "figur"]
    pruefe("Neuer Reiz alle 2-4 s", not lang, "zu lang ab: " + ", ".join(lang) if lang else "ja")

    # Beat: Schnitte und wichtige Wörter müssen auf den Schlägen des Songs liegen
    auf = lambda t: abs(t - film._schlag(film._nr(t)))
    sch = [t for s in film.k["szenen"] for t in s["schuesse"]][1:]
    ok = [t for t in sch if auf(t) <= 0.6 / FPS]
    pruefe("Schnitte auf dem Beat", len(ok) >= 0.9 * len(sch), f"{len(ok)} von {len(sch)} bei {k['ton']['bpm']:g} BPM")
    zi = ton.beat_ziele(film.k)
    ok = [i for i in zi if auf(film.zeiten[i][0]) <= 0.06]
    pruefe("Wichtige Wörter auf dem Beat", len(ok) >= 0.7 * len(zi), f"{len(ok)} von {len(zi)}")

    # Einzelbilder aus dem fertigen Video
    c = cv2.VideoCapture(str(video))

    def hol(n):
        n = int(np.clip(n, 0, film.bilder_n - 1))
        c.set(cv2.CAP_PROP_POS_FRAMES, n)
        ok, b = c.read()
        return b if ok else np.zeros((marke.H, marke.B, 3), np.uint8)
    _bogen([(f"{n / FPS:.2f}s", hol(n)) for n in (0, 1, 2, 4, 6, 9, 14, 24, 40, 58)], aus / "1_anfang.png")
    ueb = []
    for s in film.k["szenen"][1:]:
        n = round(s["von"] * FPS)
        ueb += [(f"{(n + d) / FPS:.2f}s {s['uebergang'] if d == 0 else ''}", hol(n + d)) for d in (-2, 0, 2, 5, 12)]
    for i in range(0, len(ueb), 20):
        _bogen(ueb[i:i + 20], aus / f"2_uebergaenge_{i // 20 + 1}.png")
    mitte = []
    for u in film.untertitel:
        t = (u["von"] + u["bis"]) / 2
        mitte.append((f"{t:.1f}s", hol(round(t * FPS))))
    for i in range(0, len(mitte), 20):
        _bogen(mitte[i:i + 20], aus / f"3_text_zu_bild_{i // 20 + 1}.png")
    n = film.bilder_n
    _bogen([(f"{x / FPS:.2f}s", hol(x)) for x in np.linspace(max(0, n - 75), n - 1, 10).astype(int)], aus / "4_ende.png")
    c.release()

    gut = all(p[1] for p in punkte)
    z = [f"# Prüfbericht Akte {film.nummer()}", "", f"Gesamt: {'bestanden' if gut else 'NICHT bestanden'}", "",
         "| Prüfung | Ergebnis | Messwert |", "|---|---|---|"]
    z += [f"| {a} | {'ok' if b else 'FEHLER'} | {w} |" for a, b, w in punkte]
    z += ["", "Danach die Bögen in diesem Ordner ansehen: passt das Bild zum Text, ist nichts abgeschnitten?"]
    (aus / "bericht.md").write_text("\n".join(z) + "\n", encoding="utf-8")
    print("\n".join(f"  {'ok    ' if b else 'FEHLER'} {a}: {w}" for a, b, w in punkte))
    return gut
