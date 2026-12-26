// Titelbild: Thema in ein bis zwei Wörtern, roter Streifen macht neugierig, Motiv zeigt es ohne Ton. Links der König, rechts sein Schädel.
function titelbild(g) {
  const s = 2.05, X = 540, Y = 1165, halb = (sx, fn) => { g.save(); g.beginPath(); g.rect(sx < 0 ? -300 : X, 480, sx < 0 ? X + 300 : 900, 1600); g.clip(); mit(g, X, Y, s, 0, fn); g.restore(); };
  cover(g, { titel: 'RICHARD III.', streifen: '9 HIEBE IN DEN SCHÄDEL', c1: '#4a1018', c2: '#651a22', schein: '#ff7a4a', motiv: g => {
    halb(-1, () => pritter(g, { helm: KH, kopf: { ...WUT, by: .1 }, wappen: RW, zeichen: eber, beine: 0 }));
    halb(1, () => { pritter(g, { helm: KH, kopf: { ...WUT, by: .1 }, wappen: RW, zeichen: eber, beine: 0 }); });
    g.save(); g.beginPath(); g.rect(X, 480, 900, 1600); g.clip(); glut(g, X + 120, Y, 420, '#ff3a2c', .5); mit(g, X, Y + 10, s * 1.12, 0, () => { pschaedel(g, { c: '#ffd9c8', leucht: '#ff3a2c', a: .6, augen: '#ff4030' }); marken(g, 0, 9, 0); }); g.restore();
    linie(g, [[X, 800], [X, 1425]], 7, '#ffd9a0'); glut(g, X, 1080, 420, '#ff9a5a', .25);
  } });
}
