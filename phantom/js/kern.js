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
function form(g, c, lw = 7, k = K) { fuell(g, c); if (lw) kontur(g, lw, k); }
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
  g.lineCap = g.lineJoin = 'round'; zug(); g.lineWidth = w + 2 * lw * .9; g.strokeStyle = K; g.stroke(); zug(); g.lineWidth = w; g.strokeStyle = c; g.stroke();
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
