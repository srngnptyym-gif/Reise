// Erzeugt js/karte.js: npm i world-atlas@2 topojson-client@3, dann node karte.js <ziel.js>
const t=require('topojson-client'),fs=require('fs'),L=require('world-atlas/land-50m.json'),C=require('world-atlas/countries-50m.json');
const K=35.6, mx=l=>l*K, my=b=>-Math.log(Math.tan(Math.PI/4+b*Math.PI/360))*180/Math.PI*K; // Mercator, Punkte je Grad
const P0=[mx(-20),my(48)], OST=75; const pt=([l,b])=>[mx(l)-P0[0],my(b)-P0[1]].map(Math.round);
function rund(r,tol){const o=[];let v;for(const p of r){const q=pt(p);if(!v||Math.hypot(q[0]-v[0],q[1]-v[1])>tol){o.push(q);v=q;}}return o;}
const im=(r,a)=>r.some(([l,b])=>l>a[0]&&l<a[1]&&b>a[2]&&b<a[3]), poly=g=>g.type==='Polygon'?[g.coordinates]:g.coordinates, kappe=r=>r.map(([l,b])=>[Math.min(OST,l<-168.5?l+360:l),Math.min(80,b)]);
const land=[]; for(const f of t.feature(L,L.objects.land).features??[t.feature(L,L.objects.land)]) for(const p of poly(f.geometry)) for(const r of p) if(im(r,[-125,OST,-10,79])){const q=rund(kappe(r).filter(([l,b])=>b>-60),7);if(q.length>7)land.push(q);}
const l=(n,a)=>{const f=t.feature(C,C.objects.countries).features.find(f=>f.properties.name===n);if(!f)throw n;return poly(f.geometry).map(p=>p[0]).filter(r=>im(r,a)).map(r=>rund(kappe(r),6)).filter(r=>r.length>6)};
// Sowjetunion 1969 = die 15 späteren Nachfolgestaaten zusammen
const sowjet=['Russia','Ukraine','Belarus','Estonia','Latvia','Lithuania','Moldova','Georgia','Armenia','Azerbaijan','Kazakhstan','Uzbekistan','Turkmenistan','Kyrgyzstan','Tajikistan'].flatMap(n=>l(n,[19,OST+5,35,80]));
const flach=o=>o.map(r=>r.flat()), out={land:flach(land),usa:flach(l('United States of America',[-126,-66,24,50])),sowjet:flach(sowjet),orte:{moskau:pt([37.6,55.75]),washington:pt([-77.04,38.9])}};
fs.writeFileSync(process.argv[2],'// Umrisse aus Natural Earth (gemeinfrei) über world-atlas; Mercator, Nullpunkt 20° W / 48° N, 35,6 Punkte je Grad\nconst KARTE='+JSON.stringify(out)+';\n');
console.log(out.orte,land.length,out.usa.length,out.sowjet.length);
