// Titelbild im Stil des Films. Wichtiges liegt zwischen y 240 und 1680: so beschneidet TikTok die Vorschau im Profil
function titelbild(g) {
  const T = 4 * SCHLAG + .05; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); grund(g, T, { y: 640, r: 1350 }); ringe(g, T, 640, 'rgba(50,0,5,.55)'); foto(g, 1e-3 + SCHLAG * .45, 'turm_ganz', { b: 1230, y: 600, x: 540 });
  g.save(); g.shadowColor = '#ff1a28'; g.shadowBlur = 70; mit(g, 540, 850, .98, 0, () => lustig(g, T, { aus: 1 })); g.restore(); mit(g, 540, 850, .98, 0, () => lustig(g, T)); schwarzUnten(g, 1000, 210);
  g.save(); const still = 1e-3 + SCHLAG * .45; kopf(g, still, ['ER VERKAUFTE', 'DEN EIFFELTURM'], 1330, { gr: 300, breit: 960, farbe: '#ff2b33', fertig: 1 }); g.restore();
  g.fillStyle = '#ff2b33'; g.beginPath(); g.roundRect(395, 1520, 290, 104, 8); g.fill(); wort(g, '1925', 540, 1581, 108, '#0a0001'); wort(g, 'SCHATTENFAKTEN', 540, 1730, 64, '#c40d1a'); g.drawImage(vig, 0, 0);
}
