import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {TTFLoader} from 'three/examples/jsm/loaders/TTFLoader.js';
import {Font} from 'three/examples/jsm/loaders/FontLoader.js';
import {TextGeometry} from 'three/examples/jsm/geometries/TextGeometry.js';
export {THREE,RoundedBoxGeometry};
export const FOV=36, D=9.6/Math.tan(FOV/2*Math.PI/180);
export const V3=(x,y,z=0)=>new THREE.Vector3(x,y,z);
// Q: coordinates measured in the original (600 px wide basis) -> world position that projects there at depth z
export const us=(z=0)=>.018*(D-z)/D;
export const Q=(x,y,z=0)=>V3((x-300)*us(z),(533.33-y)*us(z),z);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,t)=>a+(b-a)*t;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const outBack=x=>{x=clamp(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const outCubic=x=>1-Math.pow(1-clamp(x),3);
export const pop=(t,t0,d=.28)=>t<t0?0:outBack((t-t0)/d);
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const C={navy:'#25346f',navyD:'#18214c',gold:'#d8a136',yellow:'#ffc82e',skin:'#f4c69c',nose:'#e39a6c',ink:'#0c0d1c',cream:'#f3e6c0',paper:'#faf4e2',red:'#a31c2b',white:'#fbfbff'};
let _tex={};
export function canvasTex(w,h,draw,key){ if(key&&_tex[key])return _tex[key];
  const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;if(key)_tex[key]=t;return t}
const nz=(()=>{const r=rng(7),g=new Float32Array(65536);for(let i=0;i<65536;i++)g[i]=r();return(x,y,p=256)=>{const xi=Math.floor(x),yi=Math.floor(y),f=x-xi,k=y-yi,u=f*f*(3-2*f),v=k*k*(3-2*k),m=(a,b)=>g[((b%p+p)%p%256)*256+((a%p+p)%p%256)];return lerp(lerp(m(xi,yi),m(xi+1,yi),u),lerp(m(xi,yi+1),m(xi+1,yi+1),u),v)}})();
export const noise=nz;
export const fbm=(x,y,o=4,p=256)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*nz(x,y,p);x*=2;y*=2;p*=2;a*=.5}return s};
export const woodTex=()=>canvasTex(512,512,(c,w,h)=>{const im=c.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const n=fbm(x/20,y/256*2,4),r=Math.sin((x/18+n*9))*.5+.5,f=nz(x/1.5,y/40);const v=175+55*n+18*r-26*f;const i=(y*w+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}c.putImageData(im,0,0)},'wood');
export const clothTex=()=>{const t=canvasTex(256,256,(c,w,h)=>{const im=c.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=128+46*Math.sin((x+y)*Math.PI/3)*Math.sin((x-y)*Math.PI/6)+40*(nz(x/2,y/2,128)-.5);const i=(y*w+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}c.putImageData(im,0,0)},'cloth');t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(5,5);return t};
const _m={};
export function mat(color,o={}){const k=color+JSON.stringify(o);if(_m[k])return _m[k];const {r=.55,m=0,e,ei=1,op,flat,side,cloth,vc}=o;
  const p={color,roughness:r,metalness:m};if(e){p.emissive=e;p.emissiveIntensity=ei}if(op!==undefined){p.transparent=true;p.opacity=op;p.depthWrite=false}if(flat)p.flatShading=true;if(side)p.side=THREE.DoubleSide;if(cloth){p.bumpMap=clothTex();p.bumpScale=.6;p.roughness=.88}if(vc)p.vertexColors=true;
  return _m[k]=new THREE.MeshStandardMaterial(p)}
export const goldM=()=>mat('#e0a93c',{m:.75,r:.32});
export const glow=(color,i=1,op)=>{const k='g'+color+i+op;if(_m[k])return _m[k];return _m[k]=new THREE.MeshBasicMaterial({color:new THREE.Color(color).multiplyScalar(i),transparent:op!==undefined,opacity:op??1,depthWrite:op===undefined})};
export const M=(g,m,p,o={})=>{const x=new THREE.Mesh(g,m);if(p)x.position.copy(p);x.castShadow=o.cast??true;x.receiveShadow=o.recv??true;if(o.rz)x.rotation.z=o.rz;if(o.rx)x.rotation.x=o.rx;if(o.ry)x.rotation.y=o.ry;if(o.s)x.scale.set(...(Array.isArray(o.s)?o.s:[o.s,o.s,o.s]));return x};
export const G=(...c)=>{const g=new THREE.Group();c.flat().forEach(x=>x&&g.add(x));return g};
export const rbox=(w,h,d,r=.08,s=3)=>new RoundedBoxGeometry(w,h,d,s,Math.min(r,w/2.3,h/2.3,d/2.3));
export const cyl=(a,b,h,s=40)=>new THREE.CylinderGeometry(a,b,h,s);
export const sph=(r,a=36,b=24)=>new THREE.SphereGeometry(r,a,b);
export const caps=(r,l)=>new THREE.CapsuleGeometry(r,l,8,20);
// tube through points with varying radius and round ends
export function tube(pts,rad,seg=28,ring=16){const cv=new THREE.CatmullRomCurve3(pts,false,'centripetal'),L=cv.getLength(),fr=cv.computeFrenetFrames(seg,false),pos=[],idx=[],uv=[];
  const R=t=>{const f=t*(rad.length-1),i=Math.min(rad.length-2,Math.floor(f));return lerp(rad[i],rad[i+1],ss(0,1,f-i))};
  const st=[];const n=5;for(let i=0;i<n;i++){const a=i/n*Math.PI/2;st.push([0,-Math.cos(a),Math.sin(a)])}for(let i=0;i<=seg;i++)st.push([i/seg,0,1]);for(let i=1;i<=n;i++){const a=i/n*Math.PI/2;st.push([1,Math.sin(a),Math.cos(a)])}
  st.forEach(([t,off,sc],k)=>{const c=cv.getPointAt(t),r=R(t),i=Math.round(t*seg),T=fr.tangents[i],N=fr.normals[i],B=fr.binormals[i];for(let j=0;j<=ring;j++){const a=j/ring*Math.PI*2,q=c.clone().addScaledVector(T,off*r).addScaledVector(N,Math.cos(a)*r*sc).addScaledVector(B,Math.sin(a)*r*sc);pos.push(q.x,q.y,q.z);uv.push(j/ring,t*L/3)}
    if(k)for(let j=0;j<ring;j++){const a=(k-1)*(ring+1)+j,b=a+ring+1;idx.push(a,a+1,b,b,a+1,b+1)}});
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();return g}
// loft of superellipse cross sections along y  st:[[y,rx,rz],...]
export function loft(st,p=2.4,seg=56,rows=36){const cy=new THREE.CatmullRomCurve3(st.map(s=>V3(s[0],s[1],s[2])),false,'centripetal'),pos=[],uv=[],idx=[];
  for(let i=0;i<=rows;i++){const q=cy.getPoint(i/rows);for(let j=0;j<=seg;j++){const a=j/seg*Math.PI*2,c=Math.cos(a),s=Math.sin(a),k=Math.pow(Math.abs(c)**p+Math.abs(s)**p,-1/p);pos.push(c*k*q.y,q.x,s*k*q.z);uv.push(j/seg*3,q.x/4)}}
  for(let i=0;i<rows;i++)for(let j=0;j<seg;j++){const a=i*(seg+1)+j,b=a+seg+1;idx.push(a,a+1,b,b,a+1,b+1)}
  const cap=(row,flip)=>{const q=cy.getPoint(row/rows),b=pos.length/3;pos.push(0,q.x,0);uv.push(0,0);for(let j=0;j<seg;j++){const a=row*(seg+1)+j;flip?idx.push(b,a+1,a):idx.push(b,a,a+1)}};
  const down=st[0][0]>st[st.length-1][0];cap(0,down);cap(rows,!down);
  if(!down)for(let i=0;i<idx.length;i+=3){const t=idx[i];idx[i]=idx[i+1];idx[i+1]=t}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();return g}
// ---------- 3D text
let font;export function initFont(buf){font=new Font(new TTFLoader().parse(buf))}
const _tg={};
function glyph(ch,size,depth,bev,off){const k=[ch,size,depth,bev,off].join();return _tg[k]||(_tg[k]=new TextGeometry(ch,{font,size,depth,curveSegments:6,bevelEnabled:true,bevelThickness:bev,bevelSize:off?bev*.6+off:bev*.22,bevelOffset:0,bevelSegments:3}))}
export function text3D(str,{size=1,depth=.25,color=C.white,outline=.085,track=.045,ei=.38,oc=C.ink}={}){if(color===C.yellow)color='#ffdc2e';const dif='#'+new THREE.Color(color).multiplyScalar(color==='#ffdc2e'?.22:.42).getHexString();ei=color==='#ffdc2e'?.72:.8;let dif2=dif;if(color==='#e01505'){color='#ff1c06';dif2='#4a0400';ei=.62}const g=new THREE.Group();g.letters=[];let x=0;const sc=size/font.data.resolution*1;
  for(const ch of str){const gl=font.data.glyphs[ch]||font.data.glyphs['?'];const w=gl.ha*sc;if(ch!==' '){const l=new THREE.Group();const f=M(glyph(ch,size,depth,size*.035,0),mat(dif2,{r:.6,e:color,ei}));f.position.set(-w/2,-size*.35,0);l.add(f);if(outline){const o=M(glyph(ch,size,depth*.35,size*.03,outline*size),mat(oc,{r:.7}));o.position.set(-w/2,-size*.35,-depth*.45);l.add(o)}l.position.x=x+w/2;l.userData.x=x+w/2;g.add(l);g.letters.push(l)}x+=w+track*size}
  const W=x-track*size;g.letters.forEach(l=>{l.position.x-=W/2});g.width=W;return g}
// ---------- canvas text for cards
export function ft(c,s,x,y,size,color,{w=900,track=0,al='center'}={}){c.font=`${w} ${size}px BC`;c.fillStyle=color;c.textBaseline='alphabetic';c.letterSpacing=track+'px';c.textAlign=al;c.fillText(s,x+(al==='center'?track/2:0),y)}
export function paperNoise(c,w,h,a=.05){const r=rng(3);for(let i=0;i<w*h/90;i++){c.fillStyle=`rgba(90,60,20,${r()*a})`;c.fillRect(r()*w,r()*h,1+r()*3,1+r()*2)}}
// thick card: w,h in world units, header + lines
export function card({w,h,head,hc=C.red,lines=[],bg=C.cream,hs=.2,ls=.13,lh=.16,y0,headH=.24,th=.09,ltrack=0}){const pw=1024,ph=Math.round(1024*h/w);
  const t=canvasTex(pw,ph,(c)=>{c.fillStyle=bg;c.fillRect(0,0,pw,ph);const H=ph*headH;if(head){c.fillStyle=hc;c.fillRect(0,0,pw,H);ft(c,head,pw/2,H*.5+pw*hs*.17,pw*hs*.5,'#fff',{w:800,track:pw*.012})}
    let y=(y0??(headH+.2))*ph;for(const l of lines){ft(c,l,pw/2,y+pw*ls*.35,pw*ls,'#231a2e',{track:ltrack});y+=pw*lh}paperNoise(c,pw,ph);const g=c.createLinearGradient(0,0,pw,ph);g.addColorStop(0,'rgba(255,255,255,.10)');g.addColorStop(1,'rgba(60,30,0,.12)');c.fillStyle=g;c.fillRect(0,0,pw,ph)});
  return slab(w,h,th,t,bg)}
export function slab(w,h,th,t,edge='#d9caa0'){const g=G(M(rbox(w+.14,h+.14,th,.05),mat(C.ink,{r:.7}),V3(0,0,-th*.5)));const f=M(new THREE.PlaneGeometry(w,h,1,1),new THREE.MeshStandardMaterial({map:t,roughness:.72,emissive:'#ffffff',emissiveMap:t,emissiveIntensity:.22}),V3(0,0,th*.02+.012),{cast:false});const e=M(rbox(w,h,th,.03),mat(edge,{r:.8}),V3(0,0,-th*.5+.01));g.add(e,f);g.face=f;return g}
export function stamp(txt,w){const pw=1024,ph=300;const t=canvasTex(pw,ph,(c)=>{c.fillStyle='#fdf0dc';c.beginPath();c.roundRect(6,6,pw-12,ph-12,26);c.fill();c.strokeStyle='#e2200e';c.lineWidth=17;c.beginPath();c.roundRect(14,14,pw-28,ph-28,24);c.stroke();c.lineWidth=5;c.beginPath();c.roundRect(37,37,pw-74,ph-74,10);c.stroke();c.font='900 215px BC';const m=c.measureText(txt).width;const s=Math.min(1.25,(pw-120)/m);c.save();c.translate(pw/2,ph/2+76);c.scale(s,1);ft(c,txt,0,0,215,'#e2200e');c.restore();
   const r=rng(11);c.globalCompositeOperation='source-atop';for(let i=0;i<900;i++){c.fillStyle=`rgba(253,240,220,${r()*.35})`;c.fillRect(r()*pw,r()*ph,r()*7,r()*3)}});
  const h=w*ph/pw;const g=G(M(rbox(w,h,.12,.06),mat('#e8c9b4',{r:.7}),V3(0,0,.06)));g.add(M(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:t,transparent:true,roughness:.6}),V3(0,0,.135),{cast:false}));return g}
export const ringMesh=(color,w=.05)=>{const m=M(new THREE.TorusGeometry(1,w,10,96),new THREE.MeshBasicMaterial({color,transparent:true,depthWrite:false}),null,{cast:false,recv:false});return m};
export function waves(color,n=3,rmax=7,speed=.55,op=.6,th=.035){const g=new THREE.Group();const rs=[];for(let i=0;i<n;i++){const r=ringMesh(new THREE.Color(color).multiplyScalar(1.3),th);rs.push(r);g.add(r)}g.upd=t=>rs.forEach((r,i)=>{const f=(t*speed+i/n)%1;const s=.2+f*rmax;r.geometry.dispose();r.geometry=new THREE.TorusGeometry(s,th*1.6*(1-.4*f),8,96);r.material.opacity=op*(1-f)*ss(0,.1,f)});return g}
// ---------- renderer & post
const _clamp=()=>{if(!THREE.ShaderChunk._c){THREE.ShaderChunk._c=1;THREE.ShaderChunk.opaque_fragment='outgoingLight=min(max(outgoingLight,vec3(0.)),vec3(2.6));\n'+THREE.ShaderChunk.opaque_fragment;}};export const clampLight=_clamp;
export function createEngine(W,H){const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;
  const env=new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;
  const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});rt.depthTexture=new THREE.DepthTexture(W,H,THREE.UnsignedIntType);
  const mk=(w,h,t=THREE.HalfFloatType)=>new THREE.WebGLRenderTarget(w|0,h|0,{type:t,depthBuffer:false});const ao=mk(W/2,H/2,THREE.UnsignedByteType),b1=mk(W/6,H/6),b2=mk(W/6,H/6);
  const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));q.frustumCulled=false;const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const SM=(u,f)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:V,depthTest:false,depthWrite:false,fragmentShader:'varying vec2 v;'+f});const u=x=>({value:x});
  const am=SM({d:u(rt.depthTexture),n:u(1),f:u(100),k:u(1),asp:u(W/H)},`uniform sampler2D d;uniform float n,f,k,asp;float L(vec2 u){float z=texture2D(d,u).r;return n*f/(f-z*(f-n));}void main(){float z=L(v);if(z>f*.6){gl_FragColor=vec4(1.);return;}float o=0.;float a=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283;for(int i=0;i<14;i++){float r=(float(i)+.5)/14.;vec2 q=vec2(cos(a)/asp,sin(a))*r*r*k/z;a+=2.4;float e1=z-L(v+q),e2=z-L(v-q);float e=e1+e2;float s=smoothstep(.015,.25,e)*smoothstep(2.4,.6,max(e1,e2));o+=s;}gl_FragColor=vec4(vec3(1.-o/14.),1.);}`);
  const bm=SM({t:u(rt.texture)},`uniform sampler2D t;void main(){vec3 c=texture2D(t,v).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(min(c,vec3(6.))*smoothstep(1.45,2.8,l),1.);}`);
  const bl=SM({t:u(null),d:u(new THREE.Vector2())},`uniform sampler2D t;uniform vec2 d;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-9;i<=9;i++){float g=exp(-float(i*i)/28.);c+=texture2D(t,v+d*float(i)).rgb*g;w+=g;}gl_FragColor=vec4(c/w,1.);}`);
  const cm=SM({t:u(rt.texture),a:u(ao.texture),b:u(b1.texture),px:u(new THREE.Vector2(1/W,1/H)),aoK:u(.8),bloom:u(.7),vig:u(.35),expo:u(1),flash:u(0),fade:u(0),whip:u(0),blur:u(0),tint:u(new THREE.Color(1,1,1)),seed:u(0),sat:u(1),red:u(0),spot:u(new THREE.Vector4(0,0,0,0))},`uniform sampler2D t,a,b;uniform vec2 px;uniform float aoK,bloom,vig,expo,flash,fade,whip,blur,seed,sat,red;uniform vec3 tint;uniform vec4 spot;
   vec3 nt(vec3 c){float x=min(c.r,min(c.g,c.b));float o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<.76)return c;float d=.24;float n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}
   vec3 S(vec2 u){vec2 m=abs(mod(u+1.,2.)-1.);float o=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)o+=texture2D(a,m+vec2(x,y)*px*2.).r;o=mix(1.,o/9.,aoK);return texture2D(t,m).rgb*mix(vec3(.55,.5,.6)*o,vec3(1.),o)+texture2D(b,m).rgb*bloom;}
   void main(){vec3 c;if(abs(blur)>.001){c=vec3(0.);for(int i=0;i<18;i++){float k=(float(i)+fract(sin(dot(gl_FragCoord.xy,vec2(12.9,78.2)))*437.5))/18.-.5;c+=S(v+vec2(whip+k*blur,0.));}c/=18.;}else c=S(v+vec2(whip,0.));
   vec2 q=(v-.5)*vec2(.95,1.05);c*=1.-vig*smoothstep(.12,.62,dot(q,q)*2.);c=nt(c*expo);if(sat<.999){float l=dot(c,vec3(.3,.56,.14));float rk=red*smoothstep(.25,.55,(c.r-max(c.g,c.b)*1.9)/(c.r+.02));c=mix(vec3(l),c,max(sat,rk));}c*=tint;c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));c=mix(c,vec3(1.),flash);c*=1.-fade;c+=(fract(sin(dot(gl_FragCoord.xy+seed,vec2(12.9898,78.233)))*43758.5453)-.5)/110.;gl_FragColor=vec4(c,1.);}`);
  const pass=(m,t)=>{q.material=m;r.setRenderTarget(t);r.render(q,oc)};
  return{r,env,render(scene,cam,p){r.setRenderTarget(rt);r.render(scene,cam);const U=cm.uniforms;if((p.aoK??.8)>0){am.uniforms.n.value=cam.near;am.uniforms.f.value=cam.far;am.uniforms.k.value=(p.aoR??1.1)*1.54;pass(am,ao)}
    pass(bm,b1);for(const s of[1,2.4]){bl.uniforms.t.value=b1.texture;bl.uniforms.d.value.set(s*6/W,0);pass(bl,b2);bl.uniforms.t.value=b2.texture;bl.uniforms.d.value.set(0,s*6/H);pass(bl,b1)}
    for(const k of['aoK','bloom','vig','expo','flash','fade','whip','blur'])U[k].value=p[k]??({aoK:.8,bloom:.55,vig:.45,expo:1}[k]??0);U.tint.value.set(p.tint??'#fff');U.seed.value=(p.seed??0)%97;U.sat.value=p.sat??1;U.red.value=p.red??0;pass(cm,null)}}}
export function studio(S,{key=2.6,kc='#fff1dc',fill=.9,fc='#8fa6ff',gc='#5a3a28',rim=1.6,rc='#9db8ff',kp=[-7,11,15],env=.35}={}){const s=S.scene;const k=new THREE.DirectionalLight(kc,key);k.position.set(...kp);k.target.position.set(0,-1,0);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-9,right:9,top:13,bottom:-12,near:1,far:60});k.shadow.radius=5;k.shadow.bias=-.0006;k.shadow.normalBias=.03;s.add(k,k.target);const h=new THREE.HemisphereLight(fc,gc,fill);s.add(h);const r=new THREE.DirectionalLight(rc,rim);r.position.set(9,8,-9);s.add(r);s.environmentIntensity=env;return S.L={k,h,r}}
