// Titelbild: Brite und Deutscher stoßen an, dahinter der Christbaum
function titelbild(g) {
  cover(g, { titel: 'WEIHNACHTEN 1914', streifen: 'BIER MIT DEM FEIND', c1: '#123a3a', c2: '#1a4f4b', schein: '#ffd28a', motiv: g => {
    tanne(g, 540, 1500, 1.25, 1); const f = { lid: .05, braue: -1 };
    mit(g, 262, 2170, 1.44, 0, () => tommy(g, { lacht: 1, schal: '#a3322e', l: [-150, -400], r: [140, -640], kopf: { ...f, dreh: .3, bx: .8 } })); mit(g, 818, 2170, 1.44, 0, () => fritz(g, { lacht: 1, l: [-140, -640], r: [150, -400], kopf: { ...f, dreh: -.3, bx: -.8 } }));
    for (const s of [-1, 1]) { mit(g, 540 + s * 66, 1262, [s, 1], s * -.14, () => krug(g, 0, 0, 1.25, 0, 1)); griff(g, 540 + s * 138, 1276, 40); } for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * .3; kreis(g, 540 + Math.cos(a) * 130, 1160 + Math.sin(a) * 90, 9 + (i % 3) * 5); form(g, '#fffdf4', 5); } schnee(g, 3, 60, .9); } });
}
