# Geräusche (G) und Musik (M) dieses Films. sz(k)/ez(k) = Anfang/Ende der k-ten Szene, A/E(id) und WT(id, n) = Satz- und Wortzeiten, TB = Sekunden je Schlag.
# .an(klang, zeit, lautstärke, links-rechts, hall). Vorrat an Klängen und Musikbausteinen: gemeinsam/klang.py
# ---------- Geräusche ----------
for k in range(6): G.an(tritt(.8), .06 + k * .42, .6, (-1) ** k * .25, .3)
G.an(boom(1.1), .02, .8, 0, .3); G.an(schnarchen(1.2), sz(2) + .2, .3, .5)
G.an(ansteig(1.0), sz(3) - 1.0, .55, 0, .2); G.an(boom(1.2), sz(3), .9, 0, .3); [G.an(holz(.9 + k * .1), sz(3) + .1 + k * TB / 4, .72, 0, .25) for k in range(4)]        # Titelkarte: ein Wort je Sechzehntel
n = len(SZ); w = WT("akte", 1) + .13; G.an(holz(2.0), w, 1.0, 0, .35); G.an(boom(1.1), w, .6, 0, .4)        # Stempel am Schluss
e = WT("akte", 1) + .75; G.an(knarren(.35, .7), e + .1, .5, 0, .2); G.an(pling(2637, 1.2), e + .95, .7, .3, .5)
# ---------- Musik: die Erkennungsmusik von Schattenfakten (gemeinsam/erkennung.py). In jedem Film dasselbe Stück, hier wird nur eingeteilt, wo welcher Teil läuft ----------
# art: "voll" (alles), "druck" (Gefahr, Flucht), "ruhig" (Beat ohne Klatschen und Bass, zum Luftholen), "trauer" (Tod und Opfer: Beat nur dumpf, dazu in szenen.js { tanz: 0 }). Lückenlos von der Titelkarte bis zur Schlussszene,
# der Beat bleibt nach dem Drop bis zum Schluss. Melodie am Anfang, Drop auf der Titelkarte und Logo nach dem Stempel kommen von selbst. Keine eigene Melodie, kein anderes Tempo, kein anderer Grundton.
erkennung(sz(3), w, [(sz(3), sz(n), "voll")])       # Beispiel: [(sz(3), sz(9), "voll"), (sz(9), sz(13), "druck"), (sz(13), sz(16), "ruhig"), (sz(16), sz(24), "voll"), (sz(24), sz(27), "trauer"), (sz(27), sz(n), "voll")]
