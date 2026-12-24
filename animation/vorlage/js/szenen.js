// Szenen dieses Films. Neue Figuren und Schauplätze kommen oben hin; was ein zweiter Film braucht, wandert nach gemeinsam/.
// szene(beginn, { ein: 'schlag'|'wisch'|'blitz'|'dunkel'|'stoer'|'keiner', tanz: 0 bis 1 }, (g, t, T, d) => ...)   A/E(id) = Satzanfang/-ende, WT(id, n) = Beginn des n-ten Worts
// Techno: Köpfe, Untertitel, Aufmacher und Titelkarte tanzen von selbst. Dazu: person(g, { ...tanzt('pump'|'seit'|'hoch') }), tanztext(...) statt text(...), hopp(), wiege(), kickt(), pegel(g), laser(g). Bei Tod und Trauer immer tanz: 0

// 1 Aufmacher: Thema und Jahr stehen ab dem ersten Bild da
szene(0, { ein: 'keiner' }, (g, t) => {
  zoom(g, 1.3 - t * .05, () => { galerie(g, { nacht: .55 }); leereStelle(g); }, 540, 700); licht(g, 540, 760, 1050, .85);
  const p = t * 7.5; mit(g, 540 + Math.sin(p) * 16, 2060, 1.4, 0, () => peruggia(g, { l: [-158, -440], r: [158, -440], geh: .5, ph: p, kopf: { bx: Math.sin(t * 5), lid: .1, braue: .6, lach: .8 }, inHand: () => { mit(g, 0, -412, .7, 0, () => mona(g, { schock: ss(1, 1.3, t), mund: ss(1, 1.3, t) * .75 })); griff(g, -164, -420, 34); griff(g, 164, -420, 34); } }));
  aufmacher(g, t, ['WIE DIE MONA LISA', '1911 GEKLAUT WURDE'], { zeit: '1911' });
});
// 2
szene(A('keiner') - .12, { ein: 'wisch' }, (g, t) => { zoom(g, 1.02 + t * .03, () => { galerie(g); leereStelle(g); mit(g, 850, 1440, 1.02, 0, () => waerter(g, { atem: t * 2, kopf: { zu: 1, lach: .2 }, kr: .16 })); zzz(g, 900, 560, t); }); schild(g, 'LOUVRE', 'PARIS', ss(.2, .5, t)); });
// 3 Titelkarte, in der Sprechpause nach dem Einstieg. voll: 1 legt sie auf einen ganzen Schlag, dort liegt der Drop der Erkennungsmusik
szene(E('keiner') + .2, { ein: 'blitz', voll: 1 }, (g, t) => titelkarte(g, t, { zeilen: ['DER', 'MONA', 'LISA', 'RAUB'], gelb: [1, 2] }));
// 4 Ort und Zeit, 5 Datum, 6 Hauptfigur mit namensschild(g, t - .62, 'VINCENZO PERUGGIA', 'HANDWERKER · 29 JAHRE'): siehe monalisa/js/szenen.js, Szenen 4 bis 7
// Schluss, in jedem Film gleich: nur Titel und Bild in der Akte ändern
szene(A('akte') - .15, { ein: 'dunkel' }, (g, t, T) => akteZu(g, t, T, { id: 'akte', titel: 'MONA LISA', bild: (g, bx, zwink) => mit(g, 0, -40, 1.12, 0, () => mona(g, { rahmen: 0, bx, lid: .1, lach: 1, zwink })) }));
