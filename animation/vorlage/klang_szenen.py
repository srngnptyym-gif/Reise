# Geräusche (G) und Musik (M) dieses Films. sz(k)/ez(k) = Anfang/Ende der k-ten Szene, A/E(id) und WT(id, n) = Satz- und Wortzeiten, TB = Sekunden je Schlag.
# .an(klang, zeit, lautstärke, links-rechts, hall). Vorrat an Klängen und Musikbausteinen: gemeinsam/klang.py
# ---------- Geräusche ----------
for k in range(6): G.an(tritt(.8), .06 + k * .42, .6, (-1) ** k * .25, .3)
G.an(boom(1.1), .02, .8, 0, .3); G.an(schnarchen(1.2), sz(2) + .2, .3, .5)
G.an(ansteig(1.0), sz(3) - 1.0, .55, 0, .2); G.an(boom(1.2), sz(3), .9, 0, .3); [G.an(holz(.9 + k * .1), sz(3) + .1 + k * TB / 4, .72, 0, .25) for k in range(4)]        # Titelkarte: ein Wort je Sechzehntel
n = len(SZ); w = WT("akte", 1) + .13; G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .6, 0, .4)        # Stempel am Schluss
e = WT("akte", 1) + .75; G.an(knarren(.35, .7), e + .1, .5, 0, .2); G.an(pling(2637, 1.2), e + .95, .7, .3, .5)
# ---------- Musik: Techno. Tempo steht in pausen.json ("bpm"), GRUND ist der Grundton (38 = D, 40 = E, 33 = A) ----------
GRUND = 38; L = [(0, 74, 2), (3, 77, 2), (6, 81, 3), (10, 79, 2), (13, 77, 2), (16, 74, 2), (19, 76, 2), (22, 77, 3), (26, 73, 2), (29, 74, 3)]        # Melodie dieses Films: (Sechzehntel, Ton, Länge); jeder Film bekommt eine eigene
techno(0, sz(3) - TB, .85, saeure=.5); anlauf(sz(3) - TB, sz(3), .8); einsatz(sz(3))        # ab dem ersten Bild, Luft holen, Titelkarte
techno(sz(3), sz(n) - TB, .85, stab=.7)        # in Abschnitte teilen, jeder Teil der Geschichte klingt anders:
# melodie(sz(4), sz(6), L, 32, .75)                                          Melodie über dem Groove
# techno(a, b, .9, kick_=0, groll=0, klatsch=0)                              Bruch: nur Becken und Bass, danach anlauf() und wieder voll
# techno(a, b, .85, saeure=.9)                                               Druck, wenn es ernst wird
# still(a, b)                                                                Tod und Trauer: kein Beat, dazu in szenen.js { tanz: 0 }
M.an(flaeche([GRUND, GRUND + 7, GRUND + 12], w - sz(n), 1.2), sz(n), 1, 0, .4); einsatz(w, .7); techno(round(w / TB) * TB + TB, D - .5, .55, klatsch=.5, saeure=.5, stab=0)
