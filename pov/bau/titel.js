// Titelbild: node bau/titel.js <film> <datei.jpg>
import fs from 'fs'; import { seite } from './seite.js'; const [film, aus] = process.argv.slice(2); const s = await seite(film); fs.writeFileSync(aus, Buffer.from((await s.p.evaluate('titelbild()')).split(',')[1], 'base64')); await s.zu();
