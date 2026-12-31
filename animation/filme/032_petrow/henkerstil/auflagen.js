// Was zusätzlich im Bild passiert. Bausteine aus dem Henker (Teil 2 und 3), unten die Einstellungen dieses Films
const DUNKEL = 'rgba(16,9,9,.94)', PAPIER = '#f3e6c8', Z = (s, w) => ZEIT[s][w];
const hopp = v => { const u = kl(v / .20); return u <= 0 ? 0 : 1 + 2.4 * Math.pow(u - 1, 3) + 1.4 * Math.pow(u - 1, 2); };       // springt leicht über das Ziel hinaus
const RUECKE = [['alarm', 'Weltuntergang', 1.10, 540, 720], ['petrow', 'Nachtschicht', 1.07, 540, 720], ['sicher', 'sicher', 1.09, 540, 720], ['anruf', 'weiter', 1.10, 500, 700], ['silo', 'zurück', 1.06, 540, 800], ['fehlalarm', 'Fehlalarm', 1.08, 560, 720], ['protokoll', 'ausgefüllt', 1.08, 600, 800], ['hand', 'keine', 1.08, 540, 700]];       // [Szene, Wort, Vergrößerung, um welchen Punkt]
const STOESSE = [[.0, 13], [Z('alarm', 'Weltuntergang'), 8], [Z('frei', 'er') + .20, 8], [Z('fuenf', 'fünf') + .1, 8], [ANF.silo + .1, 7], [Z('geizig', 'geizig'), 8], [Z('keiner', 'mehr'), 7], [Z('ruege', 'Rüge'), 11], [Z('protokoll', 'nicht'), 7]];
const RAND = {};
window.TEXT = s => s;
const zahl = n => String(Math.round(n)).replace(/(\d)(?=(\d{3})+$)/g, '$1.');
window.TRAFO = (t, s, schub) => { let a = 1, x = 0, y = 0; const e = RAND[s[0]]; if (e) { a = e[0]; x = e[1] * (1 - a); y = e[2] * (1 - a); } const r = RUECKE.find(r => r[0] === s[0]); if (r) { const u = kl((t - Z(r[0], r[1])) / .10), z = 1 + (r[2] - 1) * u * (2 - u); a *= z; x = r[3] + (x - r[3]) * z; y = r[4] + (y - r[4]) * z; }
  const b = Math.max(schub, 1); x = 540 + (x - 540) * b; y = 960 + (y - 960) * b; a *= b;       // Schnittschub um die Bildmitte
  for (const [t0, g] of STOESSE) { const v = t - t0; if (v >= 0 && v < .30) { const k = g * Math.exp(-v * 14), rand = 1.012; x = 540 + (x - 540) * rand + k * Math.sin(v * 95); y = 960 + (y - 960) * rand + k * Math.cos(v * 80); a *= rand; } } return { a, x: Math.min(0, Math.max(x, W - W * a)), y: Math.min(0, Math.max(y, H - H * a)) }; };
const text = (g, s, x, y, gr, farbe, aus = 'left') => { g.font = `800 ${gr}px BC`; g.textAlign = aus; g.textBaseline = 'middle'; g.fillStyle = farbe; g.fillText(s, x, y); }, breite = (g, s, gr) => { g.font = `800 ${gr}px BC`; return g.measureText(s).width; };
function kasten(g, x, y, b, h, r, f, rand, d) { g.beginPath(); g.roundRect(x, y, b, h, r); g.fillStyle = f; g.fill(); if (d) { g.lineWidth = d; g.strokeStyle = rand; g.stroke(); } }
function auf(g, t, a, b, x, y, mal, dreh = 0) { if (t < a || t > b) return; const e = hopp(t - a) * (1 - .4 * kl((t - b + .10) / .10)); g.save(); g.globalAlpha = kl((t - a) / .06) * kl((b - t) / .10); g.translate(x, y); g.rotate(dreh); g.scale(e, e); g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 18; g.shadowOffsetY = 6; mal(); g.restore(); }
const ohne = g => { g.shadowColor = 'transparent'; };
function etikett(g, t, a, b, l, r, y = 215) { auf(g, t, a, b, 540, y, () => { const gr = 54, bl = breite(g, l, gr), br = breite(g, r, gr), ges = bl + br + 108; kasten(g, -ges / 2, -44, ges, 88, 18, DUNKEL, FARBE, 5); ohne(g); text(g, l, -ges / 2 + 34, 4, gr, FARBE); text(g, r, ges / 2 - 34, 4, gr, '#fff', 'right'); }); }
function schild(g, t, a, b, p, s, strich = 1e9) { auf(g, t, a, b, p[0], p[1], () => { const gr = 56, br = breite(g, s, gr) + 52; g.beginPath(); g.moveTo(-20, -26); g.lineTo(20, -26); g.lineTo(0, 4); g.fillStyle = PAPIER; g.fill(); kasten(g, -br / 2, -106, br, 82, 14, PAPIER); ohne(g); text(g, s, 0, -62, gr, '#1a0f0d', 'center'); const u = kl((t - strich) / .14); if (u > 0) { g.lineCap = 'round'; g.lineWidth = 13; g.strokeStyle = FARBE; g.beginPath(); g.moveTo(-br / 2 - 14, -50); g.lineTo(-br / 2 - 14 + (br + 28) * u, -50 - 26 * u); g.stroke(); } }); }       // p = Spitze des Schilds
function stempel(g, t, a, b, p, s, gr = 104, dreh = -.13) { if (t < a || t > b) return; const u = kl((t - a) / .09), z = 1.9 - .9 * u * u; g.save(); g.globalAlpha = kl((t - a) / .04) * .95 * kl((b - t) / .05 + .001); g.translate(...p); g.rotate(dreh); g.scale(z, z); const br = breite(g, s, gr) + 56; kasten(g, -br / 2, -gr * .62, br, gr * 1.24, 14, 'rgba(255,240,225,.92)', FARBE, 11); text(g, s, 0, gr * .06, gr, FARBE, 'center'); g.restore(); }
function haken(g, x, y, u, gut) { g.lineCap = g.lineJoin = 'round'; g.lineWidth = 12; g.strokeStyle = gut ? '#1f7a3a' : FARBE; const L = gut ? [[[-22, 0], [-6, 18], [26, -24]]] : [[[-20, -20], [20, 20]], [[20, -20], [-20, 20]]]; L.forEach((l, i) => { const v = kl(u * L.length - i), n = (l.length - 1) * v; if (v <= 0) return; g.beginPath(); g.moveTo(x + l[0][0], y + l[0][1]); for (let k = 1; k < l.length; k++) { const q = kl(n - k + 1); if (q > 0) g.lineTo(x + l[k - 1][0] + (l[k][0] - l[k - 1][0]) * q, y + l[k - 1][1] + (l[k][1] - l[k - 1][1]) * q); } g.stroke(); }); }
function zettel(g, t, a, b, x, y, kopf, Z_) { const e = st(t, a, a + .22), w = st(t, b - .16, b); if (t < a || t > b) return; const h = 104 + 78 * Z_.length; g.save(); g.translate(x, y - 40 * (1 - e) * (1 - e) - 620 * (1 - e) - 700 * w); g.rotate(-.035 + .05 * (1 - e)); g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 22; g.shadowOffsetY = 8; kasten(g, 0, 0, 430, h, 10, PAPIER); ohne(g); kasten(g, 0, 0, 430, 84, 10, '#7d1a12'); text(g, kopf, 215, 46, 58, '#fff', 'center');
  Z_.forEach(([s, t0, t1, gut], i) => { const yy = 134 + 78 * i, v = kl((t - t0) / .16); if (v > 0) { g.save(); g.globalAlpha = v; text(g, s, 32 - 14 * (1 - v), yy, 58, '#1a0f0d'); g.restore(); } g.lineWidth = 2; g.strokeStyle = 'rgba(60,30,20,.25)'; g.beginPath(); g.moveTo(24, yy + 38); g.lineTo(406, yy + 38); g.stroke(); haken(g, 372, yy, kl((t - t1) / .20), gut); }); g.restore(); }
function faellt(g, t, a, t0, p, s, gr, dreh) { const v = t - t0; if (t < a || v > .75) return; const k = Math.max(v, 0); g.save(); g.translate(p[0] - 60 * k, p[1] - 150 * k + 1500 * k * k); g.rotate(dreh - 1.3 * k); g.globalAlpha = .95 * (1 - kl((k - .45) / .25)); const br = breite(g, s, gr) + 56; kasten(g, -br / 2, -gr * .62, br, gr * 1.24, 14, 'rgba(255,240,225,.92)', FARBE, 11); text(g, s, 0, gr * .06, gr, FARBE, 'center'); g.restore(); }       // der Stempel löst sich und fällt ab
window.AUFLAGE = (g, t, s, T, f) => { const n = s[0], A = s[1], E = s[2], p = (k, dy = 0) => { const q = SPUR[n][k], [x, y] = q[Math.min(f, q.length - 1)]; return [x * T.a + T.x, (y + dy) * T.a + T.y]; }; g.save();
  if (n === 'bunker') etikett(g, t, Z(n, 'Sowjetunion') + .45, E - .04, 'SOWJETUNION', '1983', 345);
  if (n === 'anflug') etikett(g, t, A + .20, E + 1, 'RAKETEN', '1', 930);
  if (n === 'zwei') etikett(g, t, A - 1, E + 1, 'RAKETEN', t < Z(n, 'noch') - .05 ? '1' : '2', 930);
  if (n === 'fuenf') { const F = [Z(n, 'Dann'), Z(n, 'sind'), Z(n, 'fünf') - .06]; etikett(g, t, A - 1, E - .03, 'RAKETEN', String(2 + F.filter(x => t >= x).length), 930); }
  if (n === 'sicher') etikett(g, t, Z(n, 'ist'), E - .04, 'ALARMSTUFE', 'HÖCHSTE', 330);
  if (n === 'silo') etikett(g, t, A + .10, E - .04, 'MOSKAU', 'SCHIESST ZURÜCK?', 345);
  if (n === 'nurfuenf') schild(g, t, Z(n, 'nur'), E + 1, [Math.min(p('hand')[0], 775), p('hand')[1] + 40], 'NUR 5?');
  if (n === 'geizig') stempel(g, t, Z(n, 'geizig') - .02, E + 1, [540, 800], 'UNVOLLSTÄNDIG', 100);
  if (n === 'fehlalarm') etikett(g, t, Z(n, 'Fehlalarm') + .12, E - .04, 'MELDUNG', 'KEIN ANGRIFF', 345);
  if (n === 'recht') etikett(g, t, A + .10, E - .04, 'FALL 1', 'ER HAT RECHT', 930);
  if (n === 'keiner') etikett(g, t, A + .10, E - .04, 'FALL 2', 'KEINER MEHR DA', 930);
  if (n === 'nichts') etikett(g, t, Z(n, 'Nichts'), E - .04, 'EXPLOSIONEN', '0', 345);
  if (n === 'sonne') schild(g, t, Z(n, 'Angreifer'), E + 1, p('sonne'), 'ANGREIFER');
  if (n === 'wolken') { const w = Z(n, 'auf') + .22; schild(g, t, A + .06, w + .28, p('schatten'), 'RAKETE?', w - .04); schild(g, t, w + .30, E + 1, p('schatten', 60), 'NUR WOLKE'); }
  if (n === 'retter') etikett(g, t, A + .10, E - .04, 'BELOHNUNG', 'ORDEN?', 880);
  if (n === 'protokoll') stempel(g, t, Z(n, 'nicht'), E + 1, p('blatt', -120), 'LEER', 120);
  if (n === 'ausrede') { const m = A + .55; etikett(g, t, A + .06, m, 'HAND 1', 'HÖRER', 345); etikett(g, t, m + .02, E - .02, 'HAND 2', 'MIKROFON', 345); }
  if (n === 'hand') etikett(g, t, Z(n, 'keine'), E - .06, 'HAND FÜRS PROTOKOLL', 'FEHLT', 345);
  g.restore(); };
