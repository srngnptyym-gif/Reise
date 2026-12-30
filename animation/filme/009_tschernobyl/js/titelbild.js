// Titelbild: Thema in einem Wort, roter Streifen macht neugierig, Motiv zeigt es ohne Ton. Der junge Mann, darunter der Knopf, dahinter die blaue Säule.
function titelbild(g) {
  cover(g, { titel: 'TSCHERNOBYL', streifen: 'DER FALSCHE KNOPF', c1: '#123a34', c2: '#1c5248', schein: '#ffb050', motiv: g => {
    mit(g, 540, 1040, 1.9, 0, () => pritter(g, kittel({ ...LEO, by: .9, weit: .9, braue: -.9, mund: .3 }, { l: [-230, 420], r: [210, 420] })));
    pult(g, 1400, { leer: 1 }); glut(g, 540, 1560, 700, '#ff4a2a', .7); mit(g, 540, 1640, 1.35, 0, () => knopf(g, 0, .8)); hand(g, 700, 1390, 1.5, 400, -190);
  } });
}
