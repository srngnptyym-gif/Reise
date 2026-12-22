// Erzeugt js/karte.js: npm i world-atlas@2 topojson-client@3, dann node karte.js <ziel.js>
const t=require('topojson-client'),fs=require('fs'),L=require('world-atlas/land-50m.json'),C=require('world-atlas/countries-50m.json');
const K=35.6, mx=l=>(l+0)*K, my=b=>-Math.log(Math.tan(Math.PI/4+b*Math.PI/360))*180/Math.PI*K; // Mercator, Punkte je Grad
const P0=[mx(9.4),my(48.5)];
const pt=([l,b])=>[mx(l)-P0[0],my(b)-P0[1]];
function rund(r,tol){const o=[];let v;for(const p of r){const q=pt(p);if(!v||Math.hypot(q[0]-v[0],q[1]-v[1])>tol){o.push(q.map(x=>Math.round(x)));v=q;}}return o;}
const im=(r,a)=>r.some(([l,b])=>l>a[0]&&l<a[1]&&b>a[2]&&b<a[3]);
const poly=g=>g.type==='Polygon'?[g.coordinates]:g.coordinates;
const land=[]; for(const f of t.feature(L,L.objects.land).features??[t.feature(L,L.objects.land)]) for(const p of poly(f.geometry)) for(const r of p) if(im(r,[-110,45,5,72])){const nah=im(r,[-14,32,33,64]);const ost=r.reduce((s,q)=>s+q[0],0)/r.length>0;const cl=r.map(([l,b])=>[Math.min(60,ost&&l<-25?l+360:l),Math.min(80,b)]).filter(([l,b])=>b>-60);const q=rund(cl,nah&&r.length<4000?2.2:3);if(q.length>5)land.push(q);}
const l=n=>{const f=t.feature(C,C.objects.countries).features.find(f=>f.properties.name===n);return poly(f.geometry).map(p=>p[0]).filter(r=>im(r,n==='France'?[-5.5,10,41,52]:n==='Austria'?[9,18,46,50]:[-126,-66,24,50])).map(r=>rund(r,2)).filter(r=>r.length>8)};
const out={land,frankreich:l('France'),oesterreich:l('Austria'),usa:l('United States of America'),orte:{paris:pt([2.35,48.86]).map(Math.round),wien:pt([16.37,48.21]).map(Math.round),newyork:pt([-74,40.71]).map(Math.round)}};
const flach=o=>Array.isArray(o)&&Array.isArray(o[0])?o.map(r=>r.flat()):o; for(const k of['land','frankreich','oesterreich','usa'])out[k]=flach(out[k]);
fs.writeFileSync(process.argv[2],'// Umrisse aus Natural Earth (gemeinfrei) über world-atlas; Mercator, Nullpunkt 9,4° O / 48,5° N, 35,6 Punkte je Grad\nconst KARTE='+JSON.stringify(out)+';\n');
console.log(out.orte,land.length,out.frankreich.length,out.oesterreich.length,out.usa.length);
