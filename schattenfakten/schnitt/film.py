"""Zeichnet jedes Einzelbild des Videos. Alles hängt nur von der Zeit ab, dadurch ist es parallel berechenbar."""
import cv2
import numpy as np

from . import grafik as g
from . import marke
from .marke import B, FPS, H

KAMERAS = ["rein", "links", "raus", "rechts", "hoch", "rein", "runter"]
FOKUS = [(.5, .44), (.4, .32), (.6, .52), (.5, .64), (.36, .5)]
MUSTER = ["ringe", "streifen", "linien", "geist"]
SCHUSS = (4, 7)   # Bildausschnitte dauern 4 bis 7 Schläge


def weich(p):
    p = np.clip(p, 0, 1)
    return p * p * (3 - 2 * p)


def aus(p):
    return 1 - (1 - np.clip(p, 0, 1)) ** 3


class Film:
    def __init__(self, k, zeiten, dauer):
        self.k, self.zeiten, self.dauer = k, zeiten, dauer
        self.bilder_n = int(round(dauer * FPS))
        self.beat = 60 / k["ton"]["bpm"]
        self.takt_start = float(k["ton"]["takt_start"])
        self.luts = {n: g.lut(n) for n in marke.THEMEN}
        self.schlaege = [zeiten[i][0] for i, w in enumerate(k["woerter"]) if w["schlag"]]
        self.pausen = [(zeiten[i - 1][1], zeiten[i][0] - 0.05) for i, w in enumerate(k["woerter"])
                       if i and w["pause"] and w["pause"] >= marke.SPANNUNGSPAUSE and zeiten[i][0] - zeiten[i - 1][1] > 0.3]
        self.quellen = {}
        self._baue_szenen()
        self._baue_untertitel()
        y, x = np.mgrid[0:H, 0:B].astype(np.float32)
        self.gx, self.gy = x - B / 2, y - H / 2
        # Tiefe für den Parallax-Effekt: unten und in der Mitte näher
        self.tiefe = 0.55 * (y / H) + 0.45 * np.exp(-((x - B / 2) / (B * .33)) ** 2 - ((y - H * .5) / (H * .33)) ** 2)
        r = np.random.default_rng(4)
        self.staub = r.random((70, 5))
        self.regen = r.random((170, 4))
        self.funken = r.random((46, 5))

    # ---------- Beat ----------
    def _schlag(self, nr):
        """Zeitpunkt eines Schlags in Sekunden."""
        return self.takt_start + nr * self.beat

    def _nr(self, t, auf=False):
        """Nummer des nächstgelegenen Schlags, mit auf=True des nächsten ab t."""
        q = (t - self.takt_start) / self.beat
        return int(np.ceil(q - 1e-6)) if auf else int(round(q))

    def _schnitt(self, wort_t, davor):
        """Schnitt auf den Schlag, der am besten zum Wort passt: lieber etwas früher als später."""
        nr = self._nr(wort_t)
        for q in sorted((nr - 1, nr, nr + 1), key=lambda q: abs(self._schlag(q) - wort_t)):
            t = self._schlag(q)
            if wort_t - 0.31 <= t <= wort_t + 0.11 and t > davor + 0.35:
                return self._raster(t)
        return self._raster(max(0, wort_t - 0.05))

    def _phase(self, t):
        """(Nummer des Schlags, Anteil bis zum nächsten). Rastet auf ganze Bilder ein, damit jeder Schlag gleich stark ist."""
        nr = int(np.floor(self._takt(t)))
        return nr, max(0.0, (t * FPS - round(self._schlag(nr) * FPS)) / (self.beat * FPS))

    def _herz(self, t):
        """Herzschlag im Takt: starker Schlag auf dem Beat, kleiner Nachschlag. 0 = Ruhe, 1 = voll."""
        nr, x = self._phase(t)
        kraft = 1.0 if nr % 4 == 0 else 0.88 if nr % 2 == 0 else 0.76   # die Eins im Takt am stärksten
        return kraft * float(min(1.0, np.exp(-4.4 * x) + (0.42 * np.exp(-6 * (x - 0.4)) if x >= 0.4 else 0)))

    def _ruck(self, t):
        """Zeit in Schlägen, die auf jedem Beat vorspringt und dann ausläuft. Für Kamera und Muster."""
        nr, x = self._phase(t)
        return nr + 0.35 * x + 0.65 * float(aus(1.5 * x))

    # ---------- Zeitplan ----------
    def _raster(self, t):
        return round(t * FPS) / FPS

    def _baue_szenen(self):
        sz, w, z = self.k["szenen"], self.k["woerter"], self.zeiten
        n_ue = 0
        for i, s in enumerate(sz):
            s["nr"] = i
            s["von"] = 0.0 if i == 0 else self._schnitt(z[s["wort"]][0], sz[i - 1]["von"])
        for i, s in enumerate(sz):
            s["bis"] = sz[i + 1]["von"] if i + 1 < len(sz) else self.dauer
            s["letztes_wort"] = (sz[i + 1]["wort"] if i + 1 < len(sz) else len(w)) - 1
            if i == 0:
                s["uebergang"] = "schnitt"
            elif not s.get("uebergang"):
                s["uebergang"] = marke.UEBERGAENGE[n_ue % len(marke.UEBERGAENGE)]
                n_ue += 1
            # Lange Bildszenen in mehrere Ausschnitte teilen, Schnitt auf Satzanfang oder Schlüsselwort
            s["schuesse"] = [s["von"]]
            if s["typ"] == "bild":
                kand = [z[j][0] - 0.03 for j in range(s["wort"] + 1, s["letztes_wort"] + 1)
                        if w[j]["rot"] or w[j]["absatz"] or w[j - 1]["text"][-1] in ".!?:,"]
                alle = [z[j][0] - 0.03 for j in range(s["wort"] + 1, s["letztes_wort"] + 1)]
                while s["bis"] - s["schuesse"][-1] > (SCHUSS[1] + 0.3) * self.beat:
                    # immer genau auf einen Schlag, am liebsten auf den, der einem Satzanfang oder Schlüsselwort am nächsten ist
                    k0 = self._nr(s["schuesse"][-1])
                    wahl = [self._schlag(k0 + j) for j in range(SCHUSS[0], SCHUSS[1] + 1)]
                    wahl = [t for t in wahl if s["bis"] - t > 2.5 * self.beat] or wahl[:1]
                    weit = lambda t, l: min((abs(t - q) for q in l), default=9)
                    s["schuesse"].append(self._raster(min(wahl, key=lambda t: (weit(t, kand) > 0.17, weit(t, alle) if weit(t, kand) > 0.17 else weit(t, kand)))))
            s["text_t"] = s["von"] if s.get("text_ab_wort") is None else z[s["text_ab_wort"]][0] - 0.03
            s["stempel_t"] = self._schlag(self._nr(s["von"] + 0.25, auf=True))  # der Stempel landet auf dem Schlag
            s["teaser_t"] = s["von"] + 0.9 if s.get("teaser_ab_wort") is None else z[s["teaser_ab_wort"]][0] - 0.05

    def _baue_untertitel(self):
        w, gr = self.k["woerter"], []
        for i, x in enumerate(w):
            neu = not gr or x["absatz"] or x["pause"] or w[i - 1]["text"][-1] in ".!?:"
            if not neu:
                l = sum(len(w[j]["text"]) + 1 for j in gr[-1]) + len(x["text"])
                neu = len(gr[-1]) >= 4 or l > 24 or (w[i - 1]["text"][-1] in ",;–" and len(gr[-1]) >= 2)
            gr.append([i]) if neu else gr[-1].append(i)
        # einzelne Restwörter anhängen, außer sie stehen als eigener Satz oder nach einer Pause
        fertig = []
        for q in gr:
            erst = w[q[0]]
            if (len(q) == 1 and fertig and len(fertig[-1]) < 5 and not erst["pause"] and not erst["absatz"]
                    and w[q[0] - 1]["text"][-1] not in ".!?:"):
                fertig[-1] += q
            else:
                fertig.append(q)
        self.untertitel = []
        schnitt = {s["wort"]: s["von"] for i, s in enumerate(self.k["szenen"]) if i == 0 or abs(s["von"] - self.zeiten[s["wort"]][0]) < 0.1}
        for n, q in enumerate(fertig):
            # Untertitel wechselt im selben Bild wie der Schnitt
            a = schnitt.get(q[0], self.zeiten[q[0]][0])
            e = self.zeiten[q[-1]][1] + 0.35
            if n + 1 < len(fertig):
                nx = schnitt.get(fertig[n + 1][0], self.zeiten[fertig[n + 1][0]][0])
                e = nx if nx - e < 0.25 else e
            txt = [("*" if w[j]["rot"] else "") + w[j]["text"].upper() for j in q]
            laenge = [len(t) for t in txt]
            zl = (" ".join(txt),)
            if sum(laenge) + len(q) - 1 > 15 and len(q) > 1:
                s = min(range(1, len(q)), key=lambda c: abs(sum(laenge[:c]) - sum(laenge[c:])))
                zl = (" ".join(txt[:s]), " ".join(txt[s:]))
            self.untertitel.append(dict(von=a, bis=e, woerter=q, zeilen=zl))

    def ereignisse(self):
        """Soundeffekte passend zum Bild: [(Zeit, Name, Faktor)]"""
        aus = [(self.k["szenen"][0]["stempel_t"] - 0.01, "stempel", 1.0)]
        for s in self.k["szenen"]:
            u = s["uebergang"]
            if u in ("whip", "zoom", "blende"):
                aus.append((s["von"] - 0.2, u, 0.55))
            elif u != "schnitt":
                aus.append((s["von"], u, 0.5 if u == "glitch" else 0.8))
            for t in s["schuesse"][1:]:
                aus.append((t, "punch", 0.4))
            if s["typ"] == "zahl":
                aus += [(s["text_t"] + i * self.beat / 6, "tick", 0.35) for i in range(12)]
            if s["typ"] == "ende":
                aus.append((s["stempel_t"] - 0.01, "stempel", 1.25))
        aus += [(t, "punch", 0.9) for t in self.schlaege]
        for a, b in self.pausen:
            h = self._schlag(self._nr(a + 0.02, auf=True))
            aus += [(h if h < b - 0.3 else a + 0.06, "herz", 1.0), (b - 0.45, "sog", 0.5), (b, "wucht", 1.0)]
        return sorted(aus)

    # ---------- Farbe ----------
    def _takt(self, t):
        """Zeit in Schlägen des Songs; ganze Zahlen liegen genau auf dem Beat."""
        return (t + 0.5 / FPS - self.takt_start) / self.beat + 1e-6

    def _thema(self, s, t):
        if any(a - 0.6 / FPS <= t < a + self.beat * 2 - 0.02 for a in self.schlaege) and s["typ"] != "ende":
            return "signal"
        if s.get("thema"):
            return s["thema"]
        if s["typ"] == "ende":
            return "tiefe"
        l = self.k["farbe"]["themen"]
        return l[int(np.floor(self._takt(t) / self.k["farbe"]["wechsel_beats"])) % len(l)]

    def _tabelle(self, s, t):
        # kurzer weicher Wechsel über 3 Bilder statt hartem Flackern
        jetzt = self._thema(s, t)
        return jetzt, sum(self.luts[self._thema(s, max(s["von"], t - i / FPS))] for i in range(3)) / 3

    # ---------- Bilder ----------
    def _quelle(self, pfad):
        if pfad not in self.quellen:
            b = cv2.imdecode(np.fromfile(str(self.k["ordner"] / pfad), np.uint8), cv2.IMREAD_UNCHANGED)
            if b is None:
                raise SystemExit(f"Bild kann nicht gelesen werden: {pfad}")
            if b.ndim == 2:
                b = cv2.cvtColor(b, cv2.COLOR_GRAY2BGR)
            a = b[:, :, 3] if b.shape[2] == 4 else None
            b = b[:, :, :3]
            # Kontrast vereinheitlichen, damit Bilder aus verschiedenen Quellen zusammenpassen
            grau = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
            lo, hi = np.percentile(grau[a > 40] if a is not None else grau, (1, 99.3))
            b = np.clip((b.astype(np.float32) - lo) * (238 / max(40, hi - lo)) + 4, 0, 255).astype(np.uint8)
            self.quellen[pfad] = (b, a)
        return self.quellen[pfad]

    def _bild(self, s, t, tab):
        q, _ = self._quelle(s["bild"])
        n = max(i for i, a in enumerate(s["schuesse"]) if t >= a - 1e-6)
        a = s["schuesse"][n]
        e = s["schuesse"][n + 1] if n + 1 < len(s["schuesse"]) else s["bis"]
        p = (t - a) / max(0.3, e - a)
        fok = s.get("fokus") or FOKUS
        fx, fy = fok[n % len(fok)]
        kam = s.get("kamera") if n == 0 and s.get("kamera") else KAMERAS[(s["nr"] * 2 + n) % len(KAMERAS)]
        z = [1.12, 1.42, 1.24, 1.55][n % 4] * float(s.get("zoom", 1))
        # Kamerafahrt schiebt auf jedem Schlag nach
        ra, re = self._ruck(a), self._ruck(e)
        weg = 0.4 * p + 0.6 * float(np.clip((self._ruck(t) - ra) / max(0.5, re - ra), 0, 1.2))
        herz = self._herz(t)
        dx = dy = 0.0
        if kam == "rein":
            z *= 1 + 0.15 * weg
        elif kam == "raus":
            z *= 1.17 - 0.15 * weg
        else:
            r = (weg - .5) * 0.13
            dx = {"links": -r, "rechts": r}.get(kam, 0) * B
            dy = {"hoch": -r, "runter": r}.get(kam, 0) * H * .8
            z *= 1.05 + 0.03 * weg
        if t < 0.6 and s["nr"] == 0:
            z *= 1 + 0.16 * (1 - aus(t / 0.6))  # sofort Bewegung ab dem ersten Bild
        if n and t - a < 0.2:
            z *= 1 + 0.09 * (1 - aus((t - a) / 0.2))  # Punch-in bei jedem neuen Ausschnitt
        z *= 1 + marke.HERZ_BILD * herz
        dx += 5 * np.sin(t * 1.7) + 3 * np.sin(t * 3.1 + 1)
        dy += 5 * np.sin(t * 1.3 + 2) + 3 * np.sin(t * 2.7)
        hh, ww = q.shape[:2]
        s0 = max(B / ww, H / hh)          # so wird das Bild formatfüllend
        hx, hy = B / 2 / z / s0, H / 2 / z / s0
        cx = np.clip(fx * ww + dx / s0 / z, hx, ww - hx)
        cy = np.clip(fy * hh + dy / s0 / z, hy, hh - hy)
        f = (1 / (s0 * z)) * (1 - 0.05 * self.tiefe * (0.3 + weg))
        mx, my = (cx + self.gx * f).astype(np.float32), (cy + self.gy * f).astype(np.float32)
        b = cv2.remap(q, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        b = cv2.convertScaleAbs(b, alpha=0.97 + marke.HERZ_LICHT * herz)
        d = g.faerbe(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), tab)
        eigen = float(s.get("farbe", 0.18))
        return cv2.addWeighted(d, 1 - eigen, b, eigen, 0) if eigen else d

    def _karte(self, s, t, tab, dunkler=1.0):
        gr = g.karte_grund()
        beat = int(np.floor(self._takt(t)))
        geist = g.geistertext(s["text"].upper()) if s.get("text") else None
        art = MUSTER[(beat + s["nr"]) % (4 if geist is not None else 3)]
        m = g.muster(art, (self._ruck(t) - self._ruck(s["von"])) * self.beat * 1.3, geist)
        hell = (0.90 + 0.20 * self._herz(t)) * dunkler
        gr = cv2.multiply(gr, cv2.addWeighted(m, -0.42, m, 0, 255), scale=hell / 255)
        return g.faerbe(gr, tab)

    def _figur(self, f, s, t, tab):
        """Freigestelltes Bild (PNG mit transparentem Hintergrund) auf der Farbkarte."""
        q, a = self._quelle(s["bild"])
        p = (t - s["von"]) / (s["bis"] - s["von"])
        gr = g.faerbe(cv2.cvtColor(q, cv2.COLOR_BGR2GRAY), tab)
        a = a if a is not None else np.full(q.shape[:2], 255, np.uint8)
        hh, ww = a.shape
        oben = 430
        if s.get("text"):  # Platz für die Schrift über der Figur
            oben = 285 + self._figurtext(s, (0, 0, 0), marke.ROT)[1].shape[0] + (75 if s.get("zusatz") else 20)
        sk = max(0.4, (H + 30 - oben) / hh) * (1 + 0.07 * p + 0.032 * self._herz(t))
        seite = {"links": -1, "rechts": 1}.get(s.get("seite"), 0)
        x = B / 2 + seite * 150 + (p - .5) * 46
        y = H + 30 - hh * sk / 2 + 0.06 * hh * sk * p
        schatten = (np.zeros_like(gr), cv2.resize(cv2.GaussianBlur(cv2.resize(a, None, fx=.25, fy=.25), (0, 0), 9), (ww, hh)))
        g.lege(f, schatten, x + 26 - p * 30, y + 14, 0.65, sk * 1.03)
        g.lege(f, (gr, a), x, y, 1, sk)

    # ---------- Wetter und Oberfläche ----------
    def _wetter(self, f, s, t):
        w = s["wetter"]
        if "nebel" in w:
            n = g.nebel_textur()
            dichte = 1.0 if s["typ"] == "bild" else 0.35
            for v, st, ver in ((26, 0.20, 0), (-41, 0.13, 700)):
                x = int(t * v + ver) % B
                q = n[:, x:x + B] if v > 0 else n[::-1, x:x + B]
                st *= dichte
                f = cv2.addWeighted(f, 1, cv2.merge([q, cv2.convertScaleAbs(q, alpha=.93), cv2.convertScaleAbs(q, alpha=.86)]), st, 0)
        if not {"staub", "regen", "funken"} & set(w):
            return f
        kl = np.zeros((H // 2, B // 2, 3), np.uint8)
        if "staub" in w:
            for x, y, v, gr, ph in self.staub:
                px = (x * B + 60 * np.sin(t * (.3 + v * .5) + ph * 6)) / 2
                py = ((y * H - t * (18 + 46 * v)) % H) / 2
                hell = int(60 + 120 * (0.5 + 0.5 * np.sin(t * (1 + 2 * v) + ph * 9)))
                cv2.circle(kl, (int(px * 8), int(py * 8)), int((0.8 + 2.2 * gr) * 8), (hell, int(hell * .95), int(hell * .86)), -1, cv2.LINE_AA, 3)
        if "regen" in w:
            for x, y, v, l in self.regen:
                py = ((y * H + t * (2300 + 1300 * v)) % (H + 300) - 150) / 2
                px = (x * (B + 300) - py * .16) / 1.7
                h = int(50 + 70 * v)
                cv2.line(kl, (int(px), int(py)), (int(px - 5 - 7 * l), int(py + 34 + 52 * l)), (h, int(h * .92), int(h * .8)), 1, cv2.LINE_AA)
        if "funken" in w:
            for x, y, v, l, ph in self.funken:
                leb = (t * (.35 + .5 * v) + ph) % 1
                px = (x * B + 90 * np.sin(leb * 5 + ph * 9)) / 2
                py = (H * (1.02 - leb * (.45 + .5 * l))) / 2
                h = (1 - leb) ** 1.4
                cv2.circle(kl, (int(px * 8), int(py * 8)), int((.8 + 1.6 * l) * 8), (int(40 * h), int(80 * h), int(255 * h)), -1, cv2.LINE_AA, 3)
        kl = cv2.convertScaleAbs(cv2.GaussianBlur(kl, (0, 0), 1.1), alpha=0.9 + 0.7 * self._herz(t))
        return cv2.add(f, cv2.resize(kl, (B, H), interpolation=cv2.INTER_LINEAR))

    def _oberflaeche(self, f, s, t, n):
        f = cv2.multiply(f, g.vignette(), scale=1 / 255)
        if "flackern" in s["wetter"]:
            v = np.sin(t * 23) * np.sin(t * 7.7 + 1) * np.sin(t * 3.1)
            f = cv2.convertScaleAbs(f, alpha=float(0.93 + 0.16 * v - (0.3 if (t * 1.9) % 1 < 0.05 else 0)))
        return cv2.addWeighted(f, 1, g.korn()[(n * 5) % 9], 0.22, -0.22 * 128)

    # ---------- Übergänge ----------
    @staticmethod
    def _glitch(f, st, n):
        r = np.random.default_rng(n * 7 + 1)
        y = 0
        o = f.copy()
        while y < H:
            h = int(r.integers(24, 190))
            if r.random() < 0.3 + 0.6 * st:
                o[y:y + h] = np.roll(f[y:y + h], int(r.normal(0, 130 * st)), axis=1)
            y += h
        v = int(26 * st)
        if v:
            o[:, :, 2] = np.roll(o[:, :, 2], v, 1)
            o[:, :, 0] = np.roll(o[:, :, 0], -v, 1)
        return o

    @staticmethod
    def _schieb(f, dx, st):
        M = np.float32([[1, 0, dx], [0, 1, 0]])
        f = cv2.warpAffine(f, M, (B, H), borderMode=cv2.BORDER_REFLECT)
        return cv2.blur(f, (max(1, int(210 * st)) | 1, 1))

    @staticmethod
    def _zoom(f, z):
        aus = None
        for i in range(5):
            q = 1 + (z - 1) * (0.55 + 0.45 * i / 4)
            M = np.float32([[q, 0, B / 2 * (1 - q)], [0, q, H * .45 * (1 - q)]])
            w = cv2.warpAffine(f, M, (B, H), borderMode=cv2.BORDER_REFLECT).astype(np.float32)
            aus = w if aus is None else aus + w
        return (aus / 5).astype(np.uint8)

    def _uebergang(self, f, s, t, n):
        d = t - s["von"]
        u = s["uebergang"]
        if u == "glitch" and d < 0.23:
            f = self._glitch(f, 1 - d / 0.23, n)
        elif u == "whip" and d < 0.2:
            st = 1 - aus(d / 0.2)
            f = self._schieb(f, 620 * st, st)
        elif u == "zoom" and d < 0.2:
            f = self._zoom(f, 1 + 0.55 * (1 - aus(d / 0.2)))
        elif u == "punch" and d < 0.2:
            q = 1 + 0.2 * (1 - aus(d / 0.2))
            f = cv2.warpAffine(f, np.float32([[q, 0, B / 2 * (1 - q)], [0, q, H * .45 * (1 - q)]]), (B, H))
        elif u == "blitz" and d < 0.3:
            st = 0.72 * (1 - d / 0.3) ** 1.6
            f = cv2.addWeighted(f, 1 - st, np.full_like(f, (250, 240, 226)), st, 0)
        elif u == "blende" and d < 0.4:
            alt = self._grund(self.k["szenen"][s["nr"] - 1], t, n)
            f = cv2.addWeighted(f, float(weich(d / 0.4)), alt, float(1 - weich(d / 0.4)), 0)
        # Ausgang der alten Szene
        if s["nr"] + 1 < len(self.k["szenen"]):
            nx = self.k["szenen"][s["nr"] + 1]
            r = nx["von"] - t
            if nx["uebergang"] == "whip" and r <= 0.134:
                st = 1 - r / 0.167
                f = self._schieb(f, -560 * st * st, st * .8)
            elif nx["uebergang"] == "zoom" and r <= 0.134:
                st = 1 - r / 0.167
                f = self._zoom(f, 1 + 0.4 * st * st)
        # Erschütterung, wenn ein Stempel aufschlägt
        for ts in [s["stempel_t"]] if s["nr"] == 0 or s["typ"] == "ende" else []:
            if 0 <= t - ts < 0.25:
                a = 16 * (1 - (t - ts) / 0.25)
                f = cv2.warpAffine(f, np.float32([[1.02, 0, a * np.sin(n * 2.4) - 11], [0, 1.02, a * np.cos(n * 3.1) - 19]]), (B, H), borderMode=cv2.BORDER_REFLECT)
        return f

    # ---------- Zusammenbau ----------
    def _grund(self, s, t, n):
        thema, tab = self._tabelle(s, t)
        if s["typ"] == "bild":
            f = self._bild(s, t, tab)
        else:
            f = self._karte(s, t, tab, 0.42 if s["typ"] in ("dokument", "ende") else 1.0)
            if s["typ"] == "figur":
                self._figur(f, s, t, tab)
        f = self._wetter(f, s, t)
        self._inhalt(f, s, t, thema)
        return f

    def _inhalt(self, f, s, t, thema):
        d = t - s["von"]
        typ = s["typ"]
        tt = t - s["text_t"]
        tinte = marke.THEMEN[thema]["tinte"]
        if typ == "dokument":
            fertig = g.papier(s.get("kopf", "Akte"), s.get("zitat", "").upper(), saat=s["nr"] + 2)
            leer = g.papier(s.get("kopf", "Akte"), s.get("zitat", "").upper(), fertig=False, saat=s["nr"] + 2)
            # Zitat bleibt geschwärzt, bis die Stimme es sagt (text_ab), dann wird es aufgedeckt
            zu = g.papier(s.get("kopf", "Akte"), s.get("zitat", "").upper(), saat=s["nr"] + 2, offen=False)
            x = int(fertig[0].shape[1] * np.clip(tt / 0.2, 0, 1))
            voll = np.concatenate([fertig[0][:, :x], zu[0][:, x:]], axis=1)
            h = fertig[1].shape[0]
            y = int(h * (0.12 + 0.88 * np.clip(d / 0.9, 0, 1)))
            p = np.concatenate([voll[:y], leer[0][y:]])
            wi = -4 + 1.6 * d / max(.5, s["bis"] - s["von"])
            M = cv2.getRotationMatrix2D((320, 430), wi, 1)
            M[:, 2] += 60
            rot = cv2.warpAffine(p, M, (760, 980), flags=cv2.INTER_LINEAR)
            al = cv2.warpAffine(np.full(p.shape[:2], 255, np.uint8), M, (760, 980), flags=cv2.INTER_LINEAR)
            z = 0.90 + 0.07 * d / max(.5, s["bis"] - s["von"]) + 0.06 * (1 - aus(d / 0.25)) + 0.022 * self._herz(t)
            g.lege(f, (np.zeros_like(rot), cv2.GaussianBlur(al, (0, 0), 14)), B / 2 + 18, 742 + 26, .7, z)
            g.lege(f, (rot, al), B / 2, 742, 1, z)
        elif typ == "ende":
            p = g.papier(f"Akte {self.nummer()}", "", 640, 560, saat=9)
            z = 1.0 + 0.03 * d + 0.016 * self._herz(t)
            g.lege(f, (np.zeros_like(p[0]), cv2.GaussianBlur(p[1], (0, 0), 3)), B / 2 + 16, 546, .6, z)
            # Zeilen aufgehellt, damit der Stempel gut lesbar bleibt
            g.lege(f, (cv2.convertScaleAbs(p[0], alpha=.34, beta=88), p[1]), B / 2, 530, 1, z)
            ds = t - s["stempel_t"] + 0.13
            if ds > 0:
                q = 1 + 0.9 * (1 - aus(ds / 0.13)) + (0.03 * self._herz(t) if ds > 0.4 else 0)
                g.lege(f, g.stempel("AKTE GESCHLOSSEN", 86, marke.ROT, 8, f"NR. {self.nummer()}"), B / 2, 535, min(1, ds / .07), z * q)
            tz = t - s["teaser_t"]
            if s.get("teaser") and tz > 0:
                g.lege(f, g.text(("NÄCHSTE AKTE:",), 52, marke.ROT, pfad=marke.SCHRIFT_AKTE, rand=6), B / 2, 882, min(1, tz / .12))
                self._schriftzug(f, g.text(g.zeilen(s["teaser"].upper(), 18), 118, marke.WEISS, rand=9, breite=800), B / 2, 1064, tz, t)
        elif typ == "zahl" and tt >= 0:
            v = int(float(s["zahl"]) * aus(tt / (2 * self.beat)))  # hochzählen dauert zwei Schläge
            txt = str(v) if s["zahl"] < 10000 and s.get("einheit", "").lower() in ("jahr", "jahre", "") else f"{v:,}".replace(",", ".")
            self._schriftzug(f, g.text((txt,), 340, tinte, breite=860), B / 2, 760, tt, t, welle=True)
            if s.get("einheit"):
                g.lege(f, g.text((s["einheit"].upper(),), 120, tinte, breite=860), B / 2, 960, min(1, tt / .15), 1 + 0.04 * self._herz(t))
            self._zusatz(f, s, tinte, 1060, tt)
        elif s.get("text") and tt >= 0:
            zl = g.zeilen(s["text"].upper(), 12 if typ != "bild" else 14)
            if typ == "wort":
                e = g.text(zl, min(380, 600 // len(zl)), tinte, rot=tinte if thema == "signal" else marke.ROT, breite=880)
                y = 760
            elif typ == "figur":
                e = self._figurtext(s, tinte, tinte if thema == "signal" else marke.ROT)
                y = 285 + e[1].shape[0] / 2
            else:
                e = g.text(zl, 178, marke.WEISS, rand=10, breite=880)
                y = 800
            self._schriftzug(f, e, B / 2, y, tt, t, erstes=s["nr"] == 0, welle=typ != "bild")
            self._zusatz(f, s, tinte if typ != "bild" else marke.WEISS, y + e[1].shape[0] / 2 + 34, tt, typ == "bild")

    @staticmethod
    def _figurtext(s, tinte, rot):
        zl = g.zeilen(s["text"].upper(), 14)
        return g.text(zl, 210 if len(zl) == 1 else 165, tinte, rot=rot, breite=860)

    def _zusatz(self, f, s, farbe, y, tt, rand=False):
        if s.get("zusatz"):
            g.lege(f, g.text((s["zusatz"],), 40, farbe, pfad=marke.SCHRIFT_KLEIN, rand=5 if rand else 0, breite=820), B / 2, y, min(1, max(0, tt - .1) / .15))

    def _herzschrift(self, e, t, staerke):
        """Die Buchstaben schlagen wie ein Herz: Auf dem Beat bläht sich die Schrift auf, in der Mitte am stärksten."""
        c, a = e
        h, w = a.shape
        p = int(h * marke.HERZ_BUCHSTABE * 0.5) + 3
        u = np.linspace(-1, 1, w, dtype=np.float32)
        s = 1 + marke.HERZ_BUCHSTABE * staerke * self._herz(t) * (0.35 + 0.65 * np.cos(u * np.pi / 2))
        y = ((np.arange(h + 2 * p, dtype=np.float32)[:, None] - p - h / 2) / s[None, :] + h / 2).astype(np.float32)
        x = np.broadcast_to(np.arange(w, dtype=np.float32), y.shape).copy()
        return (cv2.remap(c, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE),
                cv2.remap(a, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT))

    def _schriftzug(self, f, e, x, y, tt, t, erstes=False, welle=False):
        """Schrift erscheint mit kurzem Glitch, wächst langsam weiter und pumpt auf jedem Beat.
        welle: auf jedem zweiten Schlag löst sich zusätzlich ein Echo der Schrift wie eine Druckwelle."""
        da = float(np.clip((tt - 0.1) / 0.2, 0, 1))
        z = 0.985 + 0.022 * tt + marke.HERZ_SCHRIFT * da * self._herz(t) + 0.13 * (1 - aus(tt / 0.17))
        if tt < 0.17 and not erstes:
            r = np.random.default_rng(int(tt * 97))
            c, a = e[0].copy(), e[1].copy()
            for q in range(0, a.shape[0], 34):
                v = int(r.normal(0, 60) * (1 - tt / 0.17))
                a[q:q + 34], c[q:q + 34] = np.roll(a[q:q + 34], v, 1), np.roll(c[q:q + 34], v, 1)
            e = (c, a)
        else:
            e = self._herzschrift(e, t, da)
        nr, ph = self._phase(t)
        if welle and tt > 0.17 and nr % 2 == 0:
            g.lege(f, e, x, y, 0.30 * (1 - min(1, ph)) ** 1.5, z * (1 + 0.24 * float(aus(ph))))
        g.lege(f, e, x, y, 1, z)

    def nummer(self):
        a = self.k["akte"]
        return f"{int(a):03d}" if str(a).isdigit() else str(a)

    def _kopf(self, f, s, t, thema):
        herz = self._herz(t)
        g.lege(f, g.ecken(), B / 2, H / 2, min(1, 0.65 + 0.5 * herz), 1 - 0.014 * herz)
        rot = (22, 4, 6) if thema == "signal" else marke.ROT
        nr = f"AKTE {self.nummer()}"
        if s["nr"] == 0:
            # Eröffnung: großer Stempel schlägt unter dem Titel ein
            ds = t - s["stempel_t"] + 0.12
            if ds >= 0:
                q = 1 + 1.0 * (1 - aus(ds / 0.12)) + (0.05 * herz if ds > 0.4 else 0)
                g.lege(f, g.stempel(nr, 92, rot, 7), B / 2 + 120, 1135, min(1, ds / .06), q)
        elif s["typ"] != "ende":
            g.lege(f, g.stempel(nr, 40, rot, 5), 178, 226, 0.92, 1 + 0.07 * herz)
        if s.get("fund"):
            ges = self.k["fund_gesamt"]
            e = g.text((f"FUND {s['fund']}" + (f"/{ges}" if ges else ""),), 64, marke.WEISS, rand=6)
            g.lege(f, e, B - 88 - e[1].shape[1] / 2, 226)

    def _untertitel(self, f, t, thema):
        for u in self.untertitel:
            if u["von"] <= t < u["bis"]:
                gesagt = sum(self.zeiten[j][0] <= t + 0.02 for j in u["woerter"])
                hell = (255, 255, 255) if thema == "signal" else (255, 52, 48)
                e = g.text(u["zeilen"], marke.UNTERTITEL_GROESSE, marke.WEISS, rot=hell, rand=11,
                           breite=marke.UNTERTITEL_BREITE, blass=max(1, gesagt))
                z = (0.9 + 0.1 * aus((t - u["von"]) / 0.1)) * (1 - marke.HERZ_UNTERTITEL * (1 - min(1, self._herz(t))))
                if thema == "signal" and any("*" in q for q in u["zeilen"]):
                    z *= 1.04
                g.lege(f, e, B / 2, marke.UNTERTITEL_Y, 1, z)
                return

    def szene(self, t):
        return max((s for s in self.k["szenen"] if s["von"] <= t + 1e-6), key=lambda s: s["von"])

    def zeichne(self, n):
        t = n / FPS
        s = self.szene(t)
        f = self._uebergang(self._grund(s, t, n), s, t, n)
        for a, b in self.pausen:  # Spannungspause: Licht geht runter, beim Wort schlagartig wieder an
            if a <= t < b:
                f = cv2.convertScaleAbs(f, alpha=1 - (0.60 - 0.24 * self._herz(t)) * weich(min(1, (t - a) / 0.3)))
        f = self._oberflaeche(f, s, t, n)
        thema = self._thema(s, t)
        self._kopf(f, s, t, thema)
        self._untertitel(f, t, thema)
        return f
