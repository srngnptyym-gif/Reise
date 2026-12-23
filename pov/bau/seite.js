// Öffnet einen Film im Browser. seite(ordner, abfrage) -> {p, zu}
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const { chromium } = createRequire(import.meta.url)('playwright'); const WURZEL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const TYP = { '.js': 'text/javascript', '.html': 'text/html; charset=utf-8', '.json': 'application/json', '.woff2': 'font/woff2' };
export async function seite(film, frage = '') {
  const srv = http.createServer((q, a) => { const f = path.join(WURZEL, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(WURZEL) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': TYP[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(a); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r)); const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('console', m => { const t = m.text(); if (!/GPU stall|GL Driver Message/.test(t)) console.log('[Seite]', t.slice(0, 900)); }); let kaputt; const fehler = new Promise((_, nein) => { kaputt = nein; }); fehler.catch(() => {}); p.on('pageerror', e => { console.log('[Fehler]', e.message, (e.stack || '').split('\n').slice(1, 3).join(' ')); kaputt(new Error('Seite hat einen Fehler')); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/${film}/film.html${frage}`); try { await Promise.race([p.waitForFunction('window.bereit', null, { timeout: 40000 }), fehler]); } catch (e) { await b.close(); srv.close(); throw e; } return { p, zu: async () => { await b.close(); srv.close(); } };
}
