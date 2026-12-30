// Aufruf: node bau/standbilder.js <ziel.jpg-Präfix> <Zeit> <Zeit> ...   (Einzelbilder zur Kontrolle, je 10 pro Bogen)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [ziel, ...zeiten] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage(); let fehler = 0; p.on('pageerror', e => { fehler++; console.log('FEHLER', e.message, (e.stack || '').split('\n')[1]); });
  await p.goto('file://' + path.resolve(__dirname, '../film.html')); await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load())));
  for (let k = 0; k * 10 < zeiten.length; k++) {
    const r = await p.evaluate(z => { const c = document.createElement('canvas'), w = 432, h = 768; c.width = w * 5; c.height = h * Math.ceil(z.length / 5); const q = c.getContext('2d'); let e = ''; z.forEach((t, i) => { try { zeichne(Math.round(t * FPS)); } catch (x) { e += t + ': ' + x.message + ' ' + x.stack.split('\n')[1] + '\n'; } q.drawImage(leinwand, (i % 5) * w, Math.floor(i / 5) * h, w, h); q.fillStyle = '#0f0'; q.font = '24px sans-serif'; q.fillText(t.toFixed(2), (i % 5) * w + 8, Math.floor(i / 5) * h + 26); }); return [c.toDataURL('image/jpeg', .85), e]; }, zeiten.slice(k * 10, k * 10 + 10).map(Number));
    if (r[1]) console.log(r[1]); fs.writeFileSync(`${ziel}${k}.jpg`, Buffer.from(r[0].split(',')[1], 'base64'));
  } await b.close(); process.exit(fehler ? 1 : 0);
})();
