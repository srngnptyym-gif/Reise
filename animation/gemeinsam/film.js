// Szenenenden: jede Szene läuft bis zur nächsten
SZ.sort((a, b) => a.von - b.von).forEach((s, i) => s.bis = SZ[i + 1]?.von ?? ZEIT.dauer);
// Techno-Filme: jeder Schnitt liegt genau auf einem halben Schlag, mit { voll: 1 } auf einem ganzen (Titelkarte: dort beginnt die Erkennungsmelodie)
if (BPM) { const e = 30 / BPM; SZ.forEach((s, i) => { if (i) { const r = s.voll ? 2 * e : e; s.von = Math.max(SZ[i - 1].von + e, Math.round((s.von + .08) / r) * r); } }); SZ.forEach((s, i) => s.bis = SZ[i + 1]?.von ?? ZEIT.dauer); }
const DROP = BPM ? SZ.find(s => s.voll)?.von ?? 0 : 0;       // Titelkarte = Drop der Erkennungsmusik: davor wird nur angedeutet getanzt, danach richtig
// ---------- Bild zu einem Zeitpunkt: Szene, Übergang, Untertitel, Filmkorn ----------
const leinwand = document.getElementById('c'), G = leinwand.getContext('2d', { willReadFrequently: true });
// Untertitel: Gruppen aus wenigen Wörtern, Wort für Wort
const GRUPPEN = []; for (const s of ZEIT.saetze) { let q = []; const zu = () => { if (q.length) GRUPPEN.push(q); q = []; }; for (const [w, a, b] of s.w) { const l = q.map(x => x.w).join(' ').length + w.length + 1; if (q.length && l > 17) zu(); q.push({ w: w.toUpperCase(), a, b, k: s.k.includes(w) }); } zu(); }
for (let i = GRUPPEN.length - 1; i > 0; i--) { const q = GRUPPEN[i], p = GRUPPEN[i - 1]; q.von = Math.max(q[0].a - (BPM ? .005 : .08), p[p.length - 1].b - .02); } GRUPPEN[0].von = 0; GRUPPEN.forEach((q, i) => q.bis = Math.min(q[q.length - 1].b + .4, GRUPPEN[i + 1]?.von ?? 1e9));
function untertitel(g, T) {
  const q = GRUPPEN.find(x => T >= x.von && T < x.bis); if (!q) return; const gr = 104; g.save(); g.font = `800 ${gr}px ${SCHRIFT}`; const sp = 34, br = q.map(x => g.measureText(x.w).width), ges = br.reduce((a, b) => a + b, 0) + sp * (q.length - 1), sk = Math.min(1, 960 / ges) * lerp(.9, 1, raus((T - q.von) / .1)); g.translate(W / 2, 1462); g.scale(sk, sk); let x = -ges / 2;
  q.forEach((w, i) => { const an = T >= w.a - .05, jetzt = an && T < (q[i + 1]?.a ?? w.b + .1), z = jetzt ? 1 + .09 * Math.exp(-(T - w.a + .05) * 9) : 1; g.save(); g.translate(x + br[i] / 2, 0); g.scale(z, z); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 18; g.shadowOffsetY = 6; const tz = { hub: w.k ? .17 : .1, dreh: w.k ? .06 : 0, tanz: an ? 1 : .5 }; tanztext(g, w.w, 0, 0, gr, 'transparent', { rand: 24, randfarbe: '#0a0b18', ...tz }); g.shadowColor = 'transparent'; tanztext(g, w.w, 0, 0, gr, an ? (w.k ? F.gelb : '#fff') : '#a9adc0', tz); g.restore(); x += br[i] + sp; }); g.restore();
}
const korn = [0, 1, 2, 3].map(k => { const c = new OffscreenCanvas(360, 360), q = c.getContext('2d'), d = q.createImageData(360, 360), r = rng(k + 1); for (let i = 0; i < d.data.length; i += 4) { const v = r() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 9; } q.putImageData(d, 0, 0); return c; });
const vig = (() => { const c = new OffscreenCanvas(W, H), q = c.getContext('2d'), v = q.createRadialGradient(W / 2, H * .46, H * .3, W / 2, H * .46, H * .68); v.addColorStop(0, 'rgba(4,5,20,0)'); v.addColorStop(1, 'rgba(4,5,20,.5)'); q.fillStyle = v; q.fillRect(0, 0, W, H); return c; })();
const zwischen = new OffscreenCanvas(W, H), ZG = zwischen.getContext('2d', { willReadFrequently: true });
function zeichne(bild) {
  const T = bild / FPS, s = SZ.findLast(x => T >= x.von - 1e-6) ?? SZ[0], t = Math.max(0, T - s.von), d = s.bis - s.von, g = G; TANZ.T = T; TANZ.k = BPM ? s.tanz ?? (T < DROP ? .3 : 1) : 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.fillStyle = N0; g.fillRect(0, 0, W, H);
  const e = s.ein ?? 'schlag', u = clamp(t / .26), z = (e === 'schlag' || e === 'blitz' ? 1 + .13 * Math.pow(1 - u, 3) : 1) * (1 + .016 * TANZ.k * kickt()); g.save(); g.translate(W / 2, 900); g.scale(z, z); g.translate(-W / 2, -900); s.f(g, t, T, d); g.restore();
  const rest = s.bis - T, nxt = SZ[SZ.indexOf(s) + 1]?.ein; let wx = 0; if (e === 'wisch' && t < .2) wx = Math.pow(1 - t / .2, 2) * 900; else if (nxt === 'wisch' && rest < .1) wx = -Math.pow(1 - rest / .1, 2) * 700;
  if (Math.abs(wx) > 4) { ZG.clearRect(0, 0, W, H); ZG.drawImage(leinwand, 0, 0); g.fillStyle = N0; g.fillRect(0, 0, W, H); for (let i = 0; i < 26; i++) { g.globalAlpha = 1 / (i + 1); const x = wx * (.62 + i * .03); g.drawImage(zwischen, x, 0); g.drawImage(zwischen, x - Math.sign(wx) * W, 0); } g.globalAlpha = 1; }
  if (e === 'blitz' && t < .2) { g.fillStyle = `rgba(255,255,255,${.85 * Math.pow(1 - t / .2, 2)})`; g.fillRect(0, 0, W, H); }
  if (e === 'dunkel' && t < .3) { g.fillStyle = `rgba(4,5,16,${1 - t / .3})`; g.fillRect(0, 0, W, H); }
  if (e === 'stoer' && t < .25) for (let i = 0; i < 14; i++) { const y = hash(i + bild * 3) * H, h = 20 + hash(i + bild) * 90; g.drawImage(leinwand, 0, y, W, h, (hash(i * 3 + bild) - .5) * 300 * (1 - t / .25), y, W, h); }
  g.drawImage(vig, 0, 0); untertitel(g, T); const n = korn[bild % 4], ox = hash(bild) * 360, oy = hash(bild + 9) * 360; g.save(); g.globalCompositeOperation = 'overlay'; for (let x = -ox; x < W; x += 360) for (let y = -oy; y < H; y += 360) g.drawImage(n, x, y); g.restore();
  if (T > ZEIT.dauer - .5) { g.fillStyle = `rgba(0,0,0,${ss(ZEIT.dauer - .5, ZEIT.dauer - .08, T)})`; g.fillRect(0, 0, W, H); }
}
window.BILDER = Math.round(ZEIT.dauer * FPS);
