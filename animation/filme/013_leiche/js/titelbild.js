// Titelbild: der Major mit geschlossenen Augen, Tasche an der Kette
function titelbild(g) {
  cover(g, { titel: 'DER TOTE', streifen: 'DER HITLER REINLEGTE', c1: '#123a50', c2: '#1c5672', schein: '#9fe0ff', motiv: g => {
    mit(g, 540, 1010, 1.5, 0, () => pritter(g, MAJ({ zu: 1, blass: .6, wange: .2 }, { beine: 1, schatten: 0, l: [-190, 520], r: [150, 420] })));
    kette13(g, [764, 1660], [600, 1700], 60, 0, 7); tasche13(g, 640, 1790, .62, -.05, { auf: 1, papier: 1 });
  } });
}
