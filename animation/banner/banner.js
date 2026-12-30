// Banner des Kanals: die Figuren aus den Filmen schauen über den Kanalnamen, in der Mitte der Schattentyp vom Profilbild.
// b, h: Größe; ty: Mitte des Namens; tb: Breite des Namens; fs: Größe der Figuren; ky: Höhe der Gesichter über ty
const FORMATE = {
  tiktok: { b: 2700, h: 900, ty: 600, tb: 1640, fs: 1.27, ky: 262, ss: .67 },                 // 3:1, Vorschau in TikTok sehr klein, darum alles groß
  youtube: { b: 2560, h: 1440, ty: 736, tb: 1400, fs: 1.06, ky: 188, ss: .55 },              // Name, Band und Augen liegen in den 1546 x 423 Pixeln, die auch das Handy zeigt
};
let BILD = {};
function banner(name) {
  const o = FORMATE[name], c = document.getElementById('c'), g = c.getContext('2d'); c.width = o.b; c.height = o.h; const mx = o.b / 2, q = o.tb / 1640;
  g.fillStyle = '#7a1226'; g.fillRect(0, 0, o.b, o.h); for (let i = 0; i < 22; i++) { const a = i * TAU / 22 + .07; g.beginPath(); g.moveTo(mx, o.ty); g.lineTo(mx + Math.cos(a) * 3000, o.ty + Math.sin(a) * 3000); g.lineTo(mx + Math.cos(a + Math.PI / 22) * 3000, o.ty + Math.sin(a + Math.PI / 22) * 3000); g.closePath(); fuell(g, '#a01c33'); }
  glut(g, mx, o.ty - 120 * q, 1300 * q, '#ff7a2a', .75); glut(g, mx, o.ty - 160 * q, 620 * q, '#ffcf3a', .4);
  // Figuren: Gesichtsmitte liegt 780 Einheiten über den Füßen
  const figur = (n, dx, s = 1, dy = 0) => { const k = o.fs * s; mit(g, mx + dx * q, o.ty - o.ky + dy * q + 780 * k, k / 2, 0, () => g.drawImage(BILD[n], -620, -2200)); };
  glut(g, mx + 1130 * q, o.ty - o.ky + 60 * q, 460 * q, '#1f8bff', .8);
  figur('phillips', -610, .98, 6); figur('fritz', 806, .96, 6); figur('tommy', 462, .96, 6); figur('peruggia', -1080, 1, -10); figur('leuchtend', 1130, 1, 0);
  mit(g, mx, o.ty - o.ky + 8 * q, o.ss, 0, () => { g.translate(-540, -640); schattentyp(g, 0); });
  const v = g.createLinearGradient(0, o.ty - 60 * q, 0, o.h); v.addColorStop(0, 'rgba(10,5,18,0)'); v.addColorStop(.5, 'rgba(10,5,18,.34)'); v.addColorStop(1, 'rgba(10,5,18,.86)'); g.fillStyle = v; g.fillRect(0, 0, o.b, o.h);
  // Name und Band
  g.font = `900 200px ${SCHRIFT}`; g.letterSpacing = '4px'; const gr = 200 * o.tb / g.measureText(MARKE_).width; g.letterSpacing = '0px';
  text(g, MARKE_, mx, o.ty, gr, F.gelb, { fett: 900, rand: gr * .31, sperr: gr * .02 }); text(g, MARKE_, mx, o.ty, gr, F.gelb, { fett: 900, sperr: gr * .02 });
  mit(g, mx, o.ty + gr * .7, 1, -.012, () => { const s = 'WISSEN, DAS NIEMAND KENNT', z = gr * .42; g.font = `900 ${z}px ${SCHRIFT}`; g.letterSpacing = z * .05 + 'px'; const w = g.measureText(s).width; g.letterSpacing = '0px'; rr(g, -w / 2 - z * .4, -z * .56, w + z * .8, z * 1.12, z * .16); form(g, F.rot, 10); text(g, s, 0, z * .04, z, '#fff', { fett: 900, sperr: z * .05 }); });
  return c.toDataURL('image/png');
}
const MARKE_ = 'SCHATTENFAKTEN';
