// Fehlalarm 1983: Stanislaw Petrow. Erster Film im Kino-Look, mit dem Schattenmann als Erkennungszeichen
import {THREE,V3,Q,us,D,M,G,rbox,cyl,sph,caps,tube,loft,clamp,lerp,ss,outBack,outCubic,pop,rng,canvasTex,noise,fbm,ft} from '../../src/core.js';
import {seat,orb} from '../../src/cast.js';
import {kinolicht,punkt,strahl,staub,nebel,regen,stoff,glatt,gold2,leuchtet,km} from '../../src/kino.js';
import {mensch,kopf,hand,POSE,misch,schirmmuetze,kopfhoerer,amOhr} from '../../src/kinoleute.js';
import {schattenmann,lichtAus,augenAuf,AUS} from '../../src/schattenmann.js';
import {beton,lack,telefon,hoerer,mikro,teeglas,stift,formular,stempelAbdruck,stempelHolz,pult,roehre,schirmBild,kartenBild,karteXY,leuchtTafel,alarmlampe,haengelampe,stuhl,hebelschalter,spirale} from '../../src/kinodinge.js';
import {W,WE,TOT} from '../../src/tl.js';
import {shot,at,en,P,titles,thud,shake,autoCaps,TR} from '../../src/helfer.js';
export {SHOTS,build} from '../../src/helfer.js';
export const KINO=1,SCHILD_Y=330;
export const TITEL={von:.34,get bis(){return Math.min(3.1,TOT()-AUS-.03)},zeilen:[{s:'ATOMALARM 1983',y:392,g:122},{s:'WAHRE GESCHICHTE',y:478,g:80,c:'#ff3a26'}]};

// ---------- Figuren
const PE=(o={})=>mensch({haar:'scheitel',haarC:'#2c1e18',stoppel:.7,muede:.8,alter:.42,haut:'#dca27a',iris:'#5f8ea6',saat:1,...o});
const GEN=(o={})=>mensch({haar:'licht',haarC:'#a3a3ac',brauC:'#4a4246',brauD:1.8,alter:1,dick:.75,rot:.95,hatM:schirmmuetze(),orden:8,sterne:3,breit:1.14,nasB:1.25,nase:1.1,iris:'#6f6a58',saat:3,...o});
const TECH=(i,o={})=>mensch({kleid:'hemd',farbe:['#7d8468','#6f7a80','#85806a','#727a66'][i%4],haar:['kurz','scheitel','licht','kurz'][i%4],haarC:['#3a2a20','#8a5a30','#5a5046','#1f1a1c'][i%4],haut:['#dba57e','#e3b08a','#d39a72','#dca67e'][i%4],alter:.2+.15*(i%4),saat:i+5,iris:'#6a7f5f',...(i%2?{brille:1}:{}),...o});
// ---------- Raum: Leitstelle im Bunker
const zentrale=(S,{tafel=0,karte=1,pulte=1,lampe=1,y0=-9}={})=>{const o={};const g=new THREE.Group();S.scene.add(g);g.add(M(new THREE.PlaneGeometry(70,46),beton('#4d5560',{rx:3,ry:2}),V3(0,8,-26),{cast:false}));g.add(M(new THREE.PlaneGeometry(70,60),beton('#3a4048',{rx:4,ry:4}),V3(0,y0-3,-6),{rx:-Math.PI/2,cast:false}));
  if(karte){const k=new THREE.MeshBasicMaterial({map:kartenBild(),color:new THREE.Color('#ffffff').multiplyScalar(1.0)});o.karte=M(new THREE.PlaneGeometry(27,14.5),k,V3(0,1.2,-25.3),{cast:false});g.add(M(rbox(28,15.5,.6,.2),lack('#20262a',.6),V3(0,1.2,-25.8)),o.karte)}
  if(tafel){o.tafel=leuchtTafel('CTAPT',13,4.0);o.tafel.position.set(0,14.2,-24.8);g.add(o.tafel)}
  for(const x of[-13,13])g.add(M(cyl(.7,.7,60,20),lack('#39424a',.6),V3(x*1.05,12,-23),{rz:Math.PI/2*0}));for(const y of[19,20.4])g.add(M(cyl(.45,.45,60,18),lack('#4a3a34',.6),V3(0,y,-22),{rz:Math.PI/2}));
  if(pulte){o.p=[];[[-6.5,-15,1],[6.5,-15,2],[0,-20,3]].forEach(([x,z,s])=>{const p=pult(9.5,{seed:s,schirme:3});p.position.set(x,y0+1.6,z);p.rotation.y=Math.PI;g.add(p);o.p.push(p)})}
  if(lampe){o.al=alarmlampe(S);o.al.position.copy(Q(92,300,-6));S.scene.add(o.al)}
  return o};
// Tisch vorn mit Telefon, Mikrofon, Protokoll
const tischplatte=(S,y,z=2.6,d=6.4)=>{const g=new THREE.Group();g.add(M(rbox(26,.4,d,.12),stoff('#27453a',{art:'wolle',rep:9,rim:.4}),V3(0,-.2,0)),M(rbox(26,.7,.5,.12),lack('#4b2a19',.35),V3(0,-.32,d/2)),M(rbox(26,8,.4,.1),lack('#34200f',.5),V3(0,-4.4,d/2-.2)));g.position.set(0,y,z);S.scene.add(g);return g};
const protokoll=(o={})=>formular('PROTOKOLL',[['DATUM',330,54],['26.09.1983',330,74,'left','#1d2f7a',360],['BESONDERE VORKOMMNISSE',470,60],['UNTERSCHRIFT',1180,54]],[[90,910,590],[90,910,690],[90,910,790],[90,910,890],[90,910,990],[430,910,1190]],{key:'prot',...o});
const szAlarm=S=>{const L=kinolicht(S,{key:3.5,kc:'#ffdcb4',seite:-1,hoch:4,vorn:10,fill:.55,fc:'#4a6a9c',rand:2.8,rc:'#ff2a18',env:.1,rand2:.5,rc2:'#2fd0c0'});const o=zentrale(S);const c=seat(S.scene,PE(),300,652,1.66,0);const yt=Q(0,838,2.6).y;tischplatte(S,yt);
  const tf=telefon();tf.position.copy(Q(128,838,3.0));tf.position.y=yt;tf.scale.setScalar(1.15);tf.rotation.y=.5;const h=hoerer();h.position.set(0,1.50,-.05);h.rotation.set(-Math.PI/2,0,Math.PI/2);tf.add(h);S.scene.add(tf);const mk=mikro();mk.position.copy(Q(455,795,3.2));mk.rotation.z=-.12;S.scene.add(mk);const pr=protokoll({w:3.4,h:4.5});pr.position.set(.3,yt+.06,3.5);pr.rotation.set(-Math.PI/2+.02,0,.12);S.scene.add(pr);
  const st=staub(S,70,{c:'#ffc9b0'}),nb=nebel(S,{n:5,y:-7,c:'#8a4a48',i:.16,z0:-16,z1:-3,b:30});
  return{o,c,L,upd:t=>{const r=o.al.upd(t);L.rand(.35+1.5*r);o.tafel&&o.tafel.st(.25+.75*(Math.sin(t*9)>-.2?1:0));st.upd(t);nb.upd(t);return r}}};
// Haende auf den Tisch legen: Punkt im Bild (600er-Mass) und Tiefe
const aufTisch=(c,seite,x,y,z,o={})=>c.arm(seite,Q(x,y,z),{welt:1,pose:'flach',finger:[seite==='L'?.25:-.25,-.05,1],flaeche:[0,-1,0],...o});
// Hoerer oder Mikrofon in die Hand geben (Teil haengt an der Hand)
const halte=(c,seite,ding,{p=[0,.62,.30],r=[0,0,Math.PI/2],s=1}={})=>{const h=c.arms[seite].h;if(ding.parent!==h){h.add(ding);ding.position.set(...p);ding.rotation.set(...r);ding.scale.setScalar(s)}};
const szBeide=S=>{      // Telefon in der einen, Mikrofon in der anderen Hand
  const L=kinolicht(S,{key:3.7,kc:'#ffdcb4',seite:-1,hoch:5,vorn:9,fill:.45,fc:'#4a6a9c',rand:3.0,rc:'#ff2a18',env:.1,rand2:.6,rc2:'#2fd0c0'});const o=zentrale(S);const c=seat(S.scene,PE(),300,640,1.75,0);const yt=Q(0,905,2.6).y;tischplatte(S,yt);const st=staub(S,70,{c:'#ffc9b0'}),nb=nebel(S,{n:5,y:-7,c:'#8a4a48',i:.16,z0:-16,z1:-3,b:30});const h=hoerer(),m=mikro();
  return{o,c,L,h,m,upd:t=>{const r=o.al.upd(t);L.rand(.45+1.3*r);o.tafel&&o.tafel.st(.25+.75*(Math.sin(t*9)>-.2?1:0));st.upd(t);nb.upd(t)},griff:()=>{amOhr(c,'L',h);c.arm('R',[1.35,-1.55,2.6],{pose:'faust',finger:[-.85,.35,.35],flaeche:[-.2,-.5,-.8],pol:[1,-.8,0]});halte(c,'R',m,{p:[-.50,.72,.28],r:[0,0,Math.PI/2],s:.95})}}};
const szVerhoer=S=>{const L=kinolicht(S,{key:3.0,kc:'#ffdfb8',seite:-1,hoch:8,vorn:9,fill:.30,fc:'#39598c',rand:2.6,rc:'#38b6ff',env:.06,rand2:.7,rc2:'#ff8a3a'});S.scene.add(M(new THREE.PlaneGeometry(60,44),beton('#3f4a52',{rx:2,ry:1.6}),V3(0,4,-13),{cast:false}));const lp=haengelampe(S,Q(300,70,-2.2),{i:420,r1:7.6,nebel:.15,L:16});
  const yt=Q(0,800,2.4).y;tischplatte(S,yt,2.2,7);const c=seat(S.scene,GEN(),300,625,1.62,-1.2);const p=protokoll();S.scene.add(p);const st=staub(S,90,{k:[-5,5,-6,6,-4,5]});return{c,L,lp,p,yt,upd:t=>{lp.upd(t);st.upd(t)}}};
export const EXTRA={
 alarm:S=>{const z=szAlarm(S);return()=>{const t=.32;z.upd(t);orb(S,{ax:.12,ay:.02,zoom:1.05});z.c.head.rotation.set(-.05,.25,.05);z.c.setFace({lid:-.95,lift:.12,brow:.2,mouth:'open',open:.45,mw:.32,gx:.4,gy:.3});aufTisch(z.c,'L',215,838,3.6);aufTisch(z.c,'R',395,828,3.4,{pose:'gespreizt'});S.post.fokus=V3(0,0,2);S.post.dof=.42}},
 beide:S=>{const z=szBeide(S);return()=>{const t=.4;z.upd(t);orb(S,{ax:-.08,ay:.0,zoom:1.06});z.c.head.rotation.set(.02,-.12,-.06);z.c.setFace({lid:-.55,brow:.12,mouth:'open',open:.3,mw:.34,gx:.1});z.griff();S.post.fokus=V3(0,0,2.4);S.post.dof=.42}},
 verhoer:S=>{const z=szVerhoer(S);return()=>{z.upd(1);orb(S,{ax:.06});z.p.position.copy(Q(318,742,3.0));z.p.rotation.set(-.12,.10,.05);z.p.scale.setScalar(.92);z.c.setFace({lid:-.25,brow:-.28,mouth:'frown',tilt:-.08,gy:-.1});z.c.arm('L',Q(172,835,2.6),{welt:1,pose:'greift',finger:[.5,.6,.4],flaeche:[1,.2,.2]});z.c.arm('R',Q(462,830,2.6),{welt:1,pose:'greift',finger:[-.5,.6,.4],flaeche:[-1,.2,.2]});S.post.fokus=V3(0,0,1.6);S.post.dof=.7}},
};
shot('auf',()=>0,augenAuf);
// 1  Licht an, Sirene, Teeglas kippt, Petrow faehrt hoch
shot('alarm',()=>.30,S=>{const z=szAlarm(S),{c}=z,gl=teeglas(),yt=Q(0,838,2.6).y;gl.scale.setScalar(1.05);S.scene.add(gl);const pf=M(new THREE.CircleGeometry(1,40),glatt('#6b2c08',{r:.05}),null,{rx:-Math.PI/2,cast:false});S.scene.add(pf);
  return(t,l,k)=>{z.upd(t);const j=outBack(l/.26),f=ss(.10,.42,l),w=Math.exp(-l*3)*Math.sin(l*40);orb(S,{ax:lerp(-.10,.10,k),ay:.02,zoom:lerp(1.0,1.10,outCubic(l/.9))+.02*k});shake(S,l,.0,.22);
    const G0=Q(405,838,4.0);gl.position.set(G0.x,yt+.05*Math.sin(f*Math.PI),G0.z);gl.rotation.set(0,.4,-1.50*f*f);pf.position.set(G0.x+1.3,yt+.03,G0.z+.1);pf.scale.set(.01+1.1*ss(.34,.8,l),.01+.75*ss(.34,.9,l),1);
    c.head.rotation.set(lerp(.55,-.06,j),lerp(-.1,.30,ss(.15,.5,l))-.25*ss(.95,1.2,l),.05);c.position.y=Q(0,652,0).y+.22*Math.sin(clamp(l/.35)*Math.PI);c.setFace({lid:lerp(0,-1.0,j),lift:.14*j,brow:.22*j,mouth:j>.5?'open':'flat',open:.42+.06*w,mw:.31,gx:lerp(0,.55,ss(.1,.4,l))-.8*ss(.95,1.2,l),gy:.35*j});
    const u=outCubic(l/.3);c.arm('L',Q(lerp(235,205,u),lerp(838,783,u),3.6),{welt:1,pose:misch('flach','gespreizt',u),finger:[.2,lerp(-.05,.55,u),1],flaeche:[0,-1,.3*u]});c.arm('R',Q(lerp(350,452,u),lerp(838,728,u),3.4),{welt:1,pose:misch('stift','gespreizt',u),finger:[.1,lerp(.1,.9,u),.7],flaeche:[-.2,-.6,.8*u]});S.post.fokus=V3(0,0,2);S.post.dof=.42;S.post.flash=.55*Math.exp(-l*16)}});
shot('aus',()=>TOT()-AUS,lichtAus);
