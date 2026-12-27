// Titelbild: Thema in einem Wort, roter Streifen macht neugierig, Motiv zeigt es ohne Ton. Ein Arbeiter starrt entsetzt auf bunte Schmetterlinge.
function titelbild(g) {
  cover(g, { titel: 'WAHNSINN', streifen: 'SIE SAHEN SCHMETTERLINGE', c1: '#0f2a2c', c2: '#2a5a54', schein: '#ffb04a', motiv: g => {
    mit(g, 540, 1130, 2.5, 0, () => pritter(g, arb(0, { weit: 1.1, braue: -1, mund: .45, bx: .5, by: -.2 }, { beine: 1, l: [-150, 420], r: [150, 420] })));
    for (const [x, y, s, w, a, f] of [[960, 930, 1.12, .35, 'blau', .95], [120, 900, 1.05, -.45, 'gelb', .95], [150, 1590, 1.3, -.3, 'orange', .95], [900, 1610, 1.15, .4, 'lila', .9], [110, 1250, .72, .3, 'rot', .8], [975, 1290, .72, -.3, 'orange', .85], [520, 850, .72, .1, 'gruen', .9]]) falter(g, x, y, s, w, 0, { art: a, f, licht: .6 });
  } });
}
