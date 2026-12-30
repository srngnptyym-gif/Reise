// Hilfen fuer jeden Film: Einstellungsliste, Titel, Namensschild, Licht, Wackeln, Statisten, Untertitel-Automatik
import {THREE,V3,Q,us,D,M,G,mat,goldM,glow,sph,cyl,caps,rbox,tube,loft,C,clamp,lerp,ss,outBack,outCubic,pop,rng,canvasTex,noise,ft,text3D,slab,stamp,studio,paperNoise} from './core.js';
import {FE,RA,IR,ZA,AN,RI,BU,ST,seat,armW,SHL,SHR,breathe,orb,makeHand} from './cast.js';
import {makeChar} from './chars.js';
import {sky,spark,rays} from './sets.js';
import {RED,tart,plate,stand,pistol,vial,samovar,candle,sconce,cloth,book,popcorn,kernel,wallShadow,panelWall,stoneWall,arch,witnessBox,flipSign,note,markX,snow,palace,lamp,curtain,seatBack,shelves,desk,phone,dot,soft,wood,inst} from './sets2.js';
import {W,WE,TOT,say} from './tl.js';
import {X as TLX} from './tl.js';
export const TR='#e01505';
export const SHOTS=[];const DEF=[];export const shot=(n,a,f)=>DEF.push([n,a,f]);
export function build(){SHOTS.length=0;const st=DEF.map(d=>d[1]());DEF.forEach(([n,,f],i)=>{const a=Math.ceil(st[i]*30-1e-6)/30,b=i+1<DEF.length?Math.ceil(st[i+1]*30-1e-6)/30:TOT();if(b<=a)throw new Error('shot '+n+' empty '+a+' '+b);SHOTS.push({n,a,b,f})})}
export const at=n=>SHOTS.find(s=>s.n===n).a,en=n=>SHOTS.find(s=>s.n===n).b;
export const P=(n,l,r,c,a=.06,b=0)=>[()=>at(n)+a,()=>en(n)-b,l,r,c];
// ---------- helpers
export const X=(...a)=>new THREE.Color(...a);
export const titles=(S,lines)=>{const g=new THREE.Group();S.hud.add(g);for(const l of lines){const t=text3D(l.s,l);const k=l.fit*.018/t.width;t.scale.setScalar(k);t.base=k;t.position.copy(Q(l.x??300,l.y,0));t.position.z=0;g.add(t);l.o=t}return{g,lines}};
export const inL=(o,t,t0,st=.02)=>o.letters.forEach((l,i)=>{const f=pop(t,t0+i*st,.24);l.scale.setScalar(Math.max(.0001,f))});
export const sit=(c,t,s=0)=>breathe(c,t,s);
export const thud=(t,t0,k=9)=>t>t0?Math.exp(-(t-t0)*k):0;
export const shake=(S,t,t0,a=.14)=>{const s=thud(t,t0);S.cam.position.y+=s*a*Math.sin(t*74);S.cam.position.x+=s*a*.5*Math.sin(t*59)};
export const wallPl=(S,m,z=-4)=>S.scene.add(M(new THREE.PlaneGeometry(40,40),m,V3(0,0,z),{cast:false}));
export const label=(S,a,b,{y=524,z=3.2,w=7.7,c='#251a4d'}={})=>{const g=new THREE.Group();const tx=canvasTex(1290,300,(x,Wd,H)=>{x.fillStyle=c;x.fillRect(0,0,Wd,H);const q=x.createLinearGradient(0,0,0,H);q.addColorStop(0,'rgba(255,255,255,.14)');q.addColorStop(1,'rgba(0,0,0,.2)');x.fillStyle=q;x.fillRect(0,0,Wd,H);ft(x,a,Wd/2,158,150,'#fff',{track:4});ft(x,b,Wd/2,258,80,'#f2c04c',{w:800,track:9})});const h=w*300/1290;g.add(M(rbox(w+.2,h+.2,.24,.06),goldM(),V3(0,0,-.14)),M(rbox(w,h,.24,.05),mat(c,{r:.4}),V3(0,0,-.04)),M(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:tx,roughness:.4,emissive:'#fff',emissiveMap:tx,emissiveIntensity:.2}),V3(0,0,.095),{cast:false}));S.scene.add(g);g.upd=(t,t0,x=300)=>{const f=outBack((t-t0)/.28);g.position.copy(Q(x,y,z)).add(V3((1-f)*-11,0,0));g.scale.setScalar(us(z)/.018);g.visible=t>t0};return g};
export const spot=(S,p,c='#ffe2b0',i=60,d=26)=>{const l=new THREE.PointLight(c,i,d,1.7);l.position.copy(p);S.scene.add(l);return l};
export const confetti=(S,n=60,cols=['#ffd23f','#f7f3e6','#46b98c','#5e8ff0'],seed=5)=>{const r=rng(seed),im=new THREE.InstancedMesh(new THREE.BoxGeometry(.26,.16,.02),new THREE.MeshStandardMaterial({roughness:.5}),n),d=new THREE.Object3D(),b=[];for(let i=0;i<n;i++){b.push([(r()-.5)*12,r(),(r()-.2)*7,r()*6,1+r()*2]);im.setColorAt(i,X(cols[(r()*cols.length)|0]))}im.frustumCulled=false;S.scene.add(im);im.upd=(t,l)=>{b.forEach((q,i)=>{d.position.set(q[0]+.5*Math.sin(t*2+q[3]),11.5+q[1]*9-l*(8+3*q[4])+l*l*1.5,q[2]);d.rotation.set(t*3*q[4]+q[3],t*2+q[3],t*q[4]);d.updateMatrix();im.setMatrixAt(i,d.matrix)});im.instanceMatrix.needsUpdate=true};return im};
export const roomK=(S,o={})=>studio(S,{key:2.1,fill:.75,rim:1.3,kc:'#ffe9cd',fc:'#ffe6d2',gc:'#6b4632',env:.32,...o});
export const cellarL=(S,o={})=>studio(S,{key:1.55,fill:.62,rim:1.2,kc:'#ffd9a4',fc:'#93a6ff',gc:'#2a2f56',rc:'#7ea0ff',env:.22,...o});
export const cellar=(S,{ar=1,sc=1,cy=0}={})=>{stoneWall(S.scene,{cy});const o={};if(ar)o.a=arch(S.scene,{x:0,y:Q(0,300,-3).y,R:5.0,z:-3.1,legs:10});if(sc){o.s=[];for(const x of[62,520]){const s=sconce();s.position.copy(Q(x,318,-3.2));s.scale.setScalar(1.15);S.scene.add(s);o.s.push(s)}o.l=[spot(S,Q(62,300,-1.4),'#ff9d45',34,14),spot(S,Q(520,300,-1.4),'#ff9d45',34,14)]}o.upd=t=>{if(sc){o.s.forEach(s=>s.upd(t));o.l.forEach((l,i)=>l.intensity=30+9*noise(t*6,i*5+1))}};return o};
export const extra=(i,o={})=>{const P=[{hair:'part',hairC:'#7a4a24',outfit:'suit',color:'#4d6b8a',lapel:'#3c5670',armD:'#42607e',tie:'#d9a441'},{hair:'wave',curls:1,noEars:1,hairC:'#c98d3c',outfit:'dress',color:'#3c7fb5',lash:1,lipC:'#b0566a',noseS:[.25,.36,.36],browT:[.03,.06,.02]},{hair:'bald',hairC:'#9b9ca6',moust:'bushy',moustC:'#9b9ca6',outfit:'suit',color:'#7a6248',lapel:'#665039',armD:'#6d563e',tie:'#3f5f5a'},{hair:'short',hairC:'#1f1a1e',outfit:'suit',color:'#5d7d5a',lapel:'#4b6749',armD:'#527050',tie:'#e4d3a0',glasses:'dark',skin:'#c98f63',noseC:'#b3774d',lidC:'#a9744d'},{hair:'wave',curls:1,noEars:1,hairC:'#3a2a30',outfit:'dress',color:'#c99a3a',lash:1,lipC:'#9c4a62',skin:'#e6b48c',noseS:[.25,.36,.36],browT:[.03,.06,.02]}];return makeChar({...P[i%P.length],...o})};
export const bow=(c,t)=>{const j=Math.sin(t*9)*.09;c.setArm('L',SHL,[-2.55,-2.15,1.0],[-.62+j,-.62,1.86],{hr:[-.5,.5,.5]});c.setArm('R',SHR,[2.55,-2.15,1.0],[.62+j,-.62,1.86],{hr:[-.5,-.5,-.5]});c.bow.rotation.z=j*1.1;c.bow.position.x=j*.3};

// Untertitel automatisch aus den Wortzeiten: autoCaps(['MÖRDER','1916.'],{'neunzehnhundertsechzehn.':'1916.'})
// Liste 1 = Schluesselwoerter (gross und rot, Schreibweise wie im Bild), Liste 2 = Zahlwoerter durch Ziffern ersetzen
export const autoCaps=(key=[],ers={},{maxZeile=15}={})=>()=>{const out=[];TLX.tl.lines.forEach((l,li)=>{let rows=[[]],len=0;const flush=()=>{rows=rows.filter(r=>r.length);if(rows.length)out.push([li,...rows]);rows=[[]];len=0};l.w.forEach(([w],i)=>{const s=(ers[w]??w).toUpperCase(),k=key.includes(s)?1:0,n=s.length*(k?1.5:1);const r=rows[rows.length-1];if(r.length&&(len+n>maxZeile||(k&&len>0))){if(rows.length===2)flush();else{rows.push([]);len=0}}rows[rows.length-1].push([i,s,k]);len+=n+1;if(/[.?!:]["“]?$/.test(w))flush()});flush()});return out};
