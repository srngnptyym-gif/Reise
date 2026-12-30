// node figuren.js: holt die Figuren freigestellt aus den Filmen und schreibt sie nach figuren/*.png (1240 x 2240, Füße unten Mitte bei 620/2200, Maßstab 2)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), R = path.resolve(__dirname, '../..');
fs.mkdirSync(path.join(__dirname, 'figuren'), { recursive: true });
const L = [
  ['peruggia', 'monalisa/film.html', `peruggia(g, { l: [-172, -440], r: [172, -440], kopf: { bx: 1, dreh: .3, lid: .05, braue: .8, lach: 1.1 }, inHand: () => { mit(g, 0, -420, .76, -.04, () => mona(g, { schock: 1, mund: .9, bx: 0 })); griff(g, -178, -424, 36); griff(g, 178, -424, 36); } })`],
  ['phillips', 'animation/filme/003_titanic/film.html', `phillips(g, { l: [-176, -500], r: [176, -500], kopf: { braue: 1.5, dick: 20, lid: .06, mund: 1, wange: 1 } })`],
  ['tommy', 'animation/filme/004_weihnachtsfrieden/film.html', `(tommy(g, { lacht: 1, schal: '#a3322e', l: [-150, -400], r: [150, -640], kopf: { lid: .05, braue: -1, dreh: .3, bx: .8 } }), krug(g, 196, -650, .92, .12, 1), griff(g, 152, -640, 32))`],
  ['fritz', 'animation/filme/004_weihnachtsfrieden/film.html', `(fritz(g, { lacht: 1, l: [-150, -640], r: [150, -400], kopf: { lid: .05, braue: -1, dreh: -.3, bx: -.8 } }), mit(g, -196, -650, [-1, 1], 0, () => krug(g, 0, 0, .92, .12, 1)), griff(g, -152, -640, 32))`],
  ['leuchtend', 'animation/filme/extra_goiania/film.html', `mensch(g, 6, { dk: .22, glow: 3, gk: 1, hg: 1, l: [-62, -500], r: [62, -500], kopf: { lid: .05, lach: 1, braue: -.8, bx: -.5 } })`],
];
(async () => { const b = await chromium.launch(); for (const [n, seite, code] of L) { const p = await b.newPage(); p.on('pageerror', e => { console.error('FEHLER', n, e.message); process.exit(1); }); await p.goto('file://' + path.join(R, seite)); await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load())));
  const d = await p.evaluate(code => { try { TANZ.k = 0; } catch {} const c = document.createElement('canvas'); c.width = 1240; c.height = 2240; const g = c.getContext('2d'); g.translate(620, 2200); g.scale(2, 2); eval(code); return c.toDataURL('image/png'); }, code);
  fs.writeFileSync(path.join(__dirname, 'figuren', n + '.png'), Buffer.from(d.split(',')[1], 'base64')); await p.close(); } await b.close(); })();
