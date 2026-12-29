// gemeinsame Teile der Werkzeuge: Pfade, Browser starten, Film laden
const fs=require('fs'),path=require('path');const W=path.join(__dirname,'..');
let pw;try{pw=require('playwright')}catch{try{pw=require(path.join(require('child_process').execSync('npm root -g').toString().trim(),'playwright'))}catch{console.error('Playwright fehlt: npm i -g playwright && npx playwright install chromium');process.exit(1)}}
const filmDir=n=>{const d=path.join(W,'filme',n||'');if(!n||!fs.existsSync(path.join(d,'film.js'))){console.error('Diesen Film gibt es nicht. Vorhanden: '+fs.readdirSync(path.join(W,'filme')).join(', '));process.exit(1)}return d};
// baut den Film neu, wenn bau.js fehlt oder aelter ist als der Code
const neuste=d=>Math.max(...fs.readdirSync(d).filter(f=>f.endsWith('.js')&&f!=='bau.js').map(f=>fs.statSync(path.join(d,f)).mtimeMs));
const frisch=film=>{const d=filmDir(film),b=path.join(d,'bau.js');if(!fs.existsSync(b)||fs.statSync(b).mtimeMs<Math.max(neuste(d),neuste(path.join(W,'src'))))require('child_process').execFileSync('node',[path.join(__dirname,'bauen.js'),film],{stdio:['ignore','ignore','inherit']})};
const args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];
async function oeffnen(film,w,h,bundle){const d=filmDir(film),b=await pw.chromium.launch({args}),p=await b.newPage();p.on('pageerror',e=>console.log('FEHLER',String(e.stack).slice(0,700)));p.on('console',m=>{const s=m.text();if(/THREE|rror/.test(s)&&!/GL Driver/.test(s))console.log('MELDUNG',s.slice(0,400))});await p.setContent('<body></body>');await p.addScriptTag({path:bundle||path.join(d,'bau.js')});
 const f=n=>fs.readFileSync(path.join(W,'schrift',n)).toString('base64');const tl=JSON.parse(fs.readFileSync(path.join(d,'tl.json')));
 const liste=await p.evaluate(o=>window.init(o),{w,h,black:f('BarlowCondensed-Black.ttf'),xbold:f('BarlowCondensed-ExtraBold.ttf'),tl});return{b,p,liste,tl}}
module.exports={frisch,fs,path,W,filmDir,oeffnen,pw,args};
