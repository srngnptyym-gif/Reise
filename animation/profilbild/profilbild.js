// Profilbild des Kanals: die zwei Augen im Dunkeln. TikTok schneidet rund aus, alles Wichtige liegt im Kreis mit Radius 470 um die Mitte.
const S1 = '#0c0c18', S2 = '#1b1a2e';
function strahlen(g, c1, c2, my = 600, n = 14) { g.fillStyle = c1; g.fillRect(0, 0, 1080, 1080); for (let i = 0; i < n; i++) { const a = i * TAU / n + .11; g.beginPath(); g.moveTo(540, my); g.lineTo(540 + Math.cos(a) * 1600, my + Math.sin(a) * 1600); g.lineTo(540 + Math.cos(a + Math.PI / n) * 1600, my + Math.sin(a + Math.PI / n) * 1600); g.closePath(); g.fillStyle = c2; g.fill(); } }
function rand(g, a = .4) { const v = g.createRadialGradient(540, 540, 330, 540, 540, 600); v.addColorStop(0, 'rgba(6,4,14,0)'); v.addColorStop(1, `rgba(6,4,14,${a})`); g.fillStyle = v; g.fillRect(0, 0, 1080, 1080); }
// großes Auge mit schrägem Lid: wach, wissend, ein bisschen finster
function grossauge(g, x, y, R, s, o = {}) {
  const { bx = .3, by = .05, lid = .3, schraeg = .2, haut = S1, iris = '#ffcf3a' } = o;
  g.save(); kreis(g, x, y, R); g.shadowColor = 'rgba(255,240,200,.55)'; g.shadowBlur = R * .5; fuell(g, '#fffdf6'); g.shadowBlur = 0; g.clip();
  const px = x + bx * R * .5, py = y + by * R * .5; kreis(g, px, py, R * .56); fuell(g, iris); kreis(g, px, py, R * .56); kontur(g, R * .07, '#241a22'); kreis(g, px, py, R * .33); fuell(g, '#14101c'); kreis(g, px - R * .17, py - R * .19, R * .13); fuell(g, '#fff');
  g.translate(x, y); g.rotate(s * -schraeg * -1); g.fillStyle = haut; g.fillRect(-R * 2, -R * 3, R * 4, R * 2 + R * 2 * lid); g.restore();
}
// der Schattentyp allein, ohne Hintergrund (auch fürs Banner); Augen bei 540/656, blick -1..1
function schattentyp(g, blick = .3) {
    const mantel = () => weich(g, [[60, 1180], [120, 930], [300, 830], [420, 790], [660, 790], [780, 830], [960, 930], [1020, 1180]], true, .5);
    mantel(); form(g, S1, 22, '#ffcf3a'); mantel(); fuell(g, S1);
    const kopf_ = () => weich(g, [[318, 470], [762, 470], [776, 640], [690, 800], [540, 852], [390, 800], [304, 640]], true, .5);
    kopf_(); form(g, S1, 22, '#ffcf3a'); kopf_(); fuell(g, S1);
    const kragen = s => mit(g, 540, 0, [s, 1], 0, () => { const zug = () => { g.beginPath(); g.moveTo(0, 1010); g.quadraticCurveTo(150, 930, 236, 760); g.lineTo(330, 668); g.quadraticCurveTo(392, 790, 372, 900); g.lineTo(250, 1000); g.lineTo(150, 1180); g.lineTo(0, 1180); g.closePath(); }; zug(); form(g, S2, 22, '#ffcf3a'); zug(); fuell(g, S2); g.save(); zug(); g.clip(); linie(g, [[0, 1034], [150, 952], [252, 778], [334, 694]], 12, 'rgba(255,255,255,.08)'); g.restore(); }); kragen(1); kragen(-1);
    // Hut
    mit(g, 540, 440, 1, -.05, () => {
      const krone = () => weich(g, [[-236, 30], [-226, -160], [-150, -262], [-20, -232], [110, -268], [214, -170], [236, 30]], true, .5), krempe = () => weich(g, [[-416, 26], [-260, -34], [0, -10], [260, -34], [416, 26], [250, 92], [0, 108], [-250, 92]], true, .55);
      krone(); form(g, S2, 22, '#ffcf3a'); krempe(); form(g, S2, 22, '#ffcf3a'); krone(); fuell(g, S2); g.save(); krone(); g.clip(); g.fillStyle = '#e0303f'; g.fillRect(-300, -74, 600, 78); g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(120, -400, 300, 500); g.restore(); krempe(); fuell(g, S2); weich(g, [[-300, 40], [0, 62], [300, 40], [240, 86], [0, 104], [-240, 86]], true, .5); fuell(g, '#0a0a14');
    });
    grossauge(g, 428, 656, 102, 1, { schraeg: .22, lid: .24, bx: blick }); grossauge(g, 652, 656, 102, -1, { schraeg: .22, lid: .24, bx: blick });
}
const MOTIVE = {
  // 1: Schattengestalt mit Hut
  schatten(g) {
    strahlen(g, '#a3182f', '#c92b3f'); glut(g, 540, 560, 680, '#ff7a2a', .8); glut(g, 540, 540, 460, '#ffcf3a', .45);
    schattentyp(g); rand(g);
  },
  // 2: jemand schaut aus der Akte heraus
  akte(g) {
    strahlen(g, '#16308f', '#2347b8', 540); glut(g, 540, 540, 640, '#46a8ff', .55);
    mit(g, 540, 560, 1, -.05, () => {
      poly(g, [[-350, 300], [-350, -330], [-300, -330], [-262, -392], [-70, -392], [-32, -330], [350, -330], [350, 300]]); form(g, '#b98a4a', 16); rr(g, -322, -300, 644, 580, 10); fuell(g, '#07070f');
      grossauge(g, -118, -146, 104, 1, { bx: .1, schraeg: .16, lid: .2, haut: '#07070f' }); grossauge(g, 118, -146, 104, -1, { bx: .1, schraeg: .16, lid: .2, haut: '#07070f' });
      const vorn = () => { g.beginPath(); g.moveTo(-392, 340); g.lineTo(-372, -20); g.lineTo(374, -20); g.lineTo(392, 340); g.closePath(); }; vorn(); form(g, '#e0ad5c', 18); g.save(); vorn(); g.clip(); g.fillStyle = 'rgba(120,60,20,.2)'; g.fillRect(210, -100, 300, 600); g.restore();
      mit(g, 0, 160, 1, -.09, () => { rr(g, -268, -78, 536, 156, 14); g.lineWidth = 15; g.strokeStyle = '#d3202f'; g.stroke(); text(g, 'GEHEIM', 0, 8, 158, '#d3202f', { fett: 900, sperr: 10 }); });
    }); rand(g, .25);
  },
  // 3: nur die Augen, so einfach wie möglich
  augen(g) {
    strahlen(g, '#ffc21f', '#ffd34f', 540); g.save(); kreis(g, 540, 540, 402); form(g, S1, 0); g.restore(); const r = 160;
    for (const s of [-1, 1]) grossauge(g, 540 + s * 170, 540, r, -s, { schraeg: .22, lid: .26, bx: .3, iris: '#ff3b46' });
  },
};
function profilbild(name) { const c = document.getElementById('c'), g = c.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, 1080, 1080); MOTIVE[name](g); return c.toDataURL('image/png'); }
