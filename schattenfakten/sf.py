#!/usr/bin/env python3
"""SchattenFakten-Startbefehl.

  python sf.py neu 007_mein_thema     neues Video aus der Vorlage anlegen
  python sf.py pruefe-text 007        Skript zählen und Konfiguration prüfen (ohne Voiceover)
  python sf.py render 007             Video rendern und Qualitätskontrolle ausführen
  python sf.py ton 007                nur den Ton neu mischen (Bilder bleiben) und prüfen
  python sf.py cover 007              Titelbild für TikTok bauen (entsteht auch bei render)
  python sf.py standbild 007 12.5     ein Einzelbild ansehen (Sekunde 12,5)
"""
import shutil
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))


def ordner(name):
    p = Path(name)
    if p.is_dir():
        return p.resolve()
    treffer = sorted(q for q in (HIER / "videos").glob(f"{name}*") if q.is_dir())
    if len(treffer) != 1:
        raise SystemExit(f"Videoordner nicht eindeutig gefunden: {name}")
    return treffer[0]


def pruefe_text(pfad):
    import yaml
    from schnitt import konfig, marke
    k = yaml.safe_load((pfad / "video.yaml").read_text(encoding="utf-8"))
    w = konfig.skript_woerter(k["skript"])
    # Erfahrungswert der Stimme „Schattenfakten“: 2,3 Wörter pro Sekunde vor dem Beschleunigen, dazu die Pausen aus dem Skript
    s = len(w) / 2.3 / marke.TEMPO + sum(x["pause"] or 0 for x in w) + 0.9
    print(f"{len(w)} Wörter, geschätzte Endlänge {s:.0f} s (Ziel 65-75 s, das sind etwa 170-200 Wörter mit Spannungspausen)")
    pos, ok = 0, True
    for n, sz in enumerate(k["szenen"], 1):
        i = konfig.finde(w, str(sz.get("ab", "")), pos)
        if i is None:
            print(f"  Szene {n}: '{sz.get('ab')}' steht nicht in dieser Reihenfolge im Skript")
            ok = False
        else:
            pos = i + 1
        if sz.get("bild") and not (pfad / sz["bild"]).exists():
            print(f"  Szene {n}: Bild fehlt noch: {sz['bild']}")
    c = k.get("cover")
    if not c:
        print("  Der Block 'cover' für das TikTok-Titelbild fehlt noch.")
    elif not (pfad / str(c.get("bild"))).exists():
        print(f"  Cover: Bild fehlt noch: {c.get('bild')}")
    if not (pfad / k["stimme"]).exists():
        print(f"  Voiceover fehlt noch: {k['stimme']}")
    print("Szenen passen zum Skript." if ok else "Bitte die Szenen anpassen.")


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    befehl, name = sys.argv[1:3]
    if befehl == "neu":
        ziel = HIER / "videos" / name
        if ziel.exists():
            raise SystemExit(f"Gibt es schon: {ziel}")
        shutil.copytree(HIER / "vorlage", ziel)
        (ziel / "bilder").mkdir(exist_ok=True)
        print(f"Angelegt: {ziel}")
        return
    pfad = ordner(name)
    if befehl == "pruefe-text":
        pruefe_text(pfad)
        return
    if befehl == "cover":
        from schnitt import cover
        cover.baue(pfad)
        return
    from schnitt import konfig, rendern
    k = konfig.lade(pfad)
    if befehl in ("render", "ton"):
        from schnitt import cover, pruefen
        if k.get("cover"):  # zuerst, damit ein Fehler sofort auffällt
            cover.baue(pfad)
        video, film, info = rendern.rendern(k, nur_ton=befehl == "ton")
        gut = pruefen.pruefen(k, film.zeiten, info, video, film.dauer)
        print("Qualitätskontrolle bestanden." if gut else "Qualitätskontrolle NICHT bestanden.")
        print(f"Einzelbilder zum Ansehen: {k['ausgabe'] / 'pruefung'}")
        sys.exit(0 if gut else 1)
    if befehl == "standbild":
        import cv2
        from schnitt.film import Film
        st, zeiten, _ = rendern.vorbereiten(k)
        f = Film(k, zeiten, rendern.dauer_von(k, st))
        for t in sys.argv[3:]:
            z = k["ausgabe"] / f"standbild_{float(t):05.2f}.png"
            cv2.imwrite(str(z), f.zeichne(int(float(t) * 30)))
            print(z)
        return
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
