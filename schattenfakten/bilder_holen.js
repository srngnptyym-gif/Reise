// Holt alle Bilder aus einem geteilten ChatGPT-Chat, in der Reihenfolge des Chats.
// Aufruf: node bilder_holen.js <https://chatgpt.com/share/...> <zielordner>
const {chromium} = require('playwright'), fs = require('fs');
const [link, ziel] = process.argv.slice(2);
if (!/^https:\/\/chatgpt\.com\/share\/[\w-]+/.test(link || '') || !ziel) { console.error('Aufruf: node bilder_holen.js <ChatGPT-Link> <zielordner>'); process.exit(2); }
(async () => {
  fs.mkdirSync(ziel, {recursive: true});
  const b = await chromium.launch(process.env.HTTPS_PROXY ? {proxy: {server: process.env.HTTPS_PROXY}} : {});
  const p = await b.newPage({viewport: {width: 1100, height: 1600}});
  const blockiert = {};
  p.on('requestfailed', r => { const h = new URL(r.url()).host; blockiert[h] = (blockiert[h] || 0) + 1; });
  await p.goto(link, {waitUntil: 'domcontentloaded', timeout: 45000});
  await p.waitForTimeout(6000);
  await p.mouse.move(550, 700);
  for (let i = 0; i < 25; i++) { await p.mouse.wheel(0, -2500); await p.waitForTimeout(80); }
  for (let i = 0; i < 40; i++) { await p.mouse.wheel(0, 1500); await p.waitForTimeout(200); }
  await p.waitForTimeout(2500);
  const liste = await p.evaluate(async () => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT), r = [];
    let text = '';
    while (w.nextNode()) {
      const n = w.currentNode;
      if (n.nodeType == 3) { const t = n.textContent.trim(); if (t) text = t.slice(0, 80); }
      else if (n.tagName == 'IMG' && n.naturalWidth > 400) r.push({src: n.currentSrc || n.src, w: n.naturalWidth, h: n.naturalHeight, text});
    }
    await Promise.all(r.map(async x => {
      try {
        const a = new Uint8Array(await (await fetch(x.src)).arrayBuffer());
        let q = ''; for (let i = 0; i < a.length; i += 32768) q += String.fromCharCode(...a.subarray(i, i + 32768));
        x.b64 = btoa(q);
      } catch (e) { x.fehler = String(e); }
    }));
    return r;
  });
  liste.forEach((x, i) => {
    const nr = String(i + 1).padStart(2, '0'), d = x.b64 && Buffer.from(x.b64, 'base64');
    if (d) fs.writeFileSync(`${ziel}/${nr}${d[0] == 0x89 ? '.png' : d[0] == 0xff ? '.jpg' : '.webp'}`, d);
    console.log(nr, `${x.w}x${x.h}`, d ? `${Math.round(d.length / 1024)} KB` : `FEHLT ${x.fehler}`, '|', x.text);
  });
  console.log(liste.length, 'Bilder', Object.keys(blockiert).length ? `blockiert: ${JSON.stringify(blockiert)}` : '');
  await b.close();
})();
