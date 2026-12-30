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
benutzt.add('mitchell');
szene(0, (g, T, t, n) => { grund(g, T, { y: 500, r: 1250 }); foto(g, T, 'vollmond', { b: 1330, y: 560, x: 560, zoom: 1 + .03 * t }); const p = herz(T); mit(g, 540, 640 + 8 * p, .86 * (1 + .03 * p) * (1 + .03 * t), 0, () => { g.save(); g.shadowColor = '#ff1a28'; g.shadowBlur = 46; astronaut(g, T, { aus: 1 }); g.restore(); if (n !== 2) astronaut(g, T); }); schwarzUnten(g, 900, 180); kopf(g, T, ['WAR DIE', 'MONDLANDUNG 1969', 'GEFÄLSCHT?'], 1300, { gr: 285, breit: 850, farbe: ROTSCHRIFT }); }); benutzt.add('vollmond');
ding(ab('hook.1', 5), (g, T, t) => bandgeraet(g, T, {}), ['ORIGINALBÄNDER'], null, { gr: 330, s: .92 });
ding(ab('hook.1', 7), (g, T, t) => bandgeraet(g, T, { weg: clamp(t / .62), schnell: -16 }), ['GELÖSCHT'], 'von der NASA selbst', { gr: 380, s: .98, dunkel: 880, hinten: 2 });
ding(ab('film.1'), (g, T, t) => klappe(g, T, t), ['NUR EIN FILM?'], null, { gr: 330, my: 780, hinten: 1 });
szene(ab('film.1', 3), (g, T, t) => { grund(g, T); augenrot(g, T, 540, 860, 1.25, { bx: Math.sin(t * 5), zu: t > .5 ? puls(.5, .74, t) : 0 }); });
bild(ab('film.1', 5), 'start11', { y: 560, b: 1330 }, ['APOLLO 11'], 'Juli 1969', { gr: 380, dunkel: 860, fahrt: .1 });
// ---------- Die Zweifel ----------
szene(ab('zuschauer.1'), (g, T, t) => { grund(g, T, { y: 640, r: 1300 }); foto(g, T, 'tvwand', { y: 560, b: 1130, zoom: 1 + .04 * t }); schwarzUnten(g, 760, 260); zaehler(g, T, t, 500, 1130, 'MILLIONEN SEHEN ZU', { gr: 460, gr2: 122, d: .8 }); }); benutzt.add('tvwand');
ding(ab('zuschauer.1', 4), (g, T, t) => fernseher(g, T, t), ['LIVE'], 'überall auf der Welt', { gr: 400, s: .86, dy: 600, hinten: 1 });
schrift(ab('zweifel.1'), ['MILLIONEN', 'ZWEIFELN'], null, { start: 1, geist: 'FAKE?' });
bild(ab('zweifel.1', 3), 'helm', { y: 600, b: 1180 }, ['BIS HEUTE'], null, { gr: 400, dunkel: 900 });
bild(ab('flagge.1'), 'flagge', { y: 500, b: 1560, x: 560, dreh: -.03 }, ['SIE WEHT'], 'Zweifel Nummer 1', { gr: 400, dunkel: 820, stoer: (T, t) => .1 });
szene(ab('flagge.2'), (g, T, t) => { mondboden(g, T, 860); mit(g, 270, 900, .76, 0, () => fahne(g, T)); schwarzUnten(g, 980, 180); unten(g, T, ['OHNE LUFT?'], null, { gr: 380, y: 1290, farbe: ROTSCHRIFT }); });
bild(ab('sterne.1'), 'mitchell', { y: 640, b: 1330, x: 500 }, ['SCHWARZER', 'HIMMEL'], 'Zweifel Nummer 2', { dunkel: 900, gr: 300 });
bild(ab('sterne.2'), 'mitchell', { y: 760, b: 1900, x: 380 }, ['KEIN STERN'], null, { dunkel: 900, gr: 360, dazu: (g, T, t) => { zeiger(g, t - .05, 250, 250, 420, 140, '01', 'STERNE: 0', { rechts: 1 }); } });
figur(ab('sterne.2', 2), astronaut, ['WARUM?'], null, { riss: [0], start: 2, y: 600, s: .92, schrift: { gr: 420 } });
schrift(ab('studio.1'), ['DAS', 'GERÜCHT'], null, { dunkel: 1, start: 1, geist: 'PSST' });
szene(ab('studio.2'), (g, T, t) => { studio(g, T, t); schwarzUnten(g, 960, 200); unten(g, T, ['GEDREHT'], null, { gr: 400, y: 1290, farbe: ROTSCHRIFT }); });
bild(ab('studio.2', 3), 'faehre', { y: 560, b: 1330 }, ['IM FILMSTUDIO?'], null, { gr: 330, dunkel: 860, fahrt: .12 });
schrift(ab('perfekt.1'), ['KLINGT', 'PERFEKT'], null, { start: 3 });
figur(ab('perfekt.1', 2), astronaut, ['ODER?'], null, { riss: [0], start: 0, y: 600, s: 1.02, schrift: { gr: 420 } });
// ---------- Die Auflösung ----------
bild(ab('perfekt.2'), 'helm2', { y: 560, b: 1260 }, ['GENAU', 'HINSEHEN'], null, { gr: 300, fahrt: .2, dunkel: 900 });
szene(ab('perfekt.2', 4), (g, T, t) => { grund(g, T, { dunkel: true }); ringe(g, T, 860, 'rgba(190,6,20,.45)'); augenrot(g, T, 540, 860, 1.3 + .12 * t, { farbe: ROTSCHRIFT, licht: '#120001', zu: t < .16 ? 1 - ss(.02, .16, t) : 0 }); }, { dunkel: 1 });
szene(ab('stange.1'), (g, T, t) => { mondboden(g, T, 870); mit(g, 250, 905, .74, 0, () => fahne(g, T, { still: 1, stange: t > SCHLAG })); schwarzUnten(g, 980, 180); zeiger(g, t - SCHLAG, 560, 173, 660, 92, '01', 'STANGE', { rechts: 1 }); unten(g, T, ['QUERSTANGE'], 'hält das Tuch oben', { gr: 360, y: 1270, farbe: ROTSCHRIFT }); });
bild(ab('stange.2'), 'falten', { y: 560, b: 1500 }, ['FALTEN'], 'vom Zusammenlegen', { gr: 420, dunkel: 860 });
schrift(ab('stange.3'), ['KEIN', 'WIND'], null, { start: 1, geist: 'ERLEDIGT' });
bild(ab('kamera.1'), 'kamera', { y: 560, b: 1200 }, ['DIE KAMERA'], 'eingestellt auf grellen Boden', { gr: 350, dunkel: 0 });
bild(ab('kamera.1', 3), 'sterne', { y: 560, b: 1700, x: 620 }, ['ZU SCHWACH'], 'Sterne brauchen lange Belichtung', { gr: 350, dunkel: 820 });
bild(ab('baender.1'), 'spule', { y: 580, b: 1050, dreh: .3 }, ['DIE BÄNDER?'], null, { gr: 350 });
ding(ab('baender.2'), (g, T, t) => bandgeraet(g, T, { weg: clamp(t / .6), schnell: 14, kopf: 'AUFNAHME' }), ['ÜBERSPIELT'], 'NASA-Bericht 2009', { gr: 370, s: .92 });
szene(ab('baender.3'), (g, T, t) => { grund(g, T, { y: 640, r: 1300 }); foto(g, T, 'projektor', { y: 540, b: 1250, zoom: 1 + .05 * t }); schwarzUnten(g, 760, 240); zaehler(g, T, t, 200000, 1120, 'BÄNDER ÜBERSPIELT', { gr: 330, gr2: 122, d: .7 }); }); benutzt.add('projektor');
teil(ab('kopien.1'), 'parkes', { y: 440, b: 1240 }, ['DIE BILDER', 'GIBT ES NOCH'], 'aufgezeichnet vom Fernsehen', { gr: 290 });
// ---------- Die Beweise ----------
bild(ab('spiegel.1'), 'aldrin', { y: 560, b: 1180, x: 540 }, ['EIN SPIEGEL'], 'Buzz Aldrin trägt ihn auf dem Foto', { gr: 350, dunkel: 900, fahrt: .02, dazu: (g, T, t) => zeiger(g, t - .15, 728, 812, 800, 610, '01', 'SPIEGEL', { rechts: 1 }) });
szene(ab('spiegel.1', 3), (g, T, t) => { mit(g, 540, 560, .92, 0, () => { g.translate(-540, -560); spiegel(g, T, t); }); schwarzUnten(g, 960, 200); unten(g, T, ['STEHT NOCH DORT'], null, { gr: 330, y: 1290, farbe: ROTSCHRIFT }); });
bild(ab('laser.1'), 'sternwarte', { y: 520, b: 1500 }, ['BIS HEUTE'], null, { gr: 400, dunkel: 860 });
szene(ab('laser.1', 2), (g, T, t) => { laserweg(g, T, t, { hin: rein_raus(clamp((t - .2) / (SCHLAG * 3))) }); unten(g, T, ['LASER ZUM MOND'], null, { gr: 330, y: 1250, farbe: CREME }); });
szene(ab('laser.1', 6), (g, T, t) => { laserweg(g, T, t, { hin: 1 }); g.fillStyle = 'rgba(4,0,0,.5)'; g.fillRect(-90, -90, W + 180, H + 180); zaehler(g, T, t, 384400, 800, 'KILOMETER', { gr: 340, gr2: 140, d: .8 }); });
szene(ab('laser.2'), (g, T, t) => { laserweg(g, T, t, { her: rein_raus(clamp((t - .1) / (SCHLAG * 2.4))) }); unten(g, T, ['ES KOMMT', 'ZURÜCK'], 'nach rund 2,5 Sekunden', { gr: 300, y: 1270, farbe: CREME }); });
bild(ab('laser.2', 3), 'aldrin', { y: 130, b: 2100, x: 225 }, ['FUNKTIONIERT'], 'seit über 50 Jahren', { gr: 400, dunkel: 900 });
bild(ab('moskau.1'), 'basilius', { y: 560, b: 1240 }, ['MOSKAU'], 'Wettlauf zum Mond', { gr: 420 });
szene(ab('moskau.2'), (g, T, t) => { karte(g, T, t, { mitte: [-150, 60], s: .168, y: 620, hell: [['sowjet', 0], ['usa', SCHLAG]], bogen: ['moskau', 'washington', .1, SCHLAG * 1.8], namen: ['MOSKAU', 'WASHINGTON'], hoch: 150, dy: [80, 90] }); unten(g, T, ['DER GRÖSSTE', 'GEGNER'], null, { gr: 290, y: 1290, farbe: CREME }); });
ding(ab('moskau.3'), (g, T, t) => telegramm(g, T, t), ['GRATULIERT'], null, { gr: 370, s: .86, hinten: 1 });
bild(ab('frage.1'), 'vollmond', { y: 560, b: 1230, x: 580 }, ['WAREN WIR', 'AUF DEM MOND?'], null, { dunkel: 940, gr: 290 });
bild(ab('frage.1', 3), 'stiefel', { y: 560, b: 1240 }, ['STIEFEL', 'IM STAUB'], null, { dunkel: 920, gr: 300 });
schrift(ab('frage.2'), ['ALLES', 'SPRICHT DAFÜR'], null, { start: 0, geist: 'ECHT' });
figur(ab('frage.3'), astronaut, ['WAS GLAUBST', 'DU?'], 'Schreib es in die Kommentare', { riss: [0], s: 1.0, y: 590, schrift: { gr: 330, y: 1240 } });
// ---------- Schluss mit Bildnachweis ----------
szene(ab('schluss.1'), (g, T, t, n) => { grund(g, T, { dunkel: true }); ringe(g, T, 540, 'rgba(170,6,20,.3)'); const zu = t > ZEIT.dauer - ab('schluss.1') * SCHLAG - .75 ? ss(0, .3, t - (ZEIT.dauer - ab('schluss.1') * SCHLAG - .75)) : puls(1.5, 1.75, t); augenrot(g, T, 540, 540, 1.15, { farbe: ROTSCHRIFT, licht: '#120001', zu }); kopf(g, T, ['AKTE', 'GESCHLOSSEN'], 950, { gr: 330, breit: 900, farbe: ROTSCHRIFT }); if (t > SCHLAG * 2) { unter(g, T, 'SCHATTENFAKTEN', 1240, { gr: 62, farbe: ROTSCHRIFT }); nachweis(g); } }, { dunkel: 1 });
function nachweis(g) { g.save(); g.font = '800 23px Inter'; g.textAlign = 'center'; g.fillStyle = '#cf3440'; g.shadowColor = '#0a0001'; g.shadowBlur = 14; const w = ('Fotos (CC BY 2.0, bearbeitet): ' + [...new Set([...benutzt].map(n => NACHWEIS[n]))].join(', ')).split(' '); let z = '', y = 1370; for (const x of w) { if (g.measureText(z + x).width > 820) { g.fillText(z.trim(), 540, y); z = ''; y += 32; } z += x + ' '; } g.fillText(z.trim(), 540, y); g.restore(); }
