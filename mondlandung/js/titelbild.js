// Titelbild im Stil des Films. Wichtiges liegt zwischen y 240 und 1680: so beschneidet TikTok die Vorschau im Profil
function titelbild(g) {
  const T = 4 * SCHLAG + .05, still = 1e-3 + SCHLAG * .45; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); grund(g, T, { y: 640, r: 1350 }); foto(g, still, 'vollmond', { b: 1500, y: 640, x: 570 });
  g.save(); g.shadowColor = '#ff1a28'; g.shadowBlur = 70; mit(g, 540, 690, 1.08, 0, () => astronaut(g, T, { aus: 1 })); g.restore(); mit(g, 540, 690, 1.08, 0, () => astronaut(g, T)); schwarzUnten(g, 990, 200);
  g.save(); kopf(g, still, ['MONDLANDUNG', 'GEFÄLSCHT?'], 1320, { gr: 330, breit: 980, farbe: '#ff2b33', fertig: 1 }); g.restore();
  g.fillStyle = '#ff2b33'; g.beginPath(); g.roundRect(395, 1530, 290, 104, 8); g.fill(); wort(g, '1969', 540, 1591, 108, '#0a0001'); wort(g, 'SCHATTENFAKTEN', 540, 1735, 64, '#c40d1a'); g.drawImage(vig, 0, 0);
}
