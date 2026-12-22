# Geräusche (G) und Musik (M) dieses Films. sz(k)/ez(k) = Anfang/Ende der k-ten Szene, A/E(id) und WT(id, n) = Satz- und Wortzeiten.
# .an(klang, zeit, lautstärke, links-rechts, hall). Vorrat an Klängen und Musikbausteinen: gemeinsam/klang.py. Vollständiges Muster: monalisa/bau/ton.py
# ---------- Geräusche ----------
for k in range(6): G.an(tritt(.8), .06 + k * .42, .6, (-1) ** k * .25, .3)
G.an(boom(1.1), .02, .8, 0, .3); G.an(schnarchen(1.2), sz(2) + .2, .3, .5)
G.an(ansteig(1.0), sz(3) - 1.0, .55, 0, .2); G.an(boom(1.2), sz(3), .9, 0, .3); [G.an(holz(.9 + k * .1), sz(3) + .12 + k * .145, .72, 0, .25) for k in range(4)]        # Titelkarte
n = len(SZ); w = WT("akte", 1) + .13; G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .9, 0, .4)        # Stempel am Schluss
e = WT("akte", 1) + .75; G.an(knarren(.35, .7), e + .1, .5, 0, .2); G.an(pling(2637, 1.2), e + .95, .7, .3, .5)
# ---------- Musik ----------
M.f = 1.5; lauf(.08, sz(2) - .05, 143, zupf(1.0))
finster(sz(2), sz(3) - .1); M.f = 1.0; M.an(blech([33, 45, 52, 57, 60], 1.6, 1.4), sz(3), .95, 0, .4)
M.f = 1.0; M.an(blech([33, 45, 52, 57, 60], 2.2, 1.5), w, 1.0, 0, .5); M.an(flaeche([33, 45, 52, 57, 60], 3.0, 1.3), w, 1, 0, .5)
