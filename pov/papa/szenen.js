// Vorschau der neuen Figuren (Casting). Die Szenen des Films kommen später hier dazu.
import { THREE, Druck, W, H, mat, mesh, stimmung, C } from '../stil/stil.js';
import { Figur3 } from '../stil/typen.js';
await Promise.all([document.fonts.load('900 60px "Londrina Solid"'), document.fonts.load('400 60px "Londrina Solid"')]);
const D = new Druck(document.getElementById('c'), 1, 1.5), S = D.szene, g = document.getElementById('e').getContext('2d'); D.u.uKlar.value = 1; D.u.uVers.value = .45; D.u.uVig.value = .2;
S.add(mesh(new THREE.PlaneGeometry(9, 9), mat('boden', { wirft: false }), [0, 0, 0], [-Math.PI / 2, 0, 0])); S.add(mesh(new THREE.PlaneGeometry(9, 5), mat('wand', { wirft: false }), [0, 2.5, -1.4]));
const L = { papa: new Figur3({ oben: 'unterhemd', bauch: 1, statur: 1.08, unten: 'boxer', hose: 'weste', hosem: 'streifen', fuss: 'latsche', latsche: 'hose', haarart: 'glatze', haar: 'braun2', bart: 'schnauz', brauen: .023, kiefer: 1.18, wange: 1.06, nase: 1.35, falten: 1, stoppeln: 1, hals: 1.2, armdick: 1.12, mantel: 'akzent', mantelrand: 'papier', iris: 'hose' }),
  mama: new Figur3({ oben: 'kleid', hemd: 'metall', muster: 'blumen', bauch: .45, haarart: 'wickler', haar: 'holz', wickler: 'akzent', wimpern: 1, kiefer: .92, wange: 1.06, nase: .92, unten: 'nackt', fuss: 'puschel', iris: 'wand2', ohrring: 1, brauen: .010, schulter: .9 }),
  bus: new Figur3({ oben: 'hemd', hemd: 'metall', krawatte: 'akzent', weste: 'hose', hut: 'schaffner', hutf: 'hose', haar: 'tusche', kiefer: 1.05, lang: 1.12, nase: 1.2, bart: 'schnauz', bartf: 'tusche', brauen: .020, schlaf: .28, bauch: .25, schuh: 'tusche', haut: 'braun', nasef: 'braun2', lid: 'braun2', iris: 'tusche' }),
  du: new Figur3({ oben: 'shirt', hemd: 'jacke', langarm: 1, haarart: 'tolle', haar: 'braun', kiefer: .96, kinn: .7, hose: 'hose', schuh: 'papier', schlaf: .22, brauen: .016, iris: 'wand2' }) };
for (const f of Object.values(L)) S.add(f.g);
const ST = ['tuer', 'bad'];
window.bild = n => { const b = n / 12, i = Math.floor(b); stimmung(ST[i % 2 ? 0 : 0]); Object.values(L).forEach(f => f.g.visible = false); D.normal(); D.licht([1.2, 3.0, 2.6], [0, .9, 0], 1.25, .40);
  if (i === 0) { ['papa', 'mama', 'bus', 'du'].forEach((k, j) => { L[k].hin([(j - 1.5) * .66, 0, 0], (1.5 - j) * .10).ruhe(0); }); L.papa.mimik({ braue: .8, laune: -.5, auge: .9 }); L.mama.mimik({ laune: .3, auge: 1 }); L.bus.mimik({ laune: .1 }); L.du.mimik({ laune: .5, mund: .3 }); D.blick([0, 1.15, 4.0], [0, .92, 0], 66); }
  else { const k = ['papa', 'mama', 'bus', 'du', 'papa', 'mama', 'papa'][i - 1], f = L[k]; f.hin([0, 0, 0], .12); if (i < 5) { f.ruhe(0); f.mimik([{ braue: .9, laune: -.6, auge: .95, blick: [.1, 0] }, { laune: .7, mund: .35, auge: 1.05 }, { laune: .15, auge: .9 }, { laune: .55, schief: .5, auge: .9, blick: [.3, .1] }][i - 1]); D.blick([.12, 1.55, 1.25], [0, 1.50, 0], 50); }
    else if (i === 5) { f.ruhe(0, { rx: .12 }); f.arme([-.42, .55, .10], [.34, -.10, .22], { l: { p: 'griff', r: [-.1, 1, .1] } }); f.mimik({ braue: 1, laune: -.8, mund: .9, auge: 1.3 }); D.blick([.3, 1.1, 2.6], [0, 1.05, 0], 52); }
    else if (i === 6) { f.ruhe(0); f.arme([-.34, .52, .14], [.34, .52, .14], { l: { p: 'griff', r: [-.1, 1, .1] }, r: { p: 'griff', r: [.1, 1, .1] } }); f.mimik({ braue: .9, laune: -.5, mund: .5, auge: 1.2 }); D.blick([-.2, 1.1, 2.6], [0, 1.05, 0], 52); }
    else { f.ruhe(0, { rx: .22 }); f.steh({ lauf: .5 }); f.arme([-.26, .10, .32], [.30, .0, -.22], { l: { p: 'faust' }, r: { p: 'faust' } }); f.mimik({ mund: .8, laune: -.3, auge: 1.4 }); D.blick([1.7, 1.0, 1.9], [0, .9, 0], 52); } }
  D.zeichne(1); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(D.r.domElement, 0, 0); return document.getElementById('e').toDataURL('image/jpeg', .94); };
window.info = { BT: .4, ende: 8, bilder: 96 }; window.bereit = 1;
