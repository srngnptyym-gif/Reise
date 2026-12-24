// Grundwerkzeuge: Mathe, Farben, Zeichnen mit Kontur, Licht, Zwischenspeicher
const W = 1080, H = 1920, FPS = 30, TAU = Math.PI * 2;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const io = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const raus = x => 1 - Math.pow(1 - clamp(x), 3);
const rein = x => Math.pow(clamp(x), 3);
const feder = x => { x = clamp(x); return x === 0 ? 0 : x === 1 ? 1 : 1 + Math.pow(2, -9 * x) * Math.sin((x * 9 - .75) * TAU / 3) * 1; }; // überschwingen
const puls = (a, b, x) => x < a || x > b ? 0 : Math.sin((x - a) / (b - a) * Math.PI);
function rng(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hash = n => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const rausch = (x, s = 0) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i + s * 57), hash(i + 1 + s * 57), u) * 2 - 1; };

const hex = h => { if (h.length === 4) h = '#' + [...h.slice(1)].map(c => c + c).join(''); return [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); };
const mix = (a, b, t) => { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(lerp(v, B[i], clamp(t))).toString(16).padStart(2, '0')).join(''); };
const rgba = (h, a) => { const c = hex(h); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; };

const K = '#10111d';           // Konturfarbe
const F = { gelb: '#ffcf3a', rot: '#ff3b46', blau: '#46a8ff', stern: '#59c8ff', weiss: '#fdf8ee', nacht: '#0d1330' };

function mit(g, x, y, s, r, fn) { g.save(); g.translate(x, y); if (r) g.rotate(r); if (s !== 1) Array.isArray(s) ? g.scale(s[0], s[1]) : g.scale(s, s); fn(); g.restore(); }
function fuell(g, c) { g.fillStyle = c; g.fill(); }
function kontur(g, lw = 7, c = K) { g.lineWidth = lw; g.strokeStyle = c; g.lineJoin = g.lineCap = 'round'; g.stroke(); }
// Kino-Look: nur Filme mit "kino": 1 in pausen.json. Weiche Schattierung am Rand jeder Form, dünnere Kontur, unscharfe Hintergründe, unten dunkel, ruhige Untertitel. Ohne den Schalter bleibt alles wie früher
const KINO = typeof ZEIT === 'undefined' ? 0 : ZEIT.kino ?? 0;
function form(g, c, lw = 7, k = K) {
  fuell(g, c); if (KINO && lw) { g.save(); g.clip(); g.lineJoin = 'round'; g.strokeStyle = 'rgba(20,6,22,.032)'; for (let b = 10; b > 1; b -= .9) { g.lineWidth = lw * b; g.stroke(); } g.restore(); }
  if (lw) kontur(g, KINO ? lw * .66 : lw, k);
}
function rr(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
function kreis(g, x, y, r, ry) { g.beginPath(); g.ellipse(x, y, Math.max(0, r), Math.max(0, ry ?? r), 0, 0, TAU); }
function poly(g, p, zu = true) { g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); if (zu) g.closePath(); }
function weich(g, p, zu = true, k = .5) { // glatte Kurve durch Punkte
  const n = p.length, q = i => zu ? p[(i + n) % n] : p[clamp(i, 0, n - 1)];
  g.beginPath(); g.moveTo(...p[0]);
  for (let i = 0; i < (zu ? n : n - 1); i++) {
    const a = q(i - 1), b = q(i), c = q(i + 1), d = q(i + 2), f = k / 3 * 1;
    g.bezierCurveTo(b[0] + (c[0] - a[0]) * f, b[1] + (c[1] - a[1]) * f, c[0] - (d[0] - b[0]) * f, c[1] - (d[1] - b[1]) * f, c[0], c[1]);
  }
  if (zu) g.closePath();
}
function linie(g, p, w, c, zu = false) { g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); if (zu) g.closePath(); g.lineWidth = w; g.strokeStyle = c; g.lineCap = g.lineJoin = 'round'; g.stroke(); }
// Glied mit zwei Knochen: liefert das Gelenk
function gelenk(ax, ay, bx, by, l1, l2, seite) {
  const dx = bx - ax, dy = by - ay, d = clamp(Math.hypot(dx, dy), 1, l1 + l2 - .5), a = Math.atan2(dy, dx);
  const c = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1), w = a + Math.acos(c) * seite;
  return [ax + Math.cos(w) * l1, ay + Math.sin(w) * l1];
}
function rohr(g, p, w, c, lw = 7) { // dickes Glied mit Kontur
  const zug = () => { g.beginPath(); g.moveTo(...p[0]); if (p.length === 3) g.quadraticCurveTo(p[1][0], p[1][1], p[2][0], p[2][1]); else for (const q of p.slice(1)) g.lineTo(...q); };
  g.lineCap = g.lineJoin = 'round'; zug(); g.lineWidth = w + 2 * lw * (KINO ? .6 : .9); g.strokeStyle = K; g.stroke(); zug(); g.lineWidth = w; g.strokeStyle = c; g.stroke();
  if (KINO && typeof c === 'string' && c[0] === '#') for (const [b, m] of [[1, .26], [.93, .22], [.86, .18], [.79, .14], [.72, .1], [.65, .07], [.58, .04], [.5, 0]]) { zug(); g.lineWidth = w * b; g.strokeStyle = m ? mix(c, '#0e061a', m) : c; g.stroke(); }
}
// Raum mit Rückwand und Boden, einmal gezeichnet. Im Kino-Look unscharf, damit die Figuren davor stehen. Muss in zoom(...) oder über den Rand hinaus liegen
function kulisse(g, name, w1, w2, b, fn, hb = 1250, unscharf = KINO ? 5 : 0) {
  g.drawImage(vorrat('ku' + name, 1560, 2400, q => { const c = unscharf ? new OffscreenCanvas(1560, 2400) : 0, z = c ? c.getContext('2d') : q; z.save(); z.translate(240, 240); z.fillStyle = verlauf(z, -240, hb, w1, w2); z.fillRect(-240, -240, 1560, hb + 240); if (fn) fn(z); z.fillStyle = verlauf(z, hb, 2160, b, mix(b, '#080614', .6)); z.fillRect(-240, hb, 1560, 2160 - hb); linie(z, [[-240, hb], [1320, hb]], KINO ? 5 : 9, K); z.restore(); if (c) { q.filter = `blur(${unscharf}px)`; q.drawImage(c, 0, 0); q.filter = 'none'; } }), -240, -240);
}
function glut(g, x, y, r, c, a = 1) { // Lichtschein
  if (a <= 0 || r <= 0) return; g.save(); g.globalCompositeOperation = 'lighter';
  const v = g.createRadialGradient(x, y, 0, x, y, r); v.addColorStop(0, rgba(c, a)); v.addColorStop(.25, rgba(c, a * .5)); v.addColorStop(.6, rgba(c, a * .12)); v.addColorStop(1, rgba(c, 0));
  g.fillStyle = v; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore();
}
function verlauf(g, y0, y1, ...f) { const v = g.createLinearGradient(0, y0, 0, y1); f.forEach((c, i) => Array.isArray(c) ? v.addColorStop(c[0], c[1]) : v.addColorStop(i / (f.length - 1), c)); return v; }
function strahl(g, x, y, w, len, breit, c, a) { // Lichtkegel
  g.save(); g.globalCompositeOperation = 'lighter'; g.translate(x, y); g.rotate(w);
  const v = g.createLinearGradient(0, 0, len, 0); v.addColorStop(0, rgba(c, a)); v.addColorStop(1, rgba(c, 0));
  g.fillStyle = v; g.beginPath(); g.moveTo(0, -breit * .06); g.lineTo(len, -breit / 2); g.lineTo(len, breit / 2); g.lineTo(0, breit * .06); g.fill(); g.restore();
}
const _sp = {};
function vorrat(name, w, h, fn) { if (!_sp[name]) { const c = new OffscreenCanvas(w, h), g = c.getContext('2d'); fn(g, w, h); _sp[name] = c; } return _sp[name]; }

const SCHRIFT = '"Barlow Condensed"';
function text(g, s, x, y, gr, c, o = {}) {
  g.save(); g.font = `${o.fett ?? 800} ${gr}px ${o.schrift ?? SCHRIFT}`; g.textAlign = o.aus ?? 'center'; g.textBaseline = 'middle'; if (o.sperr) g.letterSpacing = o.sperr + 'px';
  if (o.rand) { g.lineWidth = o.rand; g.strokeStyle = o.randfarbe ?? K; g.lineJoin = 'round'; g.strokeText(s, x, y); }
  g.fillStyle = c; g.fillText(s, x, y); const b = g.measureText(s).width; g.restore(); return b;
}
function tempo(g, t, n, c = '#ffffff', a = .8, v = 2600, y0 = 0, y1 = H, lw = 4, s = 1) { // Tempolinien
  for (let i = 0; i < n; i++) { const L = 120 + hash(i + s * 9) * 340, y = lerp(y0, y1, hash(i * 3.3 + s)), sp = v * (.6 + hash(i * 7 + s) * .8), x = W + 400 - ((t * sp + hash(i * 5 + s) * 3000) % (W + 1200)); linie(g, [[x, y], [x + L, y]], lw * (.5 + hash(i) * .8), rgba(c, a * (.35 + .65 * hash(i * 2)))); }
}
// ---------- Tanzen im Takt. Nur Filme mit "bpm" in pausen.json; ohne bpm bleibt alles wie früher ----------
const BPM = typeof ZEIT === 'undefined' ? 0 : ZEIT.bpm ?? 0, TANZ = { k: 0, T: 0 };       // k: Stärke in der laufenden Szene (0 = still), setzt film.js aus szene(..., { tanz })
const TAKT0 = typeof ZEIT === 'undefined' ? 0 : ZEIT.takt0 ?? 0;       // takt0 in pausen.json: das ganze Raster um so viele Sekunden verschieben (nur wenn der Drop auf eine feste Sekunde muss)
const takt = (T = TANZ.T) => (T - TAKT0) * BPM / 60 + (TAKT0 ? 4 : 0), kickt = (T = TANZ.T, v = 5) => BPM ? Math.exp(-(takt(T) % 1) * v) : 0, wiege = (T = TANZ.T) => BPM ? Math.sin(takt(T) * Math.PI) : 0;       // Schlagzahl; 1 genau auf der Bassdrum; links und rechts im Wechsel
const hopp = (T = TANZ.T, versatz = 0) => BPM ? Math.abs(Math.sin((takt(T) - versatz) * Math.PI)) : 0;       // 0 auf dem Schlag (unten), 1 dazwischen (oben)
const kopfTanz = (o = {}) => { const k = TANZ.k * (o.tanz ?? 1), s = o.gegen ? -1 : 1; return k ? { x: s * wiege() * 11 * k, y: (kickt() * 17 - 5) * k, r: s * wiege() * .085 * k } : { x: 0, y: 0, r: 0 }; };
// Haltung für tanzende Figuren: person(g, { ...tanzt('pump'), ... }). Stile: pump (Fäuste abwechselnd hoch), seit (Arme schwingen), hoch (beide Hände oben)
function tanzt(stil = 'pump', o = {}) {
  const k = TANZ.k * (o.k ?? 1), s = (o.gegen ? -1 : 1) * wiege(), h = hopp(); if (!k) return {}; const a = (1 + s) / 2, b = (1 - s) / 2, basis = { neig: s * .045 * k, geh: .32 * k, ph: takt() * Math.PI };
  if (stil === 'seit') return { ...basis, l: [-150 + s * 70, -440 - h * 60], r: [150 + s * 70, -440 - h * 60] };
  if (stil === 'hoch') return { ...basis, l: [-185, -850 - h * 70], r: [185, -850 - h * 70] };
  return { ...basis, l: [-190, lerp(-470, -900, a)], r: [190, lerp(-470, -900, b)] };
}
// Text, dessen Buchstaben im Takt hüpfen. Gleiche Angaben wie text(), dazu o.hub (Höhe, Anteil der Schriftgröße), o.dreh, o.welle (Versatz je Buchstabe in Schlägen)
function tanztext(g, s, x, y, gr, c, o = {}) {
  const k = TANZ.k * (o.tanz ?? 1); if (!k) return text(g, s, x, y, gr, c, o);
  g.save(); g.font = `${o.fett ?? 800} ${gr}px ${o.schrift ?? SCHRIFT}`; if (o.sperr) g.letterSpacing = o.sperr + 'px'; const B = q => g.measureText(q).width, ges = B(s), L = [...s].map((z, i) => { const w = B(z); return [z, x - ges / 2 + B(s.slice(0, i + 1)) - w / 2, i]; }); g.letterSpacing = '0px'; g.restore();
  for (const lage of o.rand ? [0, 1] : [1]) for (const [z, m, i] of L) { if (z === ' ') continue; const p = (((takt() - i * (o.welle ?? .06)) % 1) + 1) % 1, h = Math.exp(-p * 4.2); mit(g, m, y - h * gr * (o.hub ?? .13) * k, 1 + h * .07 * k, (i % 2 ? 1 : -1) * h * (o.dreh ?? .07) * k, () => text(g, z, 0, 0, gr, lage ? c : 'transparent', { ...o, sperr: 0, rand: lage ? 0 : o.rand })); }
  return ges;
}
// Klangpegel hinter der Szene: Balken springen auf die Bassdrum
function pegel(g, o = {}) {
  const n = o.n ?? 15, y = o.y ?? 1960, h = o.h ?? 800, b = (W + 40) / n, k = TANZ.k * (o.k ?? 1); if (!k) return; g.save(); g.globalAlpha *= o.a ?? .2; g.fillStyle = o.c ?? '#ffffff';
  for (let i = 0; i < n; i++) { const m = Math.abs(i - (n - 1) / 2) / n * 2, q = takt() * (i % 3 === 1 ? 2 : 1) + i * .11, u = Math.exp(-(q % 1) * 3.4), v = (.3 + .7 * u) * (1 - m * .5) * (.55 + .45 * hash(i * 7 + Math.floor(q))); const z = Math.max(1, Math.round(v * h * k / 46)); for (let j = 0; j < z; j++) g.fillRect(-20 + i * b + 5, y - (j + 1) * 46, b - 10, 37); }
  g.restore();
}
// Lichtstrahlen wie im Club, von oben. Sparsam und nur an fröhlichen Stellen
function laser(g, farben = ['#4fd8ff', '#ff4fa0', '#ffcf3a'], a = .3) { if (!TANZ.k) return; g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) { const w = Math.PI / 2 + Math.sin(takt() * Math.PI / 2 + i * 1.1) * .55 + (i - 2.5) * .16; g.globalAlpha = a * TANZ.k * (.45 + .55 * kickt(TANZ.T + i * .02, 3)); const x = 90 + i * 180; poly(g, [[x - 5, -30], [x + 5, -30], [x + Math.cos(w) * 2200 + 46, 2200], [x + Math.cos(w) * 2200 - 46, 2200]]); const v = g.createLinearGradient(0, 0, 0, 1700); v.addColorStop(0, farben[i % farben.length]); v.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = v; g.fill(); } g.restore(); }
