// Zusammenbau: Übergänge, Untertitel, Anfangszeile. zeichne(t) malt ein Bild.
const LW = document.querySelector('canvas'), G = LW.getContext('2d'); let HILF;
const WORT = { leuchtet: GRUEN, dunkeln: GRUEN, um: '#ff4d4d', '1917': '#ffcf4a', uhren: '#ffcf4a', spitz: '#ffcf4a', mund: '#ffcf4a', hundertmal: '#ffcf4a', harmlos: '#ff4d4d', 'spaß': '#ffcf4a', 'zähne': GRUEN, radium: GRUEN, knochen: GRUEN, blei: '#dfe8ff', todkranke: '#ff4d4d', gericht: '#ffcf4a', zahlen: '#ffcf4a', strahlen: GRUEN };
const reinw = w => w.toLowerCase().replace(/[.,:!?]/g, '');
function setzen(gr) {       // Zeilen: Schlagwort groß in eigener Zeile
  const L = []; let z = []; const zu = () => { if (z.length) L.push({ w: z, k: 0 }); z = []; };
  for (const w of gr) { if (WORT[reinw(w[0])]) { zu(); L.push({ w: [w], k: 1 }); } else z.push(w); } zu(); for (let i = 0; i < L.length; i++) { const l = L[i]; G.font = '800 66px BC'; if (l.k || G.measureText(l.w.map(w => w[0]).join(' ')).width < 750) continue; const m = Math.ceil(l.w.length / 2); L.splice(i, 1, { w: l.w.slice(0, m), k: 0 }, { w: l.w.slice(m), k: 0 }); i++; }
  for (const l of L) { l.t = l.w.map(w => l.k ? w[0].replace(/[.,:!?]/g, '').toUpperCase() : w[0]); l.gr = l.k ? 158 : 80; for (;;) { G.font = `800 ${l.gr}px BC`; l.b = l.t.map(s => G.measureText(s).width); l.le = l.gr * .23; l.ges = l.b.reduce((a, b) => a + b, 0) + l.le * (l.b.length - 1); if (l.ges <= 760) break; l.gr -= 2; } l.h = l.gr * (l.k ? .96 : 1.12); }
  let h = L.reduce((a, l) => a + l.h, 0), f = Math.min(1, 262 / h), y = 1322 - h * f; for (const l of L) { l.f = f; l.y = y + l.h * f / 2; y += l.h * f; } return L; }
let UT = [];
function untertitel(g, t) {
  const n = UT.reduce((a, u, i) => u.a - .05 <= t ? i : a, -1); if (n < 0 || t > 34.5) return; const u = UT[n], ende = n + 1 < UT.length ? UT[n + 1].a - .05 : 34.5, aus = kl((ende - t) / .08);
  g.save(); g.globalAlpha = aus; g.fillStyle = (() => { const q = g.createRadialGradient(515, 1215, 40, 515, 1215, 520); q.addColorStop(0, 'rgba(6,6,24,.50)'); q.addColorStop(1, 'rgba(6,6,24,0)'); return q; })(); g.save(); g.translate(0, 1215 * .62); g.scale(1, .38); g.fillRect(-20, 600, 1120, 1300); g.restore();
  for (const l of u.L) { let x = 515 - l.ges * l.f / 2; l.t.forEach((s, i) => { const w = l.w[i], v = t - w[1] + .06, b = l.b[i] * l.f, mx = x + b / 2; x += b + l.le * l.f; if (v < 0) return; const c = l.k ? WORT[reinw(w[0])] : '#ffffff', r = reinw(w[0]); let z = l.k ? .45 + .55 * fe(v, 11, 20) : .82 + .18 * fe(v, 16, 22), dy = 0, dx = 0, rot = 0, a = kl(v / .07);
      if (l.k) { if (r === 'harmlos' || r === 'um' || r === 'zahlen' || r === 'gericht') { z = 1 + 1.3 * Math.pow(Math.max(0, 1 - v / .12), 2); dx = v > .12 ? 9 * Math.exp(-(v - .12) * 9) * Math.sin(v * 80) : 0; } if (r === 'harmlos') rot = -.045; if (r === 'blei') { z = 1; dy = -340 * Math.pow(Math.max(0, 1 - v / .14), 2); } if (r === 'leuchtet' || r === 'zähne') { z = 1; if (v < .25) a = [.3, 1, .3, 1, .6, 1][Math.floor(v * 24)] ?? 1; } if (r === 'todkranke') dx = 3 * rausch(t * 18); if (r === 'strahlen' || r === 'radium' || r === 'knochen') z *= 1 + .025 * si(t, 1.4); }
      g.save(); g.globalAlpha = aus * a; g.translate(mx + dx, l.y + dy); g.rotate(rot); g.scale(z * l.f, z * l.f); g.font = `800 ${l.gr}px BC`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = l.k ? 24 : 16; g.strokeStyle = '#0b0a20'; if (l.k) { g.shadowColor = al(c, .85); g.shadowBlur = 38; } g.strokeText(s, 0, l.gr * .04); g.shadowBlur = 0; g.fillStyle = l.k ? verl(g, 0, -l.gr * .42, 0, l.gr * .42, mf(c, '#ffffff', .55), c, mf(c, '#000000', .10)) : c; g.fillText(s, 0, l.gr * .04); if (r === 'harmlos' && v > .1) { g.lineWidth = 9; g.strokeStyle = c; g.beginPath(); g.roundRect(-l.b[i] / 2 - 26, -l.gr * .47, l.b[i] + 52, l.gr * .94, 14); g.stroke(); } g.restore(); }); }
  g.restore();
}
function zeichne(t) {
  const g = G; tiefe = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'none'; g.globalCompositeOperation = 'source-over'; g.fillStyle = '#06061a'; g.fillRect(0, 0, W, H); let i = FILM.findIndex((s, k) => t < (FILM[k + 1]?.a ?? 99)); const s = FILM[i], d = s.d || 0, vor = FILM[i - 1];
  const mal = (f, t, dx = 0, dy = 0, a = 1) => { HILF ||= [leinwand(), leinwand()]; const c = HILF[0], x = c.getContext('2d'); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.fillStyle = '#06061a'; x.fillRect(0, 0, W, H); f(x, t); g.globalAlpha = a; g.drawImage(c, dx, dy); g.globalAlpha = 1; };
  if (vor && d && t < s.a + d) { const u = (t - s.a) / d, q = u < .5 ? 4 * u ** 3 : 1 - Math.pow(-2 * u + 2, 3) / 2, B = 150; 
    if (s.art === 'blende') { mal(vor.f, t); mal(s.f, t, 0, 0, st(u, 0, 1)); }
    if (s.art === 'hoch' || s.art === 'runter') { const r = s.art === 'hoch' ? 1 : -1, y = q * (H + B) * r; mal(vor.f, t, 0, y); mal(s.f, t, 0, y - (H + B) * r); const by = r > 0 ? y - B : y + H; g.fillStyle = verl(g, 0, by, 0, by + B, '#2a1630', '#6a3a44', '#2a1630'); g.fillRect(0, by, W, B); g.fillStyle = '#d89a4a'; g.fillRect(0, by, W, 10); g.fillRect(0, by + B - 10, W, 10); }
    if (s.art === 'seite') { const x = -q * (W + 90); mal(vor.f, t, x); mal(s.f, t, x + W + 90); g.fillStyle = '#1a1430'; g.fillRect(x + W, 0, 90, H); }
  } else s.f(g, t);
  g.setTransform(1, 0, 0, 1, 0, 0); finish(g, t); g.save(); const a = kl(t / .01) * (1 - st(t, 2.35, 2.6)); if (a > 0) { g.globalAlpha = a; T(g, 'DIE RADIUM GIRLS, 1917', 540, 178, 74, '#ffffff', { rand: 16 }); T(g, 'WAHRE GESCHICHTE', 540, 238, 42, '#ffcf4a', { rand: 12 }); } g.restore(); untertitel(g, t);
}
window.fertig = (async () => { await Promise.all([document.fonts.load('800 40px BC'), document.fonts.load('900 40px BC')]); UT = WORTE.map(L => ({ a: L[0][1], L: setzen(L) })); })();
