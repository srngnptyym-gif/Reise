// node figuren.js && node bauen.js [zielordner]: schreibt banner-<format>.png und vorschau.png (YouTube-Ausschnitte für Handy und Rechner)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const ziel = process.argv[2] ?? '.', b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => { console.error('FEHLER', e.message); process.exit(1); });
  await p.goto('file://' + path.join(__dirname, 'banner.html')); await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load())));
  const L = Object.fromEntries(fs.readdirSync(path.join(__dirname, 'figuren')).map(f => [f.replace('.png', ''), 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, 'figuren', f)).toString('base64')]));
  await p.evaluate(async L => { for (const [n, u] of Object.entries(L)) { const i = new Image(); i.src = u; await i.decode(); BILD[n] = i; } }, L);
  for (const n of await p.evaluate(() => Object.keys(FORMATE))) fs.writeFileSync(path.join(ziel, `banner-${n}.png`), Buffer.from((await p.evaluate(n => banner(n), n)).split(',')[1], 'base64'));
  const u = n => 'data:image/png;base64,' + fs.readFileSync(path.join(ziel, n)).toString('base64'), v = await b.newPage({ viewport: { width: 1300, height: 1130 } });
  await v.setContent(`<body style="margin:0;padding:20px;background:#888;font:22px sans-serif">YouTube am Rechner<div style="width:1260px;height:208px;background:url(${u('banner-youtube.png')}) center/1260px"></div>YouTube am Handy<div style="width:773px;height:212px;background:url(${u('banner-youtube.png')}) center/1280px"></div>TikTok groß und in Handybreite<br><img src="${u('banner-tiktok.png')}" width="1200"><br><img src="${u('banner-tiktok.png')}" width="390">`); await v.screenshot({ path: path.join(ziel, 'vorschau.png') });
  await b.close();
})();
