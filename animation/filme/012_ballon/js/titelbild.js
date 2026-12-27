// Titelbild: leuchtender Flickenballon vor der Nacht, darunter die acht Leute auf dem Blech mit Wäscheleine
function titelbild(g) {
  cover(g, { titel: 'GEFLOHEN', streifen: 'IM SELBST GENÄHTEN BALLON', c1: '#101a40', c2: '#26366e', schein: '#ffb04a', motiv: g => {
    huelle(g, 540, 1130, 1.08, 1, 0); mit(g, 540, 1300, .62, 0, () => { platte(g, 0, { m: i => ({ weit: .8, braue: -.9, mund: [.1, .25, .2, .1, .2, .3, .4, .3][i], by: i < 4 ? 0 : -.3, zu: 0 }), feuer: .8, oben: -262 }); });
  } });
}
