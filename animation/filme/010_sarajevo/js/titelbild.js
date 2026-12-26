// Titelbild: Thema in einem Wort, roter Streifen macht neugierig, Motiv zeigt es ohne Ton. Der Fahrer am Steuer erschrickt, dahinter brennt die Welt.
function titelbild(g) {
  cover(g, { titel: 'WELTKRIEG', streifen: 'EINMAL FALSCH ABGEBOGEN', c1: '#4a1418', c2: '#8a2a24', schein: '#ff9a4a', motiv: g => {
    mit(g, 540, 1010, 1.9, 0, () => pritter(g, leo({ weit: 1, braue: -1, mund: .35, bx: .5 }, { l: [-190, 380], r: [190, 380] })));
    lenkrad(g, 540, 1700, 360, .3); for (const s of [-1, 1]) faust(g, 540 + s * 360 * Math.cos(.3), 1700 + s * 360 * Math.sin(.3), 0, { haut: '#7a4a2c', s: 2.3 });
  } });
}
