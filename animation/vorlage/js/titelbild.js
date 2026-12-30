// Titelbild: Thema in ein bis zwei Wörtern, roter Streifen macht neugierig, Motiv zeigt es ohne Ton. Kopf und Gesicht bleiben frei.
function titelbild(g) {
  cover(g, { titel: 'MONA LISA', streifen: 'GEKLAUT!', motiv: g => mit(g, 540, 2085, 1.5, 0, () => peruggia(g, { l: [-172, -440], r: [172, -440], kopf: { bx: 1, dreh: .3, lid: .05, braue: .8, lach: 1.1 }, inHand: () => { mit(g, 0, -420, .76, -.04, () => mona(g, { schock: 1, mund: .9 })); griff(g, -178, -424, 36); griff(g, 178, -424, 36); } })) });
}
