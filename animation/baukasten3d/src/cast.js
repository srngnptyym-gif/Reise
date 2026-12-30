import {THREE,V3,Q,us,D,M,G,mat,goldM,sph,cyl,caps,rbox,loft,tube,clamp,lerp,ss,C} from './core.js';
import {makeChar,makeHand} from './chars.js';
export {makeHand};
const mk=(b)=>o=>makeChar({...b,...o});
export const FE=mk({hair:'slick',hairC:'#1b151d',outfit:'tux',color:'#4b3488',lapel:'#2a1d52',armD:'#443080',bowC:'#fbf8ef',legs:'#17131f',blush:.35,lidC:'#e0a981',browT:[.05,.1,.03],noseS:[.31,.5,.44]});
export const RA=mk({hair:'center',hairC:'#2c1d18',long2:1,noEars:1,beard:1,beardC:'#35231c',beardL:2.3,outfit:'robe',color:'#26343f',dark:'#1a242d',cross:1,iris:'#7fc4f0',skin:'#ecc3a0',lidC:'#b98a72',blush:.3,browC:'#2c1d18',browT:[.1,.15,.09],armR:[.62,.66,.68,.7,.66]});
export const IR0=mk({hair:'wave',hairC:'#6d3a1f',curls:1,noEars:1,outfit:'dress',color:'#0e8263',trim:'#f3e8cf',skin:'#f8d3b4',lash:1,lipC:'#b34a63',blush:.6,lidC:'#c98f8a',browT:[.03,.065,.02],browC:'#5a2f1a',noseS:[.24,.34,.34],noseC:'#eeb08e',earr:1,armR:[.44,.46,.42,.37,.32]});
export const IR=o=>{const c=IR0(o);c.body.scale.set(.86,1,.92);c.hc.scale.set(.92,.95,.95);return c};
export const ZA=mk({hair:'short',hairC:'#6f4726',beard:1,beardC:'#7c5230',beardL:.55,outfit:'uniform',color:'#23606c',dark:'#173f49',epau:1,medals:1,blush:.5,browC:'#6f4726'});
export const AN=mk({wig:1,hair:null,hairC:'#8a7a62',outfit:'gown',color:'#23242f',dark:'#181922',glasses:'gold',noEars:1,blush:.4,browC:'#8a7a62',noseS:[.3,.62,.5],armR:[.62,.66,.68,.66,.55]});
export const RI=mk({wig:2,hair:null,hairC:'#d9d2c0',outfit:'gown',color:'#6a3690',dark:'#4c2569',noEars:1,blush:.8,browC:'#d9d2c0',browT:[.13,.18,.12],armR:[.62,.66,.68,.66,.55]});
export const BU=mk({hair:'bald',hairC:'#8d8f99',outfit:'suit',color:'#36483f',lapel:'#26342d',armD:'#2f4038',tie:'#1c2420',handC:'#f7f6f0',blush:.25,browC:'#8d8f99',noseS:[.32,.56,.46]});
export const ST0=mk({hair:'bald',hairC:'#3a2a22',moust:'bushy',moustC:'#3a2a22',outfit:'suit',color:'#dc9a34',lapel:'#b87a22',armD:'#cf8e2c',tie:'#22788a',glasses:'dark',blush:.9,browC:'#3a2a22',noseS:[.42,.42,.46]});
export const ST=o=>{const c=ST0(o);c.body.scale.set(1.18,1,1.15);c.hc.scale.set(1.1,.93,1.04);return c};
// Mannschaft aus dem Titanic-Film
export const FU=mk({phones:1,hair:'part',hairC:'#4b2919'}); // Funker mit Kopfhoerern
export const F2=mk({phones:1,hair:'fringe',hairC:'#d68628',outfit:'suit',color:'#5f8446',dark:'#40592f',lapel:'#6f9553',armD:'#4a6a37',blush:.7,lidC:'#dba47c'}); // zweiter Funker, orange Haare
export const RE=mk({hair:'slick',hairC:'#251c22',outfit:'tux',color:'#39324f',lapel:'#544d6b',armD:'#2d2740',moust:'handlebar',long:1,legs:'#1b1826',blush:.25}); // Reeder, Zwirbelbart, lang
export const KA=mk({hair:'crop',hairC:'#f1eff5',hat:'captain',beard:1,color:'#1c2549',dark:'#141a36',belt:1,long:1,legs:'#12172f',blush:.8,browC:'#e9e6ee'}); // Kapitaen, weisser Bart, lang
export const LA=mk({hair:'short',hairC:'#3a2620',hat:'cap',stubble:1,color:'#2c4080',blush:.5}); // Ausguck 1, Muetze
export const LB=mk({hair:'short',hairC:'#c46a24',hat:'cap',moust:'bushy',color:'#643c46',dark:'#4a2a34',armD:'#4e2f39',blush:.6}); // Ausguck 2, Schnurrbart
export const seat=(S,c,x,y,s=1,z=-1)=>{c.position.copy(Q(x,y,z));c.scale.setScalar(s*us(z)/.018);S.add(c);c.updateMatrixWorld(true);return c};
export const armW=(c,side,sh,el,w,o)=>{c.updateMatrixWorld(true);const p=c.worldToLocal(w.clone());c.setArm(side,sh,el,[p.x,p.y,p.z],o)};
export const SHL=[-1.25,-.85,0],SHR=[1.25,-.85,0];
export const breathe=(c,t,s=0)=>{c.head.position.y=.018*Math.sin(t*2.1+s)};
export const orb=(S,{ax=0,ay=0,zoom=1,roll=0,tx=0,ty=0}={})=>{const d=D/zoom;S.cam.position.set(tx+Math.sin(ax)*Math.cos(ay)*d,ty+Math.sin(ay)*d,Math.cos(ax)*Math.cos(ay)*d);S.cam.up.set(Math.sin(roll),Math.cos(roll),0);S.cam.lookAt(tx,ty,0)};
