// Siebdruck-Comic in 3D: Szene -> (Farbe+Licht | Normale+Tiefe+Kennung) -> Tuschelinien, Rasterpunkte, versetzter Farbauftrag
import * as THREE from 'three';
THREE.ColorManagement.enabled = false;
export { THREE };
export const W = 1080, H = 1920;
export const C = {};                       // Farbtöpfe der aktuellen Stimmung (geteilte Color-Objekte)
const v3 = h => { const c = new THREE.Color(h); return c; };
export const STIMMUNG = {
  mint:  { wand:'#a5dcc6', wand2:'#4aa08f', boden:'#ecc988', metall:'#cfdcd3', metall2:'#7f9c97', holz:'#dd9350', haut:'#f7c9a0', haut2:'#f3b78d', kittel:'#e9eee4', jacke:'#f4b02f', weste:'#e5604a', hose:'#3f5d7a', papier:'#fff4da', akzent:'#ff4a3d', braun:'#9c6242', braun2:'#7d4a33', neo:'#2f4d5e', helm:'#ffc531', wasser:'#3fa9b0', nebel:'#4aa08f', schatten:[.50,.46,.78] },
  gelb:  { wand:'#f7c559', wand2:'#d9803a', boden:'#e8a765', metall:'#eadfba', metall2:'#a08a6a', holz:'#c26a35', haut:'#f9c795', haut2:'#f2b07d', kittel:'#fbf0d2', jacke:'#ef8f2b', weste:'#d2453a', hose:'#5a4a66', papier:'#fff4da', akzent:'#ff3b30', braun:'#9c5f3a', braun2:'#7c472c', neo:'#4a4660', helm:'#ffb52e', wasser:'#3f9aa6', nebel:'#d9803a', schatten:[.60,.36,.52] },
  rot:   { wand:'#e2433f', wand2:'#8f1a3a', boden:'#6d1a3c', metall:'#f3c7a8', metall2:'#a34a50', holz:'#8a2238', haut:'#ffc49a', haut2:'#f7a37c', kittel:'#ffe6cc', jacke:'#ff9a2e', weste:'#ff6a4a', hose:'#3b1438', papier:'#fff0d4', akzent:'#ffd22e', braun:'#a35a3e', braun2:'#7e3d30', neo:'#4a1c44', helm:'#ffc02e', wasser:'#5a2468', nebel:'#5a1440', schatten:[.40,.12,.34] },
  nacht: { wand:'#3b3f8f', wand2:'#252560', boden:'#2a2458', metall:'#9fa6d8', metall2:'#565a9c', holz:'#4b3a80', haut:'#c9b8e6', haut2:'#a995d2', kittel:'#d4d9f7', jacke:'#8d7be0', weste:'#7d6ad8', hose:'#1f1c48', papier:'#f0ecff', akzent:'#ff4a5d', braun:'#7d5a78', braun2:'#624566', neo:'#2a2a60', helm:'#ffce58', wasser:'#2f3f8f', nebel:'#1d1c4a', schatten:[.32,.30,.55] },
  party: { wand:'#ff86bd', wand2:'#7a45e6', boden:'#ffd440', metall:'#8be7e6', metall2:'#3fb0c9', holz:'#ff8c42', haut:'#ffd0a6', haut2:'#ffb98b', kittel:'#fffbe8', jacke:'#ffb21f', weste:'#17b7a6', hose:'#3b4fd0', papier:'#fff7e0', akzent:'#ff2f6e', braun:'#a8623f', braun2:'#8a4c34', neo:'#4a35b8', helm:'#ffd12e', wasser:'#23b7cf', nebel:'#7a45e6', schatten:[.58,.40,.85] },
  tief:  { wand:'#2a7f8c', wand2:'#155266', boden:'#1b6472', metall:'#86c9c0', metall2:'#357c86', holz:'#2f7a74', haut:'#e8b48c', haut2:'#d99a72', kittel:'#d9f2e6', jacke:'#ffb52e', weste:'#ff6a3d', hose:'#174a5e', papier:'#effff2', akzent:'#ff5a3c', braun:'#9a5a3c', braun2:'#774029', neo:'#23435a', helm:'#ffc82e', wasser:'#1f8f9c', nebel:'#0b3347', schatten:[.24,.40,.58] },
  luft:  { wand:'#58b0a6', wand2:'#2b7480', boden:'#3b8a8c', metall:'#b4ddcf', metall2:'#4d8f96', holz:'#e08a45', haut:'#f7c9a0', haut2:'#f3b78d', kittel:'#e9f4e4', jacke:'#ffbe33', weste:'#ff6a45', hose:'#25566e', papier:'#fff6dc', akzent:'#ff4f3a', braun:'#a5643f', braun2:'#84492f', neo:'#2b4a60', helm:'#ffc82e', wasser:'#1c7f93', nebel:'#0d3a4c', schatten:[.30,.36,.62] },
  schwarz:{ wand:'#1c4a5e', wand2:'#0f2c42', boden:'#123448', metall:'#4f8a96', metall2:'#1f4f62', holz:'#24505a', haut:'#d9a27a', haut2:'#c08a66', kittel:'#a9cfd0', jacke:'#ffb52e', weste:'#e8542e', hose:'#0f3046', papier:'#dff7ec', akzent:'#ff4a3a', braun:'#7a4632', braun2:'#5c3225', neo:'#16304a', helm:'#ffc02e', wasser:'#0f4a60', nebel:'#061c2e', schatten:[.20,.26,.42] },
  schirm:{ wand:'#6fc79a', wand2:'#2f7a62', boden:'#3f9070', metall:'#b8f0cc', metall2:'#3f8a6c', holz:'#5aa884', haut:'#d8ffe0', haut2:'#b4ecc4', kittel:'#d8ffe0', jacke:'#c8ffd4', weste:'#5fb890', hose:'#1f5a4a', papier:'#eaffee', akzent:'#ff5a4a', braun:'#8fd6ac', braun2:'#6cb58c', neo:'#2c6a58', helm:'#c8ffd4', wasser:'#2f8a70', nebel:'#0e3a30', schatten:[.22,.40,.36] },
  tuer:  { wand:'#ff8a5c', wand2:'#2f9e6b', boden:'#ffd27a', metall:'#cfe8e4', metall2:'#6f8fa0', holz:'#b9652a', haut:'#ffcfa6', haut2:'#f5a982', kittel:'#fff3df', jacke:'#ffc21f', weste:'#18a99b', hose:'#3c55c9', papier:'#fff8e6', akzent:'#e5295f', braun:'#a5643f', braun2:'#84492f', neo:'#33407a', helm:'#ffb52e', wasser:'#2bb5d8', nebel:'#6a3be0', schatten:[.60,.38,.72] },
  garten:{ wand:'#ffdf9e', wand2:'#2f9e57', boden:'#8ed14f', metall:'#d3ecef', metall2:'#6f9fb0', holz:'#c26a35', haut:'#ffcfa6', haut2:'#f5a982', kittel:'#fff8e6', jacke:'#ffc21f', weste:'#1f9fd0', hose:'#3c55c9', papier:'#fffaf0', akzent:'#ff3d4f', braun:'#a5643f', braun2:'#84492f', neo:'#33407a', helm:'#f2a83a', wasser:'#2bb5e8', nebel:'#63c7f2', schatten:[.52,.48,.80] },
  bad:   { wand:'#8fe0dd', wand2:'#3d9fb0', boden:'#5b6bc0', metall:'#d6eef0', metall2:'#7ba0ad', holz:'#d98a45', haut:'#ffcfa6', haut2:'#f5a982', kittel:'#f4f7ee', jacke:'#ffc21f', weste:'#ff7a45', hose:'#3c55c9', papier:'#fffaf0', akzent:'#ff3b6b', braun:'#a5643f', braun2:'#84492f', neo:'#33407a', helm:'#e8b25a', wasser:'#2f9fe0', nebel:'#7fd4f5', schatten:[.48,.50,.82] },
  still: { wand:'#8d9bb8', wand2:'#5d6a8c', boden:'#777f9c', metall:'#b8c3d6', metall2:'#6c7893', holz:'#7a6f86', haut:'#d9c3b8', haut2:'#c2a8a2', kittel:'#cfd6e2', jacke:'#ffc21f', weste:'#5f8794', hose:'#43507c', papier:'#e6ebf2', akzent:'#a34a68', braun:'#8a6a62', braun2:'#6e534f', neo:'#39415f', helm:'#b9a071', wasser:'#5f8fb5', nebel:'#5d6a8c', schatten:[.50,.52,.72] },
};
for (const k in STIMMUNG.mint) if (k !== 'schatten') C[k] = v3(STIMMUNG.mint[k]);
C.tusche = v3('#1b1029'); C.weiss = v3('#ffffff');
export const G = { // geteilte Uniforms
  uL: { value: new THREE.Vector3(0, 2.6, .6) }, uLK: { value: 1 }, uFill: { value: new THREE.Vector3(-.4, .5, .75).normalize() }, uFK: { value: .34 }, uAbf: { value: .05 }, uKeg: { value: new THREE.Vector4(0, 0, -1, -2) },
  uSM: { value: new THREE.Matrix4() }, uST: { value: null }, uSchatt: { value: 1 }, uPap: { value: C.papier }, uAkz: { value: C.akzent }, uTus: { value: C.tusche },
};
export const schattenTon = new THREE.Vector3(.5, .46, .78);
export function stimmung(a, b = a, u = 0) {
  const A = STIMMUNG[a], B = STIMMUNG[b], x = new THREE.Color();
  for (const k in A) if (k !== 'schatten') C[k].set(A[k]).lerp(x.set(B[k]), u);
  schattenTon.set(...A.schatten.map((v, i) => v + (B.schatten[i] - v) * u));
}
let nr = 1; export const kennung = () => nr++;
const VS = `out vec3 vN, vW; out vec2 vU; out float vD; out vec3 vI;
void main(){ vec4 p = vec4(position,1.); vec3 n = normal; vI = vec3(-1.);
#ifdef USE_INSTANCING
 p = instanceMatrix*p; n = mat3(instanceMatrix)*n;
#endif
#ifdef USE_INSTANCING_COLOR
 vI = instanceColor;
#endif
 vec4 w = modelMatrix*p; vW = w.xyz; vN = normalize(mat3(modelMatrix)*n); vU = uv; vec4 q = viewMatrix*w; vD = -q.z; gl_Position = projectionMatrix*q; }`;
const FS = `precision highp float; precision highp int; in vec3 vN, vW, vI; in vec2 vU; in float vD;
layout(location=0) out vec4 oA; layout(location=1) out vec4 oB;
uniform vec3 uCol, uL, uFill, uPap, uAkz, uTus; uniform float uId, uGlow, uLK, uFK, uSchatt, uMapOn, uCut, uHell, uAbf; uniform vec4 uKeg; uniform sampler2D uMap, uST; uniform mat4 uSM; uniform vec2 uRep;
void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; vec3 c = uCol; float ti = 0.; if(vI.x >= 0.) c = vI;
 if(uMapOn > .5){ vec4 m = texture(uMap, vU*uRep); if(uCut > .5 && m.a < .5) discard; c = mix(c, uPap, m.g); c = mix(c, uAkz, m.b); c = mix(c, uTus, m.r); ti = max(m.r, m.b); }
 vec3 l = uL - vW; float d = length(l); l /= d; float k = max(dot(n,l),0.);
 vec4 s = uSM*vec4(vW + n*.012, 1.); vec3 q = s.xyz/s.w*.5+.5; float sh = 1.;
 if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&s.w>0.){ float z = texture(uST, q.xy).r; if(z < d - .035) sh = 0.; }
 float keg = uKeg.w < -1.5 ? 1. : smoothstep(uKeg.w, mix(uKeg.w, 1., .35), dot(-l, uKeg.xyz)); float t = keg*k*mix(1., sh, uSchatt)*uLK*1.25/(1.+uAbf*d*d) + max(dot(n,uFill),0.)*uFK + uHell;
 t = mix(t, min(t,.9), step(.4,ti)); t = mix(t, 2., uGlow);
 oA = vec4(c, clamp(t, 0., 2.)); vec3 vn = mat3(viewMatrix)*n; oB = vec4(vn.xy, vD, uId); }`;
const DFS = `precision highp float; in vec3 vN, vW, vI; in vec2 vU; in float vD; layout(location=0) out vec4 o; uniform vec3 uL; uniform sampler2D uMap; uniform float uCut, uMapOn; void main(){ if(uCut>.5&&uMapOn>.5&&texture(uMap,vU).a<.5) discard; o = vec4(length(uL-vW),0.,0.,1.); }`;
export function mat(farbe, o = {}) {
  const u = { ...G, uCol: { value: typeof farbe === 'string' ? (C[farbe] || v3(farbe)) : farbe }, uId: { value: o.id ?? kennung() }, uGlow: { value: o.glow || 0 }, uHell: { value: o.hell || 0 },
    uMapOn: { value: o.map ? 1 : 0 }, uMap: { value: o.map || null }, uCut: { value: o.cut ? 1 : 0 }, uRep: { value: new THREE.Vector2(...(o.rep || [1, 1])) } };
  const m = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: VS, fragmentShader: FS, uniforms: u, side: o.doppelt || o.cut ? THREE.DoubleSide : THREE.FrontSide });
  m.userData.d = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: VS, fragmentShader: DFS, uniforms: u, side: THREE.DoubleSide }); m.userData.wirft = o.wirft !== false; return m;
}
export const mesh = (geo, m, p, r, s) => { const x = new THREE.Mesh(geo, m); if (p) x.position.set(...p); if (r) x.rotation.set(...r); if (s) x.scale.set(...(Array.isArray(s) ? s : [s, s, s])); return x; };
// Leinwand als Maske: rot = Tusche, grün = Papier, blau = Akzent, schwarz = Grundfarbe
export const T = 'rgb(255,0,0)', P = 'rgb(0,255,0)', A = 'rgb(0,0,255)', N = 'rgb(0,0,0)';
export function leinwand(w, h, mal, o = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); if (!o.klar) { g.fillStyle = N; g.fillRect(0, 0, w, h); }
  g.lineCap = g.lineJoin = 'round'; g.textAlign = 'center'; g.textBaseline = 'middle'; mal && mal(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.anisotropy = 4; t.generateMipmaps = !o.lebt; t.minFilter = o.lebt ? THREE.LinearFilter : THREE.LinearMipmapLinearFilter; t.premultiplyAlpha = false;
  if (o.rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.g = g; t.neu = f => { g.clearRect(0, 0, w, h); f(g, w, h); t.needsUpdate = true; }; return t;
}
export const schrift = (px, w = 900) => `${w} ${px}px "Londrina Solid"`;
// ---------- Druck
const PFS = `precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tA, tB; uniform vec3 uTus, uSch, uPap, uAkz; uniform vec2 uR; uniform float uSeed, uLid, uInv, uVig, uVers, uUnscharf, uDick, uWeiss, uSchwarz, uDoppel, uWell, uZeit, uNebel, uNebA, uKlar; uniform vec3 uNebF;
float h(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void main(){ vec2 px = 1./uR; vec2 q = vU*uR;
 vec2 wo = (vec2(n2(q/34.+uSeed*17.1), n2(q/34.+91.+uSeed*13.7))-.5)*5.2 + (vec2(n2(q/9.+uSeed*7.), n2(q/9.+40.+uSeed*5.))-.5)*1.6;
 wo *= mix(1., .30, uKlar);
 if(uWell > 0.) wo += vec2(sin(q.y/85.+uZeit*2.1)+.5*sin(q.y/37.-uZeit*3.), cos(q.x/110.+uZeit*1.7))*uWell;
 vec2 u = vU + wo*px; vec4 b = texture(tB, u); float dick = uDick*(.75+.6*n2(q/60.+uSeed*3.));
 float fI=0., fD=0., fN=0.; const int K = 12;
 for(int i=0;i<K;i++){ float a = 6.2831853*float(i)/float(K); vec2 d = vec2(cos(a),sin(a)); vec4 s = texture(tB, u+d*px*2.7*dick);
  fI += step(.5, abs(s.w-b.w)); fD += smoothstep(.035,.09, abs(s.z-b.z)/min(s.z,b.z));
  if((i&1)==0){ vec4 e = texture(tB, u+d*px*1.5*dick); fN += smoothstep(.28,.62, length(e.xy-b.xy))*2.; } }
 float li = max(smoothstep(.07,.30, max(fI,fD)/float(K)), smoothstep(.12,.42, fN/float(K))*.92);
 vec2 vo = vec2(3.6,-2.6)*px*uVers; vec4 a = texture(tA, vU+vo+wo*px*.6);
 if(uDoppel > .0){ vec4 a2 = texture(tA, vU+vo+vec2(uDoppel,0.)*px); a = mix(a, a2, .5); vec4 b2 = texture(tB, u+vec2(uDoppel,0.)*px); }
 float t = a.w; vec2 z = vU-.5; float vig = dot(z*vec2(1.25,1.05), z*vec2(1.25,1.05)); if(t < 1.9) t -= smoothstep(.12,.62,vig)*uVig;
 vec3 c = a.rgb; vec3 sch = c*uSch;
 float ca=cos(.6), sa=sin(.6); vec2 r = mat2(ca,-sa,sa,ca)*q/11.; float pu = length(fract(r)-.5)*1.414;
 float dk = 1.-smoothstep(.20,.62,t); float ras = smoothstep(pu-.07,pu+.07, dk*1.12);  if(uKlar > 0.){ float dq = 1.-smoothstep(.30,.50,t); ras = mix(ras, smoothstep(pu-.10,pu+.10, dq*1.45-.12), uKlar); }
 c = mix(c, sch, t>.66?0.:ras);
 float hs = abs(fract((q.x+q.y*.8)/15. + n2(q/40.)*.35)-.5)*2.; float tief = (1.-smoothstep(-.06,.12,t))*mix(1., .55, uKlar); c = mix(c, uTus, smoothstep(1.-tief*.62-.08, 1.-tief*.62+.08, hs)*step(.01,tief)*.85);
 float hi = smoothstep(1.02,1.10,t)*step(t,1.9); c = mix(c, mix(c,uPap,.55), hi);
 c = mix(c, uTus, li);
 if(uNebel > 0.){ float ti = b.w < .5 ? 60. : b.z; float nb = 1.-exp(-max(0., ti-uNebA)*uNebel); if(t < 1.9 || b.w < .5 || b.z > uNebA+3.) c = mix(c, uNebF, clamp(mix(nb, smoothstep(pu-.12, pu+.12, nb*1.1), .30), 0., 1.)*(t < 1.9 || b.w < .5 ? 1. : .6)); }
 float ko = n2(q/2.2)*.5+n2(q/5.)*.5; c *= mix(.955+.09*ko, .985+.03*ko, uKlar); c = mix(c, uPap, step(.985, n2(q/3.1+uSeed*0.))*.16*(1.-uKlar));
 if(uInv > 0.){ float lum = dot(c, vec3(.3,.59,.11)); vec3 iv = lum > .42 ? uTus : (lum > .2 ? uAkz : uPap); c = mix(c, iv, uInv); }
 c = mix(c, uPap, uWeiss); c = mix(c, uTus, uSchwarz);
 float lid = uLid*1.25*(.5+.10*cos((vU.x-.5)*3.0)); if(uLid > 0.){ float e = min(vU.y, 1.-vU.y); float w = (n2(vec2(q.x/26., uSeed*9.))-.5)*.008; c = mix(uTus, c, smoothstep(0.,.006, e-lid*.82+w)); }
 o = vec4(c,1.); }`;
export class Druck {
  constructor(canvas, mass = 1, fein = 1) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true }); r.outputColorSpace = THREE.LinearSRGBColorSpace; r.setSize(W * mass, H * mass, false); r.autoClear = true; r.setClearColor(0, 1);
    this.rt = new THREE.WebGLRenderTarget(W * mass * fein, H * mass * fein, { count: 2, type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: true }); this.rt.textures[1].minFilter = this.rt.textures[1].magFilter = THREE.NearestFilter;
    this.st = new THREE.WebGLRenderTarget(1536, 1536, { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); G.uST.value = this.st.texture; this.sk = new THREE.PerspectiveCamera(118, 1, .05, 14);
    this.u = { tA: { value: this.rt.textures[0] }, tB: { value: this.rt.textures[1] }, uTus: { value: C.tusche }, uSch: { value: schattenTon }, uPap: { value: C.papier }, uAkz: { value: C.akzent }, uR: { value: new THREE.Vector2(W, H) },
      uSeed: { value: 0 }, uLid: { value: 0 }, uInv: { value: 0 }, uVig: { value: .5 }, uVers: { value: 1 }, uUnscharf: { value: 0 }, uDick: { value: 1 }, uWeiss: { value: 0 }, uSchwarz: { value: 0 }, uDoppel: { value: 0 }, uWell: { value: 0 }, uZeit: { value: 0 }, uNebel: { value: 0 }, uNebA: { value: 0 }, uNebF: { value: C.nebel }, uKlar: { value: 0 } };
    this.qs = new THREE.Scene(); this.qk = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.qs.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: 'out vec2 vU; void main(){ vU = uv; gl_Position = vec4(position.xy,0.,1.); }', fragmentShader: PFS, uniforms: this.u, depthTest: false })));
    this.kam = new THREE.PerspectiveCamera(70, W / H, .03, 40); this.szene = new THREE.Scene();
  }
  blick(p, z, fov = 70, roll = 0) { const k = this.kam; k.position.set(...p); k.up.set(0, 1, 0); k.lookAt(...z); k.rotateZ(roll); if (k.fov !== fov) { k.fov = fov; } k.updateProjectionMatrix(); k.updateMatrixWorld(); }
  licht(p, z = [p[0], 0, p[2] - .01], kraft = 1, fuell = .34) { G.uL.value.set(...p); G.uLK.value = kraft; G.uFK.value = fuell; this.sk.position.set(...p); this.sk.up.set(0, 0, -1); this.sk.lookAt(...z); }
  // Taschenlampe: Kegel vom Licht zum Ziel, w = Rand (Kosinus); ohne Angabe normales Licht
  kegel(p, z, kraft = 1.6, fuell = .06, rand = .90, abfall = .05) { this.licht(p, z, kraft, fuell); const d = new THREE.Vector3(...z).sub(new THREE.Vector3(...p)).normalize(); this.sk.up.set(...(Math.abs(d.y) > .9 ? [0, 0, -1] : [0, 1, 0])); this.sk.lookAt(...z); G.uKeg.value.set(d.x, d.y, d.z, rand); G.uAbf.value = abfall; }
  normal() { G.uKeg.value.w = -2; G.uAbf.value = .05; for (const k of ['uWell', 'uNebel', 'uNebA']) this.u[k].value = 0; this.u.uNebF.value = C.nebel; }
  zeichne(seed) {
    const r = this.r; this.u.uSeed.value = seed; this.szene.updateMatrixWorld(true); this.sk.updateMatrixWorld(); this.sk.matrixWorldInverse.copy(this.sk.matrixWorld).invert(); G.uSM.value.multiplyMatrices(this.sk.projectionMatrix, this.sk.matrixWorldInverse);
    const alt = []; this.szene.traverseVisible(o => { if (o.isMesh) { alt.push([o, o.material, o.visible]); if (o.material.userData.wirft) o.material = o.material.userData.d; else o.visible = false; } });
    G.uST.value = null; r.setRenderTarget(this.st); r.setClearColor(0xffffff, 1); r.getContext().clearColor(99, 99, 99, 1); r.clear(); r.autoClear = false; r.getContext().clearColor(99, 99, 99, 1); r.getContext().clear(16640); r.render(this.szene, this.sk);
    for (const [o, m, v] of alt) { o.material = m; o.visible = v; } G.uST.value = this.st.texture;
    r.setRenderTarget(this.rt); r.getContext().clearColor(.1, .06, .16, 0); r.getContext().clear(16640); r.render(this.szene, this.kam);
    r.setRenderTarget(null); r.render(this.qs, this.qk);
  }
  aufBild(p) { const v = new THREE.Vector3(...p).project(this.kam); return [(v.x * .5 + .5) * W, (.5 - v.y * .5) * H, v.z < 1]; }
}
export const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, u) => a + (b - a) * u, mixv = (a, b, u) => a.map((v, i) => mix(v, b[i], u));
export const weich = u => { u = kl(u); return u * u * (3 - 2 * u); }, raus = u => 1 - Math.pow(1 - kl(u), 3), rein = u => Math.pow(kl(u), 3);
export const feder = u => u <= 0 ? 0 : 1 - Math.exp(-6 * u) * Math.cos(11 * u), stueck = (x, a, b) => kl((x - a) / (b - a));
export const rausch = (x, s = 0) => { const f = i => { const y = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return y - Math.floor(y); }, i = Math.floor(x), u = x - i, w = u * u * (3 - 2 * u); return (f(i) * (1 - w) + f(i + 1) * w) * 2 - 1; };
