import {clamp,lerp,outBack} from './core.js';
import {W,WE,TOT,X} from './tl.js';
import * as FILM from 'FILM';
const opt=(n,d)=>FILM[n]??d;   // CAPS, PILLS und CUTS darf ein Film weglassen
const PILLS=opt('PILLS',[]),CUTS=opt('CUTS',()=>[]),SCHILD_Y=opt('SCHILD_Y',192);   // Hoehe der Schilder oben (1080er-Mass). Neue Filme: 330, darueber liegt die Leiste der App
const RED='#ff3a26',INK='#0c0a14';
// TITEL fuer Kino-Filme (wird scharf ueber das Bild gemalt): {von,bis,zeilen:[{s,y,g,c}]}  y = Grundlinie, g = Schriftgroesse im 1080er-Mass
const TITEL=opt('TITEL',null);
let caps=null;
export function prepCaps(){const c0=opt('CAPS',[]),CAPS=typeof c0==='function'?c0():c0;const L=CAPS.map(c=>{const[l,...rows]=c;const ws=rows.flat();return{l,rows,a:W(l,ws[0][0]),b:WE(l,ws[ws.length-1][0]),lastOfLine:ws[ws.length-1][0]===X.tl.lines[l].w.length-1}});L.forEach((c,i)=>{const n=L[i+1];c.end=n?Math.min(n.a-.02,c.b+.55):Math.min(TOT()-opt('SCHLUSS',.55),c.b+.75)});caps=L}
export function titelMalen(c,T,t,k){if(t>=T.von&&t<T.bis){const a=clamp((T.bis-t)/.12);c.save();c.globalAlpha=a;c.textAlign='left';c.textBaseline='alphabetic';c.lineJoin='round';for(const z of T.zeilen){c.font=`900 ${z.g}px BC`;c.letterSpacing='2px';const w=c.measureText(z.s).width,sc=Math.min(1,800/w);for(const pass of[0,1]){let x=540-w*sc/2;[...z.s].forEach((b,i)=>{const m=c.measureText(b).width,f=outBack(clamp((t-T.von-i*.014)/.22));if(f>.01){c.save();c.translate(x+m*sc/2,z.y-z.g*.35);c.scale(sc*f,sc*f);if(pass===0){c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=22;c.shadowOffsetY=8*k;c.lineWidth=z.g*.22;c.strokeStyle=INK;c.strokeText(b,-m/2,z.g*.35)}else{c.fillStyle=z.c||'#fff';c.fillText(b,-m/2,z.g*.35)}c.restore()}x+=m*sc})}}c.restore()}}
const SZ=92,KZ=138;
export function drawOverlay(c,Wd,H,t,o={}){const k=Wd/1080;c.save();c.scale(k,k);
  if(TITEL)titelMalen(c,TITEL,t,k);
  for(const p of PILLS){const a=p[0](),b=p[1]();if(t<a||t>=b)continue;const cl=(typeof p[4]==='function'?p[4](t):p[4])||'#e9b949',l=typeof p[2]==='function'?p[2](t):p[2],r=typeof p[3]==='function'?p[3](t):p[3];const f=clamp((t-a)/.2)*clamp((b-t)/.1);c.save();c.globalAlpha=f;c.translate(540,SCHILD_Y-(1-outBack(clamp((t-a)/.22)))*34);c.font='800 47px BC';c.letterSpacing='.5px';let wl=c.measureText(l).width,wr=c.measureText(r).width;const h=80,pd=26;const tw=wl+wr+pd*4;const sc=Math.min(1,740/tw);c.scale(sc,sc);const x0=-tw/2;c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=18;c.shadowOffsetY=7;c.fillStyle='#0e0f1d';c.beginPath();c.roundRect(x0,-h/2,tw,h,14);c.fill();c.shadowColor='transparent';c.save();c.beginPath();c.roundRect(x0,-h/2,tw,h,14);c.clip();c.fillStyle=cl;c.fillRect(x0,-h/2,wl+pd*2,h);c.restore();c.lineWidth=4;c.strokeStyle=cl;c.beginPath();c.roundRect(x0,-h/2,tw,h,14);c.stroke();c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle=cl===RED?'#fff':'#14121c';c.fillText(l,x0+pd,17);c.fillStyle='#f7f5fb';c.fillText(r,x0+wl+pd*3,17);c.restore()}
  for(const p of caps)if(t>=p.a-.03&&t<p.end){c.save();c.textAlign='left';c.textBaseline='alphabetic';c.lineJoin='round';
    const R=p.rows.map(r=>{let w=0;const it=r.map(q=>{const s=q[2]?KZ:SZ;c.font=`900 ${s}px BC`;c.letterSpacing='1px';const m=c.measureText(q[1]).width;const o={x:w,m,s,q};w+=m+s*.25;return o});const last=it[it.length-1];w-=last.s*.25;return{it,w,s:Math.max(...it.map(i=>i.s))}});
    const gap=22;const hs=R.map(r=>r.s*.74);const tot=hs.reduce((a,b)=>a+b,0)+gap*(R.length-1);let y=1206-tot/2;
    const draw=(pass)=>{let yy=y;R.forEach((r,i)=>{const sc=Math.min(1,745/r.w);const base=yy+hs[i];r.it.forEach(({x,m,s,q})=>{const at=W(p.l,q[0]);if(t<at-.03)return;const f=clamp((t-at+.03)/.09);c.save();c.globalAlpha=f;c.translate(540-r.w*sc/2+x*sc,base);c.scale(sc,sc);c.font=`900 ${s}px BC`;c.letterSpacing='1px';if(pass===0){c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=20;c.shadowOffsetY=8*k;c.lineWidth=s*.23;c.strokeStyle=INK;c.strokeText(q[1],0,0)}else{c.fillStyle=q[2]?RED:'#fff';c.fillText(q[1],0,0)}c.restore()});yy+=hs[i]+gap})};draw(0);draw(1);c.restore()}
  c.restore()}
export function transition(t,p){p.whip=0;p.blur=0;p.flash=p.flash||0;p.fade=p.fade||0;for(const[k,T]of CUTS()){const d=t-T;if(k==='whip'){if(d>-.15&&d<0){const f=(d+.15)/.15;p.whip=f*f*.8;p.blur=.1+f*.65}else if(d>=0&&d<.2){const f=1-d/.2;p.whip=-f*f*f*.65;p.blur=f*f*.7}}
  if(k==='flash'&&d>=0&&d<.18)p.flash=Math.max(p.flash,.7*(1-d/.18)**1.5);
  if(k==='dissolve'){if(d>-.12&&d<0)p.blur=(d+.12);if(d>=0&&d<.12)p.blur=.12-d}
  if(k==='fade'){if(d>-.12&&d<0)p.fade=Math.max(p.fade,(d+.12)/.12);if(d>=0&&d<.2)p.fade=Math.max(p.fade,1-d/.2)}}}
