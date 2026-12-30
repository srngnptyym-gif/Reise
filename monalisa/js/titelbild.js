// Titelbild für TikTok: Wichtiges liegt in der Mitte (das Profilraster zeigt nur 3:4)
function titelbild(g) {
  sonne(g, 540, 900, '#6a162c', '#821f38', 0); glut(g, 540, 1050, 900, '#ff9a5a', .5);
  mit(g, 540, 2085, 1.5, 0, () => peruggia(g, { l: [-172, -440], r: [172, -440], kopf: { bx: 1, dreh: .3, lid: .05, braue: .8, lach: 1.1 }, inHand: () => { mit(g, 0, -420, .76, -.04, () => mona(g, { schock: 1, mund: .9, bx: 0 })); griff(g, -178, -424, 36); griff(g, 178, -424, 36); } }));
  text(g, 'MONA LISA', 540, 400, 236, F.gelb, { fett: 900, rand: 44, sperr: 2 }); mit(g, 540, 592, 1, -.035, () => { rr(g, -356, -88, 712, 176, 18); form(g, F.rot, 12); text(g, 'GEKLAUT!', 3, 6, 168, '#fff', { fett: 900, sperr: 6 }); }); g.drawImage(vig, 0, 0);
}
