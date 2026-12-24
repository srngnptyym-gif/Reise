// ---------- Kopf: ein Baukasten für alle Menschen im Film. Ursprung: Gesichtsmitte, Höhe ca. 230 ohne Hut ----------
function auge2(g, x, y, R, o) { // ein Auge mit Lid; o: bx, by, lid, schock, zu, haut
  if (o.zu) { g.beginPath(); g.moveTo(x - R * 1.1, y + (o.zu > 0 ? -2 : 6)); g.quadraticCurveTo(x, y + (o.zu > 0 ? 20 : -16), x + R * 1.1, y + (o.zu > 0 ? -2 : 6)); kontur(g, 6.5); return; }
  const r = R * (1 + o.schock * .42); g.save(); kreis(g, x, y, r + 1, r); fuell(g, '#fffdf6'); g.clip(); const p = lerp(R * .5, R * .27, o.schock), px = x + o.bx * R * .45, py = y + o.by * R * .36; kreis(g, px, py, p); fuell(g, '#241a22'); kreis(g, px - p * .35, py - p * .35, p * .3); fuell(g, '#fff');
  const h = y - r + r * 2 * o.lid * (1 - o.schock); if (h > y - r + 1) { g.fillStyle = o.haut; g.fillRect(x - r * 2, y - r * 2, r * 4, h - y + r * 2); linie(g, [[x - r * 2, h], [x + r * 2, h]], 5.5, K); } g.restore(); kreis(g, x, y, r + 1, r); kontur(g, 5.5);
}
function kopf(g, o = {}) {
  const { haut = '#f3c49d', haut2 = '#d99a72', haar = '#2b2028', b = 1, dreh = 0, lid = .18, braue = 0, dick = KINO ? 10 : 15, mund = 0, lach = .3, bx = 0, by = 0, schock = 0, bart = '', frisur = 'kurz', hut = '', nase = KINO ? .66 : 1, nasef = '#eaa980', brille = 0, zu = 0, zwink = 0, wange = 0, kinn = 0, hinten = 0, schweiss = 0 } = o;
  const d = dreh * 32, B = 88 * b;
  if (hut === 'dame') { weich(g, [[-B - 26, 40], [-B - 34, -60], [0, -150], [B + 34, -60], [B + 26, 40], [0, 70]], true, .5); form(g, haar); }
  for (const s of [-1, 1]) { const x = s * (B + 4) - d * .8; kreis(g, x, 8, 20, 28); form(g, haut); kreis(g, x, 8, 8, 14); fuell(g, haut2); }
  weich(g, [[-B * .93, -70], [0, -98], [B * .93, -70], [B, 16], [B * .84, 82 + kinn * 10], [B * .36, 120 + kinn * 24], [-B * .36, 120 + kinn * 24], [-B * .84, 82 + kinn * 10], [-B, 16]], true, .42); form(g, hinten ? haar : haut);
  if (hinten) { g.save(); g.clip(); g.fillStyle = haut; g.fillRect(-140, 84, 280, 90); g.restore(); linie(g, [[-B * .8, 86], [B * .8, 86]], 6, K); }
  else {
    g.save(); g.clip(); g.fillStyle = 'rgba(150,80,50,.2)'; g.fillRect(B * .58 + d, -100, 120, 300);
    if (wange) for (const s of [-1, 1]) { kreis(g, s * B * .62 + d, 44, 24, 17); fuell(g, `rgba(235,90,80,${.32 * wange})`); }
    if (bart === 'voll') { weich(g, [[-B - 20, 6], [-B * .72, 34], [-B * .5, 62], [d, 52], [B * .5, 62], [B * .72, 34], [B + 20, 6], [B + 20, 200], [-B - 20, 200]], true, .3); fuell(g, haar); }
    if (bart === 'stoppel') { weich(g, [[-120, 44], [0, 74], [120, 44], [120, 170], [-120, 170]]); fuell(g, 'rgba(90,70,80,.28)'); }
    g.restore();
    if (bart === 'voll') { weich(g, [[-B * .9, 60], [-B * .6, 112], [-20, 176], [20, 176], [B * .6, 112], [B * .9, 60], [B * .3, 116], [-B * .3, 116]], true, .5); form(g, haar, 6); }
    if (bart === 'spitz') { weich(g, [[d - 30, 98], [d + 30, 98], [d + 12, 156], [d - 6, 164]], true, .4); form(g, haar, 6); }
  }
  // Haare
  if (!hinten) {
    if (frisur === 'scheitel') { weich(g, [[-B - 8, 4], [-B - 12, -78], [-52, -140], [26, -142], [B + 4, -96], [B + 9, 2], [B - 12, -44], [B * .5, -72], [-24, -96], [-B * .6, -62], [-B + 12, -30]], true, .42); form(g, haar); g.beginPath(); g.moveTo(-26, -98); g.quadraticCurveTo(-34, -120, -28, -138); kontur(g, 5); g.beginPath(); g.moveTo(8, -94); g.quadraticCurveTo(50, -112, 76, -84); g.lineWidth = 6; g.strokeStyle = 'rgba(255,255,255,.2)'; g.stroke(); }
    else if (frisur === 'locke') { weich(g, [[-B - 8, 4], [-B - 10, -84], [-30, -142], [50, -134], [B + 8, -84], [B + 8, 0], [B - 14, -48], [44, -70], [34, -28], [4, -60], [-34, -84], [-B + 14, -36]], true, .4); form(g, haar); }
    else if (frisur === 'glatze') { for (const s of [-1, 1]) { weich(g, [[s * (B + 8), 12], [s * (B + 16), -26], [s * (B - 4), -62], [s * (B - 16), -18]], true, .5); form(g, haar, 6); } g.beginPath(); g.moveTo(-34, -80); g.quadraticCurveTo(-10, -92, 16, -88); g.lineWidth = 8; g.strokeStyle = 'rgba(255,255,255,.45)'; g.lineCap = 'round'; g.stroke(); }
    else if (frisur === 'wild') { weich(g, [[-B - 26, 20], [-B - 40, -50], [-B - 6, -120], [-30, -160], [40, -156], [B + 10, -116], [B + 40, -46], [B + 24, 20], [B - 8, -40], [20, -78], [-40, -76], [-B + 8, -34]], true, .55); form(g, haar); }
    else if (frisur === 'dame') { weich(g, [[-B - 16, 20], [-B - 22, -70], [-40, -140], [40, -140], [B + 22, -70], [B + 16, 20], [B - 8, -34], [0, -80], [-B + 8, -34]], true, .5); form(g, haar); }
    else if (frisur === 'kurz') { weich(g, [[-B - 6, -4], [-B - 6, -80], [-30, -128], [40, -126], [B + 6, -78], [B + 6, -4], [B - 12, -44], [0, -76], [-B + 12, -44]], true, .42); form(g, haar); }
    // Gesicht
    const R = KINO ? 17.5 : 21, ax = 37 * Math.min(1.12, b); for (const s of [-1, 1]) { const x = s * ax + d, y = -10, z = zwink && s === 1 ? -1 : zu; auge2(g, x, y, R, { bx, by, lid, schock, zu: z, haut: haut2 });
      const br = braue * 13, hoch = schock * 24; linie(g, [[x + s * 26, y - 33 - hoch + br * .2], [x, y - 40 - hoch], [x - s * 24, y - 32 - hoch + br]], dick, o.brauenf ?? haar); }
    if (brille) for (const s of [-1, 1]) { kreis(g, s * ax + d, -8, 32); g.fillStyle = 'rgba(200,235,255,.25)'; g.fill(); kontur(g, 6, brille === 1 ? '#d5a63f' : K); } if (brille) linie(g, [[d - 8, -10], [d + 8, -10]], 6, brille === 1 ? '#d5a63f' : K);
    weich(g, [[-13 * nase + d * 1.35, -2], [12 * nase + d * 1.35, -2], [27 * nase + d * 1.5, 32 * nase], [4 + d * 1.5, 46 * nase], [-22 * nase + d * 1.4, 34 * nase]], true, .5); form(g, nasef, 6);
    const m = d * 1.2, my = 82 + (nase > 1.1 ? 6 : 0); if (mund > .04) { weich(g, [[m - 25, my - 6], [m + 25, my - 6], [m + 18, my + 34 * mund], [m - 18, my + 34 * mund]], true, .6); form(g, '#6e2530', 5.5); } else { g.beginPath(); g.moveTo(m - 28, my - lach * 7); g.quadraticCurveTo(m, my + lach * 22, m + 28, my - lach * 7); kontur(g, 6); }
    if (bart === 'schnurr' || bart === 'spitz') { for (const s of [-1, 1]) { const q = o.bartw ?? 0; weich(g, [[m, 50], [m + s * 26, 52], [m + s * 56, 66], [m + s * 82, 40 - q * 14], [m + s * 74, 66], [m + s * 48, 82], [m + s * 16, 72], [m, 66]], true, .5); form(g, haar, 5.5); } }
    if (bart === 'busch' || bart === 'voll') { weich(g, [[m, 50], [m + 36, 52], [m + 66, 86], [m + 30, 82], [m, 76], [m - 30, 82], [m - 66, 86], [m - 36, 52]], true, .5); form(g, bart === 'voll' ? mix(haar, '#ffffff', .18) : haar, 5.5); }
    if (schweiss) { weich(g, [[-B + 4, -58 + schweiss * 26], [-B + 18, -32 + schweiss * 26], [-B + 4, -20 + schweiss * 26], [-B - 10, -32 + schweiss * 26]], true, .5); form(g, '#a8e2ff', 5); }
  }
  // Hüte
  const hy = -62 - schock * 26; if (hut) mit(g, d * .3, hy, [b, 1], o.hutr ?? 0, () => {
    if (hut === 'kepi') { poly(g, [[-88, 8], [-80, -92], [80, -92], [88, 8]]); form(g, o.hutf ?? '#23305e'); g.save(); g.clip(); g.fillStyle = 'rgba(5,8,30,.3)'; g.fillRect(34, -100, 80, 120); g.fillStyle = '#d5a63f'; g.fillRect(-100, -20, 200, 14); g.restore(); kreis(g, 0, -92, 80, 14); form(g, mix(o.hutf ?? '#23305e', '#ffffff', .12)); if (!hinten) { kreis(g, 0, -50, 17); form(g, '#d5a63f', 5); weich(g, [[-84, 4], [84, 4], [70, 28], [0, 38], [-70, 28]], true, .4); form(g, '#15172a'); } }
    if (hut === 'barett') { weich(g, [[-96, 10], [-128, -26], [-80, -76], [20, -90], [112, -56], [104, 4], [0, 14]], true, .5); form(g, o.hutf ?? '#8c2f3f'); linie(g, [[4, -88], [10, -108]], 11, K); }
    if (hut === 'schieber') { weich(g, [[-94, 6], [-96, -54], [-20, -84], [70, -70], [98, -20], [94, 6]], true, .45); form(g, o.hutf ?? '#5d6b8c'); weich(g, [[-60, 2], [96, 2], [112, 22], [40, 26]], true, .4); form(g, mix(o.hutf ?? '#5d6b8c', '#000000', .3)); }
    if (hut === 'zylinder') { poly(g, [[-76, 4], [-84, -170], [84, -170], [76, 4]]); form(g, '#23243a'); g.fillStyle = '#7b2a38'; g.fillRect(-77, -34, 154, 30); weich(g, [[-134, 4], [0, -10], [134, 4], [90, 24], [0, 28], [-90, 24]], true, .5); form(g, '#23243a'); }
    if (hut === 'melone') { weich(g, [[-86, 4], [-84, -60], [0, -104], [84, -60], [86, 4]], true, .5); form(g, o.hutf ?? '#3a2d35'); weich(g, [[-122, 0], [0, -8], [122, 0], [84, 22], [0, 26], [-84, 22]], true, .5); form(g, o.hutf ?? '#3a2d35'); }
    if (hut === 'stroh') { rr(g, -80, -74, 160, 78, 6); form(g, '#ecd08a'); g.fillStyle = '#28407c'; g.fillRect(-77, -32, 154, 26); weich(g, [[-132, 0], [0, -8], [132, 0], [90, 20], [0, 24], [-90, 20]], true, .5); form(g, '#ecd08a'); }
    if (hut === 'zweispitz') { weich(g, [[-168, 20], [-110, -52], [0, -122], [110, -52], [168, 20], [60, 2], [-60, 2]], true, .42); form(g, '#1d2036'); kreis(g, 0, -56, 20); form(g, '#e8e6e0', 5); kreis(g, 0, -56, 11); fuell(g, '#c8283c'); weich(g, [[-16, -110], [-24, -176], [0, -206], [24, -176], [16, -110]], true, .5); form(g, '#d5354a'); }
    if (hut === 'dame') { kreis(g, 0, -10, 156, 34); form(g, o.hutf ?? '#7a5aa8'); weich(g, [[-80, -16], [-70, -78], [0, -94], [70, -78], [80, -16]], true, .5); form(g, o.hutf ?? '#7a5aa8'); weich(g, [[40, -60], [90, -150], [150, -140], [120, -90], [70, -40]], true, .5); form(g, '#f3e6d0', 6); }
  });
}
// ---------- Körper. Ursprung: Boden Mitte, Kopfmitte bei -780 ----------
function person(g, o = {}) {
  const { kleid = 'anzug', c = '#4a4f73', c2 = mix(c, '#0a0b22', .3), hose = '#33364f', schuh = '#241b22', dick = 1, geh = 0, ph = 0, atem = 0, l = [-150, -380], r = [150, -380], hinten = 0, haut = o.kopf?.haut ?? '#f3c49d', neig = 0, ky = 0 } = o, y = Math.sin(atem * 2) * 3 - Math.abs(Math.sin(ph)) * 11 * geh, D = dick, lang = kleid === 'kittel' ? -190 : kleid === 'mantel' ? -150 : kleid === 'kleid' ? -10 : -330;
  if (kleid !== 'kleid') for (const s of [-1, 1]) { const q = ph + (s > 0 ? Math.PI : 0), f = Math.sin(q) * geh, fx = s * 42 * D + f * 74, fy = -Math.max(0, Math.cos(q)) * geh * 42; rohr(g, [[s * 42 * D, -330], [s * 44 * D + f * 42, -170], [fx, fy - 30]], 60 * Math.min(1.2, D), kleid === 'latz' ? c : hose); weich(g, [[fx - 38, fy - 34], [fx + 22, fy - 38], [fx + 62, fy - 12], [fx + 60, fy], [fx - 40, fy]], true, .35); form(g, schuh); }
  mit(g, 0, y, 1, neig, () => {
    const af = kleid === 'latz' ? '#c9574a' : c, af2 = kleid === 'latz' ? '#9c3f3a' : c2, arm = (s, h) => { const a = [s * 104 * D, -606], e = gelenk(a[0], a[1], h[0], h[1], 150, 150, (h[1] < -540 ? s : -s) * (o.ell ?? 1)); rohr(g, [a, e, h], 62, s > 0 ? af2 : af); const w = Math.atan2(h[1] - e[1], h[0] - e[0]); kreis(g, h[0] + Math.cos(w) * 18, h[1] + Math.sin(w) * 18, 29); form(g, haut); };
    if (o.armHinten) { arm(-1, l); if (o.armHinten > 1) arm(1, r); }
    const S = 116 * D, U = kleid === 'kleid' ? 210 : lang > -300 ? 142 * D : 112 * D;
    weich(g, [[-54, -668], [54, -668], [S, -634], [S + 8, -500], [(S + U) / 2, -340], [U, lang], [0, lang + 8], [-U, lang], [-(S + U) / 2, -340], [-S - 8, -500], [-S, -634]], true, .3); form(g, kleid === 'latz' ? '#c9574a' : c);
    g.save(); g.clip(); g.fillStyle = kleid === 'latz' ? '#9c3f3a' : c2; g.beginPath(); g.moveTo(S * .55, -680); g.lineTo(S + 160, -680); g.lineTo(S + 160, 20); g.lineTo(U * .62, 20); g.lineTo(S * .62, -400); g.fill();
    if (kleid === 'latz') { g.fillStyle = c; g.fillRect(-S * .62, -540, S * 1.24, 260); g.fillRect(-S - 40, -430, 2 * S + 80, 260); g.fillRect(-S * .6, -680, 30, 160); g.fillRect(S * .6 - 30, -680, 30, 160); g.fillStyle = c2; g.fillRect(S * .3, -430, S, 260); }
    g.restore();
    if (kleid === 'latz') { rr(g, -S * .62, -540, S * 1.24, 116, 8); kontur(g, 6); rr(g, -34, -512, 68, 56, 8); kontur(g, 5); }
    if (!hinten) {
      if (kleid === 'kittel') { poly(g, [[-40, -672], [40, -672], [0, -600]]); form(g, '#5d6b8c', 6); for (const s of [-1, 1]) { poly(g, [[s * 38, -678], [s * 78, -650], [s * 8, -566]]); form(g, s > 0 ? c2 : '#ffffff', 6); } linie(g, [[2, -566], [2, lang + 6]], 6, K); for (const q of [-520, -430, -340]) { kreis(g, -14, q, 8); form(g, '#9aa3bd', 4); } rr(g, 36, -390, 62, 70, 6); kontur(g, 5); }
      if (kleid === 'anzug' || kleid === 'mantel') { poly(g, [[-42, -672], [42, -672], [0, -500]]); form(g, '#f4efe4', 6); if (o.fliege) { poly(g, [[-30, -652], [0, -636], [30, -652], [30, -618], [0, -634], [-30, -618]]); form(g, o.fliege, 5); } else { poly(g, [[-12, -656], [12, -656], [16, -570], [0, -540], [-14, -572]]); form(g, o.schlips ?? '#a32f3c', 5); } for (const s of [-1, 1]) { poly(g, [[s * 38, -680], [s * 92, -648], [s * 72, -570], [s * 4, -478]]); form(g, s > 0 ? c2 : mix(c, '#ffffff', .1), 6); } linie(g, [[2, -478], [2, lang + 6]], 6, K); for (const q of [-440, -390]) { kreis(g, 18, q, 7); form(g, '#1b1426', 3); } }
      if (kleid === 'uniform') { linie(g, [[0, -660], [0, lang + 6]], 6, K); for (const q of [-600, -530, -390]) for (const s of [-1, 1]) { kreis(g, s * 30, q, 10); form(g, '#ffcf3a', 4); } rr(g, -48, -690, 96, 36, 8); form(g, c2, 6); }
      if (kleid === 'pulli') { g.save(); weich(g, [[-54, -668], [54, -668], [S, -634], [S + 8, -500], [U, lang], [-U, lang], [-S - 8, -500], [-S, -634]], true, .3); g.clip(); g.fillStyle = '#28407c'; for (let i = 0; i < 9; i++) g.fillRect(-200, -640 + i * 38, 400, 15); g.restore(); }
    }
    if (kleid === 'uniform') { rr(g, -U - 6, -472, 2 * U + 12, 34, 8); form(g, '#15172a', 6); if (!hinten) { rr(g, -20, -478, 40, 46, 6); form(g, '#d5a63f', 5); } }
    if (!o.armHinten) { arm(-1, l); arm(1, r); }
    if (o.inHand) o.inHand(g, l, r);
    const kt = kopfTanz(o); mit(g, (o.kx ?? 0) + kt.x, -790 + ky + kt.y, 1, (o.kr ?? 0) + kt.r, () => { kopf(g, { ...o.kopf, hinten: hinten || o.kopf?.hinten }); if (o.aufKopf) o.aufKopf(g); });
  });
}
// ---------- Besetzung ----------
const PERU = { bart: 'schnurr', frisur: 'scheitel', haar: '#2b2028', nase: 1.1, dick: 17 };
const peruggia = (g, o = {}) => person(g, { kleid: 'kittel', c: '#eef1f7', c2: '#c3cade', hose: '#4a4458', ...o, kopf: { ...PERU, ...o.kopf } });
const waerter = (g, o = {}) => person(g, { kleid: 'uniform', c: '#3c5a4c', dick: 1.22, hose: '#26352f', ...o, kopf: { hut: 'kepi', hutf: '#2e463b', bart: 'busch', haar: '#8d8791', b: 1.12, nase: 1.25, wange: 1, frisur: 'kurz', ...o.kopf } });
const polizist = (g, o = {}) => person(g, { kleid: 'uniform', c: '#2b3a72', dick: 1.05, hose: '#1d2547', ...o, kopf: { hut: 'kepi', bart: 'schnurr', haar: '#6b4a30', nase: 1.05, frisur: 'kurz', ...o.kopf } });
const maler = (g, o = {}) => person(g, { kleid: 'mantel', c: '#7a5a8c', hose: '#3a3048', fliege: '#e0b04a', ...o, kopf: { hut: 'barett', bart: 'voll', haar: '#a8652f', frisur: 'wild', brille: 0, ...o.kopf } });
const klempner = (g, o = {}) => person(g, { kleid: 'latz', c: '#3f6cb0', dick: 1.3, ...o, kopf: { hut: 'schieber', hutf: '#c9574a', bart: 'busch', haar: '#5b3420', b: 1.15, nase: 1.4, nasef: '#ee9a7c', wange: 1, lach: 1, frisur: 'kurz', ...o.kopf } });
const dichter = (g, o = {}) => person(g, { kleid: 'anzug', c: '#6a5348', dick: 1.3, hose: '#40342f', fliege: '#a32f3c', ...o, kopf: { b: 1.16, kinn: 1, frisur: 'scheitel', haar: '#3d2a22', nase: .95, wange: 1, dick: 10, ...o.kopf } });
const haendler = (g, o = {}) => person(g, { kleid: 'anzug', c: '#5b3a5a', dick: 1.1, hose: '#3a2a3e', schlips: '#d5a63f', ...o, kopf: { frisur: 'glatze', bart: 'voll', haar: '#c9c6cf', brille: 1, nase: 1.1, ...o.kopf } });
const carabiniere = (g, o = {}) => person(g, { kleid: 'uniform', c: '#262b4c', hose: '#1d2036', ...o, kopf: { hut: 'zweispitz', bart: 'schnurr', haar: '#1f1a22', braue: .7, lach: -.3, frisur: 'kurz', ...o.kopf } });
function picasso(g, o = {}) { person(g, { kleid: 'pulli', c: '#f4efe4', c2: '#cfcbd2', hose: '#2f3350', ...o, kopf: { frisur: 'locke', haar: '#17141f', bx: 0, ...o.kopf } }); }
function kubismus(g, t = 0) { // Picassos Gesicht, wie er es selbst gemalt hätte
  const Q = [['#e8b05a', [[-110, -120], [6, -150], [-10, 10], [-120, -10]]], ['#5a93b8', [[6, -150], [116, -96], [104, 20], [-10, 10]]], ['#d9694e', [[-120, -10], [-10, 10], [16, 140], [-84, 118]]], ['#f3dcae', [[-10, 10], [104, 20], [92, 108], [16, 140]]]]; for (const [c, p] of Q) { poly(g, p); form(g, c); }
  poly(g, [[-110, -120], [6, -150], [116, -96], [70, -86], [40, -40], [10, -100], [-70, -86]]); form(g, '#17141f'); for (let i = 0; i < 5; i++) linie(g, [[30 + i * 15, 38 + i * 3], [36 + i * 14, 92 - i * 2]], 5, 'rgba(60,30,30,.5)');
  const b = Math.sin(t * 5) * .5; kreis(g, -56, -48, 36, 22); form(g, '#fffdf6', 6); kreis(g, -56 + b * 12, -48, 12); fuell(g, K); mit(g, 58, -6, 1, 1.2, () => { kreis(g, 0, 0, 34, 20); form(g, '#fffdf6', 6); kreis(g, b * 10, 0, 11); fuell(g, K); }); poly(g, [[-6, -70], [44, 34], [-14, 40]]); form(g, '#f0c890', 6); poly(g, [[-52, 82], [6, 70], [40, 92], [-6, 100]]); form(g, '#a32f3c', 6); poly(g, [[-140, -30], [-116, -20], [-118, 30], [-146, 14]]); form(g, '#e8b05a', 6);
}
// ---------- Die Mona Lisa. Ursprung Bildmitte, Tafel 320 x 460 ----------
function mona(g, o = {}) {
  const { bx = 0, by = 0, lid = .3, lach = .45, mund = 0, schock = 0, zwink = 0, zu = 0, rahmen = 1, glas = 0, brille = 0, kr = 0, muede = 0, rot = 0 } = o;
  if (rahmen) { rr(g, -224, -294, 448, 588, 12); form(g, '#c9922f', 9); rr(g, -206, -276, 412, 552, 6); form(g, '#f0c65c', 5); rr(g, -184, -254, 368, 508, 4); form(g, '#a87324', 6); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { kreis(g, a * 206, b * 276, 30); form(g, '#f0c65c', 6); kreis(g, a * 206, b * 276, 13); form(g, '#c9922f', 5); } for (const s of [-1, 1]) { kreis(g, 0, s * 276, 40, 18); form(g, '#f0c65c', 6); kreis(g, s * 206, 0, 18, 40); form(g, '#f0c65c', 6); } }
  rr(g, -160, -230, 320, 460, 4); fuell(g, '#7d8f6a'); g.save(); g.clip(); g.fillStyle = verlauf(g, -230, 120, '#7ea394', '#d9c67e'); g.fillRect(-160, -230, 320, 360);
  weich(g, [[-180, -60], [-140, -130], [-108, -84], [-84, -120], [-50, -50], [-60, 60], [-180, 60]], true, .3); fuell(g, '#6f8f86'); weich(g, [[180, -40], [150, -120], [118, -70], [92, -104], [60, -30], [70, 80], [180, 80]], true, .3); fuell(g, '#7a9382'); weich(g, [[-180, 10], [-60, -10], [180, 6], [180, 140], [-180, 140]], true, .4); fuell(g, '#8c8450'); 
  weich(g, [[-160, 70], [-118, 36], [-140, 8], [-96, -14], [-84, -6], [-120, 14], [-96, 40], [-128, 84]], true, .5); fuell(g, '#d9c67e'); weich(g, [[160, 40], [112, 20], [140, -4], [104, -22], [98, -10], [120, 0], [92, 24], [160, 62]], true, .5); fuell(g, '#7fa8a0'); g.fillStyle = '#6b5a34'; g.fillRect(-160, 78, 320, 14);
  // Kleid, Haar, Gesicht
  weich(g, [[-52, 40], [52, 40], [128, 86], [160, 180], [170, 260], [-170, 260], [-160, 180], [-128, 86]], true, .4); form(g, '#3f4a34', 5); weich(g, [[-46, 38], [46, 38], [58, 66], [0, 96], [-58, 66]], true, .5); form(g, '#e6bd80', 4);
  mit(g, 0, 40, 1, kr, () => { g.translate(0, -40);
    weich(g, [[0, -198], [62, -176], [88, -100], [92, 0], [84, 76], [44, 60], [-44, 60], [-84, 76], [-92, 0], [-88, -100], [-62, -176]], true, .45); form(g, '#4a2c1c', 5);
    weich(g, [[0, -170], [50, -148], [64, -84], [54, -22], [24, 22], [0, 30], [-24, 22], [-54, -22], [-64, -84], [-50, -148]], true, .5); form(g, '#f0cb91', 5); g.save(); g.clip(); g.fillStyle = 'rgba(160,100,50,.22)'; g.fillRect(28, -180, 60, 240); if (rot) for (const s of [-1, 1]) { kreis(g, s * 38, -42, 17, 11); fuell(g, `rgba(230,80,70,${.5 * rot})`); } g.restore();
    for (const s of [-1, 1]) { weich(g, [[0, -182], [s * 40, -166], [s * 70, -110], [s * 66, -40], [s * 56, -76], [s * 38, -124], [0, -160]], true, .5); fuell(g, '#4a2c1c'); } g.beginPath(); g.moveTo(-88, -96); g.quadraticCurveTo(0, -176, 88, -96); g.lineWidth = 4; g.strokeStyle = 'rgba(30,14,10,.6)'; g.stroke();
    for (const s of [-1, 1]) auge2(g, s * 27, -86, 17, { bx, by, lid: lerp(lid, .62, muede), schock, zu: zwink && s === 1 ? -1 : zu, haut: '#d9a866' });
    if (brille) { for (const s of [-1, 1]) { rr(g, s * 30 - 27, -106, 54, 38, 12); form(g, '#14151f', 5); linie(g, [[s * 30 - 12, -96], [s * 30 - 2, -80]], 5, 'rgba(255,255,255,.55)'); } linie(g, [[-6, -94], [6, -94]], 8, K); }
    g.beginPath(); g.moveTo(-4, -74); g.quadraticCurveTo(-10, -50, -9, -40); g.quadraticCurveTo(0, -30, 10, -38); kontur(g, 5);
    if (mund > .04) { kreis(g, 0, -10 + mund * 6, 13 + mund * 5, 4 + mund * 17); form(g, '#7a2a30', 5); } else { g.beginPath(); g.moveTo(-23, -14 - lach * 6); g.quadraticCurveTo(0, -12 + lach * 16, 24, -16 - lach * 9); kontur(g, 5.5); }
  });
  // Hände
  weich(g, [[-140, 200], [-60, 160], [30, 168], [44, 196], [-40, 214], [-130, 250]], true, .5); form(g, '#a8762f', 5); weich(g, [[150, 210], [70, 170], [-20, 172], [-34, 196], [50, 220], [140, 256]], true, .5); form(g, '#b98436', 5); weich(g, [[-44, 170], [10, 160], [46, 176], [36, 200], [-20, 206], [-50, 192]], true, .5); form(g, '#f0cb91', 5); for (const q of [-16, 0, 16]) linie(g, [[q - 6, 184], [q + 4, 203]], 4, K);
  if (glas) { g.fillStyle = 'rgba(190,230,255,.16)'; g.fillRect(-160, -230, 320, 460); poly(g, [[-120, -230], [-60, -230], [-160, 40], [-160, -120]]); fuell(g, 'rgba(255,255,255,.28)'); poly(g, [[-30, -230], [-10, -230], [-160, 170], [-160, 110]]); fuell(g, 'rgba(255,255,255,.2)'); }
  g.restore(); rr(g, -160, -230, 320, 460, 4); kontur(g, 7);
}
function paket(g, o = {}) { // Tafel, in ein Tuch gewickelt
  rr(g, -150, -210, 300, 420, 14); form(g, '#d9cdb4', 8); g.save(); g.clip(); for (const [a, b, c, d] of [[-150, -120, 40, -210], [-150, 80, 150, -60], [-60, 210, 150, 60]]) linie(g, [[a, b], [c, d]], 6, 'rgba(90,70,50,.4)'); g.fillStyle = 'rgba(90,70,60,.22)'; g.fillRect(50, -220, 120, 440); g.restore(); linie(g, [[-150, 0], [150, 0]], 10, '#7a5236'); linie(g, [[0, -210], [0, 210]], 10, '#7a5236'); kreis(g, 0, 0, 17); form(g, '#8f6241', 5);
  if (o.guck) { rr(g, -92, -132, 184, 74, 34); form(g, '#2a1a1c', 7); g.save(); g.clip(); for (const s of [-1, 1]) auge2(g, s * 38, -94, 22, { bx: o.bx ?? 0, by: 0, lid: o.lid ?? .2, schock: o.schock ?? 0, zu: 0, haut: '#d9a866' }); g.restore(); }
}
