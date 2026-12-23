// Titelbild: Phillips brüllt in die Funktaste, hinter ihm wartet der Eisberg
function titelbild(g) {
  cover(g, { titel: 'TITANIC', streifen: 'HALT DIE KLAPPE!', c1: '#0f2450', c2: '#17346c', schein: '#7fb8ff', motiv: g => { eisberg(g, 160, 1420, 1.05, { dunkel: .1 }); eisberg(g, 960, 1420, .95, { dunkel: .2 }); see(g, 1410, 0); mit(g, 540, 2330, 1.8, 0, () => phillips(g, { l: [-176, -500], r: [176, -500], kopf: { braue: 1.5, dick: 20, lid: .06, mund: 1, wange: 1 } })); } });
}
