// Standbilder: node bau/stand.js milgram <ausgabe> <schlag> [schlag ...]
import fs from 'fs'; import { seite } from './seite.js'; const [film, aus, ...z] = process.argv.slice(2); const s = await seite(film); const BT = await s.p.evaluate('info.BT'); let i = 0;
for (const b of z) { const t = Date.now(); const u = await s.p.evaluate(n => bild(n), Math.round(b * BT * 30)); fs.writeFileSync(`${aus}${String(i++).padStart(3, '0')}.jpg`, Buffer.from(u.split(',')[1], 'base64')); } await s.zu();
