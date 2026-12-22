// ---------- Minka, die Katze ----------
const FELL = '#6d7699', FELL2 = '#525a7c', STREIF = '#3f4666', WEISS = '#f6f1e7', AUGE = '#ffc930';
function katzeKopf(g, o = {}) { // Ursprung: Kopfmitte, Breite ca. 240
  const { lid = 0, pup = .55, bx = 0, by = 0, maske = false, lach = .3, ohrL = 0, ohrR = 0, dreh = 0, boese = 0, funkel = 0, mund = 0, spiegel = null, hinten = 0 } = o;
  const d = dreh * 26;
  for (const [s, zuck] of [[-1, ohrL], [1, ohrR]]) mit(g, s * 70 - d * .5, -62, [s, 1], zuck * .35, () => { // Ohren
    weich(g, [[-42, 6], [-22, -60], [26, -118], [44, -50], [46, 22]], true, .55); form(g, FELL);
    if (s === 1) { poly(g, [[40, -82], [16, -66], [45, -52]]); g.save(); g.globalCompositeOperation = 'destination-out'; g.restore(); fuell(g, o.hinter ?? '#1a2145'); linie(g, [[36, -86], [17, -67], [43, -50]], 7, K); }
    if (!hinten) { weich(g, [[-20, -6], [-6, -52], [18, -84], [28, -44], [30, 6]], true, .5); fuell(g, '#e79aa4'); }
  });
  weich(g, [[0, -96], [72, -82], [116, -18], [126, 30], [88, 74], [0, 96], [-88, 74], [-126, 30], [-116, -18], [-72, -82]], true, .52); form(g, FELL);
  g.save(); g.clip();
  // Schatten unten, Streifen auf der Stirn
  weich(g, [[-140, 20], [-90, 60], [0, 76], [90, 60], [140, 20], [140, 120], [-140, 120]]); fuell(g, FELL2);
  for (const x of [-26, 0, 26]) { g.beginPath(); g.moveTo(x * 1.2 + d, -104); g.lineTo(x * .8 + d, -58 + Math.abs(x) * .3); g.lineWidth = 13; g.lineCap = 'round'; g.strokeStyle = STREIF; g.stroke(); }
  for (const s of [-1, 1]) for (const y of [16, 40]) { g.beginPath(); g.moveTo(s * 134, y - 6); g.quadraticCurveTo(s * 112, y, s * 98, y + 8); g.lineWidth = 11; g.strokeStyle = STREIF; g.stroke(); }
  if (hinten) { g.restore(); return; }
  // weiße Schnauze
  weich(g, [[d, -46], [20 + d, 6], [62 + d, 46], [44 + d, 96], [-44 + d, 96], [-62 + d, 46], [-20 + d, 6]], true, .5); fuell(g, WEISS);
  g.restore();
  if (maske) { // Diebesmaske
    for (const s of [-1, 1]) { linie(g, [[s * 108, -14], [s * 122, -22]], 30, '#17182a'); }
    weich(g, [[-122, -30], [-60, -62], [d, -34], [60, -62], [122, -30], [118, 18], [62, 34], [d, 12], [-62, 34], [-118, 18]], true, .55); form(g, '#17182a', 5, '#05060d');
  }
  for (const s of [-1, 1]) { // Augen
    const x = s * 50 + d, y = -8, rx = 33, ry = 35;
    if (lid >= .88 || (s === 1 && o.zwink)) { const w = !!(s === 1 && o.zwink); g.beginPath(); g.moveTo(x - 30, y + 4); g.quadraticCurveTo(x, y + (w ? -26 : 34), x + 30, y + 4); if (maske) { kontur(g, 13, '#05060d'); kontur(g, 8, AUGE); } else kontur(g, 8); if (w) funke(g, x + 62, y - 56, 36); continue; }
    g.save(); g.beginPath(); g.ellipse(x, y, rx, ry, s * .12, 0, TAU); g.fillStyle = AUGE; g.fill(); g.clip();
    const v = g.createRadialGradient(x, y + 16, 2, x, y, 40); v.addColorStop(0, '#fff2a8'); v.addColorStop(.6, AUGE); v.addColorStop(1, '#d9861a'); g.fillStyle = v; g.fillRect(x - 40, y - 40, 80, 80);
    kreis(g, x + bx * 11, y + by * 9, lerp(4, 27, pup), lerp(29, 29, pup)); fuell(g, '#0c0d18');
    if (spiegel) spiegel(g, x + bx * 11, y + by * 9, s);
    kreis(g, x - 9 + bx * 8, y - 13 + by * 6, 8.5); fuell(g, '#fff'); kreis(g, x + 11 + bx * 8, y + 11 + by * 6, 4); fuell(g, 'rgba(255,255,255,.8)');
    if (lid > 0 || boese) { g.fillStyle = maske ? '#262842' : FELL2; g.beginPath(); const h = y - 42 + lid * 84; g.moveTo(x - 44, y - 60); g.lineTo(x + 44, y - 60); g.lineTo(x + 44, h - s * boese * 16 + boese * 12); g.quadraticCurveTo(x, h + 12, x - 44, h + s * boese * 16 + boese * 12); g.fill(); g.lineWidth = 6; g.strokeStyle = K; g.beginPath(); g.moveTo(x + 44, h - s * boese * 16 + boese * 12); g.quadraticCurveTo(x, h + 12, x - 44, h + s * boese * 16 + boese * 12); g.stroke(); }
    g.restore(); g.beginPath(); g.ellipse(x, y, rx, ry, s * .12, 0, TAU); kontur(g, 6);
    if (funkel) glut(g, x, y, 90, AUGE, funkel);
  }
  // Nase, Mund, Schnurrhaare
  weich(g, [[-14 + d * 1.2, 32], [14 + d * 1.2, 32], [d * 1.2, 47]], true, .5); form(g, '#ef8a94', 5);
  const m = d * 1.15; g.beginPath(); g.moveTo(m, 48); g.lineTo(m, 56); g.moveTo(m, 56); g.quadraticCurveTo(m - 14, 70 + lach * 4, m - 32 - lach * 6, 60 - lach * 12); g.moveTo(m, 56); g.quadraticCurveTo(m + 14, 70 + lach * 4, m + 32 + lach * 6, 60 - lach * 12); kontur(g, 5.5);
  if (mund > 0) { weich(g, [[m - 14, 60], [m + 14, 60], [m + 9, 62 + 22 * mund], [m - 9, 62 + 22 * mund]], true, .6); form(g, '#b8434f', 5); }
  for (const s of [-1, 1]) for (const [y, e] of [[44, 34], [56, 60], [66, 84]]) { g.beginPath(); g.moveTo(s * 66 + d, y); g.quadraticCurveTo(s * 118 + d * .5, y - 6, s * 168, e - 2); g.lineWidth = 3; g.strokeStyle = 'rgba(255,255,255,.75)'; g.stroke(); }
}
function schwanz(g, p, w = 30) { // Schwanz aus Punkten, Spitze weiß
  const zug = (a, b) => { weich(g, p.slice(a, b), false, .5); };
  g.lineCap = 'round'; g.lineJoin = 'round'; zug(0, p.length); g.lineWidth = w + 13; g.strokeStyle = K; g.stroke(); zug(0, p.length); g.lineWidth = w; g.strokeStyle = FELL; g.stroke();
  const n = p.length; const a = p[n - 2], b = p[n - 1]; g.beginPath(); g.moveTo(lerp(a[0], b[0], .35), lerp(a[1], b[1], .35)); g.lineTo(...b); g.lineWidth = w - 1; g.strokeStyle = WEISS; g.stroke();
  for (let i = 1; i < n - 2; i++) { const q = p[i], r = p[i + 1], u = Math.atan2(r[1] - q[1], r[0] - q[0]) + Math.PI / 2, m = [(q[0] + r[0]) / 2, (q[1] + r[1]) / 2], l = w * .36; g.beginPath(); g.moveTo(m[0] - Math.cos(u) * l, m[1] - Math.sin(u) * l); g.lineTo(m[0] + Math.cos(u) * l, m[1] + Math.sin(u) * l); g.lineWidth = 9; g.strokeStyle = STREIF; g.stroke(); }
}
function katzeSitz(g, o = {}) { // sitzt frontal, Ursprung: Boden Mitte, Höhe ca. 420
  const t = o.t ?? 0, sw = Math.sin(t * 2.2) * 22, at = Math.sin(t * 2.6) * 3;
  schwanz(g, [[70, -34], [128, -22], [170, -40 + sw * .3], [186, -92 + sw * .4], [168 + sw * .5, -140], [176 + sw, -186]], 30);
  weich(g, [[0, -262 + at], [66, -230 + at], [104, -120], [118, -40], [84, 0], [-84, 0], [-118, -40], [-104, -120], [-66, -230 + at]], true, .5); form(g, FELL);
  g.save(); g.clip(); for (const s of [-1, 1]) for (const y of [-150, -112, -74]) { g.beginPath(); g.moveTo(s * 124, y - 8); g.quadraticCurveTo(s * 100, y, s * 80, y + 10); g.lineWidth = 13; g.lineCap = 'round'; g.strokeStyle = STREIF; g.stroke(); }
  weich(g, [[-130, -30], [-60, -20], [60, -20], [130, -30], [130, 20], [-130, 20]]); fuell(g, FELL2); g.restore();
  if (o.hinten) { for (const y of [-200, -160, -120, -80]) { g.beginPath(); g.moveTo(-26, y); g.quadraticCurveTo(0, y - 14, 26, y); g.lineWidth = 13; g.lineCap = 'round'; g.strokeStyle = STREIF; g.stroke(); } }
  else weich(g, [[0, -236 + at], [46, -196], [40, -128], [0, -96], [-40, -128], [-46, -196]], true, .5); if (!o.hinten) fuell(g, WEISS); // Brust
  if (!o.hinten) for (const s of [-1, 1]) { // Hinterpfoten, Vorderbeine
    kreis(g, s * 82, -14, 34, 20); form(g, WEISS); 
    const hebt = s === 1 ? (o.pfote ?? 0) : 0;
    if (hebt > 0) { const e = [s * 34 + 70 * hebt, -130 - 40 * hebt], p = [s * 34 + 40 * hebt, -20 - 200 * hebt]; rohr(g, [[s * 32, -120], e, p], 40, FELL); kreis(g, p[0], p[1], 27, 26); form(g, WEISS); }
    else { rohr(g, [[s * 32, -118], [s * 32, -30]], 42, FELL); kreis(g, s * 32, -16, 30, 21); form(g, WEISS); for (const q of [-9, 9]) linie(g, [[s * 32 + q, -8], [s * 32 + q, -16]], 4, K); }
  }
  if (o.halsband) { g.beginPath(); g.moveTo(-66, -240 + at); g.quadraticCurveTo(0, -192 + at, 66, -240 + at); kontur(g, 28); g.lineWidth = 16; g.strokeStyle = '#e8323f'; g.stroke(); kreis(g, 0, -196 + at, 19); form(g, F.gelb, 5); }
  mit(g, o.kx ?? 0, -318 + at + (o.ky ?? 0), o.ks ?? 1, o.neig ?? 0, () => katzeKopf(g, o));
}
function katzeSeite(g, o = {}) { // läuft nach rechts, Ursprung: Boden Mitte, Länge ca. 380
  const { ph = 0, duck = 0, renn = 0, hebe = 0, still = 0 } = o, amp = (1 - still) * lerp(34, 78, renn), hub = (1 - still) * lerp(20, 34, renn);
  const wipp = Math.sin(ph * 2) * lerp(4, 12, renn) * (1 - still), h = 128 - duck * 58 + wipp;
  const fuss = (x, p) => { const c = Math.cos(p), s = Math.sin(p); return [x + c * amp, -Math.max(0, s) * hub]; };
  const bein = (hx, hy, p, hinten, fern) => { const [fx, fy] = fuss(hx + (hinten ? -6 : 8), p), l = 74 - duck * 6, kn = gelenk(hx, hy, fx, fy - 14, l, l, hinten ? -1 : 1); const c = fern ? FELL2 : FELL; rohr(g, [[hx, hy], kn, [fx, fy - 16]], hinten ? 38 : 34, c); kreis(g, fx + 9, fy - 14, 27, 17); form(g, fern ? '#d5cfc4' : WEISS); };
  const off = renn ? .5 : Math.PI;
  bein(-92, -h + 6, ph + off, true, true); bein(96, -h + 10, ph + (renn ? Math.PI + .5 : Math.PI * 1.5), false, true);
  const u = o.schwanz ?? 1, wd = Math.sin(ph + (o.t ?? 0) * 3) * 12; // 1 = hoch, 0 = flach nach hinten
  schwanz(g, [[-126, -h - 14], [-172, lerp(-h + 16, -h - 46, u)], [-206, lerp(-h + 34, -h - 100, u)], [lerp(-250, -200, u) + wd * .4, lerp(-h + 40, -h - 160, u)], [lerp(-300, -176, u) + wd, lerp(-h + 34, -h - 206, u)]], 28);
  weich(g, [[-138, -h - 8], [-104, -h - 56], [-20, -h - 50 + duck * 14], [70, -h - 58], [132, -h - 40], [138, -h + 18], [84, -h + 40], [-10, -h + 36], [-90, -h + 44], [-134, -h + 26]], true, .5); form(g, FELL);
  g.save(); g.clip(); weich(g, [[-150, -h + 10], [0, -h + 20], [150, -h + 6], [150, -h + 70], [-150, -h + 70]]); fuell(g, FELL2); for (const x of [-92, -56, -20, 16, 50]) { g.beginPath(); g.moveTo(x - 6, -h - 66); g.quadraticCurveTo(x + 4, -h - 34, x - 4, -h - 16); g.lineWidth = 14; g.lineCap = 'round'; g.strokeStyle = STREIF; g.stroke(); } g.restore();
  if (o.beutel) { linie(g, [[-10, -h - 54], [30, -h + 38]], 12, '#17182a'); rr(g, -44, -h - 30, 62, 56, 14); form(g, '#3a2c3f', 6); }
  bein(-96, -h + 10, ph, true, false); bein(100, -h + 14, ph + (renn ? Math.PI : Math.PI / 2), false, false);
  if (o.halsband) { linie(g, [[122, -h - 44], [140, -h + 10]], 26, K); linie(g, [[122, -h - 44], [140, -h + 10]], 15, '#e8323f'); }
  mit(g, 166, -h - 74 + duck * 26 - hebe * 30, .84, (o.neig ?? 0) + wipp * .004, () => { katzeKopf(g, { dreh: .7, ...o }); if (o.stern) diamant(g, 24, 86, .32, o.t ?? 0); });
}

// ---------- Der Blaue Stern ----------
function diamant(g, x, y, s, t = 0, a = 1) {
  glut(g, x, y, 420 * s, F.stern, .55 * a * (1 + .15 * Math.sin(t * 5)));
  mit(g, x, y, s, 0, () => {
    const P = [[-70, -70], [70, -70], [122, -14], [0, 124], [-122, -14]]; poly(g, P); fuell(g, '#2f9df2');
    const q = (p, c) => { poly(g, p); fuell(g, c); };
    q([[-70, -70], [-122, -14], [-56, -14]], '#8fe0ff'); q([[-70, -70], [-56, -14], [0, -70]], '#c8f3ff'); q([[0, -70], [-56, -14], [56, -14]], '#66c9ff'); q([[0, -70], [56, -14], [70, -70]], '#a9eaff'); q([[70, -70], [56, -14], [122, -14]], '#3ba5f0');
    q([[-122, -14], [-56, -14], [0, 124]], '#4fb9fb'); q([[-56, -14], [56, -14], [0, 124]], '#1f86dd'); q([[56, -14], [122, -14], [0, 124]], '#1766b8');
    poly(g, P); kontur(g, 8); linie(g, [[-122, -14], [122, -14]], 4, 'rgba(10,20,60,.5)');
    for (let i = 0; i < 4; i++) { const f = Math.max(0, Math.sin(t * 3.1 + i * 1.7)) ** 8, p = [[-60, -60], [90, -20], [-20, 60], [40, -66]][i]; funke(g, p[0], p[1], 46 * f); }
  });
}
function funke(g, x, y, r, c = '#ffffff') { if (r < 1) return; g.fillStyle = c; g.beginPath(); for (let i = 0; i < 8; i++) { const a = i * TAU / 8, q = i % 2 ? r * .16 : r; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); g.fill(); }

// ---------- Kommissar Falk ----------
const HAUT = '#f0bd94', HAUT2 = '#d99a72', HAAR = '#3b2a2c', MANTEL = '#c69a5f', MANTEL2 = '#9d7545', HUT = '#7d5f41';
function falkKopf(g, o = {}) { // Ursprung: Gesichtsmitte, Höhe ca. 330 mit Hut
  const { dreh = 0, lid = .28, braue = 0, mund = 0, lach = 0, bx = 0, by = 0, hut = true, hinten = 0, schock = 0 } = o, d = dreh * 34;
  if (!hut) { weich(g, [[-92, 20], [-100, -70], [-60, -138], [20, -150], [84, -116], [102, -50], [92, 20]], true, .5); form(g, HAAR); }
  for (const s of [-1, 1]) { const x = s * 94 - d * .8; kreis(g, x, 6, 22, 30); form(g, HAUT); kreis(g, x, 6, 9, 15); fuell(g, HAUT2); }
  weich(g, [[-88, -70], [0, -96], [88, -70], [94, 20], [80, 92], [34, 126], [-34, 126], [-80, 92], [-94, 20]], true, .42); form(g, hinten ? HAAR : HAUT);
  if (hinten) { g.save(); g.clip(); g.fillStyle = HAUT; g.fillRect(-100, 84, 200, 80); g.restore(); linie(g, [[-70, 88], [70, 88]], 6, K); }
  else {
    g.save(); g.clip();
    weich(g, [[-110, 40], [-60, 62], [0, 70], [60, 62], [110, 40], [110, 150], [-110, 150]]); fuell(g, 'rgba(120,84,78,.38)'); // Bartschatten
    g.fillStyle = 'rgba(150,80,50,.22)'; g.fillRect(52 + d, -100, 80, 260);
    for (const s of [-1, 1]) { g.fillStyle = mix(HAAR, '#b9b4b4', .55); g.beginPath(); g.moveTo(s * 100, -90); g.lineTo(s * 72 + d * .3, -80); g.lineTo(s * 80 + d * .3, 6); g.lineTo(s * 100, 14); g.fill(); }
    if (!hut) { weich(g, [[-110, -110], [-84, -58], [-20, -74], [50, -66], [96, -50], [110, -120]], true, .5); fuell(g, HAAR); }
    g.restore();
    for (const s of [-1, 1]) { // Augen
      const x = s * 40 + d, y = -8, R = 23 + schock * 9;
      g.beginPath(); g.moveTo(x - 24, y + 26); g.quadraticCurveTo(x, y + 40, x + 24, y + 26); kontur(g, 5, rgba('#8f5a48', .75)); // Augenringe
      g.save(); kreis(g, x, y, R + 1, R); fuell(g, '#fffdf6'); g.clip(); kreis(g, x + bx * 10, y + by * 8, lerp(11, 6.5, schock)); fuell(g, '#241a22'); kreis(g, x + bx * 10 - 4, y + by * 8 - 4, 3.2); fuell(g, '#fff');
      const h = y - R + (R * 2) * lid * (1 - schock); g.fillStyle = HAUT2; g.fillRect(x - 36, y - 50, 72, h - y + 50); linie(g, [[x - 36, h], [x + 36, h]], 6, K); g.restore(); kreis(g, x, y, R + 1, R); kontur(g, 5.5);
      const b = braue * 14; g.beginPath(); g.moveTo(x - s * 30 * -1, y - 34 - schock * 22 - b * -.3); g.lineTo(x - s * 26, y - 32 - schock * 22 + b); g.lineWidth = 17; g.lineCap = 'round'; g.strokeStyle = HAAR; g.stroke();
    }
    weich(g, [[-15 + d * 1.35, -4], [13 + d * 1.35, -4], [30 + d * 1.5, 40], [4 + d * 1.5, 54], [-24 + d * 1.4, 42]], true, .5); form(g, '#e8a87c', 6); // Nase
    const m = d * 1.2; if (mund > .04) { weich(g, [[m - 24, 84], [m + 24, 84], [m + 18, 88 + 34 * mund], [m - 18, 88 + 34 * mund]], true, .6); form(g, '#6e2530', 5.5); } else { g.beginPath(); g.moveTo(m - 22, 92 - lach * 4); g.quadraticCurveTo(m, 92 + lach * 14, m + 22, 92 - lach * 4); kontur(g, 6); }
    weich(g, [[m, 54], [m + 34, 58], [m + 58, 82], [m + 24, 80], [m, 74], [m - 24, 80], [m - 58, 82], [m - 34, 58]], true, .5); form(g, HAAR, 5.5); // Schnauzer
  }
  if (hut) { const hy = -58 - schock * 26;
    weich(g, [[-86, hy - 4], [-84, hy - 92], [-40, hy - 124], [0, hy - 108], [40, hy - 124], [84, hy - 92], [86, hy - 4]], true, .45); form(g, HUT);
    g.save(); g.clip(); g.fillStyle = '#2d2230'; g.fillRect(-100, hy - 40, 200, 40); g.fillStyle = 'rgba(40,20,20,.22)'; g.fillRect(38, hy - 130, 60, 130); g.restore();
    weich(g, [[-150, hy + 6], [-70, hy - 14], [0, hy - 10], [70, hy - 14], [150, hy + 6], [80, hy + 24], [0, hy + 30], [-80, hy + 24]], true, .5); form(g, HUT); }
}
function hand(g, x, y, r = 25) { kreis(g, x, y, r); form(g, HAUT); }
function falk(g, o = {}) { // Ganzkörper, Ursprung: Boden Mitte, Höhe ca. 980
  const { ph = 0, geh = 0, l = [-150, -420], r = [150, -420], atem = 0 } = o, y = Math.sin(atem * 2) * 3 - Math.abs(Math.sin(ph)) * 10 * geh;
  for (const s of [-1, 1]) { const f = Math.sin(ph + (s > 0 ? Math.PI : 0)) * geh, fx = s * 44 + f * 70, fy = -Math.max(0, Math.cos(ph + (s > 0 ? Math.PI : 0))) * geh * 40; rohr(g, [[s * 46, -300], [s * 48 + f * 40, -160], [fx, fy - 30]], 62, '#3a3f5c'); weich(g, [[fx - 40, fy - 34], [fx + 24, fy - 38], [fx + 66, fy - 12], [fx + 64, fy], [fx - 42, fy]], true, .35); form(g, '#2a1d20'); }
  mit(g, 0, y, 1, 0, () => {
    const arm = (s, h) => { const a = [s * 124, -640], e = gelenk(a[0], a[1], h[0], h[1], 150, 150, h[1] < -560 ? s : (s > 0 ? -1 : 1) * (o.ell ?? 1)); rohr(g, [a, e, h], 72, s > 0 ? MANTEL2 : MANTEL); const w = Math.atan2(h[1] - e[1], h[0] - e[0]); mit(g, h[0], h[1], 1, w, () => { rr(g, -26, -42, 26, 84, 8); form(g, MANTEL2); }); hand(g, h[0] + Math.cos(w) * 22, h[1] + Math.sin(w) * 22, 32); };
    if (o.armHinten) arm(-1, l);
    weich(g, [[-60, -712], [60, -712], [138, -672], [150, -520], [140, -360], [176, -190], [60, -176], [0, -182], [-60, -176], [-176, -190], [-140, -360], [-150, -520], [-138, -672]], true, .32); form(g, MANTEL);
    g.save(); g.clip(); g.fillStyle = MANTEL2; g.beginPath(); g.moveTo(70, -720); g.lineTo(210, -720); g.lineTo(210, -150); g.lineTo(96, -150); g.lineTo(84, -420); g.fill(); g.restore();
    if (!o.hinten) {
      poly(g, [[-44, -716], [44, -716], [0, -560]]); form(g, '#f4efe4', 6); poly(g, [[-13, -700], [13, -700], [18, -610], [0, -580], [-16, -612]]); form(g, '#a32f3c', 5); // Hemd, Krawatte
      for (const s of [-1, 1]) { poly(g, [[s * 40, -724], [s * 104, -690], [s * 84, -610], [s * 6, -540]]); form(g, s > 0 ? MANTEL2 : '#d6ab6f', 6); }
      linie(g, [[2, -540], [2, -190]], 6, K); for (const q of [-500, -330]) for (const s of [-1, 1]) { kreis(g, s * 34, q, 9); form(g, '#5d4128', 4); }
    } else linie(g, [[0, -400], [0, -190]], 6, K);
    rr(g, -146, -434, 292, 40, 10); form(g, MANTEL2, 6); if (!o.hinten) { rr(g, -26, -442, 52, 56, 8); form(g, '#5d4128', 6); }
    if (!o.armHinten) arm(-1, l); arm(1, r);
    if (o.inHand) o.inHand(g, l, r);
    mit(g, (o.kx ?? 0), -826 + (o.ky ?? 0), 1, o.neig ?? 0, () => { rr(g, -40, 90, 80, 50, 12); falkKopf(g, o); });
  });
}
