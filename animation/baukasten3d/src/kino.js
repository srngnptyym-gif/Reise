// Kino-Look (seit 31.12.2026): dunkler Hintergrund, starkes Licht von einer Seite, farbige Lichtkante, Unschaerfe in der Tiefe, Nebel, Staub.
// Zuschaltbar je Film mit   export const KINO=1;   im film.js. Ohne diese Zeile laeuft alles wie vorher (createEngine in core.js), alte Filme bleiben gleich.
import {THREE,V3,Q,us,D,M,G,clamp,lerp,ss,rng,noise,fbm,canvasTex,rbox,cyl,sph,mat} from './core.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';

// ---------- Lichtkante: gilt fuer alle Stoffe aus km(). Farbe und Richtung (Welt) je Einstellung ueber kinolicht()
export const KANTE={rc1:{value:new THREE.Color(0,0,0)},rd1:{value:V3(1,.4,-.6)},rc2:{value:new THREE.Color(0,0,0)},rd2:{value:V3(-1,.2,-.6)},kd:{value:V3(-1,1,1)},kc:{value:new THREE.Color(1,1,1)},wt:{value:0}};
// Material mit Lichtkante. rim = Staerke, sss = Licht scheint an der Schattengrenze rot durch die Haut, jaw = {value} schiebt das Kinn nach unten, eigen = eigene Kantenfarben (Schattenmann)
export function km(p,{rim=1,sss=0,jaw,eigen,pow=2.6,wind=0}={}){const m=new THREE.MeshStandardMaterial(p),u={rk:{value:rim},sk:{value:sss},jw:jaw||{value:0},pw:{value:pow},wk:{value:wind}};m.userData.u=u;
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,eigen?{...KANTE,...eigen}:KANTE,u);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float jw,wk,wt;').replace('#include <begin_vertex>','#include <begin_vertex>\nif(jw>0.){float j_=smoothstep(-1.02,-1.5,transformed.y)*smoothstep(-.5,.5,transformed.z);transformed.y-=jw*j_;transformed.z-=jw*.35*j_;}if(wk>0.){float w_=smoothstep(-1.5,-8.,transformed.y)*wk;transformed.x+=w_*(sin(wt*3.1+transformed.y*.7)*.55+.7);transformed.z+=w_*sin(wt*4.3+transformed.y*.9+transformed.x*1.3)*.5;}');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 rc1,rd1,rc2,rd2,kd,kc;uniform float rk,sk,pw;').replace('#include <opaque_fragment>',`{vec3 V_=normalize(vViewPosition);float f_=pow(1.-clamp(dot(normal,V_),0.,1.),pw);vec3 a_=normalize((viewMatrix*vec4(rd1,0.)).xyz),b_=normalize((viewMatrix*vec4(rd2,0.)).xyz);
     outgoingLight+=rk*(rc1*f_*smoothstep(-.15,.75,dot(normal,a_))+rc2*f_*smoothstep(-.15,.75,dot(normal,b_)))*(.35+.65*diffuseColor.rgb/(max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b))+.05));
     if(sk>0.){float l_=dot(normal,normalize((viewMatrix*vec4(kd,0.)).xyz));outgoingLight+=sk*kc*diffuseColor.rgb*vec3(.42,.10,.05)*smoothstep(-.55,.05,l_)*(1.-smoothstep(.05,.5,l_));}}
     #include <opaque_fragment>`)};
  m.customProgramCacheKey=()=>'kino';return m}
const _c={};
export const zwi=(k,f)=>_c[k]||(_c[k]=f());

// ---------- Stoffe: gewebte Muster als Bild, damit man den Stoff aus der Naehe sieht
const web=(art)=>zwi('web'+art,()=>{const t=canvasTex(512,512,(c,w,h)=>{const im=c.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v;
  if(art==='koeper'){const s=((x+y)%8)/8;v=.62+.3*Math.sin(s*Math.PI)+.10*((y>>2)%2)}
  else if(art==='wolle'){v=.7+.42*(noise(x/3.2,y/3.2,160)-.5)+.34*(noise(x/1.3,y/1.3,256)-.5)+.05*Math.sin((x+y)*Math.PI/4)}
  else if(art==='leder'){v=.72+.5*(fbm(x/9,y/9,3,57)-.45)}
  else{v=.72+.16*Math.sin(x*Math.PI/4)*Math.cos(y*Math.PI/8)+.16*Math.cos(y*Math.PI/4)*Math.sin(x*Math.PI/8)+.14*(noise(x/2,y/2,256)-.5)}
  const i=(y*w+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=clamp(v)*255;im.data[i+3]=255}c.putImageData(im,0,0)});t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.NoColorSpace;return t});
export const stoff=(color,{art='koeper',rep=5,r=.9,rim=1,bump=1.1,side,m=0,vc}={})=>zwi(['st',color,art,rep,r,rim,bump,side,m,vc].join(),()=>{const t=web(art).clone();t.repeat.set(rep,rep);t.needsUpdate=true;const p={color:new THREE.Color(color).multiplyScalar(1.28),roughness:r,metalness:m,map:t,bumpMap:t,bumpScale:bump};if(side)p.side=THREE.DoubleSide;if(vc)p.vertexColors=true;return km(p,{rim})});
export const glatt=(color,{r=.5,m=0,rim=1,e,ei=1,side}={})=>zwi(['gl',color,r,m,rim,e,ei,side].join(),()=>{const p={color,roughness:r,metalness:m};if(e){p.emissive=e;p.emissiveIntensity=ei}if(side)p.side=THREE.DoubleSide;return km(p,{rim})});
export const gold2=()=>glatt('#d9a441',{r:.3,m:.8,rim:.6});
export const leuchtet=(color,i=1)=>zwi('le'+color+i,()=>new THREE.MeshBasicMaterial({color:new THREE.Color(color).multiplyScalar(i)}));

// ---------- Licht. seite: -1 Hauptlicht von links, 1 von rechts
export function kinolicht(S,{key=3.4,kc='#ffd9ae',seite=-1,hoch=7,vorn=8,fill=.26,fc='#5a78c8',gc='#1a1420',rand=2.2,rc='#37c8ff',rand2=0,rc2='#ff5a2a',env=.10,sch=1}={}){const s=S.scene;
  const k=new THREE.DirectionalLight(kc,key);k.position.set(seite*12,hoch,vorn);k.target.position.set(0,-1,0);k.castShadow=!!sch;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-11,right:11,top:13,bottom:-13,near:1,far:60});k.shadow.radius=4;k.shadow.bias=-.0006;k.shadow.normalBias=.035;s.add(k,k.target);
  const h=new THREE.HemisphereLight(fc,gc,fill);s.add(h);s.environmentIntensity=env;
  const r=new THREE.DirectionalLight(rc,rand*.55);r.position.set(-seite*10,5,-8);s.add(r);
  KANTE.rc1.value.set(rc).multiplyScalar(rand);KANTE.rd1.value.set(-seite*1,.35,-.45);KANTE.rc2.value.set(rc2).multiplyScalar(rand2);KANTE.rd2.value.set(seite*1,.2,-.7);KANTE.kd.value.set(seite*12,hoch,vorn);KANTE.kc.value.set(kc).multiplyScalar(key*.33);
  return S.L={k,h,r,rand:x=>{KANTE.rc1.value.set(rc).multiplyScalar(rand*x);r.intensity=rand*.55*x},rand2:x=>KANTE.rc2.value.set(rc2).multiplyScalar(rand2*x)}}
export const punkt=(S,p,c='#ff9d45',i=30,d=22,dec=1.7)=>{const l=new THREE.PointLight(c,i,d,dec);l.position.copy(p);S.scene.add(l);return l};

// ---------- Lichtkegel: sichtbarer Strahl von a nach b, mit ziehenden Schwaden darin
export function strahl(S,a,b,{r0=.35,r1=4.2,c='#ffe2b0',i=.5,licht=0,schatten=0,weich=1.6}={}){const L=a.distanceTo(b),g=new THREE.CylinderGeometry(r0,r1,L,56,24,true);g.translate(0,-L/2,0);
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{c:{value:new THREE.Color(c)},i:{value:i},t:{value:0},L:{value:L},w:{value:weich}},
   vertexShader:'varying vec3 n_,v_,p_;void main(){n_=normalize(normalMatrix*normal);vec4 q=modelViewMatrix*vec4(position,1.);v_=normalize(-q.xyz);p_=position;gl_Position=projectionMatrix*q;}',
   fragmentShader:`uniform vec3 c;uniform float i,t,L,w;varying vec3 n_,v_,p_;float h(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float n(vec3 x){vec3 p=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(p),h(p+vec3(1,0,0)),f.x),mix(h(p+vec3(0,1,0)),h(p+vec3(1,1,0)),f.x),f.y),mix(mix(h(p+vec3(0,0,1)),h(p+vec3(1,0,1)),f.x),mix(h(p+vec3(0,1,1)),h(p+vec3(1,1,1)),f.x),f.y),f.z);}
    void main(){float k=-p_.y/L;float e=pow(abs(dot(normalize(n_),v_)),w);float s=.45+.75*n(p_*vec3(.55,.35,.55)+vec3(t*.25,t*.16,0.))+.25*n(p_*1.7+vec3(-t*.3,t*.2,1.));float a=i*e*s*pow(1.-k,1.3)*smoothstep(0.,.03,k);gl_FragColor=vec4(c*a,1.);}`});
  const o=new THREE.Mesh(g,m);o.position.copy(a);o.quaternion.setFromUnitVectors(V3(0,-1,0),b.clone().sub(a).normalize());o.renderOrder=5;S.scene.add(o);
  if(licht){const l=new THREE.SpotLight(c,licht,L*3,Math.atan(r1/L)*1.05,.55,1.1);l.position.copy(a);l.target.position.copy(b);if(schatten){l.castShadow=true;l.shadow.mapSize.set(1024,1024);l.shadow.bias=-.0008;l.shadow.normalBias=.04;l.shadow.radius=4}S.scene.add(l,l.target);o.l=l}
  o.upd=t=>{m.uniforms.t.value=t};o.st=x=>{m.uniforms.i.value=i*x;if(o.l)o.l.intensity=licht*x};return o}
const flocke=()=>canvasTex(64,64,(c)=>{const g=c.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,64,64)},'flocke');
// Staub: schwebt im Kasten [x0,x1,y0,y1,z0,z1]
export function staub(S,n=90,{k=[-7,7,-9,9,-6,6],c='#ffe9c8',g=.075,i=.8,v=.25,seed=3}={}){const r=rng(seed),b=[],im=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:flocke(),color:new THREE.Color(c).multiplyScalar(.85),transparent:true,opacity:i,depthWrite:false,blending:THREE.AdditiveBlending}),n),d=new THREE.Object3D();for(let j=0;j<n;j++)b.push([lerp(k[0],k[1],r()),lerp(k[2],k[3],r()),lerp(k[4],k[5],r()),r()*6.28,.35+1.3*r()*r(),.5+r()]);im.frustumCulled=false;im.renderOrder=6;S.scene.add(im);const H=k[3]-k[2];
  im.upd=t=>{b.forEach((q,j)=>{const y=k[2]+(((q[1]-k[2]-t*v*q[5])%H)+H)%H;d.position.set(q[0]+.5*Math.sin(t*.5*q[5]+q[3]),y,q[2]+.4*Math.cos(t*.4+q[3]));d.quaternion.copy(S.cam.quaternion);d.scale.setScalar(g*q[4]*(.7+.3*Math.sin(t*2.2*q[5]+q[3])));d.updateMatrix();im.setMatrixAt(j,d.matrix)});im.instanceMatrix.needsUpdate=true};return im}
// Nebel: mehrere weiche Schwaden, die langsam ziehen
const schwade=()=>canvasTex(512,256,(c,w,h)=>{const im=c.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const u=x/w*2-1,v=y/h*2-1,f=clamp(fbm(x/62,y/40,5,64)*2.1-.62),e=Math.pow(clamp(1-u*u),1.2)*Math.pow(clamp(1-v*v),1.1);const i=(y*w+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=255;im.data[i+3]=255*f*e}c.putImageData(im,0,0)},'schwade');
export function nebel(S,{n=6,y=-6,h=3,z0=-9,z1=3,c='#7f93b8',i=.22,b=20,v=.5,seed=9}={}){const r=rng(seed),g=new THREE.Group();g.q=[];for(let j=0;j<n;j++){const z=lerp(z0,z1,(j+.5)/n),m=new THREE.Mesh(new THREE.PlaneGeometry(b*(.8+.6*r()),h*(1+.8*r())*2),new THREE.MeshBasicMaterial({map:schwade(),color:c,transparent:true,opacity:i,depthWrite:false}));m.position.set((r()-.5)*8,y+(r()-.5)*h,z);m.renderOrder=3+j*.01;g.add(m);g.q.push([m,m.position.x,r()*6.28,(r()>.5?1:-1)*v*(.5+r())])}S.scene.add(g);g.upd=t=>g.q.forEach(([m,x,p,s])=>{m.position.x=x+s*t+1.2*Math.sin(t*.3+p);m.material.opacity=i*(.75+.25*Math.sin(t*.7+p))});return g}
// Regen: schraege Striche
export function regen(S,n=160,{k=[-9,9,-11,11,-8,5],c='#a9c4ea',i=.35,l=1.1,v=26,schraeg=.12}={}){const r=rng(5),b=[],im=new THREE.InstancedMesh(new THREE.PlaneGeometry(.022,1),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:i,depthWrite:false,blending:THREE.AdditiveBlending}),n),d=new THREE.Object3D(),H=k[3]-k[2];for(let j=0;j<n;j++)b.push([lerp(k[0],k[1],r()),r()*H,lerp(k[4],k[5],r()),.7+.6*r()]);im.frustumCulled=false;im.renderOrder=6;S.scene.add(im);im.upd=t=>{b.forEach((q,j)=>{const y=k[3]-((q[1]+t*v*q[3])%H);d.position.set(q[0]+schraeg*(y-k[2]),y,q[2]);d.rotation.set(0,0,-Math.atan(schraeg));d.scale.set(1,l*q[3],1);d.updateMatrix();im.setMatrixAt(j,d.matrix)});im.instanceMatrix.needsUpdate=true};return im}

// ---------- Bildrechner: wie createEngine, dazu Tiefenunschaerfe, Filmkurve, Farbstimmung, Korn.  S.post: fokus (Punkt im Raum), dof (Staerke, 0 = aus), schatten/licht (Farbtoene), korn, plus alles Bisherige
export function createKino(W,H){const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;
  const env=new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;
  const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});rt.depthTexture=new THREE.DepthTexture(W,H,THREE.UnsignedIntType);
  const mk=(w,h,t=THREE.HalfFloatType)=>new THREE.WebGLRenderTarget(w|0,h|0,{type:t,depthBuffer:false});const ao=mk(W/2,H/2,THREE.UnsignedByteType),mi=mk(W,H),df=mk(W/2,H/2),b1=mk(W/6,H/6),b2=mk(W/6,H/6);
  const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));q.frustumCulled=false;const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const SM=(u,f)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:V,depthTest:false,depthWrite:false,fragmentShader:'varying vec2 v;'+f});const u=x=>({value:x});
  const LIN='uniform sampler2D d;uniform float n,f;float L(vec2 u){float z=texture2D(d,u).r;return n*f/(f-z*(f-n));}';
  const am=SM({d:u(rt.depthTexture),n:u(1),f:u(100),k:u(1),asp:u(W/H)},LIN+`uniform float k,asp;void main(){float z=L(v);if(z>f*.6){gl_FragColor=vec4(1.);return;}float o=0.;float a=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283;for(int i=0;i<14;i++){float r=(float(i)+.5)/14.;vec2 q=vec2(cos(a)/asp,sin(a))*r*r*k/z;a+=2.4;float e1=z-L(v+q),e2=z-L(v-q);float e=e1+e2;float s=smoothstep(.015,.25,e)*smoothstep(2.4,.6,max(e1,e2));o+=s;}gl_FragColor=vec4(vec3(1.-o/14.),1.);}`);
  const mm=SM({t:u(rt.texture),a:u(ao.texture),px:u(new THREE.Vector2(1/W,1/H)),aoK:u(.8)},`uniform sampler2D t,a;uniform vec2 px;uniform float aoK;void main(){float o=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)o+=texture2D(a,v+vec2(x,y)*px*2.).r;o=mix(1.,o/9.,aoK);gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(9.))*mix(vec3(.45,.42,.55)*o,vec3(1.),o),1.);}`);
  // Unschaerfe: Radius in Bildpunkten der halben Groesse, Spirale mit goldenem Winkel
  const dm=SM({t:u(mi.texture),d:u(rt.depthTexture),n:u(1),f:u(100),fz:u(30),k:u(1),mx:u(20),px:u(new THREE.Vector2(2/W,2/H))},LIN+`uniform sampler2D t;uniform float fz,k,mx;uniform vec2 px;float B(float z){return clamp(abs(z-fz)/z*k,0.,1.)*mx;}
   void main(){float z0=L(v),s0=B(z0);vec3 c=texture2D(t,v).rgb;float w=1.,vo=0.;float R=mx*mx/104.;float r=R*(.6+.8*fract(sin(dot(gl_FragCoord.xy,vec2(12.9,78.2)))*437.5)),a=6.283*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));
   for(int i=0;i<52;i++){if(r>mx)break;vec2 q=v+vec2(cos(a),sin(a))*px*r;float z=L(q),s=B(z);if(z>z0)s=clamp(s,0.,s0*2.);float m=smoothstep(r-.7,r+.7,s);c+=mix(c/w,texture2D(t,q).rgb,m);if(z<z0-.4)vo+=m;w+=1.;a+=2.39996;r+=R/r;}
   gl_FragColor=vec4(c/w,max(smoothstep(.35,1.6,s0),smoothstep(.08,.5,vo/w)));}`);
  const bm=SM({t:u(mi.texture)},`uniform sampler2D t;void main(){vec3 c=texture2D(t,v).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(min(c,vec3(6.))*smoothstep(1.1,2.6,l),1.);}`);
  const bl=SM({t:u(null),d:u(new THREE.Vector2())},`uniform sampler2D t;uniform vec2 d;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-9;i<=9;i++){float g=exp(-float(i*i)/28.);c+=texture2D(t,v+d*float(i)).rgb*g;w+=g;}gl_FragColor=vec4(c/w,1.);}`);
  const cm=SM({t:u(mi.texture),df:u(df.texture),b:u(b1.texture),dofK:u(0),bloom:u(.8),vig:u(.6),expo:u(1),flash:u(0),fade:u(0),whip:u(0),blur:u(0),tint:u(new THREE.Color(1,1,1)),seed:u(0),sat:u(1),red:u(0),ts:u(new THREE.Color()),tl:u(new THREE.Color()),korn:u(1)},`uniform sampler2D t,df,b;uniform float dofK,bloom,vig,expo,flash,fade,whip,blur,seed,sat,red,korn;uniform vec3 tint,ts,tl;
   vec3 film(vec3 x){x*=.82;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
   vec3 S(vec2 u){vec2 m=abs(mod(u+1.,2.)-1.);vec3 c=texture2D(t,m).rgb;if(dofK>0.){vec4 q=texture2D(df,m);c=mix(c,q.rgb,q.a);}return c+texture2D(b,m).rgb*bloom;}
   void main(){vec3 c;if(abs(blur)>.001){c=vec3(0.);for(int i=0;i<18;i++){float k=(float(i)+fract(sin(dot(gl_FragCoord.xy,vec2(12.9,78.2)))*437.5))/18.-.5;c+=S(v+vec2(whip+k*blur,0.));}c/=18.;}else c=S(v+vec2(whip,0.));
   vec2 q=(v-vec2(.5,.52))*vec2(1.05,.92);c*=1.-vig*smoothstep(.10,.62,dot(q,q)*2.);c=film(c*expo);float l=dot(c,vec3(.3,.56,.14));c*=mix(ts,tl,smoothstep(.05,.75,l));
   if(sat!=1.){float g=dot(c,vec3(.3,.56,.14));float rk=red*smoothstep(.25,.55,(c.r-max(c.g,c.b)*1.9)/(c.r+.02));c=max(mix(vec3(g),c,sat<1.?max(sat,rk):sat),vec3(0.));}c*=tint;
   c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));float gr=fract(sin(dot(floor(gl_FragCoord.xy)+seed*1.7,vec2(12.9898,78.233)))*43758.5453)-.5;c+=gr*(.010+.022*korn*(1.-smoothstep(.0,.7,l)));
   c=mix(c,vec3(1.),flash);c*=1.-fade;gl_FragColor=vec4(c,1.);}`);
  const pass=(m,t)=>{q.material=m;r.setRenderTarget(t);r.render(q,oc)};const tmp=V3(0,0,0),dir=V3(0,0,0);
  return{r,env,kino:1,render(scene,cam,p){r.setRenderTarget(rt);r.render(scene,cam);const U=cm.uniforms;am.uniforms.n.value=dm.uniforms.n.value=cam.near;am.uniforms.f.value=dm.uniforms.f.value=cam.far;am.uniforms.k.value=(p.aoR??1.1)*1.54;pass(am,ao);mm.uniforms.aoK.value=p.aoK??.85;pass(mm,mi);
    const dk=p.dof??1;if(dk>0){cam.getWorldDirection(dir);dm.uniforms.fz.value=p.fokus?tmp.copy(p.fokus).sub(cam.position).dot(dir):tmp.set(0,0,0).sub(cam.position).dot(dir);dm.uniforms.k.value=dk*2.0;dm.uniforms.mx.value=H*.011;pass(dm,df)}U.dofK.value=dk;
    pass(bm,b1);for(const s of[1,2.6]){bl.uniforms.t.value=b1.texture;bl.uniforms.d.value.set(s*6/W,0);pass(bl,b2);bl.uniforms.t.value=b2.texture;bl.uniforms.d.value.set(0,s*6/H);pass(bl,b1)}
    for(const k of['bloom','vig','expo','flash','fade','whip','blur'])U[k].value=p[k]??({bloom:.7,vig:.55,expo:1}[k]??0);U.tint.value.set(p.tint??'#fff');U.ts.value.set(p.schatten??'#d9e2ff').multiplyScalar(1.12);U.tl.value.set(p.licht??'#fff6e8').multiplyScalar(1.03);U.seed.value=(p.seed??0)%97;U.sat.value=p.sat??1.12;U.red.value=p.red??0;U.korn.value=p.korn??1;pass(cm,null)}}}
