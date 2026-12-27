// Titelbild: Capone in Hut, Zigarre und Seidenunterwäsche, knallrote Wangen, Preisschild
function titelbild(g) {
  cover(g, { titel: 'AL CAPONE', streifen: 'DIE UNTERHOSEN-FALLE', c1: '#1c3a4a', c2: '#2a5a68', schein: '#ffd08a', motiv: g => {
    mit(g, 540, 1034, 1.46, 0, () => pritter(g, CAPU({ bx: -.2, by: .1, weit: .8, braue: -.9, lach: -.2, wange: 2.4, haut: '#f4b090' }, { beine: 1, schatten: 0, l: [-230, 470], r: [230, 470] })));
    preis22(g, 800, 1752, 1.5, .1, '12 $');
  } });
}
