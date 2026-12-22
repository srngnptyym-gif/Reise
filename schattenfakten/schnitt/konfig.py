"""Liest die Konfigurationsdatei eines Videos und meldet Fehler verständlich."""
import re
from pathlib import Path

import yaml

from . import marke

TYPEN = {"bild", "figur", "wort", "zahl", "dokument", "ende"}
KAMERA = {"rein", "raus", "links", "rechts", "hoch", "runter"}
WETTER = {"nebel", "staub", "regen", "funken", "flackern"}
SZENEN_FELDER = {
    "ab", "typ", "bild", "text", "text_ab", "zusatz", "zahl", "einheit", "zitat", "kopf", "thema",
    "uebergang", "kamera", "wetter", "fokus", "zoom", "fund", "farbe", "teaser", "teaser_ab", "seite",
}


class KonfigFehler(SystemExit):
    pass


def norm(wort):
    w = wort.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        w = w.replace(a, b)
    return re.sub(r"[^a-z0-9]", "", w)


def skript_woerter(text):
    """Zerlegt das Skript. *Wort* = rot im Untertitel, **Wort** = rot + Farbschlag.
    … = kurze Pause vor dem nächsten Wort, [0.8] = Spannungspause in Sekunden (im fertigen Video)."""
    aus, pause, absatz = [], False, True
    for zeile in text.splitlines():
        zeile = zeile.split("#")[0].strip()
        if not zeile:
            continue
        absatz = True
        for roh in zeile.split():
            if roh in ("…", "..."):
                pause = 0.25
                continue
            lang = re.fullmatch(r"\[(\d+(?:[.,]\d+)?)\]", roh)
            if lang:
                pause = min(2.0, float(lang[1].replace(",", ".")))
                continue
            stark = roh.startswith("**")
            rot = roh.startswith("*")
            sauber = roh.replace("*", "")
            if not norm(sauber):
                if aus:
                    aus[-1]["text"] += " " + sauber
                continue
            aus.append(dict(text=sauber, norm=norm(sauber), rot=rot, schlag=stark, pause=pause, absatz=absatz))
            pause = absatz = False
    return aus


def finde(woerter, phrase, ab=0):
    ziel = [norm(p) for p in phrase.replace("*", "").split() if norm(p)]
    for i in range(ab, len(woerter) - len(ziel) + 1):
        if [w["norm"] for w in woerter[i:i + len(ziel)]] == ziel:
            return i
    return None


def lade(ordner):
    ordner = Path(ordner)
    datei = ordner / "video.yaml" if ordner.is_dir() else ordner
    ordner = datei.parent
    if not datei.exists():
        raise KonfigFehler(f"Keine Konfiguration gefunden: {datei}")
    k = yaml.safe_load(datei.read_text(encoding="utf-8")) or {}
    fehler = []
    for feld in ("akte", "stimme", "skript", "szenen"):
        if k.get(feld) in (None, "", []):
            fehler.append(f"Feld '{feld}' fehlt")
    if fehler:
        raise KonfigFehler("Fehler in video.yaml:\n- " + "\n- ".join(fehler))

    k["ordner"] = ordner
    k["ausgabe"] = ordner / "ausgabe"
    k["stimme_pfad"] = ordner / k["stimme"]
    k.setdefault("testclip", False)
    k.setdefault("fund_gesamt", 0)
    k["ton"] = {"bpm": marke.SONG_BPM, "beat": True, "musik": None, "musik_start": 0.0, "tiktok_song": None, "song_ende": marke.SONG_ENDE,
                "takt_start": 0.0, "atmo": "wind",
                "musik_db": -24, "atmo_db": -33, "sfx_db": -17, **(k.get("ton") or {})}
    k["farbe"] = {"wechsel_beats": 2, "themen": marke.FARBWECHSEL, **(k.get("farbe") or {})}
    k["woerter"] = skript_woerter(k["skript"])

    pos = 0
    for n, s in enumerate(k["szenen"], 1):
        name = f"Szene {n}"
        for feld in set(s) - SZENEN_FELDER:
            fehler.append(f"{name}: unbekanntes Feld '{feld}'")
        s.setdefault("typ", "bild")
        if s["typ"] not in TYPEN:
            fehler.append(f"{name}: Typ '{s['typ']}' gibt es nicht ({', '.join(sorted(TYPEN))})")
        i = finde(k["woerter"], str(s.get("ab", "")), pos) if s.get("ab") else (0 if n == 1 else None)
        if i is None:
            fehler.append(f"{name}: '{s.get('ab')}' steht nicht (oder nicht in dieser Reihenfolge) im Skript")
            i = pos
        s["wort"], pos = i, i + 1
        for feld in ("text_ab", "teaser_ab"):
            if s.get(feld):
                j = finde(k["woerter"], str(s[feld]), i)
                if j is None:
                    fehler.append(f"{name}: '{s[feld]}' ({feld}) steht nicht im Skript")
                s[feld + "_wort"] = j
        if s["typ"] in ("bild", "figur"):
            if not s.get("bild"):
                fehler.append(f"{name}: 'bild' fehlt")
            elif not (ordner / s["bild"]).exists():
                fehler.append(f"{name}: Bilddatei fehlt: {s['bild']}")
        if s.get("thema") and s["thema"] not in marke.THEMEN:
            fehler.append(f"{name}: Thema '{s['thema']}' gibt es nicht")
        if s.get("uebergang") and s["uebergang"] not in marke.UEBERGAENGE + ["schnitt"]:
            fehler.append(f"{name}: Übergang '{s['uebergang']}' gibt es nicht")
        if s.get("kamera") and s["kamera"] not in KAMERA:
            fehler.append(f"{name}: Kamera '{s['kamera']}' gibt es nicht")
        w = s.get("wetter", ["nebel", "staub"])
        s["wetter"] = [w] if isinstance(w, str) else list(w)
        for x in set(s["wetter"]) - WETTER:
            fehler.append(f"{name}: Wetter '{x}' gibt es nicht")
    if k["szenen"][0]["wort"] != 0:
        fehler.append("Szene 1 muss beim ersten Wort beginnen")
    if not k["stimme_pfad"].exists():
        fehler.append(f"Voiceover fehlt: {k['stimme']}")
    if fehler:
        raise KonfigFehler("Fehler in video.yaml:\n- " + "\n- ".join(fehler))
    return k
