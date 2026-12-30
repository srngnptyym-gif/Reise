// ---------- Schauplätze und Requisiten ----------
function silhouette(g, breit, hoch, fn, farbe, a = 1) { // zeichnet fn einfarbig; Ursprung unten Mitte
  const c = vorrat('sil', 2200, 2200, () => { }), q = c.getContext('2d'); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-over'; q.clearRect(0, 0, 2200, 2200);
  q.translate(1100, 2000); q.scale(breit, hoch); fn(q); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = farbe; q.fillRect(0, 0, 2200, 2200);
  g.save(); g.globalAlpha = a; g.drawImage(c, -1100, -2000); g.restore();
}
function himmel(g, a = '#070b22', b = '#1a2660', t = 0, sterne = 90) {
  g.fillStyle = verlauf(g, 0, H, a, [.75, b], b); g.fillRect(-300, -300, W + 600, H + 600);
  for (let i = 0; i < sterne; i++) { const x = hash(i) * W, y = hash(i + 200) * H * .6; g.fillStyle = `rgba(255,255,255,${.25 + .6 * Math.abs(Math.sin(t * 1.5 + i * 2))})`; g.beginPath(); g.arc(x, y, 1.2 + hash(i + 9) * 2.4, 0, TAU); g.fill(); }
}
function mond(g, x, y, r) {
  glut(g, x, y, r * 3.6, '#9fb4ff', .42); kreis(g, x, y, r); fuell(g, '#fdf4d3'); g.save(); g.clip(); kreis(g, x - r * .3, y - r * .22, r * 1.02); fuell(g, '#fffbe8'); g.fillStyle = '#eadfb8'; for (const [a, b, c] of [[.3, -.3, .2], [-.35, .25, .26], [.35, .42, .15], [-.1, -.55, .12], [.62, .1, .1]]) { kreis(g, x + a * r, y + b * r, c * r); fuell(g, 'rgba(214,200,158,.65)'); } g.restore();
}
function stadt(g, seed, y, dx, farbe, licht, hoehe = 700, breite = 130, vor = '') { // Häuserzeile, kachelt bei 2160
  const c = vorrat(`stadt${seed}${farbe}`, 2160, 1400, q => {
    const r = rng(seed); let x = 0; while (x < 2160) {
      let b = breite * (.7 + r() * .8); if (2160 - x - b < 60) b = 2160 - x; const h = hoehe * (.35 + r() * .65), o = 1400 - h; q.fillStyle = verlauf(q, o, 1400, farbe, mix(farbe, '#05081a', .55)); q.fillRect(x, o, b + 1, h);
      if (r() < .35) { q.fillRect(x + b * .4, o - 60, 7, 60); q.fillStyle = '#ff5964'; q.beginPath(); q.arc(x + b * .4 + 3, o - 62, 6, 0, TAU); q.fill(); } else if (r() < .4) { q.fillRect(x + b * .2, o - 26, b * .5, 28); }
      const n = Math.floor(b / 30); for (let i = 0; i < n; i++) for (let j = 0; j < (h - 40) / 42; j++) if (r() < licht) { q.fillStyle = r() < .72 ? '#ffd27a' : '#9fd0ff'; q.globalAlpha = .55 + r() * .45; q.fillRect(x + 11 + i * ((b - 12) / n), o + 26 + j * 42, 15, 21); q.globalAlpha = 1; }
      x += b;
    }
  }); const k = ((dx % 2160) + 2160) % 2160; g.drawImage(c, -k, y - 1400); g.drawImage(c, 2160 - k, y - 1400);
}
function backstein(g, name, farbe, fuge) { g.drawImage(vorrat('bs' + name, 1400, 2200, (q) => { q.fillStyle = fuge; q.fillRect(0, 0, 1400, 2200); const r = rng(5); for (let j = 0; j < 40; j++) for (let i = -1; i < 12; i++) { q.fillStyle = mix(farbe, r() < .5 ? '#000000' : '#8890c8', r() * .16); q.beginPath(); q.roundRect(i * 128 + (j % 2) * 64 + 4, j * 56 + 4, 120, 48, 5); q.fill(); } }), -160, -140); }

function schild(g, a, b, k = 1, c = F.gelb) { // Marke oben
  if (k <= 0) return; g.save(); g.font = `800 46px ${SCHRIFT}`; const wa = g.measureText(a).width, wb = b ? g.measureText(b).width : 0, w = wa + (b ? wb + 78 : 0) + 64; g.translate(W / 2, 208); g.scale(lerp(.6, 1, feder(k)), lerp(.6, 1, feder(k))); g.globalAlpha = clamp(k * 3);
  rr(g, -w / 2, -40, w, 80, 16); g.fillStyle = 'rgba(10,11,26,.88)'; g.fill(); g.lineWidth = 5; g.strokeStyle = c; g.stroke(); text(g, a, -w / 2 + 32, 3, 46, c, { aus: 'left' });
  if (b) { kreis(g, -w / 2 + 32 + wa + 39, 2, 6); fuell(g, c); text(g, b, -w / 2 + 32 + wa + 78, 3, 46, '#fff', { aus: 'left' }); } g.restore();
}
function pfotenabdruck(g, x, y, s, r, c) { mit(g, x, y, s, r, () => { g.fillStyle = c; weich(g, [[0, -4], [30, 12], [38, 40], [16, 50], [0, 44], [-16, 50], [-38, 40], [-30, 12]]); g.fill(); for (const [a, b, q] of [[-44, -4, -.5], [-18, -34, -.15], [18, -34, .15], [44, -4, .5]]) { g.save(); g.translate(a, b); g.rotate(q); kreis(g, 0, 0, 14, 20); g.fill(); g.restore(); } }); }
function katzenpfote(g, x, y, r, s = 1, laenge = 900) { // großer Arm von außen, Pfote bei x,y, r = Richtung zum Körper
  mit(g, x, y, s, r, () => { rohr(g, [[laenge, 0], [0, 0]], 96, FELL, 9); for (const q of [150, 240, 330]) linie(g, [[q, -40], [q + 14, 0]], 20, STREIF); weich(g, [[70, -58], [10, -66], [-58, -40], [-66, 6], [-52, 48], [10, 66], [70, 56], [92, 0]], true, .5); form(g, WEISS, 9); for (const q of [-22, 20]) linie(g, [[-60, q], [-30, q * .8]], 7, K); });
}

// Museumssaal: hoch, Marmorboden in Perspektive
const SAAL_Y = 1290;
function saal(g, hell = 1) {
  g.drawImage(vorrat('saal', 1400, 2200, q => {
    q.translate(160, 140); q.fillStyle = verlauf(q, -140, SAAL_Y, '#141b45', '#2b3a7c'); q.fillRect(-160, -140, 1400, SAAL_Y + 140);
    for (let i = -1; i < 6; i++) { q.fillStyle = 'rgba(8,12,36,.25)'; q.fillRect(i * 230 + 40, -140, 6, SAAL_Y + 140); }
    for (const x of [540]) { // großes Rundbogenfenster
      const fen = d => { q.beginPath(); q.moveTo(x - 210 - d, 900 + d); q.lineTo(x - 210 - d, 330); q.arc(x, 330, 210 + d, Math.PI, 0); q.lineTo(x + 210 + d, 900 + d); q.closePath(); };
      fen(34); form(q, '#39498f', 8); fen(0); q.save(); q.fillStyle = verlauf(q, 120, 900, '#0b1238', '#2f4597'); q.fill(); q.clip(); for (let i = 0; i < 40; i++) { q.fillStyle = 'rgba(255,255,255,.7)'; q.beginPath(); q.arc(x - 200 + hash(i) * 400, 130 + hash(i + 50) * 500, 1.5 + hash(i + 7) * 2, 0, TAU); q.fill(); } kreis(q, x + 90, 330, 62); fuell(q, '#fdf4d3'); q.fillStyle = '#0a0f2e'; for (let i = 0; i < 9; i++) q.fillRect(x - 210 + i * 48, 760 - hash(i + 3) * 160, 46, 400); q.restore(); fen(0); kontur(q, 9);
      linie(q, [[x, 122], [x, 900]], 12, K); for (const y of [330, 520, 710]) linie(q, [[x - 210, y], [x + 210, y]], 12, K); }
    for (const [x, f, t] of [[165, '#8c3b4f', 0], [915, '#3f7f6c', 1]]) { rr(q, x - 92, 470, 184, 250, 6); form(q, '#c99a3e', 8); rr(q, x - 70, 492, 140, 206, 2); form(q, f, 6); q.save(); q.clip(); if (t) { kreis(q, x, 580, 36, 46); fuell(q, '#e8c39c'); weich(q, [[x - 80, 720], [x - 50, 640], [x, 622], [x + 50, 640], [x + 80, 720]]); fuell(q, '#26324f'); kreis(q, x, 546, 40, 24); fuell(q, '#5a3a2a'); } else { weich(q, [[x - 90, 700], [x - 40, 610], [x + 10, 650], [x + 50, 590], [x + 90, 700]]); fuell(q, '#2f1f38'); kreis(q, x + 26, 545, 22); fuell(q, '#ffd27a'); } q.restore(); }
    for (const x of [-20, 1100]) { rr(q, x - 88, -140, 176, SAAL_Y + 130, 0); form(q, '#8f97c4', 8); for (const k of [-50, -16, 18, 52]) linie(q, [[x + k, -140], [x + k, SAAL_Y - 60]], 9, '#6d76a8'); q.fillStyle = 'rgba(20,24,70,.35)'; q.fillRect(x + 20, -140, 68, SAAL_Y + 130); rr(q, x - 112, SAAL_Y - 74, 224, 78, 8); form(q, '#a4abd2', 8); }
    const vx = 540, vy = 900; q.save(); q.beginPath(); q.rect(-160, SAAL_Y, 1400, 1000); q.clip(); q.fillStyle = '#39457f'; q.fillRect(-160, SAAL_Y, 1400, 1000);
    const zy = i => SAAL_Y + (i * i * 9 + i * 34), sx = (k, y) => vx + (k * 150) * (y - vy) / (SAAL_Y - vy); for (let i = 0; i < 9; i++) for (let k = -14; k < 14; k++) if ((i + k) & 1) { const a = zy(i), b = zy(i + 1); poly(q, [[sx(k, a), a], [sx(k + 1, a), a], [sx(k + 1, b), b], [sx(k, b), b]]); fuell(q, '#56639f'); }
    q.fillStyle = verlauf(q, SAAL_Y, 2060, 'rgba(8,10,34,.05)', 'rgba(8,10,34,.75)'); q.fillRect(-160, SAAL_Y, 1400, 1000); q.restore(); linie(q, [[-160, SAAL_Y], [1240, SAAL_Y]], 9, K); rr(q, -160, SAAL_Y - 40, 1400, 36, 0); form(q, '#222c63', 7);
  }), -160, -140);
  g.save(); g.globalCompositeOperation = 'lighter'; poly(g, [[330, 330], [750, 330], [980, 1700], [380, 1700]]); const v = g.createLinearGradient(0, 330, 0, 1700); v.addColorStop(0, 'rgba(120,150,255,.16)'); v.addColorStop(1, 'rgba(120,150,255,0)'); g.fillStyle = v; g.fill(); g.restore();
}
function vitrine(g, x, y, s, o = {}) { // Ursprung: Boden Mitte
  const t = o.t ?? 0; mit(g, x, y, s, 0, () => {
    kreis(g, 0, 0, 190, 34); fuell(g, 'rgba(5,6,22,.5)');
    poly(g, [[-120, -14], [120, -14], [104, -420], [-104, -420]]); form(g, '#8f97c4', 8); poly(g, [[34, -14], [120, -14], [104, -420], [30, -420]]); fuell(g, '#6d76a8'); poly(g, [[-120, -14], [120, -14], [104, -420], [-104, -420]]); kontur(g, 8);
    rr(g, -150, -38, 300, 44, 8); form(g, '#a4abd2', 8); rr(g, -134, -462, 268, 48, 8); form(g, '#b7bde0', 8); rr(g, -74, -330, 148, 62, 6); form(g, '#d5a63f', 6); text(g, 'BLAUER STERN', 0, -298, 24, K);
    weich(g, [[-92, -466], [-84, -500], [0, -506], [84, -500], [92, -466]], true, .5); form(g, '#a32f3c', 6); // Kissen
    if (!o.leer) diamant(g, 0, -560 + Math.sin(t * 1.6) * 6, .52, t); else if (o.abdruck) pfotenabdruck(g, 0, -498, .55, 0, '#e9ddc8');
    const h = o.auf ?? 0; mit(g, 0, -h * 170, 1, h * .16, () => { rr(g, -118, -724, 236, 262, [70, 70, 4, 4]); g.fillStyle = 'rgba(160,215,255,.14)'; g.fill(); kontur(g, 7, 'rgba(200,230,255,.85)'); linie(g, [[-88, -500], [-88, -650]], 10, 'rgba(255,255,255,.5)'); linie(g, [[-88, -676], [-84, -690]], 10, 'rgba(255,255,255,.5)'); kreis(g, 0, -734, 14); form(g, '#d5a63f', 6); });
  });
}
function laser(g, x0, y0, x1, y1, a = 1, w = 5) { if (a <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = a; linie(g, [[x0, y0], [x1, y1]], w * 7, 'rgba(255,30,60,.10)'); linie(g, [[x0, y0], [x1, y1]], w * 3, 'rgba(255,30,60,.35)'); linie(g, [[x0, y0], [x1, y1]], w, '#ff5a6e'); g.restore(); for (const [x, y] of [[x0, y0], [x1, y1]]) if (x > -20 && x < W + 20) glut(g, x, y, 60, F.rot, .7 * a); }
function kamera(g, x, y, s, dreh, an = 1, t = 0) { // Überwachungskamera
  mit(g, x, y, s, 0, () => { rr(g, -18, -96, 36, 70, 6); form(g, '#5b648f', 7); rr(g, -46, -112, 92, 26, 8); form(g, '#7d86b3', 7); mit(g, 0, -10, [Math.cos(dreh * .9) * .5 + .5, 1], dreh * .28, () => { rr(g, -66, -38, 132, 86, 22); form(g, '#d9dded', 8); g.save(); g.clip(); g.fillStyle = '#a9b0cf'; g.fillRect(-80, 14, 160, 50); g.restore(); kreis(g, dreh * 26, 4, 30); form(g, '#1a1c30', 7); kreis(g, dreh * 30, 4, 15); fuell(g, '#38407a'); kreis(g, dreh * 30 - 7, -4, 5); fuell(g, '#fff'); if (an) { kreis(g, 48, -22, 7); fuell(g, F.rot); if (Math.sin(t * 9 + x) > -.3) glut(g, 48, -22, 46, F.rot, .9); } }); });
}
function auto(g, x, y, s, o = {}) { // Seitenansicht nach rechts; Ursprung: Boden Mitte, Länge ca. 620
  const { farbe = '#e9edf7', polizei = false, t = 0, v = 18, ph = 0 } = o; mit(g, x, y + Math.sin(t * 21 + x) * 1.6, s, 0, () => {
    kreis(g, 0, 2, 320, 20); fuell(g, 'rgba(0,0,10,.45)');
    weich(g, [[-170, -128], [-118, -206], [40, -210], [130, -132]], true, .28); form(g, polizei ? '#dfe4f2' : farbe, 8); poly(g, [[-146, -134], [-104, -190], [-34, -192], [-34, -134]]); form(g, '#1c2550', 6); poly(g, [[-16, -134], [-16, -192], [32, -192], [94, -134]]); form(g, '#1c2550', 6); poly(g, [[-120, -140], [-92, -186], [-74, -186], [-102, -140]]); fuell(g, 'rgba(255,255,255,.22)');
    if (o.fahrer) { g.save(); poly(g, [[-16, -134], [-16, -192], [32, -192], [94, -134]]); g.clip(); mit(g, 24, -156, .24, 0, () => falkKopf(g, { dreh: 1, lid: .6 })); g.restore(); }
    weich(g, [[-300, -40], [-300, -122], [-180, -140], [130, -138], [270, -112], [306, -66], [300, -36], [0, -32]], true, .22); form(g, farbe, 8); g.save(); g.clip(); g.fillStyle = 'rgba(10,15,50,.2)'; g.fillRect(-320, -64, 640, 60); if (polizei) { g.fillStyle = '#1f63d6'; g.fillRect(-320, -104, 640, 30); for (let i = 0; i < 12; i++) { g.fillStyle = i & 1 ? '#fff' : '#1f63d6'; g.fillRect(-310 + i * 54, -74, 54, 13); } } g.restore(); weich(g, [[-300, -40], [-300, -122], [-180, -140], [130, -138], [270, -112], [306, -66], [300, -36], [0, -32]], true, .22); kontur(g, 8); if (polizei) mit(g, -20, -88, [o.kehrt ? -1 : 1, 1], 0, () => text(g, 'POLIZEI', 0, 0, 32, '#fff', { fett: 900, sperr: 3 }));
    linie(g, [[-34, -130], [-34, -48]], 5, K); linie(g, [[-90, -112], [-60, -112]], 6, K);
    weich(g, [[270, -98], [300, -84], [296, -66], [262, -76]]); form(g, '#fff3b8', 5); rr(g, -304, -108, 18, 32, 5); form(g, F.rot, 5);
    for (const q of [-186, 186]) { kreis(g, q, -36, 58); fuell(g, K); kreis(g, q, -38, 47); form(g, '#23253a', 7); kreis(g, q, -38, 27); form(g, '#aab1cc', 5); for (let i = 0; i < 5; i++) { const a = i * TAU / 5 + ph + t * v; linie(g, [[q, -38], [q + Math.cos(a) * 23, -38 + Math.sin(a) * 23]], 6, '#5b648f'); } }
    if (polizei) { rr(g, -76, -234, 116, 26, 8); form(g, '#2a2f4d', 6); const l = Math.sin(t * 24 + x * .01) > 0; rr(g, -70, -232, 50, 20, 5); fuell(g, l ? '#7ec3ff' : '#1b4ea8'); rr(g, -16, -232, 50, 20, 5); fuell(g, l ? '#1b4ea8' : '#7ec3ff'); glut(g, l ? -45 : 9, -224, 230, '#2b7bff', 1); }
    strahl(g, 296, -80, .03, 620, 250, '#fff0b0', .42);
  });
}
function heli(g, x, y, s, t, o = {}) {
  mit(g, x, y + Math.sin(t * 3) * 10, s, .05, () => {
    if (o.licht !== undefined) strahl(g, 60, 70, o.licht, 1800, 620, '#e8f0ff', .5);
    rohr(g, [[-120, -10], [-380, -46]], 34, '#2f4fa8', 8); poly(g, [[-360, -60], [-420, -140], [-384, -146], [-340, -58]]); form(g, '#2f4fa8', 8); mit(g, -396, -96, 1, t * 40, () => linie(g, [[-46, 0], [46, 0]], 9, 'rgba(210,220,255,.8)'));
    weich(g, [[-170, 0], [-120, -88], [20, -108], [140, -66], [180, 10], [120, 74], [-90, 74]], true, .5); form(g, '#3a63d0', 9); weich(g, [[40, -96], [138, -60], [172, 6], [70, 8], [36, -30]], true, .4); form(g, '#a8d6ff', 7); poly(g, [[70, -72], [96, -64], [84, -10], [64, -10]]); fuell(g, 'rgba(255,255,255,.55)'); text(g, 'POLIZEI', -58, 24, 44, '#fff', { fett: 900 }); rr(g, -50, -72, 60, 52, 10); form(g, '#a8d6ff', 6);
    linie(g, [[-110, 118], [130, 118]], 12, K); linie(g, [[-60, 74], [-70, 118]], 9, K); linie(g, [[70, 74], [80, 118]], 9, K); linie(g, [[0, -106], [0, -140]], 18, K); const w = Math.cos(t * 46) * 340; g.save(); g.globalAlpha = .35; kreis(g, 0, -142, 340, 16); fuell(g, '#cdd8ff'); g.restore(); linie(g, [[-w, -144], [w, -140]], 12, '#1a1f3c');
    if (Math.sin(t * 16) > 0) glut(g, -396, -150, 120, F.rot, 1); glut(g, 60, 72, 120, '#ffffff', .8);
  });
}
function mannInSchwarz(g, o = {}) { // Ursprung: Boden Mitte
  const { hoch = 0, t = 0 } = o; for (const s of [-1, 1]) { rohr(g, [[s * 40, -300], [s * 44, -30]], 58, '#1d1e30'); weich(g, [[s * 44 - 36, -30], [s * 44 + 30, -34], [s * 44 + 56, -6], [s * 44 - 36, 0]], true, .4); form(g, '#0d0e18'); }
  weich(g, [[-56, -640], [56, -640], [118, -600], [120, -420], [100, -280], [-100, -280], [-120, -420], [-118, -600]], true, .32); form(g, '#24263c'); g.save(); g.clip(); g.fillStyle = 'rgba(0,0,10,.35)'; g.fillRect(40, -660, 120, 400); g.restore(); rr(g, -52, -664, 104, 50, 16); form(g, '#24263c');
  for (const s of [-1, 1]) { const h = [s * lerp(120, 190, hoch), lerp(-400, -800, hoch)], a = [s * 104, -580], e = gelenk(a[0], a[1], h[0], h[1], 130, 130, hoch > .5 ? s : -s); rohr(g, [a, e, h], 58, s > 0 ? '#1d1e30' : '#24263c'); kreis(g, h[0], h[1] - 10, 27); form(g, '#c98d63'); if (s < 0 && !o.ohneEis) { mit(g, h[0], h[1] - 34 + (o.eisFall ?? 0) * 700, 1, (o.eisFall ?? 0) * 3, () => { poly(g, [[-26, -20], [26, -20], [0, 48]]); form(g, '#e0a458', 6); kreis(g, 0, -40, 33); form(g, '#ffb3c7', 6); kreis(g, 0, -80, 26); form(g, '#fff3d6', 6); }); } }
  mit(g, 0, -760, 1, Math.sin(t * 30) * .02 * hoch, () => { for (const s of [-1, 1]) { kreis(g, s * 84, 6, 18, 25); form(g, '#c98d63'); } weich(g, [[-80, -60], [0, -92], [80, -60], [84, 20], [50, 96], [-50, 96], [-84, 20]], true, .45); form(g, '#d99c70'); weich(g, [[-92, -30], [-84, -96], [0, -128], [84, -96], [92, -30], [0, -52]], true, .4); form(g, '#17182a'); for (const s of [-1, 1]) { kreis(g, s * 32, 0, 20, 23); form(g, '#fff', 5); kreis(g, s * 32, 2, 7); fuell(g, K); linie(g, [[s * 18, -36], [s * 50, -32]], 9, '#2a1d20'); } g.beginPath(); g.moveTo(-4, 20); g.lineTo(6, 34); g.lineTo(-6, 36); kontur(g, 5); kreis(g, 0, 64, lerp(12, 18, hoch), lerp(4, 18, hoch)); form(g, '#6e2530', 5); });
}
function wohnzimmer(g) {
  g.drawImage(vorrat('wohn', 1400, 2200, q => {
    q.translate(160, 140); q.fillStyle = verlauf(q, -140, 1400, '#3c2b4f', '#6a4460'); q.fillRect(-160, -140, 1400, 1540); for (let i = 0; i < 20; i++) { q.fillStyle = 'rgba(255,220,180,.045)'; q.fillRect(-160 + i * 76, -140, 36, 1540); }
    rr(q, 110, 300, 420, 470, 10); form(q, '#d9b48a', 9); rr(q, 140, 330, 360, 410, 4); q.save(); q.fillStyle = verlauf(q, 330, 740, '#0a1030', '#2a3f8e'); q.fill(); q.clip(); for (let i = 0; i < 22; i++) { q.fillStyle = 'rgba(255,255,255,.7)'; q.fillRect(150 + hash(i) * 340, 340 + hash(i + 40) * 200, 3, 3); } for (let i = 0; i < 9; i++) { const h = 90 + hash(i + 2) * 170; q.fillStyle = '#0c1233'; q.fillRect(136 + i * 42, 742 - h, 40, h); for (let j = 0; j < 9; j++) if (hash(i * 9 + j) > .6) { q.fillStyle = '#ffd27a'; q.fillRect(144 + i * 42 + (j % 2) * 15, 756 - h + Math.floor(j / 2) * 28, 9, 13); } } q.restore(); rr(q, 140, 330, 360, 410, 4); kontur(q, 8); linie(q, [[320, 330], [320, 740]], 11, K); linie(q, [[140, 520], [500, 520]], 11, K);
    for (const s of [0, 1]) { weich(q, s ? [[500, 270], [600, 280], [590, 560], [620, 830], [530, 830], [540, 540]] : [[140, 270], [40, 280], [50, 560], [20, 830], [110, 830], [100, 540]], true, .4); form(q, '#a8384a', 8); } rr(q, 10, 254, 620, 26, 12); form(q, '#7a5236', 7);
    for (const [x, y, w, h] of [[720, 420, 150, 180], [900, 500, 130, 150]]) { rr(q, x, y, w, h, 6); form(q, '#d5a63f', 7); rr(q, x + 16, y + 16, w - 32, h - 32, 2); form(q, '#7fb7c9', 5); q.save(); q.clip(); mit(q, x + w / 2, y + h * .72, .34, 0, () => katzeKopf(q, { hinter: '#7fb7c9', lach: 1 })); q.restore(); }
    q.fillStyle = verlauf(q, 1330, 2060, '#7a4a35', '#4a2b28'); q.fillRect(-160, 1330, 1400, 760); for (let j = 0; j < 7; j++) linie(q, [[-160, 1330 + j * j * 16 + j * 22], [1240, 1330 + j * j * 16 + j * 22]], 5, 'rgba(30,14,20,.45)'); linie(q, [[-160, 1330], [1240, 1330]], 9, K); rr(q, -160, 1290, 1400, 38, 0); form(q, '#d9b48a', 7);
  }), -160, -140);
}
function lampe(g, x, y, t) { linie(g, [[x, y], [x, y - 700]], 22, K); linie(g, [[x, y], [x, y - 700]], 10, '#c99a3e'); kreis(g, x, y, 76, 16); form(g, '#c99a3e'); poly(g, [[x - 62, y - 850], [x + 62, y - 850], [x + 116, y - 680], [x - 116, y - 680]]); form(g, '#ffd88a', 8); glut(g, x, y - 730, 760, '#ffb25a', .62); }
