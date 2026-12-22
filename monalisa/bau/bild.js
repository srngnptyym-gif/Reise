// Rendert alle Einzelbilder parallel zu ton-losem Video: node bau/bild.js <zielordner> [prozesse] [nur-zeiten | nur=<teil>]
const { chromium } = require('playwright'), { spawn } = require('child_process'), fs = require('fs'), path = require('path');
(async () => {
  const ziel = path.resolve(process.argv[2]), N = +(process.argv[3] ?? 4); fs.mkdirSync(ziel, { recursive: true });
  const seite = async () => { const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => { console.error('FEHLER', e.message); process.exit(1); }); await p.goto('file://' + path.resolve(__dirname, '../film.html')); await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load()))); return [b, p]; };
  const [b0, p0] = await seite(), n = await p0.evaluate(() => BILDER);
  fs.writeFileSync(path.resolve(__dirname, '../ton/szenen.json'), JSON.stringify(await p0.evaluate(() => SZ.map(s => ({ von: s.von, bis: s.bis, ein: s.ein ?? 'schlag' }))))); await b0.close();
  if (process.argv[4] === 'nur-zeiten') return;
  let fertig = 0; const t0 = Date.now(), je = Math.ceil(n / N), teile = [];
  await Promise.all(Array.from({ length: N }, async (_, k) => {
    const datei = path.join(ziel, `teil${k}.mp4`); teile.push([k, datei]); if (process.argv[4]?.startsWith('nur=') && +process.argv[4].slice(4) !== k) return; const [b, p] = await seite();
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-threads', '2', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', datei], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = k * je; i < Math.min(n, (k + 1) * je); i++) { const d = await p.evaluate(i => { zeichne(i); return leinwand.toDataURL('image/jpeg', .95); }, i); if (!ff.stdin.write(Buffer.from(d.slice(23), 'base64'))) await new Promise(r => ff.stdin.once('drain', r)); if (++fertig % 300 === 0) console.log(fertig, '/', n, ((Date.now() - t0) / 1000).toFixed(0) + 's'); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  }));
  fs.writeFileSync(path.join(ziel, 'liste.txt'), teile.sort((a, b) => a[0] - b[0]).map(x => `file '${x[1]}'`).join('\n')); console.log('fertig', n, 'Bilder', ((Date.now() - t0) / 1000).toFixed(0) + 's');
})();
