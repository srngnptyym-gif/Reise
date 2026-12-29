// Kleine Vorlage: 5 Einstellungen, 11 Sekunden. Kopieren, umbenennen, eigene Szenen bauen.
// Alles haengt an den Wortzeiten: W(satz,wort) = Anfang, WE(satz,wort) = Ende (Zaehlung ab 0, -1 = letztes Wort)
import {THREE,V3,Q,M,G,mat,goldM,rbox,sph,clamp,lerp,ss,outBack,stamp,studio} from '../../src/core.js';
import {FE,BU,ZA,seat,armW,SHL,SHR,orb} from '../../src/cast.js';
import {tart,plate,candle,wallShadow,panelWall,stoneWall,arch,desk,palace,snow,note,cloth} from '../../src/sets2.js';
import {sky,rays} from '../../src/sets.js';
import {W,WE,TOT,say} from '../../src/tl.js';
import {shot,at,en,P,titles,sit,thud,shake,roomK,cellar,cellarL,spot,label,autoCaps,TR} from '../../src/helfer.js';
export {SHOTS,build} from '../../src/helfer.js';

// Untertitel: Schluesselwoerter gross und rot, Zahlwoerter als Ziffern
export const CAPS=autoCaps(['TÖRTCHEN.','NACHTS.','1916.','KLOPFT','STÖRT?','VERBOTEN.'],{'neunzehnhundertsechzehn.':'1916.'});
// zweiteilige Schilder oben:  P(einstellung, links, rechts)
export const PILLS=[P('palast','ST. PETERSBURG','WINTER 1916'),P('klopft','BESUCH','UNANGEMELDET'),P('amt','DAS AMT','HAT HUNGER')];
// Uebergaenge am Anfang einer Einstellung: whip (schneller Schwenk), flash (Blitz), fade (ueber Schwarz); alles andere ist harter Schnitt
export const CUTS=()=>[['whip',at('palast')],['fade',at('klopft')],['flash',at('amt')]];

// ---- 1  Einstieg: Hauptfigur sofort da, Titel oben (3 Sekunden lang)
shot('haken',()=>0,S=>{
  roomK(S);panelWall(S.scene,{split:380});desk(S.scene,Q(0,560,1).y,{z:1});
  const c=seat(S.scene,FE(),300,470,.95,-.8);                       // Figur an Bildpunkt x 300, y 470 (Hals), Groesse .95, Tiefe -.8
  const t0=G(plate(1.3),tart());S.scene.add(t0);
  const T=titles(S,[{s:'DER TÖRTCHEN-FÜRST',y:103,fit:420,size:1.3},{s:'NUR EINE VORLAGE',y:163,fit:330,size:1.2,color:TR}]);T.g.traverse(m=>{m.castShadow=false});
  return(t,l,k)=>{                                                  // t = Sekunde im Film, l = Sekunde in der Einstellung, k = 0 bis 1
    orb(S,{ax:lerp(-.12,.05,ss(0,1,k)),ay:.03,zoom:lerp(1,1.06,k)});sit(c,t);
    const p=Q(300,540-12*Math.sin(t*3),2.2);t0.position.copy(p);t0.rotation.y=t*.6;
    armW(c,'L',SHL,[-2.6,-2,1],p.clone().add(V3(-1.2,-.25,-.2)));armW(c,'R',SHR,[2.6,-2,1],p.clone().add(V3(1.2,-.25,-.2)));
    c.head.rotation.set(.06,.1*Math.sin(t*2),.04);c.setFace({lid:-.1,brow:.1,lift:.12,gy:-.3,mouth:'smile',mw:.45,blink:c.live(t,.5)})}});
// ---- 2  Ort und Zeit
shot('palast',()=>W(2,0)-.12,S=>{
  studio(S,{key:1.35,kc:'#b9c9ff',fill:.6,rim:1.2,env:.28,kp:[-8,12,16]});sky(S.scene,{hy:.6,top:'#070a26',mid:'#1b2660',hor:'#4a4f94',seed:12});
  const p=palace(S.scene);p.scale.setScalar(.78);p.position.set(0,Q(0,560,0).y,-3);const sn=snow(S.scene,420);
  return(t,l,k)=>{orb(S,{ax:lerp(-.14,.08,k),ay:.07,zoom:lerp(1.02,1.2,k)});sn.upd(t)}});
// ---- 3  Es kippt
shot('klopft',()=>W(3,0)-.1,S=>{
  cellarL(S);const o=cellar(S);const c=seat(S.scene,FE(),300,470,.95,-.4);cloth(S.scene,Q(0,560,1).y);
  return(t,l,k)=>{const h=W(3,2);orb(S,{ax:lerp(.12,-.06,k),ay:.03,zoom:lerp(1,1.12,k)});o.upd(t);sit(c,t);shake(S,t,h,.12);
    const e=ss(h,h+.12,t);c.setArm('L',SHL,[-2.5,-2,.7],[-1.6,-2.8,1.8]);c.setArm('R',SHR,[2.5,-2,.7],[1.6,-2.8,1.8]);
    c.head.rotation.set(0,.5*e,0);c.setFace({lid:lerp(-.1,-1.05,e),lift:.2*e,brow:.1,gx:.5*e,mouth:e>.5?'open':'smile',open:.4,mw:.3})}});
// ---- 4  Figur spricht: say(satz,t) bewegt den Mund nach der Lautstaerke
shot('wer',()=>W(4,0)-.08,S=>{
  studio(S,{key:2.4});const r=rays(S.scene,{c1:'#b8231a',c2:'#7c120e',cx:300,cy:400});const c=seat(S.scene,FE({long:1}),300,470,1.1,-.3);
  return(t,l,k)=>{const e=say(4,t);orb(S,{ax:lerp(-.08,.08,k),zoom:lerp(1.02,1.1,k)});r&&(r.rotation.z=t*.15);
    c.setArm('L',SHL,[-2.8,-1.5,.6],[-2.9,.3,1.1],{hr:[-.7,.2,.4]});c.setArm('R',SHR,[2.8,-1.5,.6],[2.9,.3,1.1],{hr:[-.7,-.2,-.4]});
    c.head.rotation.set(-.07*e,0,.04*Math.sin(t*9));c.setFace({lid:-.8,brow:-.4,thick:1.3,lift:.1+.12*e,mouth:'open',open:.1+.85*e,mw:.42})}});
// ---- 5  Stempel als Pointe
shot('amt',()=>W(5,0)-.08,S=>{
  roomK(S,{gc:'#23405a'});panelWall(S.scene,{split:380,c2:'#1f4a5c'});const c=seat(S.scene,ZA(),300,352,.8,-1.2);
  const n=note([['TÖRTCHEN',150,130],['ANTRAG NR. 1',250,70]],{w:6.4,h:3.9,head:'BESCHEID'});S.scene.add(n);const st=stamp('VERBOTEN',5.6);S.scene.add(st);const h=W(5,3)-.02;
  return(t,l,k)=>{orb(S,{ax:lerp(.1,-.05,k),ay:.02,zoom:lerp(1,1.08,k)});sit(c,t);n.position.copy(Q(300,lerp(760,456,outBack(l/.3)),2));n.rotation.z=-.03;
    const q=clamp((t-h)/.13);st.visible=t>h;st.scale.setScalar(lerp(1.8,1,q*q));st.position.copy(Q(300,503,2)).add(V3(0,0,lerp(2,.32,q*q)));st.rotation.z=.07;shake(S,t,h+.13,.16);
    c.setArm('L',SHL,[-2.7,-1.9,.8],[-3.1,-3,2.6]);c.setArm('R',SHR,[2.7,-1.9,.8],[3.1,-3,2.6]);c.setFace({lid:-.4,brow:-.35,thick:1.3,mouth:t>h?'smirk':'frown',blink:c.live(t,.2)});
    S.post.end=ss(TOT()-.3,TOT()-.04,t)}});                         // am Schluss nach Schwarz

// Titelbild (ohne Untertitel):  node werkzeuge/bild.js vorlage 1080 bilder/test titelbild
export const EXTRA={titelbild:S=>{studio(S,{key:2.2});stoneWall(S.scene);const c=seat(S.scene,FE({long:1}),300,650,1.3,-.6);const T=titles(S,[{s:'TÖRTCHEN',y:176,fit:400,size:1.6},{s:'FÜRST',y:290,fit:400,size:2,color:TR}]);S.hudk=.6;
  return t=>{orb(S,{ax:-.05,ay:.02});c.setArm('L',SHL,[-2.6,-2,1],[-1.5,-3,1.9]);c.setArm('R',SHR,[2.6,-2,1],[1.5,-3,1.9]);c.setFace({lid:-.15,brow:.15,lift:.14,mouth:'smile',mw:.5})}}};
