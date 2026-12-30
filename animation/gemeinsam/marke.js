// ---------- Schattenfakten: was in jedem Film gleich ist ----------
const MARKE = 'SCHATTENFAKTEN';
function augen(g, x, y, s, o = {}) { // Zeichen des Kanals: zwei Augen im Dunkeln
  mit(g, x, y, s, 0, () => { rr(g, -92, -38, 184, 76, 38); form(g, '#0a0b18', 7, o.rand ?? K); g.save(); g.clip(); for (const q of [-1, 1]) auge2(g, q * 38, 0, 23, { bx: o.bx ?? 0, by: 0, lid: o.lid ?? .22, schock: 0, zu: o.zu ?? 0, haut: '#2a2140' }); g.restore(); });
}
function band(g, x, y, s = 1, o = {}) { // Namensband mit Augen
  mit(g, x, y, s, 0, () => { g.font = `800 62px ${SCHRIFT}`; g.letterSpacing = '9px'; const w = g.measureText(MARKE).width; g.letterSpacing = '0px'; rr(g, -w / 2 - 112, -48, w + 156, 96, 18); g.fillStyle = 'rgba(10,11,26,.94)'; g.fill(); g.lineWidth = 6; g.strokeStyle = F.gelb; g.stroke(); augen(g, -w / 2 - 42, 1, .56, { bx: o.bx ?? .6, rand: '#0a0b18' }); text(g, MARKE, 32, 4, 62, '#fff', { sperr: 9 }); });
}
// Aufmacher: große Zeile ab dem allerersten Bild, z. B. ['WIE DIE MONA LISA', '1911 GEKLAUT WURDE']. Rest: Sekunden, die sie stehen bleibt
function aufmacher(g, t, zeilen, o = {}) {
  const steht = o.steht ?? 2.2; if (t > steht + .25) return; const weg = ss(steht, steht + .25, t), y0 = o.y ?? 350, gr = o.gr ?? 150;
  g.save(); g.globalAlpha = 1 - weg; g.translate(0, -weg * 90);
  zeilen.forEach((z, i) => { g.font = `900 ${gr}px ${SCHRIFT}`; const s = Math.min(1, 960 / g.measureText(z).width) * (1 + .05 * Math.exp(-t * 7)); mit(g, W / 2, y0 + i * gr * .98, s, -.012, () => tanztext(g, z, 0, 0, gr, i % 2 ? F.gelb : '#fff', { fett: 900, rand: 34 })); });
  g.restore(); schild(g, o.art ?? 'WAHRE GESCHICHTE', o.zeit, 1, o.farbe ?? F.gelb);
}
// Titelkarte nach dem Einstieg: Wörter schlagen nacheinander in den Rahmen. o: zeilen ['DER', 'MONA', 'LISA', 'RAUB'], gelb [1, 2], unter, c1, c2. Dauer rund 1,1 s
const titelschlag = i => BPM ? i * 15 / BPM : .02 + i * .145;      // Einschlag des i-ten Worts, auch für den Ton
function titelkarte(g, t, o) {
  sonne(g, 540, 860, o.c1 ?? '#5a1428', o.c2 ?? '#701c34', t); glut(g, 540, 860, 900, '#ff9a5a', .35);
  mit(g, 540, 850, [2.05, 1.95], Math.exp(-t * 5) * Math.sin(t * 24) * .05, () => { rr(g, -160, -230, 320, 460, 4); fuell(g, '#241026'); leerrahmen(g); });
  const gr = o.zeilen.map((z, i) => { const m = (o.gelb ?? []).includes(i) ? 290 : z.length <= 3 ? 130 : 210; g.font = `900 ${m}px ${SCHRIFT}`; g.letterSpacing = '4px'; const b = g.measureText(z).width; g.letterSpacing = '0px'; return m * Math.min(1, 570 / b); }), k0 = Math.min(1, 790 / gr.reduce((a, b) => a + b * .86, 0)); let y = 862 - gr.reduce((a, b) => a + b * .86 * k0, 0) / 2;
  o.zeilen.forEach((z, i) => { const h = gr[i] * k0, m = y + h * .43, k = clamp((t - titelschlag(i)) / .13); y += h * .86; if (k > 0) mit(g, 540, m, lerp(2.4, 1, k), 0, () => { g.globalAlpha = k; tanztext(g, z, 0, 0, h, (o.gelb ?? []).includes(i) ? F.gelb : '#fff', { fett: 900, rand: 20, sperr: 4 }); g.globalAlpha = 1; }); });
  const q = ss(.5, .7, t); if (q > 0) { g.globalAlpha = q; text(g, o.unter ?? 'EINE WAHRE GESCHICHTE', 540, 1560, 76, '#fff', { sperr: 6, rand: 16 }); g.globalAlpha = 1; }
}
// Namensschild, das bei der Vorstellung der Hauptfigur hereinfährt; t = Sekunden seit Beginn
function namensschild(g, t, name, zeile) {
  const k = raus(t / .25); if (t <= 0) return; mit(g, lerp(1500, 540, k), 1240, 1, -.04, () => { rr(g, -600, -88, 1200, 176, 0); form(g, '#a3222e', 9); g.font = `900 108px ${SCHRIFT}`; const s = Math.min(1, 960 / g.measureText(name).width); text(g, name, 0, -22, 108 * s, '#fff', { fett: 900, sperr: 2 }); text(g, zeile, 0, 56, 50, F.gelb, { sperr: 6 }); });
}
// Schluss: Akte klappt zu, Stempel, dann schaut noch einmal jemand heraus. o: titel, id (Satz „Akte geschlossen.“), bild(g, blick, zwinkern)
function akteZu(g, t, T, o) {
  flaeche(g, '#3a2226'); for (let i = 0; i < 12; i++) linie(g, [[-20, i * 170 + 20], [W + 20, i * 170 + 44]], 7, 'rgba(12,4,8,.4)'); licht(g, 540, 820, 1150, .85);
  const w = WT(o.id, 1), z = io((T - A(o.id) - .05) / .42), end = T - w - .75, lang = ZEIT.dauer - (T - end) - .5, zu = Math.min(1.7, lang - .3), auf = ss(.1, .4, end) * (1 - ss(zu, zu + .15, end)), s = Math.cos(z * Math.PI);
  zoom(g, 1 + t * .012, () => mit(g, 540, 820, 1.04, -.03, () => {
    rr(g, -400, -520, 800, 1040, 16); form(g, '#b98a4a', 10); rr(g, -370, -490, 740, 980, 4); form(g, '#fbf0d2', 7);
    g.save(); rr(g, -370, -490, 740, 980, 4); g.clip(); mit(g, end > 0 ? 196 : 0, 0, 1, 0, () => o.bild(g, end > 0 && end < .85 ? -.9 : 0, end > .9 && end < 1.25)); g.restore(); rr(g, -370, -490, 740, 980, 4); kontur(g, 7);
    mit(g, -400, 0, [z < 1 ? -s : 1 - auf * .52, 1 + auf * .03], 0, () => {
      if (s < 0 || z >= 1) { g.beginPath(); g.moveTo(0, -520); g.lineTo(500, -520); g.lineTo(530, -580); g.lineTo(740, -580); g.lineTo(770, -520); g.lineTo(800, -520); g.lineTo(800, 520); g.lineTo(0, 520); g.closePath(); form(g, '#d9a95c', 10); rr(g, 110, -400, 580, 240, 10); form(g, '#fff7e0', 7); text(g, 'AKTE', 400, -340, 66, '#8a4a36', { sperr: 14 }); g.font = `900 124px ${SCHRIFT}`; const k = Math.min(1, 530 / g.measureText(o.titel).width); text(g, o.titel, 400, -240, 124 * k, '#23203a', { fett: 900 }); augen(g, 400, 350, .8, { bx: Math.sin(T * 2.2) }); text(g, MARKE, 400, 440, 62, '#7a4a2c', { sperr: 12 }); }
      else { rr(g, -800, -520, 800, 1040, 16); form(g, '#d9a95c', 10); } });
    mit(g, -400, 0, [1 - auf * .52, 1], 0, () => stempel(g, 'GESCHLOSSEN', 400, 90, 122, T - w));
  }), 540, 820);
}
// Titelbild: oben das Thema in ein bis zwei Wörtern, roter Streifen, Motiv, kein Kanalname. Wichtiges liegt zwischen y 240 und 1680 (Profilraster)
function cover(g, o) {
  sonne(g, 540, 900, o.c1 ?? '#6a162c', o.c2 ?? '#821f38', 0); glut(g, 540, 1050, 900, o.schein ?? '#ff9a5a', .5); o.motiv(g);
  const passt = (s, gr, breit, sp) => { g.font = `900 ${gr}px ${SCHRIFT}`; g.letterSpacing = sp + 'px'; const b = g.measureText(s).width; g.letterSpacing = '0px'; return gr * Math.min(1, breit / b); };
  text(g, o.titel, 540, 400, passt(o.titel, 236, 960, 2), F.gelb, { fett: 900, rand: 44, sperr: 2 });
  mit(g, 540, 592, 1, -.035, () => { const gr = passt(o.streifen, 168, 800, 6); g.font = `900 ${gr}px ${SCHRIFT}`; g.letterSpacing = '6px'; const b = g.measureText(o.streifen).width; g.letterSpacing = '0px'; rr(g, -b / 2 - 44, -88, b + 88, 176, 18); form(g, F.rot, 12); text(g, o.streifen, 3, 6, gr, '#fff', { fett: 900, sperr: 6 }); });
  g.drawImage(vig, 0, 0);       // kein Kanalname auf dem Titelbild (Nutzerwunsch 25.12.2026)
}
