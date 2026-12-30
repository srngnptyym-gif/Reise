// node bauen.js [zielordner]: schreibt profilbild-<name>.png (1080 x 1080) und vorschau.png (rund, in echten TikTok-Größen)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const ziel = process.argv[2] ?? '.', b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1500, height: 1000 } }); p.on('pageerror', e => { console.error('FEHLER', e.message); process.exit(1); });
  await p.goto('file://' + path.join(__dirname, 'profilbild.html')); await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load()))); const alle = [];
  for (const n of await p.evaluate(() => Object.keys(MOTIVE))) { const d = await p.evaluate(n => profilbild(n), n); alle.push(d); fs.writeFileSync(path.join(ziel, `profilbild-${n}.png`), Buffer.from(d.split(',')[1], 'base64')); }
  await p.setContent(`<body style="margin:0;font:0/0 a">${['#fff', '#000'].map(f => `<div style="background:${f};padding:20px;display:flex;gap:26px;align-items:center;height:450px;box-sizing:border-box">${alle.map(d => [300, 96, 48].map(s => `<img src="${d}" style="width:${s}px;height:${s}px;border-radius:50%">`).join('')).join('')}</div>`).join('')}`);
  await p.screenshot({ path: path.join(ziel, 'vorschau.png'), clip: { x: 0, y: 0, width: 1500, height: 900 } }); await b.close();
})();
