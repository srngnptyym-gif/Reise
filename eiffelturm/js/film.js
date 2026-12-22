// Setzt jedes Bild zusammen: Szene, Kamerastoß im Herzschlag, Bildstörung beim Schnitt, Filmkorn
SZ.sort((a, b) => a.von - b.von).forEach((s, i) => s.bis = SZ[i + 1]?.von ?? ZEIT.dauer);
const leinwand = document.getElementById('c'), G = leinwand.getContext('2d', { willReadFrequently: true });
const korn = [0, 1, 2, 3].map(k => { const c = new OffscreenCanvas(360, 360), q = c.getContext('2d'), d = q.createImageData(360, 360), r = rng(k + 1); for (let i = 0; i < d.data.length; i += 4) { const v = r() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 26; } q.putImageData(d, 0, 0); return c; });
const vig = (() => { const c = new OffscreenCanvas(W, H), q = c.getContext('2d'), v = q.createRadialGradient(W / 2, 880, 620, W / 2, 880, 1330); v.addColorStop(0, 'rgba(10,0,1,0)'); v.addColorStop(1, 'rgba(10,0,1,.62)'); q.fillStyle = v; q.fillRect(0, 0, W, H); return c; })();
function zeichne(bild) {
  const T = bild / FPS, s = SZ.findLast(x => T >= x.von - 1e-4) ?? SZ[0], t = Math.max(0, T - s.von), g = G, p = herz(T), b = beat(T); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  // Kamera: Stoß nach vorn und kleiner Wackler auf jedem Schlag
  const r = (hash(b * 1.3) - .5) * .022 * p, dx = (hash(b * 2.1) - .5) * 34 * p, dy = (hash(b * 3.7) - .5) * 26 * p - 6 * p, z = 1.012 + .022 * p + .09 * Math.pow(1 - clamp(t / .16), 3); g.save(); g.translate(W / 2 + dx, 860 + dy); g.rotate(r); g.scale(z, z); g.translate(-W / 2, -860); SZENE = s === SZ[0] ? 9 : t + (s.dunkel ? .14 : 0); s.f(g, T, t); g.restore();
  // Störung: stark beim Schnitt, schwächer auf jedem vierten Schlag
  const saat = Math.floor(T * 15) + 1, schnitt = bild > 2 ? Math.pow(1 - clamp(t / .15), 1.3) : 0, takt = (b % 4 === 2 && t > .3) ? .27 * Math.pow(1 - clamp(phase(T) / .1), 1.2) : 0; stoerung(g, Math.max(schnitt, takt, s.stoer?.(T, t) ?? 0), saat);
  if (schnitt > .3 && !s.dunkel) { g.fillStyle = `rgba(255,70,85,${.2 * schnitt})`; g.fillRect(0, 0, W, H); }
  g.drawImage(vig, 0, 0); const n = korn[bild % 4], ox = hash(bild) * 360, oy = hash(bild + 9) * 360; g.save(); g.globalCompositeOperation = 'overlay'; for (let x = -ox; x < W; x += 360) for (let y = -oy; y < H; y += 360) g.drawImage(n, x, y); g.restore();
  if (T > ZEIT.dauer - .3) { g.fillStyle = `rgba(0,0,0,${ss(ZEIT.dauer - .3, ZEIT.dauer - .05, T)})`; g.fillRect(0, 0, W, H); }
}
window.BILDER = Math.round(ZEIT.dauer * FPS);
