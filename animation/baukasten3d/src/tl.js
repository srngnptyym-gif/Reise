import {clamp} from './core.js';
export const X={tl:null};
export const W=(l,w=0)=>{const a=X.tl.lines[l].w;return a[w<0?a.length+w:w][1]}, WE=(l,w=-1)=>{const a=X.tl.lines[l].w;return a[w<0?a.length+w:w][2]};
export const TOT=()=>X.tl.total;
// how loud the prince is right now (drives his mouth)
export const say=(l,t)=>{const e=X.tl.env;const a=X.tl.lines[l].w;let on=0;for(const[,s,d]of a)if(t>=s-.02&&t<d+.03)on=Math.max(on,clamp((t-s+.02)/.05)*clamp((d+.03-t)/.05));if(!on)return 0;if(e&&e.length){const x=t*30,i=Math.floor(x),g=k=>e[clamp(k,0,e.length-1)]??0;return clamp((g(i-1)+2*g(i)+g(i+1))/4)}return on*(.45+.45*Math.sin(t*31)*Math.sin(t*17+1))};
