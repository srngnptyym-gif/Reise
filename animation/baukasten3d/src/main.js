import {THREE,FOV,createEngine,initFont,clamp,clampLight} from './core.js';
import {createKino} from './kino.js';
import * as FILM from 'FILM';
const {SHOTS,build}=FILM,opt=(n,d)=>FILM[n]??d;
import {drawOverlay,transition,prepCaps} from './overlay.js';
import {X} from './tl.js';
const envAt=t=>X.tl.env[clamp(Math.floor(t*30),0,X.tl.env.length-1)]||0;   // Lautstaerke der Stimme, 0 bis 1
let E,W,H,cur=null,out,ox;
window.init=async o=>{W=o.w;H=o.h;X.tl=o.tl;const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;for(const[w,f]of[[900,o.black],[800,o.xbold]]){const ff=new FontFace('BC',b(f),{weight:String(w)});await ff.load();document.fonts.add(ff)}initFont(b(o.black));E=(opt('KINO',0)?createKino:createEngine)(W,H);clampLight();out=document.createElement('canvas');out.width=W;out.height=H;ox=out.getContext('2d',{willReadFrequently:true});ox.imageSmoothingQuality='high';build();prepCaps();return SHOTS.map(s=>[s.n,s.a,s.b])};
function open(i){if(cur){cur.S.scene.traverse(o=>{o.geometry&&o.geometry.dispose()});(cur.S.free||[]).forEach(f=>f());cur.S.scene.environment=null}const scene=new THREE.Scene();scene.environment=E.env;scene.background=new THREE.Color('#05060f');const cam=new THREE.PerspectiveCamera(FOV,W/H,2,900);cam.layers.enable(1);const hud=new THREE.Group();scene.add(hud);const s=SHOTS[i];const S={scene,cam,post:{},env:envAt,eng:E,L:null,hud,a:s.a,b:s.b,d:s.b-s.a};const up=s.f(S);cur={i,S,up}}
window.frame=(t,q=.94)=>{if(typeof t==='string')return extra(t,q);let i=SHOTS.findIndex(s=>t>=s.a-1e-6&&t<s.b-1e-6);if(i<0)i=SHOTS.length-1;if(!cur||cur.i!==i)open(i);const S=cur.S;S.post={seed:Math.round(t*30)};cur.up(t,t-S.a,clamp((t-S.a)/S.d));if(S.hud.children.length){S.cam.updateMatrixWorld();S.hud.position.copy(S.cam.position);S.hud.quaternion.copy(S.cam.quaternion);const hk=S.hudk||1;S.hud.scale.setScalar(hk);S.hud.translateZ(-29.5452*hk)}transition(t,S.post);E.render(S.scene,S.cam,S.post);ox.drawImage(E.r.domElement,0,0);if(S.post.film){const f=Math.round(t*18);let r=(f*9301+49297)%233280/233280;ox.fillStyle='rgba(255,255,255,.25)';if(f%3===0)ox.fillRect(r*W,0,Math.max(1,W/700),H);ox.fillStyle=`rgba(0,0,0,${.05+.09*r})`;ox.fillRect(0,0,W,H);for(let k=0;k<4;k++){r=(r*7919+.137)%1;const y=((r*104729)%1)*H;ox.fillStyle=k%2?'rgba(0,0,0,.5)':'rgba(255,255,255,.5)';ox.beginPath();ox.ellipse(r*W,y,W/260*(1+r),W/420,r*3,0,7);ox.fill()}}if(S.post.dim){ox.fillStyle=`rgba(9,8,22,${S.post.dim})`;ox.fillRect(0,0,W,H)}if(!window.noText){ox.save();drawOverlay(ox,W,H,t);ox.restore()}if(S.post.end){ox.fillStyle=`rgba(0,0,0,${S.post.end})`;ox.fillRect(0,0,W,H)}return out.toDataURL('image/jpeg',q)};
window.__cur=()=>({S:cur.S,THREE});

// einzelnes Standbild ohne Untertitel, zum Beispiel das Titelbild: EXTRA.titelbild im Film
const extra=(n,q)=>{SHOTS.push({n,a:1e6,b:1e6+1,f:opt('EXTRA',{})[n]});window.noText=1;cur=null;const u=window.frame(1e6+.5,q);window.noText=0;SHOTS.pop();cur=null;return u};
