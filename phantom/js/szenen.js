// ---------- Szenen: jede bekommt g, t (Sekunden seit Schnitt), T (Filmzeit), d (Dauer) ----------
const Z = Object.fromEntries(ZEIT.saetze.map(s => [s.id, s])), A = id => Z[id].a, E = id => Z[id].b, WT = (id, i) => Z[id].w[i][1];
const SZ = []; const szene = (von, o, f) => SZ.push({ von, ...o, f });
const N0 = '#0b1030';

// 1 Riesenschatten an der Wand
function einbrecher(g, t) { // so stellt sich die Polizei das Phantom vor
  const w = Math.sin(t * 5) * 30; rohr(g, [[-60, -330], [-96 - w * .5, -170], [-90 - w, -20]], 96, K); rohr(g, [[60, -330], [110 + w * .5, -180], [100 + w, -20]], 96, K);
  weich(g, [[-70, -700], [70, -700], [210, -600], [190, -430], [170, -260], [-170, -260], [-200, -430], [-220, -600]], true, .4); form(g, K); kreis(g, -230, -560, 150, 170); form(g, K); // Sack
  rohr(g, [[170, -600], [330, -640], [350, -880]], 84, K); linie(g, [[350, -860], [372, -1130], [430, -1160]], 34, K); rohr(g, [[-170, -600], [-250, -700], [-190, -760]], 84, K);
  weich(g, [[-120, -690], [-130, -830], [-60, -960], [10, -990], [80, -950], [130, -830], [120, -690]], true, .45); form(g, K);
}
szene(0, { ein: 'keiner' }, (g, t, T, d) => {
  g.save(); g.translate(W / 2, 900); g.scale(1.06 + t * .035, 1.06 + t * .035); g.translate(-W / 2, -900);
  backstein(g, 'wand', '#3b4580', '#1a2048');
  const lx = 540 + Math.sin(t * 1.5) * 60, v = g.createRadialGradient(lx, 760, 60, lx, 760, 880); v.addColorStop(0, 'rgba(255,226,150,.62)'); v.addColorStop(.62, 'rgba(255,190,90,.32)'); v.addColorStop(.7, 'rgba(8,10,34,.62)'); v.addColorStop(1, 'rgba(6,8,28,.93)'); g.fillStyle = v; g.fillRect(-200, -200, W + 400, H + 400);
  for (const [x, y, r] of [[170, 480, -.06], [905, 560, .05]]) mit(g, x, y, 1, r, () => { rr(g, -115, -160, 230, 320, 6); form(g, '#efe2c2', 7); text(g, 'GESUCHT', 0, -118, 48, '#a3222e', { fett: 900 }); rr(g, -82, -84, 164, 156, 4); form(g, '#cdbd97', 5); text(g, '?', 0, 0, 170, '#2b2230', { fett: 900 }); text(g, '100.000 €', 0, 112, 40, '#2b2230'); });
  const k = raus(t / 2.1); mit(g, lerp(900, 520, k), 1640 + Math.abs(Math.sin(t * 5)) * -26, 1, 0, () => { silhouette(g, lerp(1.1, 1.45, k), lerp(1.15, 1.5, k), q => einbrecher(q, t), '#05061a', .94); const a = ss(1.15, 1.35, t); if (a) for (const s of [-1, 1]) mit(g, s * 52 + 8, -1050 * lerp(1.15, 1.5, k) / 1.5 - 32, 1, 0, () => { poly(g, [[-s * 34, 14], [s * 36, -16 * a], [s * 20, 20 * a]]); fuell(g, F.gelb); glut(g, 0, 0, 110, F.gelb, .7 * a); }); });
  g.restore();
});
// 2 Auf der Waage
szene(A('kilo') - .12, { ein: 'blitz' }, (g, t) => {
  g.fillStyle = '#ffb82e'; g.fillRect(0, 0, W, H); g.save(); g.translate(W / 2, 900); g.rotate(t * .25); for (let i = 0; i < 16; i++) { g.fillStyle = '#ffcb52'; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(i * TAU / 16) * 1700, Math.sin(i * TAU / 16) * 1700); g.lineTo(Math.cos((i + .5) * TAU / 16) * 1700, Math.sin((i + .5) * TAU / 16) * 1700); g.fill(); } g.restore();
  const f = clamp(t / .28), sink = f < 1 ? 0 : 26 * Math.exp(-(t - .28) * 5) * Math.cos((t - .28) * 17) + 14, kg = f < 1 ? 0 : clamp(4 * raus((t - .28) / .45) + .2 * Math.exp(-(t - .28) * 5) * Math.sin(t * 40), 0, 9);
  mit(g, W / 2, 1345, 1.42, 0, () => { kreis(g, 0, 8, 290, 26); fuell(g, 'rgba(120,60,0,.35)'); weich(g, [[-190, 0], [-160, -170], [160, -170], [190, 0]], true, .15); form(g, '#e6433f', 8); poly(g, [[60, -168], [160, -168], [188, -2], [80, -2]]); fuell(g, 'rgba(90,10,20,.25)'); rr(g, -124, -134, 248, 100, 14); form(g, '#1a2036', 7); text(g, kg.toFixed(1).replace('.', ',') + ' kg', 0, -80, 88, '#7dffb0', { fett: 800 }); rr(g, -26, -214 + sink * .5, 52, 50, 6); form(g, '#aab1cc', 7); rr(g, -220, -240 + sink * .5, 440, 34, 14); form(g, '#e8ecf8', 8);
    const sq = f < 1 ? 1 : 1 - .22 * Math.exp(-(t - .28) * 6) * Math.cos((t - .28) * 20); mit(g, 0, lerp(-1500, -238, f * f) + sink * .5, [(2 - sq) * .98, sq * .98], 0, () => katzeSitz(g, { t, maske: true, lid: t > .95 && t < 1.12 ? 1 : 0, pup: .45, lach: .8, hinter: '#ffb82e', boese: .25 })); });
  if (t > .28 && t < .7) { g.save(); g.globalAlpha = 1 - (t - .28) / .42; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const q = 330 + (t - .28) * 500; linie(g, [[W / 2 + s * q, 880 - i * 60], [W / 2 + s * (q + 90), 850 - i * 95]], 14, '#fff'); } g.restore(); }
  schild(g, 'GEWICHT', '4,0 KILO', ss(.55, .9, t), F.gelb);
});
// 3 Zwölf Einbrüche: Stadtplan
szene(A('zwoelf') - .1, { ein: 'wisch' }, (g, t) => {
  g.save(); g.translate(W / 2, 860); g.rotate(-.16 + t * .03); g.scale(1.25 - t * .06, 1.25 - t * .06); g.translate(-W / 2, -860);
  g.drawImage(vorrat('plan', 1900, 2500, q => { q.fillStyle = '#16204f'; q.fillRect(0, 0, 1900, 2500); const r = rng(3); for (let x = 0; x < 1900; x += 146) for (let y = 0; y < 2500; y += 146) { if (r() < .08) { q.fillStyle = '#1d4a48'; q.beginPath(); q.roundRect(x + 14, y + 14, 118, 118, 14); q.fill(); continue; } const n = r() < .5; for (const k of [0, 1]) { q.fillStyle = mix('#26336f', '#3a4a92', r()); q.beginPath(); n ? q.roundRect(x + 14 + k * 62, y + 14, 56, 118, 8) : q.roundRect(x + 14, y + 14 + k * 62, 118, 56, 8); q.fill(); } } q.lineWidth = 64; q.strokeStyle = '#2f6bb8'; q.beginPath(); q.moveTo(-50, 700); q.bezierCurveTo(600, 500, 900, 1500, 1950, 1350); q.stroke(); q.lineWidth = 26; q.strokeStyle = '#41508f'; q.beginPath(); q.moveTo(300, 0); q.lineTo(1300, 2500); q.stroke(); }), -400, -400);
  const P = [[260, 700], [830, 690], [540, 780], [760, 850], [230, 900], [600, 960], [900, 1000], [400, 1060], [730, 1130], [210, 1180], [520, 1230], [880, 1230]]; const bis = (t - .08) / .075;
  P.forEach(([x, y], i) => { if (bis < i) return; const k = clamp((bis - i) / 3), h = lerp(-260, 0, raus(k)); g.save(); g.globalAlpha = .5 * (1 - clamp((bis - i) / 9)); kreis(g, x, y, 20 + (bis - i) * 13); kontur(g, 8, F.rot); g.restore(); kreis(g, x, y, 22 * k, 9 * k); fuell(g, 'rgba(0,0,0,.4)'); mit(g, x, y + h, 1, 0, () => { g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-20, -40, -46, -56, -46, -92); g.arc(0, -92, 46, Math.PI, 0); g.bezierCurveTo(46, -56, 20, -40, 0, 0); form(g, F.rot, 8); kreis(g, 0, -92, 18); form(g, '#fff', 5); }); });
  g.restore(); text(g, String(clamp(Math.floor(bis) + 1, 0, 12)), W / 2, 420, 330, '#fff', { fett: 900, rand: 34 });
});
// 4 Beute
szene(A('acht') - .08, { ein: 'schlag' }, (g, t) => {
  g.fillStyle = verlauf(g, 0, H, '#1c1036', '#4c2261'); g.fillRect(0, 0, W, H); glut(g, W / 2, 950, 900, '#ffc44d', .5);
  for (let i = 0; i < 26; i++) { const x = hash(i) * W, y = ((hash(i + 5) * 1500 + t * (700 + hash(i + 2) * 500)) % 1500) - 80, c = Math.cos(t * 9 + i); if (y < 1180) mit(g, x, y, [Math.max(.12, Math.abs(c)), 1], .3 * hash(i), () => { kreis(g, 0, 0, 34); form(g, F.gelb, 6); kreis(g, 0, 0, 22); kontur(g, 5, '#c98f1a'); }); }
  mit(g, W / 2, 1270, 1.15, 0, () => { weich(g, [[-520, 160], [-400, 10], [-250, -60], [-90, -170], [60, -200], [220, -120], [380, -20], [520, 160]], true, .4); form(g, '#d99a1f', 9); g.save(); g.clip(); for (let i = 0; i < 90; i++) { const x = -480 + hash(i) * 960, y = -190 + hash(i + 31) * 340; kreis(g, x, y, 32, 22); form(g, i % 3 ? F.gelb : '#ffe07a', 5); } g.restore();
    for (const [x, y, r] of [[-250, -90, -.3], [230, -140, .25], [-60, -200, .06], [330, -20, -.1]]) mit(g, x, y, 1, r, () => { poly(g, [[-80, 26], [80, 26], [60, -26], [-60, -26]]); form(g, '#ffd84d', 7); poly(g, [[-60, -26], [60, -26], [52, -40], [-52, -40]]); form(g, '#fff0a0', 6); });
    for (const [x, y, c] of [[-150, -100, '#ff4f6e'], [110, -70, '#4fe0a0'], [-330, 0, '#59c8ff'], [260, 10, '#c77dff']]) mit(g, x, y, .36, .2, () => { poly(g, [[-70, -60], [70, -60], [110, 0], [0, 100], [-110, 0]]); form(g, c, 16); poly(g, [[-70, -60], [0, -60], [-40, 0], [-110, 0]]); fuell(g, 'rgba(255,255,255,.5)'); }); });
  const k = ss(.55, 1.0, t) * (1 - ss(1.25, 1.8, t)), px = lerp(1300, 700, k); if (k > 0) { const q = t > 1.1; for (let i = 0; i < 13; i++) { const a = i / 12 * Math.PI, x = px - 60 - Math.cos(a) * 120 * (q ? .5 : 1), y = 1080 + Math.sin(a) * 170; kreis(g, x, y, 17); form(g, '#fdf8ee', 5); } katzenpfote(g, px, 1060, -.25, 1.05); }
  const z = Math.floor(8e6 * raus(t / .9)); text(g, z.toLocaleString('de-DE') + ' €', W / 2, 460, 168, F.gelb, { fett: 900, rand: 26 }); text(g, 'BEUTE', W / 2, 330, 70, '#fff', { sperr: 14, rand: 14 });
});
// 5 Null Fingerabdrücke
szene(A('null') - .1, { ein: 'wisch' }, (g, t) => {
  g.fillStyle = verlauf(g, 0, H, '#0b2b3d', '#0c1a33'); g.fillRect(0, 0, W, H); g.save(); g.globalAlpha = .13; for (let i = -10; i < 24; i++) linie(g, [[i * 90, 0], [i * 90 + 700, H]], 26, '#9fe6ff'); g.restore();
  const f0 = io((t - .15) / .75), x = lerp(250, 552, f0) + Math.sin(t * 2) * 14, y = lerp(700, 885, f0) + Math.cos(t * 3) * 10;
  g.save(); kreis(g, x, y, 250); g.clip(); g.fillStyle = '#bfe9f2'; g.fillRect(x - 260, y - 260, 520, 520); pfotenabdruck(g, 560, 880, 3.2, .3, '#3d6f86'); g.globalAlpha = .4; linie(g, [[x - 200, y + 60], [x + 40, y - 200]], 50, '#fff'); g.restore(); kreis(g, x, y, 250); kontur(g, 62); kreis(g, x, y, 250); kontur(g, 40, '#c9d0ea'); rohr(g, [[x + 200, y + 200], [x + 420, y + 430]], 60, '#7a4a35', 9); 
  schild(g, 'FINGERABDRÜCKE', '0', ss(.05, .35, t), F.rot);
});
// 6 Pinnwand
szene(A('nennt') - .1, { ein: 'schlag' }, (g, t) => {
  g.save(); g.translate(W / 2, 820); g.scale(1.02 + t * .09, 1.02 + t * .09); g.translate(-W / 2, -820); g.fillStyle = '#a9774a'; g.fillRect(-100, -100, W + 200, H + 200); for (let i = 0; i < 420; i++) { g.fillStyle = i & 1 ? 'rgba(70,35,15,.28)' : 'rgba(255,220,170,.2)'; g.fillRect(hash(i) * W, hash(i + 77) * H, 9, 6); }
  const P = [[190, 470, -.08], [880, 430, .07], [160, 1010, .06], [915, 1040, -.07], [540, 330, .02]]; const Q = [540, 790]; 
  P.forEach(([x, y, r], i) => mit(g, x, y, 1, r, () => { rr(g, -125, -110, 250, 230, 4); form(g, '#fbf6ea', 6); rr(g, -106, -92, 212, 156, 2); form(g, ['#38508f', '#7a4a5c', '#3f6f66', '#8c6a3a', '#38508f'][i], 5); if (i === 0) mit(g, 0, 60, .3, 0, () => { for (const k of [-200, -70, 70, 200]) { rr(g, k - 30, -330, 60, 300, 4); form(g, '#d6d2c2', 12); } poly(g, [[-300, -330], [300, -330], [0, -470]]); form(g, '#d6d2c2', 12); }); else if (i === 1) diamant(g, 0, -20, .4, t); else if (i === 2) pfotenabdruck(g, 0, -20, 1, .2, '#0f2f2b'); else if (i === 3) { rr(g, -50, -62, 100, 96, 8); form(g, '#8f97c4', 7); kreis(g, 0, -14, 26); form(g, '#d9dded', 6); } else text(g, '23:47', 0, -14, 76, '#ffcf3a'); text(g, ['BANK', 'JUWELIER', 'SPUR?', 'TRESOR', 'IMMER NACHTS'][i], 0, 92, 34, '#3a2a2c'); }));
  P.forEach(([x, y], i) => { const k = ss(.1 + i * .1, .35 + i * .1, t), sy = y + (i === 4 ? 114 : -100); linie(g, [[x, sy], [lerp(x, Q[0], k), lerp(sy, Q[1] - 190, k)]], 7, '#d3202f'); kreis(g, x, sy, 13); form(g, F.rot, 5); });
  mit(g, Q[0], Q[1], 1, -.02, () => { rr(g, -190, -200, 380, 460, 4); form(g, '#fbf6ea', 8); rr(g, -160, -170, 320, 330, 2); g.fillStyle = '#4a5274'; g.fill(); g.save(); g.clip(); weich(g, [[-170, 180], [-130, 60], [-60, 20], [60, 20], [130, 60], [170, 180]], true, .4); fuell(g, '#0c0e1c'); kreis(g, 0, -40, 72, 84); fuell(g, '#0c0e1c'); weich(g, [[-120, -78], [-60, -92], [-50, -150], [50, -150], [60, -92], [120, -78], [0, -66]], true, .4); fuell(g, '#0c0e1c'); g.restore(); rr(g, -160, -170, 320, 330, 2); kontur(g, 6); text(g, '?', 0, -10, 200, '#fff', { fett: 900 }); text(g, 'UNBEKANNT', 0, 212, 62, '#a3222e', { fett: 900 }); kreis(g, 0, -190, 16); form(g, F.rot, 5); });
  g.restore(); const v = g.createRadialGradient(W / 2, 800, 200, W / 2, 800, 1200); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(10,4,20,.88)'); g.fillStyle = v; g.fillRect(0, 0, W, H);
});
// 7 Titel
function auge(g, x, y, r, auf, pup, s) { g.save(); g.translate(x, y); g.scale(s, 1); const lid = q => { g.beginPath(); g.moveTo(-r, 14); g.quadraticCurveTo(-r * .2, -r * 1.05 * q, r * .95, -r * .3 * q); g.quadraticCurveTo(r * .7, r * .95 * q, -r, 14); }; lid(auf); g.save(); g.clip(); const v = g.createRadialGradient(0, 0, 4, 0, 0, r); v.addColorStop(0, '#fff3a6'); v.addColorStop(.5, '#ffc930'); v.addColorStop(1, '#d4720f'); g.fillStyle = v; g.fillRect(-r, -r, 2 * r, 2 * r); kreis(g, 0, 0, r * pup, r * .72); fuell(g, '#05060f'); kreis(g, -r * .26, -r * .26, r * .11); fuell(g, '#fff'); g.restore(); lid(auf); kontur(g, 10, '#05060f'); g.restore(); glut(g, x, y, r * 2.6, '#ffb52e', .5 * auf); }
function titel(g, t, kratz = true) {
  const k = feder(clamp(t / .3)); mit(g, W / 2, 1000, lerp(2.4, 1, clamp(t / .13)) * lerp(.97, 1, k), -.035, () => { g.globalAlpha = clamp(t / .08); text(g, 'DAS', -210, -165, 130, '#fff', { fett: 900, rand: 26, sperr: 8 }); text(g, 'PHANTOM', 0, 0, 268, F.gelb, { fett: 900, rand: 34 });
    if (kratz && t > .34) { const q = raus((t - .34) / .22); for (const i of [-1, 0, 1]) { const x = 250 + i * 62; poly(g, [[x + 66, -172], [x + 74, -166], [lerp(x + 70, x - 70, q), lerp(-168, 150, q)], [lerp(x + 62, x - 92, q), lerp(-172, 190, q)]]); fuell(g, '#0a0b18'); } } });
}
szene(A('phantom') - .1, { ein: 'dunkel' }, (g, t, T, d) => {
  g.fillStyle = verlauf(g, 0, H, '#05060f', '#131536'); g.fillRect(0, 0, W, H); const auf = ss(0, .22, t) * (t > 2.0 && t < 2.18 ? .08 : 1), z = 1 + t * .035; g.save(); g.translate(W / 2, 700); g.scale(z, z); g.translate(-W / 2, -700);
  g.save(); g.globalAlpha = .9; mit(g, W / 2, 690, 3.6, 0, () => { weich(g, [[0, -96], [72, -82], [116, -18], [126, 30], [88, 74], [0, 96], [-88, 74], [-126, 30], [-116, -18], [-72, -82]], true, .52); fuell(g, '#0c0e22'); for (const s of [-1, 1]) mit(g, s * 70, -62, [s, 1], 0, () => { weich(g, [[-42, 6], [-22, -60], [26, -118], [44, -50], [46, 22]], true, .55); fuell(g, '#0c0e22'); }); }); g.restore();
  for (const s of [-1, 1]) auge(g, W / 2 + s * 190, 640, 140, auf, lerp(.62, .13, ss(.2, .55, t)), s); g.restore();
  if (T > WT('phantom', 1) - .06) titel(g, T - WT('phantom', 1) + .06);
});
// 8 Museum außen
szene(A('freitag') - .12, { ein: 'wisch' }, (g, t, T, d) => {
  const k = io(t / 3.2); g.save(); g.translate(0, lerp(280, 0, k)); g.translate(W / 2, 1200); const z = 1 + Math.max(0, t - 2.4) * .045; g.scale(z, z); g.translate(-W / 2, -1200);
  g.save(); g.translate(0, -520); himmel(g, '#060a22', '#1e2c70', t); g.restore(); mond(g, 830, -120 + k * 330, 105); stadt(g, 11, 1290, 100 + t * 12, '#16205a', .22, 900, 150); stadt(g, 12, 1300, 400 + t * 24, '#101844', .3, 560, 120);
  for (const [x, s] of [[80, -1], [1000, 1]]) strahl(g, x, 1300, -Math.PI / 2 + s * .25 + Math.sin(t * .9 + s) * .28, 1700, 330, '#cfdcff', .26);
  // Gebäude
  g.fillStyle = verlauf(g, 1290, 2100, '#2b3568', '#12183c'); g.fillRect(-200, 1290, W + 400, 1200);
  g.beginPath(); g.arc(540, 760, 170, Math.PI, 0); g.closePath(); form(g, '#4b9c93', 9); for (const x of [-90, 0, 90]) { g.beginPath(); g.moveTo(540 + x, 758); g.quadraticCurveTo(540 + x * .9, 650, 540, 592); kontur(g, 6, '#2d6b68'); } rr(g, 522, 520, 36, 76, 8); form(g, '#d5a63f', 7); rr(g, 350, 752, 380, 60, 4); form(g, '#cfc6b4', 8);
  if (t > 2.9) mit(g, lerp(330, 760, (t - 2.9) / 1.25), 752, .2, 0, () => silhouette(g, 1, 1, q => katzeSeite(q, { ph: t * 15, renn: 1, schwanz: .5 }), '#070a1e'));
  rr(g, 90, 940, 900, 330, 0); form(g, '#cfc6b4', 9); poly(g, [[60, 946], [1020, 946], [540, 790]]); form(g, '#e6dfcf', 9); poly(g, [[160, 926], [920, 926], [540, 812]]); form(g, '#b7ad98', 7); diamant(g, 540, 872, .3, t);
  rr(g, 70, 940, 940, 74, 0); form(g, '#e6dfcf', 9); text(g, 'STADTMUSEUM', 540, 979, 60, '#2b2f52', { fett: 900, sperr: 14 });
  rr(g, 440, 1052, 200, 220, 0); form(g, '#ffcf6b', 9); linie(g, [[540, 1052], [540, 1272]], 8, K); glut(g, 540, 1190, 380, '#ffb84a', .55);
  for (const x of [150, 270, 390, 690, 810, 930]) { rr(g, x - 32, 1020, 64, 252, 0); form(g, '#e6dfcf', 8); for (const q of [-12, 10]) linie(g, [[x + q, 1032], [x + q, 1262]], 6, '#b7ad98'); g.fillStyle = 'rgba(30,30,90,.2)'; g.fillRect(x + 10, 1022, 20, 248); rr(g, x - 42, 1014, 84, 24, 4); form(g, '#f4eee0', 7); }
  for (const x of [330, 750]) mit(g, x, 1030, 1, Math.sin(t * 1.4 + x) * .015, () => { poly(g, [[-46, 0], [46, 0], [46, 170], [0, 200], [-46, 170]]); form(g, '#2a4fb8', 7); diamant(g, 0, 78, .24, t); });
  for (let i = 0; i < 4; i++) { rr(g, 50 - i * 40, 1268 + i * 30, 980 + i * 80, 34, 3); form(g, mix('#e6dfcf', '#8f8aa0', i * .22), 7); } 
  for (const x of [40, 1040]) { linie(g, [[x, 1420], [x, 1170]], 18, K); kreis(g, x, 1150, 30); form(g, '#fff0b8', 7); glut(g, x, 1150, 260, '#ffd27a', .7); }
  g.restore(); schild(g, 'FREITAG', '23:47 UHR', ss(.15, .5, t));
});
// 9 Der Blaue Stern
szene(A('stern') - .12, { ein: 'schlag' }, (g, t, T, d) => {
  const z = lerp(1, 1.5, io(t / d)); g.fillStyle = verlauf(g, 0, H, '#070b2a', '#1b2766'); g.fillRect(0, 0, W, H); g.save(); g.translate(W / 2, 820); g.scale(z * 1.0, z * 1.0); g.translate(-W / 2, -820);
  for (let i = 0; i < 14; i++) { const x = hash(i) * W, y = 300 + hash(i + 3) * 900; glut(g, x, y, 60 + hash(i + 8) * 120, i & 1 ? '#4a6dff' : '#7a5cff', .22); }
  g.save(); g.globalCompositeOperation = 'lighter'; g.translate(W / 2, 830); g.rotate(t * .18); for (let i = 0; i < 10; i++) { const v = g.createLinearGradient(0, 0, 900, 0); v.addColorStop(0, 'rgba(110,200,255,.34)'); v.addColorStop(1, 'rgba(110,200,255,0)'); g.fillStyle = v; g.rotate(TAU / 10); g.beginPath(); g.moveTo(0, 0); g.lineTo(900, -70); g.lineTo(900, 70); g.fill(); } g.restore();
  vitrine(g, W / 2, 1690, 1.55, { t }); for (let i = 0; i < 9; i++) { const f = Math.max(0, Math.sin(t * 2.4 + i * 2.1)) ** 6; funke(g, 330 + hash(i) * 420, 600 + hash(i + 4) * 380, 58 * f); } g.restore();
  strahl(g, W / 2, -80, Math.PI / 2, 1500, 700, '#dfe9ff', .3);
  schild(g, 'DER BLAUE STERN', '', ss(.7, 1.1, t), F.stern); if (T > A('drei') - .05) text(g, Math.floor(3e6 * raus((T - A('drei') + .05) / .55)).toLocaleString('de-DE') + ' €', W / 2, 352, 156, F.gelb, { fett: 900, rand: 28 });
});
// 10 Zwölf Kameras
szene(A('kameras') - .1, { ein: 'wisch' }, (g, t, T) => {
  g.fillStyle = verlauf(g, 0, H, '#1c2658', '#0f1536'); g.fillRect(0, 0, W, H); for (let i = 0; i < 5; i++) linie(g, [[0, 330 + i * 260], [W, 330 + i * 260]], 12, '#0a0f2b'); const t0 = T - WT('kameras', 1) + .25;
  for (let i = 0; i < 12; i++) { const x = 210 + (i % 3) * 330, y = 470 + Math.floor(i / 3) * 260, k = feder(clamp((t0 - i * .055) / .3)); if (k <= 0) continue; const w = Math.sin(t * 2.6 + i * .5); g.save(); g.globalCompositeOperation = 'lighter'; const v = g.createLinearGradient(x, y, x + w * 200, y + 330); v.addColorStop(0, 'rgba(255,60,80,.3)'); v.addColorStop(1, 'rgba(255,60,80,0)'); g.fillStyle = v; g.beginPath(); g.moveTo(x + w * 20, y); g.lineTo(x + w * 200 - 110, y + 340); g.lineTo(x + w * 200 + 110, y + 340); g.fill(); g.restore(); kamera(g, x, y, 1.35 * k, w, 1, t); }
  schild(g, 'KAMERAS', '12', ss(.8, 1.1, t), F.rot);
});
// 11 Vierzig Laser
const STR = Array.from({ length: 40 }, (_, i) => { const a = hash(i + 1), b = hash(i + 61); return i % 3 ? [-30, 250 + a * 1100, W + 30, 250 + b * 1100] : [a * W, -30, b * W, 1500]; });
szene(A('laser') - .1, { ein: 'schlag' }, (g, t) => { saal(g); g.fillStyle = 'rgba(8,4,26,.62)'; g.fillRect(0, 0, W, H); vitrine(g, W / 2, 1420, .82, { t }); const n = t / .017; STR.forEach((s, i) => { if (n > i) laser(g, ...s, .55 + .45 * clamp(1 - (n - i) / 14), 4); }); glut(g, W / 2, 800, 1100, F.rot, .22 + .1 * Math.sin(t * 14)); schild(g, 'LASER', String(clamp(Math.floor(n), 0, 40)), 1, F.rot); });
// 12 Falk stellt sich vor
szene(A('falk') - .1, { ein: 'blitz' }, (g, t) => {
  g.fillStyle = verlauf(g, 0, H, '#0f6b78', '#0a3650'); g.fillRect(0, 0, W, H); g.save(); g.globalAlpha = .28; g.translate(W / 2, 900); g.rotate(-.35); for (let i = -7; i < 8; i++) { g.fillStyle = i & 1 ? '#15899a' : '#0b4a60'; g.fillRect(-1500, i * 170 + (t * 60) % 340, 3000, 85); } g.restore(); tempo(g, t, 16, '#d6fbff', .7, 3600, 120, 1500, 7);
  const k = raus(t / .35); mit(g, lerp(1500, 680, k) - t * 22, 2090, 1.62, 0, () => falk(g, { lid: .3, braue: .7, l: [-120, -470], r: [118, -480], atem: t, bx: -.3 }));
  const q = raus((t - .15) / .3); mit(g, lerp(-700, 60, q), 400, 1, -.05, () => { text(g, 'KOMMISSAR', 0, -20, 92, '#fff', { aus: 'left', fett: 800, rand: 20, sperr: 6 }); text(g, 'FALK', 0, 130, 260, F.gelb, { aus: 'left', fett: 900, rand: 32 }); });
});
// 13 Drei Jahre Jagd
szene(A('jagt') - .1, { ein: 'wisch' }, (g, t, T, d) => {
  const j = clamp(Math.floor(t / .72), 0, 2), v = 900; g.save(); g.fillStyle = verlauf(g, 0, H, ['#141d52', '#3b1a4e', '#0f3d4a'][j], ['#2b3a86', '#7a2f63', '#1f7a78'][j]); g.fillRect(0, 0, W, H); mond(g, 880, 690, 80); stadt(g, 21 + j, 1250, t * 420, ['#1a2566', '#4a2160', '#134e5a'][j], .3, 700, 140); 
  g.save(); g.translate(-(t * v) % 256, 0); g.beginPath(); g.rect(-20, 1090, W + 400, 190); g.clip(); g.fillStyle = '#1b2148'; g.fillRect(-20, 1090, W + 400, 200); for (let i = 0; i < 11; i++) for (let r = 0; r < 4; r++) { rr(g, i * 128 + (r & 1) * 64 - 30, 1094 + r * 48, 118, 40, 4); fuell(g, '#2c3568'); } g.restore(); linie(g, [[0, 1088], [W, 1088]], 14, K); g.fillStyle = '#252b52'; g.fillRect(0, 1280, W, 700); linie(g, [[0, 1280], [W, 1280]], 9, K); for (let i = 0; i < 7; i++) { const x = ((i * 320 - t * v * 1.3) % 2240 + 2240) % 2240 - 200; rr(g, x, 1520, 170, 18, 6); fuell(g, '#57609a'); }
  // Schwanzspitze verschwindet vorn, Falk rennt hinterher
  mit(g, 815 + Math.sin(t * 5) * 26, 1400, .74, 0, () => katzeSeite(g, { ph: t * 17, renn: 1, maske: true, beutel: true, schwanz: .35, t }));
  strahl(g, 530, 1000, .3 + Math.sin(t * 8) * .05, 900, 380, '#fff3b8', .5); mit(g, 262 + Math.sin(t * 3) * 18, 1500, .84, .1, () => falk(g, { geh: 1.5, ph: t * 13, dreh: .9, braue: .9, mund: .5 + .3 * Math.sin(t * 20), lid: .1, l: [-200 - Math.sin(t * 13) * 70, -520], r: [250, -560 + Math.sin(t * 13) * 30], inHand: (q, l, r) => mit(q, r[0] + 40, r[1] - 6, 1, .05, () => { rr(q, -30, -18, 90, 36, 8); form(q, '#3a3f5c', 6); poly(q, [[56, -20], [92, -36], [92, 36], [56, 20]]); form(q, '#8f97c4', 6); }) }));
  tempo(g, t, 14, '#ffffff', .5, 4200, 200, 1700, 6, j + 2); g.restore(); mit(g, W / 2, 400, lerp(1.35, 1, raus((t - j * .72) / .18)), 0, () => text(g, 'JAHR ' + (j + 1), 0, 0, 230, '#fff', { fett: 900, rand: 32 }));
});
// 14 Die Falle
function falleBild(g, t, o = {}) { saal(g); strahl(g, W / 2, -60, Math.PI / 2, 1700, 760, '#e8efff', .34); vitrine(g, W / 2, 1440, .92, { t, ...o }); }
szene(A('falle') - .1, { ein: 'schlag' }, (g, t, T, d) => {
  g.save(); g.translate(W / 2, 1050); const z = 1 + t * .05; g.scale(z, z); g.translate(-W / 2, -1050); falleBild(g, t); for (const [x, s] of [[150, 1], [930, -1]]) kamera(g, x, 330, 1.2, s * .7 + Math.sin(t * 2) * .2, 1, t); STR.slice(0, 12).forEach((s, i) => { if (i % 3) laser(g, s[0], s[1] * .5 + 640, s[2], s[3] * .5 + 640, .5, 3); });
  mit(g, 850, 1560, .92, 0, () => falk(g, { dreh: -.5, bx: -.7, lach: ss(1, 1.6, t), braue: .5, lid: .22, l: [-96, -500], r: [98, -470], atem: t })); g.restore();
  schild(g, 'HEUTE NACHT', 'DIE FALLE', ss(.1, .45, t), F.rot); 
});
// 15 Das Lüftungsgitter
szene(A('gitter') - .1, { ein: 'dunkel' }, (g, t) => {
  g.fillStyle = verlauf(g, 0, H, '#1a2352', '#0c1130'); g.fillRect(0, 0, W, H); g.save(); g.translate(W / 2, 860); g.scale(1 + t * .06, 1 + t * .06); g.translate(-W / 2, -860); for (let i = 0; i < 5; i++) linie(g, [[-100, 160 + i * 380], [W + 100, 160 + i * 380]], 9, 'rgba(5,8,26,.7)'); for (const x of [90, 990]) linie(g, [[x, -100], [x, H + 100]], 9, 'rgba(5,8,26,.7)');
  rr(g, 190, 560, 700, 620, 18); form(g, '#4b5484', 10); rr(g, 240, 610, 600, 520, 8); form(g, '#05060f', 9); 
  const auf = raus((t - .95) / .4), kopf = raus((t - 1.35) / .5), blick = ss(.3, .6, t); g.save(); rr(g, 240, 610, 600, 520, 8); g.clip();
  if (kopf <= 0) for (const s of [-1, 1]) { kreis(g, 540 + s * 88, 880, 48, 52 * blick * (t > .72 && t < .84 ? .1 : 1)); fuell(g, AUGE); kreis(g, 540 + s * 88, 880, 13, 44 * blick); fuell(g, '#05060f'); glut(g, 540 + s * 88, 880, 190, '#ffb52e', .5 * blick); }
  else { mit(g, 540, lerp(1010, 900, kopf), lerp(1.55, 2.15, kopf), Math.sin(t * 2) * .03, () => katzeKopf(g, { maske: true, boese: .45, pup: .25, hinter: '#05060f', bx: Math.sin(t * 5) * .9, lach: .7 })); } g.restore();
  mit(g, 240, 1130, 1, auf * 1.75 + (auf >= 1 ? Math.sin((t - 1.35) * 9) * .1 * Math.exp(-(t - 1.35) * 3) : 0), () => { g.translate(-240, -1130); if (auf < 1 || true) { rr(g, 226, 596, 628, 548, 14); kontur(g, 34); kontur(g, 20, '#8f97c4'); for (let i = 0; i < 8; i++) { rr(g, 246, 632 + i * 62, 588, 28, 6); form(g, '#7680b4', 6); } } });
  for (const [x, y, i] of [[262, 632, 0], [818, 632, 1], [818, 1108, 2]]) { const k = clamp((t - .1 - i * .22) / .3), f = Math.max(0, t - .4 - i * .22); mit(g, x + f * 90 * (i ? 1 : -1), y + f * f * 2600, 1, k * 9 + f * 8, () => { kreis(g, 0, 0, 19); form(g, '#d5dbf0', 6); linie(g, [[-10, 0], [10, 0]], 6, K); }); }
  if (kopf > .3) for (const s of [-1, 1]) mit(g, 540 + s * 210, 1130, 1.7, 0, () => { weich(g, [[-34, 18], [-36, -20], [0, -34], [36, -20], [34, 18]], true, .5); form(g, WEISS); for (const q of [-12, 12]) linie(g, [[q, 14], [q, 0]], 5, K); });
  g.restore();
});
// 16 Vier Pfoten
szene(A('pfoten') - .1, { ein: 'schlag' }, (g, t, T) => {
  g.fillStyle = verlauf(g, 0, 1100, '#121a48', '#24306e'); g.fillRect(0, 0, W, 1100); g.save(); g.beginPath(); g.rect(0, 1080, W, 900); g.clip(); g.fillStyle = '#3b4888'; g.fillRect(0, 1080, W, 900); for (let i = 0; i < 6; i++) for (let k = -8; k < 9; k++) if ((i + k) & 1) { const y = q => 1080 + q * q * 16 + q * 60, x = (a, q) => W / 2 + a * 230 * (1 + (y(q) - 1080) / 420); poly(g, [[x(k, i), y(i)], [x(k + 1, i), y(i)], [x(k + 1, i + 1), y(i + 1)], [x(k, i + 1), y(i + 1)]]); fuell(g, '#5a69b0'); } g.restore(); linie(g, [[0, 1080], [W, 1080]], 9, K); glut(g, 540, 1180, 700, '#6f8cff', .28);
  [[250, 1190, 1], [420, 1290, 0], [690, 1190, 1], [850, 1290, 0]].forEach(([x, y, f], i) => { const k = clamp((t - .06 - i * .2) / .2), yy = lerp(-700, y, k * k), s = k >= 1 ? 1 - .25 * Math.exp(-(t - .26 - i * .2) * 9) : 1.08; if (k <= 0) return; g.save(); g.globalAlpha = .28; mit(g, x, 2 * y - yy + 24, [1, -.7], 0, () => { rohr(g, [[0, -1500], [0, -70]], 116, FELL2, 9); kreis(g, 6, -40, 92, 58); fuell(g, WEISS); }); g.restore(); kreis(g, x + 6, y + 12, 104 * k, 26 * k); fuell(g, 'rgba(6,8,30,.45)'); mit(g, x, yy, [2 - s, s], 0, () => { rohr(g, [[0, -1700], [0, -70]], 116, f ? FELL2 : FELL, 9); for (const q of [-250, -340, -430, -520]) linie(g, [[-40, q], [20, q + 14]], 24, STREIF); linie(g, [[0, -190], [0, -70]], 116, f ? '#d5cfc4' : WEISS); weich(g, [[-86, 6], [-84, -52], [-10, -88], [74, -64], [104, -16], [92, 8]], true, .45); form(g, f ? '#d5cfc4' : WEISS, 9); for (const q of [18, 58]) linie(g, [[q, 0], [q + 3, -28]], 8, K); }); const p = t - .26 - i * .2; if (p > 0 && p < .5) { g.save(); g.globalAlpha = (1 - p * 2) * .5; for (const q of [-1, 1]) kreis(g, x + q * (100 + p * 160), y - p * 40, 26 + p * 40, 18 + p * 26), fuell(g, '#c9d4ff'); g.restore(); } });
  const y = 460, k = T > A('geraeusch') - .1 ? 1 : 0; if (k) { const q = feder((T - A('geraeusch') + .1) / .3); mit(g, W / 2, y, q, 0, () => { rr(g, -330, -100, 660, 200, 28); g.fillStyle = 'rgba(8,10,28,.86)'; g.fill(); g.lineWidth = 6; g.strokeStyle = '#7dffb0'; g.stroke(); linie(g, [[-290, 0], [80, 0]], 8, '#7dffb0'); text(g, '0 dB', 200, 4, 110, '#7dffb0', { fett: 900 }); }); }
});
// 17 Überwachungskamera
function rahmen(g, x, y, w, h, c, s, k = 1) { if (k <= 0) return; g.save(); g.globalAlpha = k; for (const [a, b, p, q] of [[x, y, 1, 1], [x + w, y, -1, 1], [x, y + h, 1, -1], [x + w, y + h, -1, -1]]) linie(g, [[a + p * 54, b], [a, b], [a, b + q * 54]], 9, c); g.font = `800 42px ${SCHRIFT}`; const b = g.measureText(s).width + 32; g.fillStyle = c; g.fillRect(x, y - 66, b, 54); text(g, s, x + 16, y - 37, 42, '#06140f', { aus: 'left' }); g.restore(); }
szene(A('kam') - .1, { ein: 'stoer' }, (g, t, T, d) => {
  saal(g); vitrine(g, 540, 1350, .8, { t }); mit(g, 850, 1370, .74, 0, () => falk(g, { hinten: 1, atem: t, l: [-130, -440], r: [130, -440] })); const x = lerp(-240, 640, t / d); mit(g, x, 1385, .8, 0, () => katzeSeite(g, { ph: t * 7, maske: true, beutel: true, duck: .35, schwanz: .85, t, lid: 0, pup: .3 }));
  g.save(); g.globalCompositeOperation = 'color'; g.fillStyle = '#1fae7a'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#9fe8c4'; g.fillRect(0, 0, W, H); g.restore(); g.fillStyle = 'rgba(0,20,12,.22)'; for (let y = 0; y < H; y += 8) g.fillRect(0, y, W, 3); const by = (t * 700) % (H + 300) - 150; g.fillStyle = 'rgba(160,255,210,.07)'; g.fillRect(0, by, W, 130);
  rahmen(g, 690, 620, 320, 770, '#7dffb0', 'MENSCH', ss(.3, .45, t)); rahmen(g, x - 230, 1060, 480, 345, '#ffd24a', T > A('menschen') + .15 ? 'KATZE: EGAL' : 'PRÜFE …', ss(.45, .6, t)); if (Math.sin(t * 7) > -.2) { kreis(g, 92, 316, 18); fuell(g, F.rot); } text(g, 'REC  KAM 07', 130, 320, 54, '#d8ffe9', { aus: 'left', fett: 600 }); text(g, '23:52:' + String(10 + Math.floor(t)).padStart(2, '0'), W - 70, 320, 54, '#d8ffe9', { aus: 'right', fett: 600 });
  linie(g, [[50, 240], [W - 50, 240], [W - 50, 1720], [50, 1720]], 5, 'rgba(200,255,225,.5)', true); if (T > A('menschen') + .35) schild(g, 'EINDRINGLINGE', '0', ss(0, .3, T - A('menschen') - .35), '#7dffb0');
});
// 18 Unter den Lasern durch
szene(A('las') - .1, { ein: 'wisch' }, (g, t, T, d) => {
  g.save(); const z = lerp(1.0, 1.16, io(t / d)); g.translate(W / 2, 1200); g.scale(z, z); g.translate(-W / 2, -1320); g.fillStyle = verlauf(g, 0, 1400, '#160c34', '#31205c'); g.fillRect(-200, -200, W + 400, 1700); for (let i = 0; i < 6; i++) { rr(g, i * 260 - 200 - t * 30, 200, 60, 1240, 0); form(g, '#251a4c', 7); } g.fillStyle = verlauf(g, 1420, 2000, '#3b2c74', '#160f36'); g.fillRect(-200, 1420, W + 400, 800); linie(g, [[-200, 1420], [W + 200, 1420]], 9, K);
  const x = lerp(120, 660, ss(0, d * .95, t)), nah = ss(A('hoch') + 1.35 - A('las') - .5, A('hoch') + 1.35 - A('las') - .15, t), st = t > 1.5 && t < 2.3 ? 1 : 0;
  g.save(); g.globalAlpha = .25; mit(g, x, 1424, [.92, -.6], 0, () => katzeSeite(g, { ph: t * 6, maske: true, duck: .25, schwanz: lerp(1.05, .02, nah), t })); g.restore();
  mit(g, x, 1420, .92, 0, () => katzeSeite(g, { ph: t * 6, maske: true, beutel: true, duck: .25, schwanz: lerp(1.0, .02, nah), t, by: -.7, bx: .4, lach: .9, pup: .45, lid: nah > .9 && t > d - .55 && t < d - .35 ? 1 : 0, hebe: .1 }));
  for (let i = 0; i < 9; i++) { const y = 1010 - i * 88; laser(g, -30, y + Math.sin(i) * 26, W + 30, y - Math.sin(i * 2) * 26, .85 + .15 * Math.sin(t * 20 + i), 6); } 
  const sp = x - 185; if (nah > .05 && nah < .95) for (let i = 0; i < 8; i++) { const a = hash(i + Math.floor(T * 20)) * TAU; linie(g, [[sp, 1006], [sp + Math.cos(a) * 60, 1006 + Math.sin(a) * 60]], 6, '#ffd0c0'); }
  g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgba(255,30,70,.07)'; g.fillRect(-200, -200, W + 400, H + 400); g.restore(); g.restore(); schild(g, 'LASERHÖHE', '60 CM', ss(.15, .45, t), F.rot); if (T > A('hoch')) schild2(g, 'KATZENHÖHE: 30 CM', T - A('hoch'));
});
function schild2(g, s, t) { const k = feder(clamp(t / .3)); mit(g, W / 2, 318, k, 0, () => text(g, s, 0, 0, 58, '#fff', { rand: 16 })); }
// 19 Und Falk?
szene(A('undfalk') - .12, { ein: 'schlag' }, (g, t, T, d) => {
  g.save(); g.translate(W / 2, 900); g.scale(1.02 + t * .02, 1.02 + t * .02); g.translate(-W / 2, -900); saal(g); strahl(g, 300, -60, Math.PI / 2, 1700, 700, '#e8efff', .32); const kl = T - A('klicken'), h = ss(.35, 1.1, kl), nimm = ss(1.25, 1.6, kl), px = 270;
  vitrine(g, px, 1420, .82, { t, auf: h, leer: nimm > .5, abdruck: true });
  mit(g, px + 216, 1105, 1, 0, () => { poly(g, [[-84, 10], [84, 10], [72, 316], [-72, 316]]); form(g, '#7d86b8', 8); rr(g, -104, -8, 208, 36, 7); form(g, '#a4abd2', 8); rr(g, -96, 300, 192, 30, 7); form(g, '#a4abd2', 8); });
  if (kl > -.6) mit(g, px + 216, lerp(1500, 1105, raus((kl + .6) / .5)), .74, 0, () => { katzeSitz(g, { maske: true, pfote: 0, t, kx: -20, bx: -1, by: h > .5 ? -.3 : .2, pup: .8, lach: .9, neig: -.08, hinter: '#2b3a7c' }); rohr(g, [[-40, -130], [-120, -190], [-180 + 0, lerp(-250, -330, h) + nimm * 120]], 40, FELL); kreis(g, -186, lerp(-250, -330, h) + nimm * 120, 28); form(g, WEISS); if (nimm > .5) diamant(g, -186, -260 + (1 - nimm) * 40, .4, t); });
  const kw = WT('klicken', 5) - A('klicken') - .05; if (kl > kw && kl < kw + .9) { const q = feder((kl - kw) / .3); mit(g, 330, 560, q, -.12, () => { text(g, 'klick', 0, 0, 130, F.gelb, { fett: 900, rand: 24 }); }); }
  g.restore();
  g.save(); g.globalAlpha = 1; mit(g, 800, 2010 + Math.sin(t * 2) * 4, 1.5, 0, () => falk(g, { dreh: .35, bx: kl > .55 && kl < 1.3 ? -1 : .5, by: 0, lid: .42, braue: kl > .55 ? -.6 : 0, l: [-60, lerp(-520, -600, ss(.2, .8, t))], r: [130, -430], atem: t, inHand: (q, l) => mit(q, l[0] - 18, l[1] - 56, 1, 0, () => { rr(q, -38, -46, 76, 92, 8); form(q, '#f6f1e7', 6); q.beginPath(); q.arc(-44, 0, 24, 1.4, 4.9); kontur(q, 22); q.beginPath(); q.arc(-44, 0, 24, 1.4, 4.9); kontur(q, 10, '#f6f1e7'); pfotenabdruck(q, 4, 2, .5, 0, '#a32f3c'); for (const s of [-12, 12]) { q.beginPath(); for (let i = 0; i < 9; i++) q.lineTo(s + Math.sin(t * 4 + i * .8) * 8, -56 - i * 9); q.lineWidth = 6; q.lineCap = 'round'; q.strokeStyle = 'rgba(255,255,255,.45)'; q.stroke(); } }) })); g.restore();
  schild(g, 'KOMMISSAR FALK', 'HOCHKONZENTRIERT', ss(.1, .4, t));
});
// 20 Er dreht sich um
szene(A('umdreht') - .1, { ein: 'schlag' }, (g, t, T, d) => {
  const k = io((t - .35) / .75); g.save(); g.translate(-k * 150, 0); saal(g); g.restore(); g.save(); g.globalAlpha = k * (1 - k) * 4; tempo(g, t, 24, '#cfe0ff', .8, 7000, 100, 1800, 12); g.restore(); mit(g, 540, 2830, 2.35, 0, () => { falk(g, { dreh: lerp(.25, -1.5, k), bx: lerp(.4, -1, ss(.1, .4, t)), lid: lerp(.4, .05, k), braue: lerp(0, -.8, k), l: [-150, -420], r: [150, -420] }); });
});
// 21 Weg.
szene(A('weg') - .12, { ein: 'wisch' }, (g, t, T, d) => {
  const n = E('weg') - A('weg') + .3; if (t < n) { const z = lerp(1.25, 1.7, raus(t / n)); g.save(); g.translate(W / 2, 1010); g.scale(z, z); g.translate(-W / 2, -1010); falleBild(g, t, { leer: true, abdruck: true, auf: 0 }); g.restore(); g.fillStyle = 'rgba(4,6,24,.35)'; g.fillRect(0, 0, W, H); strahl(g, W / 2, -60, Math.PI / 2, 1500, 640, '#fff', .3); if (T > WT('weg', 3) - .04) mit(g, W / 2, 470, lerp(1.8, 1, raus((T - WT('weg', 3) + .04) / .14)), -.04, () => text(g, 'WEG!', 0, 0, 330, F.rot, { fett: 900, rand: 40 })); }
  else { const q = t - n, z = lerp(1.9, 3.3, raus(q / .5)), w = Math.sin(q * 60) * 7 * Math.exp(-q * 2); g.fillStyle = '#d92f45'; g.fillRect(0, 0, W, H); g.save(); g.translate(W / 2, 900); for (let i = 0; i < 28; i++) { g.rotate(TAU / 28); g.fillStyle = '#f2576a'; g.beginPath(); g.moveTo(0, 0); g.lineTo(1800, -70 - 30 * hash(i + Math.floor(q * 18))); g.lineTo(1800, 60); g.fill(); } g.restore(); mit(g, W / 2 + w, 960 + 826 * z, z, 0, () => falk(g, { schock: raus(q / .12), mund: raus(q / .15), lid: 0, braue: -1 })); }
});
// 22 Alarm
szene(A('alarm') - .06, { ein: 'blitz' }, (g, t) => {
  const p = .5 + .5 * Math.sin(t * 16); g.fillStyle = mix('#5a0a1c', '#d3132c', p); g.fillRect(0, 0, W, H); g.save(); g.globalCompositeOperation = 'lighter'; g.translate(W / 2, 860); for (const o of [0, Math.PI]) { g.save(); g.rotate(t * 7 + o); const v = g.createLinearGradient(0, 0, 1400, 0); v.addColorStop(0, 'rgba(255,160,140,.8)'); v.addColorStop(1, 'rgba(255,60,60,0)'); g.fillStyle = v; g.beginPath(); g.moveTo(0, 0); g.lineTo(1500, -420); g.lineTo(1500, 420); g.fill(); g.restore(); } g.restore();
  mit(g, W / 2, 1010, 1.7, 0, () => { rr(g, -170, 0, 340, 70, 14); form(g, '#2b2f4d', 9); g.beginPath(); g.moveTo(-126, 0); g.lineTo(-126, -110); g.arc(0, -110, 126, Math.PI, 0); g.lineTo(126, 0); g.closePath(); form(g, '#ff4a56', 9); linie(g, [[-80, -40], [-80, -120]], 20, 'rgba(255,255,255,.6)'); kreis(g, 0, -80, 44); fuell(g, '#fff3c4'); }); glut(g, W / 2, 860, 620, '#ff6a5a', .9); mit(g, W / 2 + Math.sin(t * 70) * 8, 440, 1, 0, () => text(g, 'ALARM', 0, 0, 380, '#fff', { fett: 900, rand: 40 }));
});
// 23 Streifenwagen
szene(A('streifen') - .1, { ein: 'wisch' }, (g, t) => {
  himmel(g, '#070b26', '#26347e', t); stadt(g, 31, 1120, t * 500, '#1a2566', .3, 850, 150); stadt(g, 32, 1140, t * 1100, '#121a4a', .35, 480, 120); g.fillStyle = '#23284c'; g.fillRect(0, 1130, W, 900); linie(g, [[0, 1130], [W, 1130]], 10, K); for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) { const x = ((i * 460 - t * 3400) % 2760 + 2760) % 2760 - 400; rr(g, x, 1290 + r * 280, 250, 20 + r * 10, 6); fuell(g, '#dfe4f7'); }
  const blau = Math.sin(t * 24) > 0; g.fillStyle = blau ? 'rgba(40,110,255,.13)' : 'rgba(40,110,255,.03)'; g.fillRect(0, 0, W, H); [[1230, .8, 0], [1330, 1.0, -430], [1470, 1.25, 120], [1230, .8, -900], [1330, 1.0, -1240], [1470, 1.25, -1000]].forEach(([y, s, o], i) => auto(g, o + 200 + t * (1050 + i * 60), y + 60, s, { polizei: true, t, v: 24 }));
  tempo(g, t, 12, '#cfe0ff', .7, 5200, 200, 1700, 7); schild(g, 'STREIFENWAGEN', '20', ss(.05, .3, t), F.blau);
});
// 24 Hubschrauber
szene(A('heli') - .08, { ein: 'schlag' }, (g, t) => { himmel(g, '#060a24', '#2a3990', t); mond(g, 230, 420, 100); stadt(g, 41, 1560, t * 60, '#1a2566', .35, 700, 150); stadt(g, 42, 1700, 300 + t * 130, '#0f1743', .4, 520, 130); heli(g, lerp(1250, 480, raus(t / .9)), 720, 1.5, t, { licht: 1.35 + Math.sin(t * 2.4) * .22 }); g.fillStyle = '#0a0f2e'; g.fillRect(0, 1698, W, 300); });
// 25 Mann in Schwarz
szene(A('sucht') - .1, { ein: 'wisch' }, (g, t, T, d) => {
  const n = WT('sucht', 5) - A('sucht') + .02; if (t < n) { g.fillStyle = verlauf(g, 0, H, '#0b1a3a', '#0a1028'); g.fillRect(0, 0, W, H); for (let i = 0; i < 24; i++) linie(g, [[0, i * 84], [W, i * 84]], 2, 'rgba(90,150,255,.18)'); for (let i = 0; i < 14; i++) linie(g, [[i * 84, 0], [i * 84, H]], 2, 'rgba(90,150,255,.18)'); mit(g, W / 2, 1440, 1.2 + t * .03, 0, () => { silhouette(g, 1, 1, q => mannInSchwarz(q, { ohneEis: true }), '#03050f', 1); }); text(g, '?', W / 2, 530, 170, F.gelb, { fett: 900 }); const y = 360 + ((t * 900) % 1100); g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgba(90,170,255,.3)'; g.fillRect(140, y, W - 280, 12); g.restore(); linie(g, [[140, 330], [W - 140, 330], [W - 140, 1300], [140, 1300]], 8, F.blau, true); schild(g, 'FAHNDUNG', 'MANN IN SCHWARZ', ss(.05, .35, t), F.blau); }
  else { const q = t - n; himmel(g, '#0a0f30', '#2a3578', t); stadt(g, 51, 1300, 200, '#1a2566', .3, 900, 150); g.fillStyle = '#2b3160'; g.fillRect(0, 1300, W, 800); linie(g, [[0, 1300], [W, 1300]], 10, K); const e = ss(.15, .3, q); g.fillStyle = `rgba(4,6,24,${.55 * e})`; g.fillRect(0, 0, W, H); if (e) { strahl(g, 560, -300, Math.PI / 2, 2100, 900, '#f2f6ff', .75 * e); kreis(g, 540, 1500, 330, 74); fuell(g, `rgba(240,245,255,${.5 * e})`); } const f = Math.max(0, q - 1.15); mit(g, 540, 1520, 1.12, 0, () => mannInSchwarz(g, { hoch: raus((q - .35) / .22), t, eisFall: 0 })); for (const s of [-1, 1]) { const k = raus((q - .5) / .4); mit(g, W / 2 + s * lerp(1100, 560, k), 1640, [s * -.95, .95], 0, () => auto(g, 0, 0, 1, { polizei: true, kehrt: s > 0, t, v: 24 * (1 - k) })); } if (q > .4) for (const s of [-1, 1]) if (Math.sin(t * 22) * s > 0) glut(g, W / 2 + s * 480, 1300, 700, '#2b7bff', .6); if (q > .45) schild(g, 'FALSCHER MANN', '', ss(.45, .75, q), F.rot); }
});
// 26 Die Katze auf dem Dach
szene(A('katze') - .15, { ein: 'dunkel' }, (g, t, T, d) => {
  g.save(); const z = lerp(1, 1.12, io(t / d)); g.translate(W / 2, 1000); g.scale(z, z); g.translate(-W / 2, -1000); himmel(g, '#060922', '#2c3a92', t, 130); mond(g, 560, 720, 330); stadt(g, 61, 1500, 300 + t * 14, '#141d55', .3, 560, 130); const hx = lerp(1250, 40, t / d); heli(g, hx, 330, .5, t, { licht: 1.75 + Math.sin(t * 1.4) * .3 });
  for (let i = 0; i < 3; i++) if (Math.sin(t * 15 + i * 2) > 0) glut(g, 160 + i * 380, 1520, 260, '#2b7bff', .5);
  // Dach
  poly(g, [[-200, 1366], [W + 200, 1300], [W + 200, 2300], [-200, 2300]]); form(g, '#33274f', 10); g.save(); g.clip(); for (let r = 0; r < 9; r++) for (let i = -2; i < 14; i++) { const x = i * 104 + (r & 1) * 52, y = 1376 + r * 74 - x * .05; g.beginPath(); g.arc(x, y, 52, 0, Math.PI); g.closePath(); form(g, mix('#5a3f78', '#33274f', r / 9), 6); } g.restore(); linie(g, [[-200, 1366], [W + 200, 1300]], 34, K); linie(g, [[-200, 1364], [W + 200, 1298]], 20, '#7a5a9c');
  rr(g, 860, 1040, 130, 280, 4); form(g, '#6b4a5c', 9); rr(g, 842, 1016, 166, 40, 6); form(g, '#8a6272', 8);
  const halt = A('niemand') + .25 - A('katze') + .15, tt = Math.min(t, halt), x = lerp(60, 480, ss(0, halt, tt)), st = ss(halt - .15, halt, t), w = T - E('niemand'); mit(g, x, 1352 - x * .05, 1.12, -.05, () => katzeSeite(g, { ph: tt * 7.4, still: st, maske: true, beutel: true, schwanz: 1, t, stern: true, dreh: lerp(.7, .1, st), bx: lerp(.6, 0, st), lid: w > .05 && w < .34 ? 0 : 0, pup: .5, lach: 1, neig: st * -.06, zwink: w > .05 && w < .5 }));
  g.restore();
});
// 27 Vier Uhr morgens
szene(A('vieruhr') - .15, { ein: 'dunkel' }, (g, t) => {
  g.fillStyle = verlauf(g, 0, 1300, '#141a44', '#4a4378', '#8a5f86'); g.fillRect(0, 0, W, H); for (let i = 0; i < 30; i++) { g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(hash(i) * W, hash(i + 5) * 500, 3, 3); } stadt(g, 71, 1220, t * 60, '#2a2a5e', .1, 760, 150); stadt(g, 72, 1240, 300 + t * 150, '#1c1f4a', .08, 460, 120); g.fillStyle = verlauf(g, 1230, 1950, '#3a3a66', '#1c1d3e'); g.fillRect(0, 1230, W, 800); linie(g, [[0, 1230], [W, 1230]], 10, K); for (let i = 0; i < 5; i++) { const x = ((i * 520 - t * 420) % 2600 + 2600) % 2600 - 300; rr(g, x, 1530, 200, 20, 6); fuell(g, '#8c8bb5'); }
  for (let i = 0; i < 3; i++) { const x = ((i * 760 - t * 330) % 2280 + 2280) % 2280 - 300; linie(g, [[x, 1240], [x, 560]], 24, K); linie(g, [[x, 1240], [x, 560]], 11, '#4b5484'); linie(g, [[x, 560], [x + 110, 540]], 20, K); kreis(g, x + 120, 556, 40, 20); form(g, '#ffe2a0', 7); strahl(g, x + 120, 560, Math.PI / 2, 760, 560, '#ffd27a', .42); }
  auto(g, 470 + Math.sin(t) * 20, 1440, 1.15, { farbe: '#8a5a4a', t, v: 7, fahrer: true }); g.strokeStyle = 'rgba(190,205,255,.35)'; g.lineWidth = 3; for (let i = 0; i < 90; i++) { const x = (hash(i) * 1300 - t * 90) % 1300, y = ((hash(i + 9) * 2000 + t * 1700) % 2000) - 40; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 7, y + 46); g.stroke(); }
  mit(g, W / 2, 430, 1, 0, () => { }); schild(g, '04:00 UHR', 'FEIERABEND', ss(.15, .5, t));
});
// 28 Müde. Geschlagen.
szene(A('muede') - .2, { ein: 'schlag' }, (g, t, T) => {
  g.fillStyle = '#12142c'; g.fillRect(0, 0, W, H); const l = Math.max(0, Math.sin(t * 3.1)) ** 2; mit(g, 540, 2360 + Math.sin(t * 9) * 3, 1.95, 0, () => falk(g, { lid: lerp(.5, .82, ss(0, 1.4, t)), braue: -.7, neig: Math.sin(t * 1.4) * .04 + ss(.7, 1.2, t) * .06, ky: ss(.7, 1.2, t) * 16, l: [-96, -470], r: [96, -470] }));
  g.fillStyle = 'rgba(14,16,44,.48)'; g.fillRect(0, 0, W, H); glut(g, lerp(-200, W + 200, (t * .55) % 1), 500, 900, '#ffc06a', .5); g.save(); g.lineWidth = 86; g.strokeStyle = K; g.beginPath(); g.ellipse(540, 1710, 430, 300, 0, Math.PI * 1.03, Math.PI * 1.97); g.stroke(); g.lineWidth = 62; g.strokeStyle = '#2b2f4d'; g.stroke(); g.restore(); for (const s of [-1, 1]) { kreis(g, 540 + s * 300, 1500, 62); form(g, HAUT, 9); for (const q of [-22, 0, 22]) linie(g, [[540 + s * 300 + q, 1462], [540 + s * 300 + q, 1492]], 7, K); }
  poly(g, [[-60, -60], [W + 60, -60], [W + 60, 250], [W - 90, 330], [90, 330], [-60, 250]]); form(g, '#1c1f3c', 10); for (const s of [0, 1]) { poly(g, s ? [[W + 60, 240], [W - 90, 330], [W + 10, 1500], [W + 60, 1500]] : [[-60, 240], [90, 330], [-10, 1500], [-60, 1500]]); form(g, '#1c1f3c', 10); } for (let i = 0; i < 46; i++) { const y = 350 + ((hash(i + 3) * 1100 + t * 60 * hash(i)) % 1100), x = 90 + hash(i) * 900; kreis(g, x, y, 4 + hash(i + 2) * 6, 7 + hash(i + 2) * 8); fuell(g, 'rgba(190,215,255,.35)'); } const w = -Math.PI / 2 + Math.sin(t * 3.6) * .95; for (const x of [330, 860]) { linie(g, [[x, 1450], [x + Math.cos(w) * 900, 1450 + Math.sin(w) * 900]], 18, 'rgba(8,9,22,.8)'); }
});
// 29 Die Wohnungstür
szene(A('tuer') - .15, { ein: 'dunkel' }, (g, t, T) => {
  const k = io((t - .25) / .7); g.save(); g.translate(W / 2, 1100); g.scale(1 + t * .03, 1 + t * .03); g.translate(-W / 2, -1100); g.fillStyle = verlauf(g, 0, H, '#1a1430', '#2c2044'); g.fillRect(-100, -100, W + 200, H + 200); poly(g, [[-100, 1330], [W + 100, 1330], [W + 100, 2100], [-100, 2100]]); fuell(g, '#2a1b30'); for (let i = 0; i < 6; i++) linie(g, [[540 + (i - 2.5) * 200, 1330], [540 + (i - 2.5) * 640, 2100]], 5, 'rgba(10,6,20,.6)'); linie(g, [[-100, 1330], [W + 100, 1330]], 9, K);
  rr(g, 262, 420, 556, 916, 4); form(g, '#5a3f55', 10); rr(g, 300, 458, 480, 878, 0); form(g, '#0b0a18', 9); g.save(); rr(g, 300, 458, 480, 878, 0); g.clip(); g.fillStyle = verlauf(g, 458, 1336, '#ffd58a', '#ffb45e'); g.fillRect(300, 458, 480 * k, 880); g.globalAlpha = k; for (let i = 0; i < 5; i++) linie(g, [[300, 1336 - i * 30], [780, 1336 - i * 30]], 6, 'rgba(150,80,30,.35)'); if (k > .1) mit(g, 540, 1336, .86, 0, () => falk(g, { lid: .5, braue: -.5, neig: .05, lach: ss(1.2, 1.7, t), by: .8, l: [-120, -400], r: [130, -400] })); g.restore();
  mit(g, 300, 458, [1 - k * .82, 1], 0, () => { g.save(); g.transform(1, k * -.12, 0, 1, 0, 0); rr(g, 0, 0, 480, 878, 0); form(g, '#7a4636', 9); for (const y of [50, 460]) { rr(g, 60, y, 360, 360, 4); form(g, '#8d5441', 7); } kreis(g, 430, 460, 20); form(g, F.gelb, 6); g.restore(); });
  g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = k; poly(g, [[300, 1336], [300 + 480 * k, 1336], [1060, 2100], [20, 2100]]); g.fillStyle = verlauf(g, 1336, 2000, 'rgba(255,190,100,.6)', 'rgba(255,170,80,.05)'); g.fill(); g.restore(); glut(g, 540, 1000, 800, '#ffb45e', .35 * k);
  kreis(g, 540, 1668, 190, 28); fuell(g, 'rgba(5,3,14,.55)'); mit(g, 540, 1664, 1.28, 0, () => katzeSitz(g, { hinten: 1, t: t * 1.7, ohrL: puls(.3, .55, t) * -.6, ohrR: puls(.4, .65, t) * .5, hinter: '#3a2238', halsband: true })); g.restore();
});
// 30 Na, Minka?
szene(A('minka') - .2, { ein: 'schlag' }, (g, t, T, d) => {
  g.fillStyle = verlauf(g, 0, H, '#e07a4f', '#8f3f5a'); g.fillRect(0, 0, W, H); glut(g, 540, 700, 1000, '#ffd58a', .6); for (let i = 0; i < 9; i++) { const x = hash(i) * W, y = 1500 - ((t * 130 + hash(i + 4) * 1300) % 1300); g.save(); g.globalAlpha = .28; mit(g, x, y, .5 + hash(i) * .5, Math.sin(t + i) * .3, () => { g.beginPath(); g.moveTo(0, 26); g.bezierCurveTo(-60, -20, -30, -60, 0, -26); g.bezierCurveTo(30, -60, 60, -20, 0, 26); fuell(g, '#ffe3c2'); }); g.restore(); }
  const st = ss(.75, 1.05, t), kr = st * Math.sin(t * 13), z = 1 + t * .03; mit(g, 540, 1720, 2.35 * z, 0, () => katzeSitz(g, { t, halsband: true, pup: .78, lid: lerp(t > .35 && t < .5 ? 1 : 0, .93, ss(.85, 1.15, t)), lach: 1, neig: st * .1 + kr * .025, ky: st * 8, hinter: '#d9764f' })); if (st > 0) mit(g, 700 + kr * 16, lerp(200, 640, raus((t - .6) / .4)) + Math.abs(kr) * 8, 1, .22, () => { rohr(g, [[190, -700], [0, 0]], 150, MANTEL, 10); mit(g, 6, -20, 1, .26, () => { rr(g, -90, -60, 180, 60, 14); form(g, MANTEL2, 9); }); weich(g, [[-70, 0], [66, -10], [74, 74], [40, 120], [-40, 126], [-78, 70]], true, .5); form(g, HAUT, 9); for (const q of [-46, -10, 28]) rohr(g, [[q, 80], [q - 10, 146 + kr * 7]], 32, HAUT, 8); });
  schild(g, 'MINKA', 'FALKS KATZE', ss(.2, .5, t));
});
// 31 Er erzählt ihr alles
function sofa(g, t, o = {}) {
  wohnzimmer(g); lampe(g, 975, 1400, t); mit(g, 500, 1480, 1, 0, () => { rr(g, -470, -560, 940, 420, 70); form(g, '#2f7f86', 10); linie(g, [[0, -550], [0, -200]], 7, '#1f5d66'); });
  mit(g, 330, 1640, 1.0, 0, () => falk(g, { hut: false, lid: .3, dreh: .55, bx: .7, by: .35, mund: o.mund ?? 0, braue: Math.sin(t * 5) * .5, l: [-190, -480], r: [lerp(170, 230, .5 + .5 * Math.sin(t * 4.2)), lerp(-560, -760, .5 + .5 * Math.sin(t * 4.2 + .6))], ky: Math.sin(t * 8) * 4 }));
  mit(g, 500, 1480, 1, 0, () => { rr(g, -470, -210, 940, 150, 40); form(g, '#3a969c', 10); linie(g, [[0, -204], [0, -66]], 7, '#1f5d66'); for (const s of [-1, 1]) { rr(g, s * 460 - 80, -330, 160, 320, 60); form(g, '#2f7f86', 10); } rr(g, -480, -80, 960, 74, 20); form(g, '#256970', 10); });
  mit(g, 730, 1290, .92, 0, () => katzeSitz(g, { t, halsband: true, dreh: -.7, bx: -.9, by: -.5, pup: o.pup ?? .6, lach: .5, lid: o.lid ?? 0, ohrL: o.ohr ?? 0, hinter: '#2f7f86' }));
  kreis(g, 520, 1690, 360, 60); form(g, '#8d5441', 10); kreis(g, 520, 1676, 360, 56); form(g, '#a8674f', 8); mit(g, 640, 1660, .9, 0, () => { rr(g, -34, -80, 68, 80, 8); form(g, '#f6f1e7', 7); });
}
const mundBei = T => { for (const s of ZEIT.saetze) for (const w of s.w) if (T >= w[1] && T <= w[2]) return .35 + .4 * Math.abs(Math.sin(T * 19)); return 0; };
function symbol(g, i, t) { // Kamera, Laser, Tresor
  if (i === 0) kamera(g, 0, 26, 1.05, Math.sin(t * 3), 1, t); else if (i === 1) { for (const [y, r] of [[-60, .1], [0, -.12], [60, .06]]) mit(g, 0, y, 1, r, () => { linie(g, [[-105, 0], [105, 0]], 22, 'rgba(255,60,80,.3)'); linie(g, [[-105, 0], [105, 0]], 10, F.rot); }); } else { rr(g, -88, -88, 176, 176, 16); form(g, '#8f97c4', 9); rr(g, -64, -64, 128, 128, 10); form(g, '#6d76a8', 6); mit(g, 0, 0, 1, t * 2.4, () => { kreis(g, 0, 0, 36); form(g, '#d9dded', 7); for (let k = 0; k < 3; k++) mit(g, 0, 0, 1, k * Math.PI / 3, () => linie(g, [[-46, 0], [46, 0]], 9, K)); }); }
}
szene(A('erzaehlt') - .15, { ein: 'schlag' }, (g, t, T, d) => { g.save(); g.translate(560, 1100); g.scale(1.04 + t * .02, 1.04 + t * .02); g.translate(-560, -1100); sofa(g, t, { mund: mundBei(T) }); g.restore();
  ['wkam', 'wlas', 'wtre'].forEach((id, i) => { const k = T - A(id) + .08; if (k < 0) return; const f = feder(clamp(k / .35)), x = 210 + i * 330, y = 440 + Math.sin(t * 2 + i * 2) * 10; mit(g, x, y, f, 0, () => { kreis(g, 0, 0, 142); form(g, '#fdf8ee', 10); mit(g, 0, 0, .95, 0, () => symbol(g, i, t)); }); });
  schild(g, 'JEDEN ABEND', '', ss(.2, .5, t)); });
// 32 In ihren Augen
szene(A('wtre') + 1.0, { ein: 'schlag' }, (g, t, T, d) => { g.fillStyle = verlauf(g, 0, H, '#4a2b4f', '#1b1236'); g.fillRect(0, 0, W, H); glut(g, 960, 500, 900, '#ffb25a', .4); const i = Math.floor(t / .42) % 3; mit(g, 540, 940, 3.6 + t * .12, Math.sin(t) * .02, () => katzeKopf(g, { pup: lerp(.6, 1, ss(0, .5, t)), lach: .2, hinter: '#3a2244', spiegel: (q, x, y) => mit(q, x, y, .2, 0, () => symbol(q, i, t)) })); });
// 33 Und Minka?
szene(A('undminka') - .12, { ein: 'schlag' }, (g, t, T, d) => {
  const b = WT('hoert', 3), m = T > b - .02 ? clamp((T - b + .02) / .1) : 0, st = m > 0 && T < b + .3; g.fillStyle = m ? verlauf(g, 0, H, '#1a0b2e', '#5c1230') : verlauf(g, 0, H, '#6a4460', '#33203f'); g.fillRect(0, 0, W, H); if (!m) { mit(g, 190, 1560, 1.5, 0, () => { falk(g, { hut: false, dreh: .5, mund: .5 + .3 * Math.sin(t * 15), lid: .3 }); }); g.fillStyle = 'rgba(62,36,72,.68)'; g.fillRect(0, 0, W, H); } else { g.save(); g.translate(W / 2, 900); g.rotate(t * .3); for (let i = 0; i < 18; i++) { g.rotate(TAU / 18); g.fillStyle = 'rgba(255,60,80,.13)'; g.beginPath(); g.moveTo(0, 0); g.lineTo(1700, -120); g.lineTo(1700, 120); g.fill(); } g.restore(); }
  const wx = st ? (hash(Math.floor(T * 30)) - .5) * 40 : 0; mit(g, 560 + wx, 1000, lerp(2.7, 3.2, io(t / d)) + (m ? .16 : 0), m ? 0 : Math.sin(t * 1.2) * .05, () => katzeKopf(g, { maske: !!m, boese: m * .7, pup: m ? .16 : .7, lach: m ? 1 : .25, funkel: m * .5, ohrR: puls(.35, .6, t) * .7, ohrL: puls(.55, .8, t) * -.6, bx: m ? 0 : -.8, hinter: m ? '#3a0f30' : '#553850', dreh: m ? 0 : -.3, lid: T > b + .95 && T < b + 1.1 ? 1 : 0 }));
  if (st) { g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 9; i++) { const y = hash(i + Math.floor(T * 30)) * H; g.fillStyle = i & 1 ? 'rgba(255,40,80,.35)' : 'rgba(60,200,255,.3)'; g.fillRect(0, y, W, 14 + hash(i) * 50); } g.restore(); }
});
// 34 Der Napf
function napf(g, x, y, s, t, fund) { mit(g, x, y, s, 0, () => { kreis(g, 0, 16, 300, 40); fuell(g, 'rgba(20,8,20,.45)'); kreis(g, 0, -150, 262, 74); form(g, '#7d1d30', 10); g.save(); g.beginPath(); g.rect(-400, -700, 800, 560); g.ellipse(0, -150, 256, 70, 0, 0, TAU); g.clip('nonzero'); const f = (n, dy, o) => { for (let i = 0; i < n; i++) { const a = hash(i + o) * TAU, r = Math.sqrt(hash(i + o + 40)); const px = Math.cos(a) * r * 226, py = -158 + dy + Math.sin(a) * r * 46 - (1 - r) * 74; mit(g, px, py, 1, hash(i) * 6, () => { if (i % 3) { kreis(g, 0, 0, 24, 18); form(g, '#b8713a', 5); } else { weich(g, [[-26, 0], [0, -14], [16, 0], [30, -13], [30, 13], [16, 0], [0, 14]], true, .3); form(g, '#d9924e', 5); } }); } }; f(34, 0, 1); if (fund > 0) { mit(g, 30, lerp(-120, -262, fund), 1, .2, () => diamant(g, 0, 0, .78, t, fund)); } f(20, 40, 90); g.restore(); weich(g, [[-262, -150], [-300, 4], [300, 4], [262, -150]], true, .12); const zug = () => { g.beginPath(); g.moveTo(-262, -150); g.bezierCurveTo(-262, -60, 262, -60, 262, -150); g.lineTo(306, -4); g.quadraticCurveTo(0, 34, -306, -4); g.closePath(); }; zug(); form(g, '#e8323f', 10); g.save(); zug(); g.clip(); g.fillStyle = 'rgba(90,0,30,.28)'; g.fillRect(120, -200, 220, 260); g.restore(); zug(); kontur(g, 10); text(g, 'MINKA', 0, -30, 84, '#fff', { fett: 900, sperr: 6 }); }); }
szene(A('unddann') - .3, { ein: 'dunkel' }, (g, t, T, d) => {
  const fund = feder(clamp((T - A('napf') + .05) / .6)), blau = clamp((T - A('napf')) / .4); g.save(); const z = lerp(1, 1.28, io((t - .6) / 2.2)); g.translate(590, 1010); g.scale(z, z); g.translate(-590, -1190); g.fillStyle = verlauf(g, 0, 1240, '#3a2a55', '#7a4a6a'); g.fillRect(-200, -200, W + 400, 1500); for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { rr(g, i * 150 - 60, j * 150 + 30, 140, 140, 10); fuell(g, (i + j) & 1 ? 'rgba(255,220,220,.07)' : 'rgba(255,220,220,.03)'); } rr(g, -200, 1170, W + 400, 80, 0); form(g, '#54334f', 9); g.fillStyle = verlauf(g, 1250, 2000, '#8c5a58', '#3a2238'); g.fillRect(-200, 1250, W + 400, 1000); linie(g, [[-200, 1250], [W + 200, 1250]], 9, K); glut(g, 900, 300, 1000, '#ffb25a', .3);
  mit(g, 800, 1330, 1.12, 0, () => katzeSitz(g, { t, halsband: true, dreh: -.4, bx: -.5, by: .6, pup: .55, lach: ss(1.1, 1.6, t), hinter: '#74476a', lid: puls(.8, .98, t) > .3 ? 1 : 0 })); napf(g, 400, 1500, 1.25, t, fund); 
  const k = t < .75 ? 1 : 1 - ss(.75, 1.0, t); if (k > 0) { for (let i = 0; i < 12; i++) { const q = (t * 2.4 + hash(i)) % 1; if (t < .75) mit(g, 400 + (hash(i + 7) - .5) * 130, lerp(820, 1290, q * q), 1, q * 7, () => { kreis(g, 0, 0, 24, 18); form(g, '#b8713a', 5); }); } mit(g, 400 + (1 - k) * -700, 690, 1.1, 2.4, () => { rr(g, -120, -190, 240, 340, 10); form(g, '#4fa39a', 9); mit(g, 0, 0, 1, Math.PI, () => { rr(g, -90, -60, 180, 120, 60); fuell(g, '#fdf8ee'); text(g, 'KATZENFUTTER', 0, 0, 30, '#2b2230'); }); }); }
  g.fillStyle = `rgba(30,90,220,${.22 * blau})`; g.fillRect(-200, -200, W + 400, H + 400); glut(g, 440, 1150, 900, F.stern, .32 * blau); for (let i = 0; i < 10; i++) { const f = Math.max(0, Math.sin(t * 3 + i * 1.9)) ** 5 * blau; funke(g, 440 + (hash(i) - .5) * 560, 1130 + (hash(i + 5) - .5) * 460, 70 * f, '#e8fbff'); } g.restore();
});
// 35 Falk begreift
szene(E('napf') + .35, { ein: 'schlag' }, (g, t) => { g.fillStyle = verlauf(g, 0, H, '#0a1030', '#1d5fae'); g.fillRect(0, 0, W, H); glut(g, 540, 1750, 1500, F.stern, .75); const z = lerp(2.4, 3.0, raus(t / 1.6)), s = ss(.35, .55, t); mit(g, 540, 930 + 826 * z, z, 0, () => { falk(g, { hut: false, lid: lerp(.4, 0, s), schock: s, mund: ss(.55, .75, t) * .5, by: .9, braue: -.9 * s }); }); g.save(); g.globalCompositeOperation = 'soft-light'; g.fillStyle = verlauf(g, 300, 1700, 'rgba(10,20,90,.9)', 'rgba(120,220,255,.9)'); g.fillRect(0, 0, W, H); g.restore(); for (let i = 0; i < 6; i++) { const f = Math.max(0, Math.sin(t * 4 + i * 1.7)) ** 6; funke(g, 160 + hash(i) * 760, 1250 + hash(i + 5) * 300, 60 * f); } });
// 36 Zwinkern und Schluss
szene(E('napf') + 2.0, { ein: 'schlag' }, (g, t, T, d) => {
  g.fillStyle = verlauf(g, 0, H, '#ffb82e', '#f0763a'); g.fillRect(0, 0, W, H); g.save(); g.translate(W / 2, 900); g.rotate(t * .25); for (let i = 0; i < 16; i++) { g.rotate(TAU / 16); g.fillStyle = 'rgba(255,232,150,.4)'; g.beginPath(); g.moveTo(0, 0); g.lineTo(1700, -160); g.lineTo(1700, 160); g.fill(); } g.restore(); const w = t > .45 && t < .95; mit(g, 540, 940, 3.1, w ? .06 : 0, () => { katzeKopf(g, { pup: .5, lach: 1, hinter: '#ffb02e', ohrR: w ? .3 : 0, zwink: w }); });
  const k = rein((t - 1.05) / .45); if (k > 0) { const r = lerp(1500, 0, clamp(k)); g.save(); g.beginPath(); g.rect(0, 0, W, H); g.moveTo(690, 910); g.ellipse(690, 910, r * .55, r, 0, 0, TAU, true); g.clip('evenodd'); g.fillStyle = '#05060f'; g.fillRect(0, 0, W, H); g.restore(); }
  if (t > 1.6) { g.fillStyle = verlauf(g, 0, H, '#05060f', '#131536'); g.fillRect(0, 0, W, H); const q = t - 1.6; for (const s of [-1, 1]) auge(g, W / 2 + s * 170, 660, 118, ss(0, .2, q) * (q > 1.15 && q < 1.32 ? .06 : 1), .3, s); titel(g, q - .15); if (q > .75) { g.globalAlpha = ss(.75, 1.05, q); text(g, 'ENDE … ODER?', W / 2, 1260, 82, '#fff', { fett: 800, sperr: 10 }); g.globalAlpha = 1; } }
});
SZ.forEach((s, i) => s.bis = SZ[i + 1]?.von ?? ZEIT.dauer);
