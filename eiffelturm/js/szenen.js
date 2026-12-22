// Alle Szenen. Jede beginnt auf einem Schlag: ab('satz.stück', zusätzliche Schläge)
const STUECK = Object.fromEntries(ZEIT.saetze.map(s => [s.id, s])), ab = (id, n = 0) => STUECK[id].schlag + n, benutzt = new Set();
function szene(b0, f, o = {}) { SZ.push({ von: b0 * SCHLAG, b0, f: (g, T, t) => f(g, T, t, beat(T) - b0), ...o }); }
const ROTSCHRIFT = '#ff2b33';
// Reine Schrift: Hintergrund wechselt mit dem Beat (Geisterschrift, Ringe, Linien, Streifen)
function schrift(b0, zeilen_, sub, o = {}) { szene(b0, (g, T, t, n) => { const d = !!o.dunkel; grund(g, T, { dunkel: d }); HINTEN[(Math.floor(n / (o.takt ?? 1)) + (o.start ?? 0)) % HINTEN.length](g, T, o.geist ?? zeilen_.at(-1), { dunkel: d, start: b0 * 130 }); const c = d ? ROTSCHRIFT : undefined, h = kopf(g, T, zeilen_, 830, { gr: 420, breit: 900, farbe: c }); unter(g, T, sub, 830 + h / 2 + 62, { gr: 54, farbe: c }); }, { dunkel: o.dunkel, stoer: o.stoer }); }
function unten(g, T, zeilen_, sub, o = {}) { const gr = o.gr ?? 290, y = o.y ?? 1235, h = kopf(g, T, zeilen_, y, { gr, breit: 890, farbe: o.farbe }); unter(g, T, sub, y + h / 2 + 50, { farbe: o.farbe }); }
const schwarzUnten = (g, y0, l = 260) => { const v = g.createLinearGradient(0, y0, 0, y0 + l); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, '#000'); g.fillStyle = v; g.fillRect(-80, y0, W + 160, H - y0 + 80); };
// Foto oben, Schrift darunter. o.dunkel: rote Schrift auf Schwarz
function bild(b0, n, fo, zeilen_, sub, o = {}) { benutzt.add(n); szene(b0, (g, T, t) => { const f = { ...fo, zoom: (fo.zoom ?? 1) * (1 + (o.fahrt ?? .05) * t) }; grund(g, T, { y: o.dunkel ? 640 : 1010, r: 1330 }); if (!o.dunkel && o.geist !== false) geist(g, T, zeilen_.at(-1), { start: b0 * 130, y: 1260, farbe: 'rgba(70,0,8,.2)' }); foto(g, T, n, f); if (o.dunkel) schwarzUnten(g, o.dunkel); o.dazu?.(g, T, t); unten(g, T, zeilen_, sub, { farbe: o.dunkel ? ROTSCHRIFT : undefined, ...o }); }, { stoer: o.stoer }); }
// Geteiltes Bild: Foto randvoll oben, harte Kante, rote Fläche mit Schrift
function teil(b0, n, fo, zeilen_, sub, o = {}) { benutzt.add(n); szene(b0, (g, T, t) => { const y0 = (o.kante ?? 890) + 10 * herz(T); g.fillStyle = mix('#8a0713', '#c00a1a', .3 + .7 * herz(T)); g.fillRect(-80, -80, W + 160, y0 + 90); foto(g, T, n, { ...fo, zoom: (fo.zoom ?? 1) * (1 + (o.fahrt ?? .06) * t) }); g.save(); g.beginPath(); g.rect(-80, y0, W + 160, H); g.shadowColor = '#000'; g.shadowBlur = 60; g.fillStyle = '#c40314'; g.fill(); g.clip(); g.shadowBlur = 0; grund(g, T, { y: 1240, r: 1150 }); kante(g, T); g.restore(); o.dazu?.(g, T, t); unten(g, T, zeilen_, sub, { y: 1210, ...o }); }); }
// Gezeichnetes oben, Schrift darunter
function ding(b0, zeichnen, zeilen_, sub, o = {}) { szene(b0, (g, T, t, n) => { grund(g, T, { y: 900, r: 1300 }); if (o.hinten != null) HINTEN[(o.hinten + n) % HINTEN.length](g, T, zeilen_.at(-1), { start: b0 * 130, y: 640 }); mit(g, 540, o.dy ?? 560, o.s ?? .8, 0, () => { g.translate(-540, -(o.my ?? 700)); zeichnen(g, T, t, n); }); if (o.dunkel) schwarzUnten(g, o.dunkel); unten(g, T, zeilen_, sub, { farbe: o.dunkel ? ROTSCHRIFT : undefined, ...o }); }); }
// Figur groß im Bild, wechselt im Takt zwischen Schattenriss und Licht
function figur(b0, wer, zeilen_, sub, o = {}) { szene(b0, (g, T, t, n) => { grund(g, T, { y: 660 }); HINTEN[(n + (o.start ?? 0)) % HINTEN.length](g, T, zeilen_.at(-1), { start: b0 * 130, y: 560 }); const p = herz(T); mit(g, 540, (o.y ?? 640) + 10 * p, (o.s ?? .96) * (1 + .03 * p) * (1 + .02 * t), 0, () => wer(g, T, { aus: (o.riss ?? [1]).includes(n), ...(o.wie?.(T, t) ?? {}) })); schwarzUnten(g, 900, 200); o.dazu?.(g, T, t); unten(g, T, zeilen_, sub, { farbe: ROTSCHRIFT, y: 1250, ...o.schrift }); }); }

// ---------- Einstieg ----------
benutzt.add('turm_ganz');
szene(0, (g, T, t, n) => { grund(g, T, { y: 560, r: 1250 }); foto(g, T, 'turm_ganz', { b: 900, y: 520, zoom: 1 + .03 * t }); const p = herz(T); mit(g, 540, 850 + 8 * p, .66 * (1 + .03 * p) * (1 + .03 * t), 0, () => { g.save(); g.shadowColor = '#ff1a28'; g.shadowBlur = 40; lustig(g, T, { aus: 1 }); g.restore(); if (n !== 2) lustig(g, T); }); schwarzUnten(g, 1010, 130); kopf(g, T, ['WIE EIN MANN 1925', 'DEN EIFFELTURM', 'VERKAUFTE'], 1335, { gr: 250, breit: 900, farbe: ROTSCHRIFT }); });
schrift(ab('polizei.1'), ['NIE ZUR', 'POLIZEI'], 'Der Käufer zeigt ihn nicht an', { geist: 'SCHWEIGT' });
bild(ab('paris.1'), 'turm_pan', { y: 600, b: 1130 }, ['PARIS'], 'Frühling 1925', { gr: 400 });
teil(ab('paris.2'), 'nieten', { y: 440, b: 1560 }, ['DER TURM', 'ROSTET'], null);
bild(ab('paris.3'), 'turm_fuss', { y: 560, b: 1120, unten: 830, lauf: 260 }, ['ZU TEUER'], 'So steht es in der Zeitung', { gr: 330 });
ding(ab('lustig.1'), (g, T, t) => mit(g, 540, 700, lerp(.2, 1, raus(t / .22)), (1 - raus(t / .22)) * 4, () => { g.translate(-540, -700); zeitung(g, T, { kopf: ['EIFFELTURM', 'ROSTET'] }); }), ['DAS LIEST'], null, { gr: 330 });
figur(ab('lustig.1', 2), lustig, ['VICTOR', 'LUSTIG'], 'Er nennt sich Graf', { riss: [0] });
figur(ab('falsch.1'), lustig, ['FALSCHER', 'GRAF'], null, { riss: [], start: 2, wie: (T, t) => ({ bx: 1 }), dazu: (g, T, t) => { zeiger(g, t - .1, 428, 745, 290, 930, '01', 'NARBE'); zeiger(g, t - SCHLAG, 672, 700, 742, 930, '02', 'KEIN ADEL', { rechts: 1 }); } });
schrift(ab('falsch.2'), ['FALSCHE', 'NAMEN'], 'Robert Miller · Robert Duval · Victor Lustig', { geist: 'MILLER · DUVAL · LUSTIG' });
// ---------- Der Plan ----------
bild(ab('brief.1'), 'schreibm', { y: 580, b: 1060 }, ['GEFÄLSCHT'], null, { gr: 330 });
ding(ab('brief.1', 2), (g, T, t) => brief(g, T, t), ['BRIEFE'], 'angeblich vom Ministerium', { gr: 330 });
ding(ab('hotel.1'), (g, T) => reihe(g, T, 560), ['SCHROTT-', 'HÄNDLER'], null, { s: .92, dy: 640, hinten: 1, dunkel: 860 });
teil(ab('hotel.1', 3), 'crillon', { y: 430, b: 1560 }, ['LUXUSHOTEL'], 'an der Place de la Concorde', { gr: 330 });
schrift(ab('geheim.1'), ['STRENG', 'GEHEIM'], null, { dunkel: 1, start: 1, geist: 'PSST' });
szene(ab('geheim.2'), (g, T, t) => { grund(g, T); augenrot(g, T, 540, 860, 1.25, { bx: Math.sin(t * 5), zu: t > .5 ? puls(.5, .74, t) : 0 }); });
bild(ab('geheim.3'), 'turm_ganz', { y: 560, b: 900, unten: 900, lauf: 200 }, ['ABRISS'], 'Der Eiffelturm soll verschwinden', { gr: 380, stoer: (T, t) => t > SCHLAG * 2 ? .16 + .5 * ss(SCHLAG * 2, SCHLAG * 4, t) : 0 });
szene(ab('eisen.1'), (g, T, t) => { grund(g, T, { y: 640, r: 1300 }); kante(g, T); g.save(); g.translate(945, 470); g.rotate(Math.PI / 2); wort(g, 'DER EIFFELTURM', 0, 0, 150 * (1 + .04 * herz(T)), 'rgba(12,0,1,.92)'); g.restore(); foto(g, T, 'turm_ganz2', { x: 545, y: 650, b: 1130, zoom: 1 + .02 * t, unten: 930, lauf: 200 }); zeiger(g, t - .12, 432, 640, 590, 500, '01', 'GEWICHT', { rechts: 1 }); zeiger(g, t - SCHLAG, 432, 110, 560, 230, '02', '300 METER', { rechts: 1 }); zaehler(g, T, t, 7000, 1190, 'TONNEN EISEN', { gr: 390 }); }); benutzt.add('turm_ganz2');
teil(ab('eisen.1', 3), 'rost', { y: 440, b: 1500 }, ['ZU', 'VERKAUFEN'], null, { fahrt: .07 });
// ---------- Das Opfer ----------
schrift(ab('poisson.1'), ['EINER', 'BEISST AN'], null, { start: 1 });
figur(ab('poisson.2'), poisson, ['ANDRÉ', 'POISSON'], 'Schrotthändler', { riss: [0], wie: () => ({ sorge: 0 }) });
figur(ab('poisson.3'), poisson, ['ER ZWEIFELT'], null, { riss: [1], start: 2, wie: T => ({ bx: Math.sin(T * 7) }), schrift: { gr: 330, y: 1230 } });
ding(ab('schmier.1'), (g, T, t) => umschlag(g, T, t), ['SCHMIERGELD'], 'verlangt Lustig heimlich', { gr: 330, my: 760, dy: 600, s: .95, hinten: 3 });
schrift(ab('echt.1'), ['DAS', 'ÜBERZEUGT'], 'Klingt verrückt?', { start: 2 });
schrift(ab('echt.2'), ['KORRUPT?'], null, { start: 1 });
figur(ab('echt.3'), lustig, ['ECHTER', 'BEAMTER'], 'denkt Poisson', { riss: [2], start: 1 });
ding(ab('wien.1'), (g, T, t) => geldregen(g, T, 26, 1, 900), ['ER ZAHLT'], null, { gr: 380, s: 1, dy: 700, dunkel: 860 });
teil(ab('wien.2'), 'lok', { y: 440, b: 1420 }, ['FLUCHT'], null, { fahrt: .2, gr: 400 });
szene(ab('wien.2', 2), (g, T, t) => { karte(g, T, t, { mitte: [0, -10], s: 1.32, y: 760, hell: [['frankreich', 0], ['oesterreich', SCHLAG * 1.6]], bogen: ['paris', 'wien', .1, SCHLAG * 1.5], namen: ['PARIS', 'WIEN'], hoch: 150 }); unten(g, T, ['NACH WIEN'], null, { gr: 330, y: 1330, farbe: CREME }); });
bild(ab('warten.1'), 'dom', { y: 560, b: 900, unten: 830, lauf: 240 }, ['WIEN'], 'Er wartet', { gr: 400 });
ding(ab('warten.1', 2), (g, T, t) => zeitung(g, T, {}), ['WO BLEIBT DIE', 'SCHLAGZEILE?'], null);
schrift(ab('warten.2'), ['SIE KOMMT', 'NIE'], null, { start: 3, dunkel: 1 });
figur(ab('scham.1'), poisson, ['ER SCHÄMT', 'SICH'], 'und schweigt', { riss: [0, 3], start: 1, wie: (T, t) => ({ neig: ss(.2, 1.2, t) }) });
// ---------- Noch einmal ----------
bild(ab('nochmal.1'), 'turm_himmel', { y: 600, b: 1000, unten: 860, lauf: 230 }, ['NOCH MAL!'], 'Selber Turm, neues Opfer', { gr: 330 });
szene(ab('nochmal.2'), (g, T, t, n) => { grund(g, T, { y: 560 }); HINTEN[n % 2 ? 1 : 3](g, T, 'POLIZEI', { y: 560 }); polizist(g, 200, 640, .95, T); polizist(g, 880, 640, .95, T); polizist(g, 540, 600, 1.25, T); schwarzUnten(g, 860, 200); unten(g, T, ['POLIZEI!'], 'Diesmal zeigt ihn jemand an', { gr: 400, farbe: ROTSCHRIFT }); });
bild(ab('nochmal.3'), 'gasse', { y: 640, b: 1150 }, ['ENTWISCHT'], null, { gr: 330, dunkel: 860, fahrt: .1 });
szene(ab('nochmal.3', 2), (g, T, t) => { karte(g, T, t, { mitte: [-1720, 100], s: .27, y: 700, hell: [['frankreich', 0], ['usa', SCHLAG * 1.5]], bogen: ['paris', 'newyork', .08, SCHLAG * 1.4], namen: ['PARIS', 'NEW YORK'], hoch: 130 }); unten(g, T, ['IN DIE USA'], null, { gr: 330, y: 1290, farbe: CREME }); });
schrift(ab('newyork.1'), ['10 JAHRE', 'SPÄTER'], null, { start: 2, geist: '1935' });
teil(ab('newyork.2'), 'chrysler', { y: 470, b: 1500 }, ['NEW YORK'], '1935', { gr: 380 });
ding(ab('newyork.3'), (g, T, t) => geldregen(g, T, 30, 5, 1000), ['FALSCHGELD'], null, { gr: 330, s: 1, dy: 700, dunkel: 860 });
teil(ab('newyork.4'), 'handschellen', { y: 400, b: 1560 }, ['VERHAFTET'], null, { gr: 330 });
bild(ab('flucht.1'), 'zellfenster', { y: 700, b: 1300, x: 420 }, ['AUSBRUCH'], null, { gr: 380, dunkel: 1000 });
bild(ab('flucht.2'), 'zellfenster', { y: 860, b: 1950, x: 250 }, ['DURCHS', 'FENSTER'], null, { dunkel: 980, fahrt: .3 });
szene(ab('flucht.3'), (g, T, t) => { grund(g, T); laken(g, T, t); schwarzUnten(g, 960, 220); unten(g, T, ['AN BETTLAKEN'], null, { gr: 330, y: 1300, farbe: ROTSCHRIFT }); });
schrift(ab('alcatraz.1'), ['27 TAGE', 'SPÄTER'], null, { start: 0, geist: '27' });
teil(ab('alcatraz.1', 3), 'handschellen2', { y: 440, b: 1500 }, ['GEFASST'], null, { gr: 400 });
bild(ab('alcatraz.2'), 'alca_insel', { y: 620, b: 1230 }, ['ALCATRAZ'], null, { gr: 380 });
bild(ab('alcatraz.2', 2), 'alca_schatten', { y: 640, b: 1130 }, ['20 JAHRE', 'HAFT'], null, { dunkel: 940 });
// ---------- Die Wendung ----------
schrift(ab('beweis.1'), ['KEIN', 'BEWEIS'], 'für den Verkauf des Eiffelturms', { dunkel: 1, takt: 2 });
ding(ab('beweis.2'), (g, T, t) => mappe(g, T, t), ['KEINE AKTE'], null, { gr: 330, my: 640, dy: 590, s: 1 });
ding(ab('beweis.3'), (g, T, t) => zeitung(g, T, { r: .04 }), ['KEIN ARTIKEL'], 'aus dem Jahr 1925', { gr: 330 });
ding(ab('buch.1'), (g, T) => buch(g, T), ['ERST 1961'], 'macht ein Buch den Trick berühmt', { gr: 330, hinten: 1 });
schrift(ab('buch.2'), ['14 JAHRE', 'NACH SEINEM TOD'], null, { start: 0, geist: '1947' });
benutzt.add('turm_ganz2');
bild(ab('frage.1'), 'turm_ganz2', { y: 620, b: 1130, unten: 850, lauf: 240 }, ['HAT ER IHN', 'VERKAUFT?'], null);
figur(ab('frage.2'), lustig, ['ODER UNS', 'REINGELEGT?'], null, { riss: [0], s: 1.08, y: 660, wie: (T, t) => ({ bx: 0, zu: t > 1.5 ? puls(1.5, 1.75, t) : 0 }) });
// ---------- Schluss mit Bildnachweis ----------
szene(ab('schluss.1'), (g, T, t, n) => { grund(g, T, { dunkel: true }); ringe(g, T, 540, 'rgba(170,6,20,.3)'); const zu = t > ZEIT.dauer - ab('schluss.1') * SCHLAG - .75 ? ss(0, .3, t - (ZEIT.dauer - ab('schluss.1') * SCHLAG - .75)) : puls(1.5, 1.75, t); augenrot(g, T, 540, 540, 1.15, { farbe: ROTSCHRIFT, licht: '#120001', zu }); kopf(g, T, ['AKTE', 'GESCHLOSSEN'], 950, { gr: 330, breit: 900, farbe: ROTSCHRIFT }); if (t > SCHLAG * 2) { unter(g, T, 'SCHATTENFAKTEN', 1240, { gr: 62, farbe: ROTSCHRIFT }); nachweis(g); } }, { dunkel: 1 });
function nachweis(g) { g.save(); g.font = '800 23px Inter'; g.textAlign = 'center'; g.fillStyle = '#cf3440'; g.shadowColor = '#0a0001'; g.shadowBlur = 14; const w = ('Fotos (CC BY 2.0, bearbeitet): ' + [...new Set([...benutzt].map(n => NACHWEIS[n]))].join(', ')).split(' '); let z = '', y = 1370; for (const x of w) { if (g.measureText(z + x).width > 820) { g.fillText(z.trim(), 540, y); z = ''; y += 32; } z += x + ' '; } g.fillText(z.trim(), 540, y); g.restore(); }
