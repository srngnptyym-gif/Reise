// Der rot-schwarze Stil: Lichtkreis, Geisterschrift, Ringe, Linien, Streifen, Herzschlag auf dem Beat, Bildstörung
const BPM = 145, SCHLAG = 60 / BPM, HELL = '#f8061a', ROT = '#c40314', TIEF = '#4a0007', LICHT = '#ff2b33', MITTEL = '#8c0610';
const beat = T => Math.floor(T / SCHLAG + 1e-4), phase = T => T - beat(T) * SCHLAG;
// Herzschlag: harter Schlag auf dem Beat, kleiner Nachschlag auf der halben Zeit (bum-bum). Jeder zweite Beat ist stärker
function herz(T, versatz = 0) { T = Math.max(0, T - versatz); const p = phase(T), stark = beat(T) % 2 ? .68 : 1; return stark * Math.exp(-p / .072) + (p > SCHLAG / 2 ? .34 * Math.exp(-(p - SCHLAG / 2) / .06) : 0); }
const flaeche = new OffscreenCanvas(W, H), FG = flaeche.getContext('2d', { willReadFrequently: true });

function grund(g, T, o = {}) { // roter Lichtkreis, atmet mit dem Herzschlag
  const p = herz(T), y = o.y ?? 860, r = (o.r ?? 1120) * (1 + .07 * p), v = g.createRadialGradient(W / 2, y, 40, W / 2, y, r);
  if (o.dunkel) { v.addColorStop(0, mix('#1c0003', '#2a0005', p)); v.addColorStop(.6, '#0b0001'); v.addColorStop(1, '#000'); }
  else { v.addColorStop(0, HELL); v.addColorStop(.34, '#e00418'); v.addColorStop(.62, '#a00210'); v.addColorStop(.86, '#5a0009'); v.addColorStop(1, TIEF); }
  g.fillStyle = v; g.fillRect(-60, -60, W + 120, H + 120);
}
function geist(g, T, s, o = {}) { // riesige Laufschrift hinter allem
  const gr = o.gr ?? 760; g.save(); g.font = `${gr}px Bebas`; g.textBaseline = 'middle'; g.fillStyle = o.farbe ?? (o.dunkel ? 'rgba(150,4,16,.34)' : 'rgba(70,0,8,.36)'); const wort = s + ' · ', b = g.measureText(wort).width, x = -((T * (o.tempo ?? 330) + (o.start ?? 0)) % b); for (let q = x; q < W + 60; q += b) g.fillText(wort, q, (o.y ?? 900) + 40); g.restore();
}
function ringe(g, T, y = 860, c = 'rgba(50,0,5,.62)') { const a = beat(T) * 46 + 46 * raus(phase(T) / .2); g.save(); g.strokeStyle = c; for (let i = 0; i < 15; i++) { const r = ((i * 92 + a) % 1380); g.lineWidth = i % 3 ? 3 : 7; kreis(g, W / 2, y, r); g.stroke(); } g.restore(); }
function linien(g, T, c = 'rgba(50,0,5,.6)') { const a = beat(T) * 60 + 60 * raus(phase(T) / .2) + T * 40; g.save(); g.fillStyle = c; for (let i = 0; i < 11; i++) { const y = ((i * 190 - a) % 2090 + 2090) % 2090 - 60; g.fillRect(-60, y, W + 120, i % 2 ? 5 : 9); } g.restore(); }
function streifen(g, T, c = 'rgba(70,0,8,.42)') { const a = (beat(T) * 40 + 40 * raus(phase(T) / .2) + T * 60) % 130; g.save(); g.translate(W / 2, H / 2); g.rotate(.42); g.fillStyle = c; for (let x = -1500 + a; x < 1500; x += 130) g.fillRect(x, -1500, 46, 3000); g.restore(); }
// Kante: links dunkler, rechts heller, dazwischen ein weicher Knick wie bei gefaltetem Papier
function kante(g, T, dunkel) { const x = 430 + 26 * Math.sin(T * 1.3) + 18 * herz(T); g.save(); g.translate(x, 0); g.rotate(.05); const v = g.createLinearGradient(-30, 0, 150, 0), c = dunkel ? '120,3,12' : '58,0,6'; v.addColorStop(0, `rgba(${c},${dunkel ? .5 : .38})`); v.addColorStop(1, `rgba(${c},0)`); g.fillStyle = v; g.fillRect(-900, -200, 1060, H + 400); g.restore(); }
const HINTEN = [(g, T, s, o) => geist(g, T, s, o), (g, T, s, o) => ringe(g, T, o.y, o.dunkel ? 'rgba(190,6,20,.55)' : undefined), (g, T, s, o) => linien(g, T, o.dunkel ? 'rgba(190,6,20,.5)' : undefined), (g, T, s, o) => streifen(g, T, o.dunkel ? 'rgba(130,4,14,.4)' : undefined), (g, T, s, o) => kante(g, T, o.dunkel)];

// Überschrift: jeder Buchstabe schlägt für sich, von der Mitte nach außen
const passend = (g, zeilen, breit, max) => { g.font = '100px Bebas'; return Math.min(max, ...zeilen.map(z => 100 * breit / g.measureText(z).width)); };
let SZENE = 9; // Zeit seit Szenenbeginn, setzt film.js
function kopf(g, T, zeilen, y, o = {}) { // y = Mitte des Blocks
  const alle = zeilen.join('').length, takt = Math.min(.024, .2 / alle); let nr = 0; g.save(); const stehen = []; const gr = passend(g, zeilen, o.breit ?? 940, o.gr ?? 300), zh = gr * (zeilen.slice(1).some(z => /[ÄÖÜÉ]/.test(z)) ? 1.0 : .86); g.font = `${gr}px Bebas`; g.textBaseline = 'middle'; g.textAlign = 'center'; g.fillStyle = o.farbe ?? '#050000'; const ges = zeilen.length * zh;
  zeilen.forEach((z, i) => { const b = g.measureText(z).width, ym = y - ges / 2 + zh * (i + .5) + gr * .045; [...z].forEach((c, k) => { if (c === ' ') return; const e = o.fertig ? 1 : clamp((SZENE - .02 - takt * nr++) / .15); if (e <= 0) return; const l = g.measureText(z.slice(0, k)).width, w = g.measureText(z.slice(0, k + 1)).width - l, x = l + w / 2 - b / 2, p = herz(T, Math.abs(x) / 26000); g.save(); g.translate(W / 2 + x * (1 + .055 * p), ym); g.scale(1 + .05 * p, 1 + .13 * p); g.globalAlpha = e; if (e < 1) g.filter = `blur(${((1 - e) * 16).toFixed(1)}px)`; else { stehen.push([c, g.getTransform()]); g.shadowColor = o.farbe ? 'rgba(0,0,0,.75)' : 'rgba(40,0,4,.5)'; g.shadowBlur = 22; g.shadowOffsetY = 8; } g.fillText(c, (1 - e) * 26, 0); g.restore(); }); });
  for (const [c, m] of stehen) { g.setTransform(m); g.fillText(c, 0, 0); }
  g.restore(); return ges;
}
function unter(g, T, s, y, o = {}) { if (!s) return; const p = herz(T); g.save(); g.translate(W / 2, y); g.scale(1 + .03 * p, 1 + .03 * p); g.font = `800 ${o.gr ?? 50}px Inter`; const b = g.measureText(s).width, k = Math.min(1, 930 / b); g.scale(k, k); g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = g.strokeStyle = o.farbe ? '#0a0001' : '#dd0417'; g.shadowBlur = 24; g.lineWidth = 20; g.lineJoin = 'round'; g.strokeText(s, 0, 0); g.strokeText(s, 0, 0); g.shadowBlur = 0; g.fillStyle = o.farbe ?? '#050000'; g.fillText(s, 0, 0); g.restore(); }

// Foto: Weiß wird Rot, Schwarz bleibt Schwarz. unten: Höhe, ab der das Bild in Rot ausläuft
function foto(g, T, n, o = {}) {
  const im = FOTOS[n], b = (o.b ?? 1080), h = b * im.height / im.width, p = herz(T), z = (o.zoom ?? 1) * (1 + .038 * p); FG.setTransform(1, 0, 0, 1, 0, 0); FG.globalCompositeOperation = 'source-over'; FG.fillStyle = '#fff'; FG.fillRect(0, 0, W, H);
  FG.save(); FG.translate(o.x ?? W / 2, o.y ?? 700); FG.rotate((o.dreh ?? 0) + .006 * p * (beat(T) % 2 ? 1 : -1)); FG.scale(o.spiegel ? -z : z, z); FG.drawImage(im, -b / 2, -h / 2, b, h); FG.restore();
  if (o.unten) { const v = FG.createLinearGradient(0, o.unten, 0, o.unten + (o.lauf ?? 330)); v.addColorStop(0, 'rgba(255,255,255,0)'); v.addColorStop(1, '#fff'); FG.fillStyle = v; FG.fillRect(0, o.unten, W, H - o.unten); }
  if (o.oben) { const v = FG.createLinearGradient(0, o.oben, 0, o.oben - 300); v.addColorStop(0, 'rgba(255,255,255,0)'); v.addColorStop(1, '#fff'); FG.fillStyle = v; FG.fillRect(0, 0, W, o.oben); }
  const li = (o.x ?? W / 2) - b * z / 2, re = li + b * z; if (li > -24 || re < W + 24) for (const [r, d] of [[li + 14, 150], [re - 14, -150]]) { const v = FG.createLinearGradient(r, 0, r + d, 0); v.addColorStop(0, '#fff'); v.addColorStop(1, 'rgba(255,255,255,0)'); FG.fillStyle = v; d > 0 ? FG.fillRect(0, 0, Math.max(0, r + d), H) : FG.fillRect(r + d, 0, W, H); }
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'multiply'; g.drawImage(flaeche, 0, 0); g.restore();
}
// Bildstörung: waagerechte Scheiben verrutschen, dazu ein versetzter dunkler Schatten
function stoerung(g, st, saat, o = {}) {
  if (st <= .02) return; FG.setTransform(1, 0, 0, 1, 0, 0); FG.globalCompositeOperation = 'copy'; FG.drawImage(g.canvas, 0, 0); FG.globalCompositeOperation = 'source-over'; let y = 0, i = 0; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  while (y < H) { const h = 14 + hash(saat * 7.7 + i) ** 2 * 150, an = hash(saat * 3.1 + i * 1.7) < .3 + .6 * st, d = an ? (hash(saat * 5.3 + i * 2.9) - .5) * 520 * st : 0; if (Math.abs(d) > 2) { g.drawImage(flaeche, 0, y, W, h, d, y, W, h); g.drawImage(flaeche, 0, y, W, h, d + (d > 0 ? -W : W), y, W, h); if (hash(saat + i * 9.1) < .55) { g.globalAlpha = .4; g.globalCompositeOperation = 'multiply'; g.drawImage(flaeche, 0, y, W, h, d * 1.35 + 16, y, W, h); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; } } y += h; i++; }
  g.restore();
}
// Zeichen des Kanals: zwei Augen im Dunkeln, hier in Rot
function augenrot(g, T, x, y, s, o = {}) { const p = herz(T), zu = o.zu ?? 0; mit(g, x, y, s * (1 + .06 * p), 0, () => { for (const q of [-1, 1]) { g.save(); g.translate(q * 150, 0); const h = 62 * (1 - zu); weich(g, [[-118, 6], [-40, -h], [50, -h * .92], [118, -8 * (1 - zu)], [46, h * .7], [-46, h * .66]]); g.fillStyle = o.farbe ?? '#050000'; g.fill(); if (zu < .8) { g.clip(); kreis(g, (o.bx ?? 0) * 34, -4, 40); fuell(g, o.licht ?? HELL); kreis(g, (o.bx ?? 0) * 34, -4, 19 + 5 * p); fuell(g, o.farbe ?? '#050000'); } g.restore(); } }); }
// ---------- Beschriftung, Zähler, Landkarte ----------
const CREME = '#fff1df';
function zeiger(g, t, x0, y0, x1, y1, nr, s, o = {}) { // Punkt am Bild, dünne Linie, Beschriftung mit doppeltem Strich
  const k = raus(t / .22), k2 = clamp((t - .1) / .16); if (k <= 0) return; g.save(); g.strokeStyle = g.fillStyle = CREME; g.shadowColor = 'rgba(0,0,0,.8)'; g.shadowBlur = 14; g.lineWidth = 3; kreis(g, x0, y0, 13); g.stroke(); kreis(g, x0, y0, 5); g.fill(); g.font = '800 38px Inter'; g.letterSpacing = '5px'; const b = g.measureText(s).width, li = o.rechts ? x1 : x1 - b; g.beginPath(); g.moveTo(x0, y0 + Math.sign(y1 - y0) * 13); g.lineTo(x0, lerp(y0, y1, k)); if (k2 > 0) g.lineTo(lerp(x0, o.rechts ? li + b : li, k2), y1); g.stroke(); if (k2 > 0) { g.globalAlpha = k2; g.fillRect(li, y1 + 8, b * k2, 2); g.textAlign = 'left'; g.fillText(s, li, y1 - 18); g.font = '800 21px Inter'; g.fillText(nr, li, y1 - 66); } g.restore();
}
function zaehler(g, T, t, bis, y, sub, o = {}) { const n = Math.round(bis * raus(t / (o.d ?? .95))), s = n.toLocaleString('de-DE'), p = herz(T); g.save(); g.translate(540, y); g.scale(1 + .06 * p, 1 + .06 * p); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = CREME; g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 30; g.font = `${o.gr ?? 400}px Bebas`; g.fillText(s, 0, 0); g.font = `${o.gr2 ?? 130}px Bebas`; g.letterSpacing = '6px'; g.fillText(sub, 0, (o.gr ?? 400) * .54); g.restore(); }
const PF = Object.fromEntries(['land', 'frankreich', 'oesterreich', 'usa'].map(k => { const p = new Path2D(); for (const r of KARTE[k]) { for (let i = 0; i < r.length; i += 2) i ? p.lineTo(r[i], r[i + 1]) : p.moveTo(r[i], r[i + 1]); p.closePath(); } return [k, p]; }));
function karte(g, T, t, o) { // o.mitte: Kartenpunkt in Bildmitte, o.s: Maßstab, o.hell: leuchtende Länder, o.bogen: [von, nach, ab wann, Dauer]
  const p = herz(T), s = o.s * (1 + .05 * p) * (1 + .03 * t), [mx, my] = o.mitte; g.fillStyle = mix('#6d0510', '#8f0816', p); g.fillRect(-90, -90, W + 180, H + 180); g.save(); g.translate(540, o.y ?? 700); g.scale(s, s); g.translate(-mx, -my); g.lineJoin = 'round'; g.fillStyle = '#150002'; g.fill(PF.land); g.lineWidth = 2.4 / s; g.strokeStyle = '#a30d1b'; g.stroke(PF.land);
  for (const [k, ab_] of o.hell) { const e = clamp((t - ab_) / .1); if (e <= 0) continue; g.globalAlpha = e; g.shadowColor = '#ff5a4a'; g.shadowBlur = 30 + 30 * p; g.fillStyle = mix('#d9c6ae', CREME, .35 + .65 * p); g.fill(PF[k]); g.shadowBlur = 0; g.globalAlpha = 1; }
  g.restore(); const X = q => [540 + (q[0] - mx) * s, (o.y ?? 700) + (q[1] - my) * s];
  const [von, nach, ab_, d] = o.bogen, A = X(KARTE.orte[von]), Z = X(KARTE.orte[nach]), hoch = o.hoch ?? 230, C = [(A[0] + Z[0]) / 2, Math.min(A[1], Z[1]) - hoch * 2], k = rein_raus(clamp((t - ab_) / d)), B = u => [(1 - u) ** 2 * A[0] + 2 * u * (1 - u) * C[0] + u * u * Z[0], (1 - u) ** 2 * A[1] + 2 * u * (1 - u) * C[1] + u * u * Z[1]];
  g.save(); g.strokeStyle = g.fillStyle = CREME; g.shadowColor = '#ff2b33'; g.shadowBlur = 24; g.lineCap = 'round'; g.lineWidth = 9; if (k > 0) { g.beginPath(); for (let i = 0; i <= 40; i++) { const q = B(k * i / 40); i ? g.lineTo(...q) : g.moveTo(...q); } g.stroke(); const q = B(k); kreis(g, q[0], q[1], 14); g.fill(); }
  const ort = (q, name, an, dy) => { if (!an) return; g.shadowColor = 'rgba(0,0,0,.95)'; g.shadowBlur = 16; g.fillStyle = CREME; kreis(g, q[0], q[1], 12); g.fill(); g.lineWidth = 4; const w = (phase(T) / SCHLAG); g.globalAlpha = 1 - w; kreis(g, q[0], q[1], 14 + 52 * w); g.stroke(); g.globalAlpha = 1; g.font = '800 46px Inter'; g.letterSpacing = '3px'; g.textAlign = 'center'; g.lineWidth = 12; g.strokeStyle = '#150002'; g.strokeText(name, q[0], q[1] + dy); g.fillText(name, q[0], q[1] + dy); g.strokeStyle = CREME; };
  ort(A, o.namen[0], true, o.dy?.[0] ?? 74); ort(Z, o.namen[1], k > .96, o.dy?.[1] ?? 74); g.restore();
}
const rein_raus = u => u < .5 ? 2 * u * u : 1 - (2 - 2 * u) ** 2 / 2;
const SZ = [];
