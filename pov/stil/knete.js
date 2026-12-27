// Knet-Look (ab Film 9): weiche Spielzeugfiguren aus Knete und Vinyl, ohne schwarze Umrisse. Echtes Licht, weiche Schatten, Umgebungsspiegelung, Tiefenschatten (AO), leichtes Leuchten.
// Eigenes Bild, unabhängig von stil.js (Siebdruck). Farben als normale Hex-Werte.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
export { THREE, mergeGeometries };
export const W = 1080, H = 1920, PI = Math.PI;
export const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, u) => a + (b - a) * u, mixv = (a, b, u) => a.map((v, i) => mix(v, b[i], u));
export const weich = u => { u = kl(u); return u * u * (3 - 2 * u); }, raus = u => 1 - Math.pow(1 - kl(u), 3), rein = u => Math.pow(kl(u), 3), stueck = (x, a, b) => kl((x - a) / (b - a));
export const feder = u => u <= 0 ? 0 : 1 - Math.exp(-6 * u) * Math.cos(11 * u);
export const rausch = (x, s = 0) => { const f = i => { const y = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return y - Math.floor(y); }, i = Math.floor(x), u = x - i, w = u * u * (3 - 2 * u); return (f(i) * (1 - w) + f(i + 1) * w) * 2 - 1; };
export const V = (...a) => new THREE.Vector3(...a), F = h => new THREE.Color(h);
// ---------- Material
// weiches Licht um die Kante herum (Knete lässt Licht ein wenig durch) und heller Rand
const LICHT = THREE.ShaderChunk.lights_physical_pars_fragment.replace('float dotNL = saturate( dot( geometryNormal, directLight.direction ) );', 'float dotNL = saturate( ( dot( geometryNormal, directLight.direction ) + .22 ) / 1.22 );');
export const MEHLFARBE = { value: new THREE.Vector3(.93, .90, .85) };      // Farbe des Staubs: Mehl; Schnee im Garten (Film 12) ist kälter
export function knet(farbe, o = {}) {
  const m = new THREE.MeshStandardMaterial({ color: farbe, roughness: o.rau ?? .58, metalness: o.metall ?? 0, envMapIntensity: o.spiegel ?? 1, map: o.map || null, transparent: !!o.durch, opacity: o.durch ?? 1, side: o.doppelt ? THREE.DoubleSide : THREE.FrontSide, emissive: o.glut || '#000000', emissiveIntensity: o.glutk ?? 1, vertexColors: !!o.bunt });
  const rand = { value: o.rand ?? .38 }, haut = { value: o.haut ?? 0 }; m.userData.u = o.u || {}; const mehl = m.userData.mehl = { value: 0 };      // Mehlstaub (Film 11): 0 = keiner, 1 = ganz weiß
  m.onBeforeCompile = s => { Object.assign(s.uniforms, { uRand: rand, uHaut: haut, uMehl: mehl, uMehlF: MEHLFARBE }, m.userData.u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOb; varying vec3 vOn;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvOb = position; vOn = normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vOb; varying vec3 vOn; uniform float uRand, uHaut, uMehl; uniform vec3 uMehlF;\nfloat mH(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,37.719)))*43758.5453); } float mRau(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(mH(i),mH(i+vec3(1.,0.,0.)),f.x),mix(mH(i+vec3(0.,1.,0.)),mH(i+vec3(1.,1.,0.)),f.x),f.y),mix(mix(mH(i+vec3(0.,0.,1.)),mH(i+vec3(1.,0.,1.)),f.x),mix(mH(i+vec3(0.,1.,1.)),mH(i+vec3(1.,1.,1.)),f.x),f.y),f.z); }\n' + (o.kopfcode || '')).replace('#include <lights_physical_pars_fragment>', LICHT)
      .replace('#include <color_fragment>', '#include <color_fragment>\nfloat rauPlus = 0.;\n' + (o.farbcode || '')).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + rauPlus, .04, 1.);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nif(uMehl > 0.){ float ob = dot(normal, normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz)); float fl = .5*mRau(vOb*7.)+.32*mRau(vOb*17.)+.18*mRau(vOb*41.); float w = clamp(uMehl*1.55 - .55 + .45*ob + 1.1*(fl-.5), 0., 1.); w = max(w, uMehl*.45*clamp(ob+.3,0.,1.))*smoothstep(-.26, -.04, rauPlus); diffuseColor.rgb = mix(diffuseColor.rgb, uMehlF, w); }')
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\nreflectedLight.directSpecular = min(reflectedLight.directSpecular, vec3(3.))*smoothstep(.02, .16, saturate(dot(normal, normalize(vViewPosition))));')      // sonst blitzen einzelne Randpunkte weiß
      .replace('#include <opaque_fragment>', (o.endcode || '') + 'float kante = pow(1. - saturate(dot(normal, normalize(vViewPosition))), 2.6);\noutgoingLight += diffuseColor.rgb*(kante*uRand + vec3(.16,.045,.03)*uHaut);\n#include <opaque_fragment>'); };
  m.customProgramCacheKey = () => (o.kopfcode || '') + (o.farbcode || '') + (o.endcode || ''); return m;
}
export const mesh = (geo, m, p, r, s) => { const x = new THREE.Mesh(geo, m); if (p) x.position.set(...p); if (r) x.rotation.set(...r); if (s) x.scale.set(...(Array.isArray(s) ? s : [s, s, s])); x.castShadow = x.receiveShadow = true; return x; };
export const gruppe = (...k) => { const g = new THREE.Group(); g.add(...k.flat()); return g; };
// ---------- Formen
const hoch = (x, e) => Math.sign(x) * Math.pow(Math.abs(x), e);
// Superellipsoid: e = 2 Kugel, größer = kastiger. o.zu: oben schmaler (+) oder unten schmaler (-), o.form(p) verformt frei
export function wulst(rx, ry, rz, e = 2, o = {}) {
  const nu = o.nu || 40, nv = o.nv || 26, eh = o.eh || e, P = [], N = [], U = [], I = [], uv = !!o.uv, n = uv ? nu + 1 : nu;
  const f = (u, v) => { const c = Math.cos(v), s = Math.sin(v), k = Math.cos(u), l = Math.sin(u); let y = hoch(s, 2 / eh), q = hoch(c, 2 / eh), x = q * hoch(l, 2 / e), z = q * hoch(k, 2 / e); const t = 1 - (o.zu || 0) * y; const p = [x * rx * t, y * ry, z * rz * t]; return o.form ? o.form(p, u, v) : p; };
  for (let j = 0; j <= nv; j++) for (let i = 0; i < n; i++) { const u = i / nu * 2 * PI + PI, v = (j / nv - .5) * PI, p = f(u, v); P.push(...p); if (uv) { const h = 1e-3, v2 = kl(v, -PI / 2 + .02, PI / 2 - .02), a = f(u + h, v2), b = f(u - h, v2), c = f(u, v2 + h), d = f(u, v2 - h), t = V(a[0] - b[0], a[1] - b[1], a[2] - b[2]).cross(V(c[0] - d[0], c[1] - d[1], c[2] - d[2])).normalize(); N.push(t.x, t.y, t.z); U.push(i / nu, j / nv); } }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * n + i, b = j * n + (uv ? i + 1 : (i + 1) % nu); I.push(a, b, b + n, a, b + n, a + n); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); if (uv) { g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); } else g.computeVertexNormals(); return g;
}
// Pelz: Kopie einer Form, die dort dicker ist, wo maske(p) = 1 ist, sonst verschwindet sie im Kopf (Haare, Bart, Kopftuch, Mütze)
export function pelz(geo, maske, dick, tief = -.05) { const g = geo.clone(), p = g.attributes.position, n = geo.attributes.normal; for (let i = 0; i < p.count; i++) { const a = [p.getX(i), p.getY(i), p.getZ(i)], m = maske(a), k = typeof dick === 'function' ? dick(a) : dick, d = mix(tief, k, kl(m)); p.setXYZ(i, a[0] + n.getX(i) * d, a[1] + n.getY(i) * d, a[2] + n.getZ(i) * d); } g.computeVertexNormals(); return g; }
export const kapsel = (r, l, s = 14) => new THREE.CapsuleGeometry(r, l, 6, s), kugel = (r, s = 24) => new THREE.SphereGeometry(r, s, Math.round(s * .7)), rohr = (a, b, h, s = 28) => new THREE.CylinderGeometry(a, b, h, s), ring = (r, d, s = 40, b = 2 * PI) => new THREE.TorusGeometry(r, d, 10, s, b);
// abgerundeter Kasten
export const kiste = (w, h, d, r = .03, s = 3) => new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2 - 1e-4, h / 2 - 1e-4, d / 2 - 1e-4));
// viele kleine Teile zu einer Form: [[geo, [x,y,z], [rx,ry,rz], s], ...]
export function klump(teile) { const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); return mergeGeometries(teile.map(([g, p = [0, 0, 0], r = [0, 0, 0], s = 1]) => { let x = g.index ? g.toNonIndexed() : g.clone(); for (const k of Object.keys(x.attributes)) if (k !== 'position' && k !== 'normal') x.deleteAttribute(k); return x.applyMatrix4(m.compose(V(...p), q.setFromEuler(e.set(...r)), Array.isArray(s) ? V(...s) : V(s, s, s))); })); }
export const schlauch = (pts, r, s = 40, zu = false) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(...p)), zu), s, r, 10, zu);
// Wurm: Schlauch mit wechselnder Dicke, runde Enden. pts = Punkte, rs = Radien (gleich viele), flach = Breite zu Tiefe
export function wurm(pts, rs, o = {}) { const n = o.n || 28, m = o.m || 14, c = new THREE.CatmullRomCurve3(pts.map(p => V(...p))), P = [], I = [], fr = c.computeFrenetFrames(n, false), rad = u => { const x = u * (rs.length - 1), i = Math.min(rs.length - 2, Math.floor(x)); return mix(rs[i], rs[i + 1], weich(x - i)); }; for (let i = 0; i <= n; i++) { const u = i / n, p = c.getPoint(u), k = Math.min(1, Math.sqrt(Math.max(0, 1 - Math.pow(Math.max(0, 1 - Math.min(u, 1 - u) / (o.ende ?? .10)), 2)))), r = rad(u) * k; for (let j = 0; j < m; j++) { const a = j / m * 2 * PI, x = Math.cos(a) * r, y = Math.sin(a) * r * (o.flach || 1), q = p.clone().addScaledVector(fr.normals[i], x).addScaledVector(fr.binormals[i], y); P.push(q.x, q.y, q.z); } } for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * m + j, b = i * m + (j + 1) % m; I.push(a, b, b + m, a, b + m, a + m); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g; }
export const dreh = (pts, s = 48) => new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(...p)), s);
export function leinwand(w, h, mal, o = {}) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.lineCap = g.lineJoin = 'round'; g.textAlign = 'center'; g.textBaseline = 'middle'; mal(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (o.rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...o.rep); } t.g = g; return t; }
// ---------- Bild
const VOLL = 'out vec2 vU; void main(){ vU = uv; gl_Position = vec4(position.xy,0.,1.); }';
const AOF = `precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tT; uniform vec2 uR; uniform mat4 uPi; uniform float uRad, uPy;
vec3 ort(vec2 u){ float z = texture(tT,u).r; vec4 p = uPi*vec4(vec3(u,z)*2.-1.,1.); return p.xyz/p.w; }
void main(){ vec3 p = ort(vU); if(-p.z > 30.){ o = vec4(1.,1.,0.,1.); return; } vec2 e = 1./uR; vec3 l = ort(vU-vec2(e.x,0.)), r = ort(vU+vec2(e.x,0.)), a = ort(vU+vec2(0.,e.y)), b = ort(vU-vec2(0.,e.y));
 vec3 dx = abs(l.z-p.z) < abs(r.z-p.z) ? p-l : r-p, dy = abs(b.z-p.z) < abs(a.z-p.z) ? p-b : a-p; vec3 n = normalize(cross(dx,dy)); vec2 q = floor(vU*uR); float w = fract(52.9829189*fract(dot(q,vec2(.06711056,.00583715))))*6.2831853; float s = 0.;
 float rp = min(uRad*uPy/(-p.z), .16);
 for(int i=0;i<12;i++){ float f = (float(i)+.5)/12., g = w + float(i)*2.399963; vec2 d = vec2(cos(g)*uR.y/uR.x, sin(g))*rp*sqrt(f)*.5; vec3 v = ort(vU+d)-p; float ll = length(v)+1e-4; s += max(0., dot(n,v)/ll-.12)*smoothstep(uRad*1.6, uRad*.4, ll); }
 o = vec4(clamp(1.-s/12.*2.1,0.,1.), 0., 0., 1.); }`;
const WEICHF = `precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tA, tT; uniform vec2 uR; float t(vec2 u){ return texture(tT,u).r; } void main(){ float z = t(vU), s = 0., g = 0.; for(int y=-2;y<=2;y++) for(int x=-2;x<=2;x++){ vec2 u = vU+vec2(x,y)/uR; float k = step(abs(t(u)-z), .0025*(1.-z)*40.+.00002); s += texture(tA,u).r*k; g += k; } o = vec4(s/max(g,1.),0.,0.,1.); }`;
const HELLF = `precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tA; uniform vec2 uR; void main(){ vec3 c = vec3(0.); for(int y=0;y<2;y++) for(int x=0;x<2;x++) c += min(texture(tA, vU+(vec2(x,y)*2.-1.)/uR).rgb, vec3(6.)); c *= .25; float l = max(c.r,max(c.g,c.b)); o = vec4(c*smoothstep(1.05,1.9,l),1.); }`;
const GAUSS = `precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tA; uniform vec2 uD; void main(){ vec3 c = vec3(0.); float g = 0.; for(int i=-8;i<=8;i++){ float w = exp(-float(i*i)/28.); c += texture(tA, vU+uD*float(i)).rgb*w; g += w; } o = vec4(c/g,1.); }`;
const ENDE = `precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tA, tO, tB; uniform vec2 uR; uniform float uDoppel, uWell, uZeit, uBunt, uSatt, uVig, uHell, uBloom, uSchwarz; uniform vec3 uTon;
vec3 neutral(vec3 c){ float x = min(c.r,min(c.g,c.b)), f = x < .08 ? x-6.25*x*x : .04; c -= f; float p = max(c.r,max(c.g,c.b)); if(p < .76) return c; float d = .24, q = 1.-d*d/(p+d-.76); c *= q/p; float g = 1.-1./(.15*(p-q)+1.); return mix(c, vec3(q), g); }
vec3 srgb(vec3 c){ return mix(c*12.92, 1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055, step(.0031308,c)); }
vec3 hol(vec2 u){ vec3 c = texture(tA,u).rgb; float a = texture(tO,u).r; c *= pow(vec3(a), vec3(.82,1.0,1.02)); return c; }
void main(){ vec2 u = vU; if(uWell > 0.) u += vec2(sin(u.y*13.+uZeit*3.1), cos(u.x*9.+uZeit*2.3))*uWell; vec2 z = u-.5; vec3 c;
 if(uBunt > 0.){ vec2 d = z*uBunt; c = vec3(hol(u+d).r, hol(u).g, hol(u-d).b); } else c = hol(u);
 if(uDoppel > 0.) c = mix(c, hol(u+vec2(uDoppel,uDoppel*.25)), .45);
 c += texture(tB,u).rgb*uBloom; c *= uHell*uTon; c *= 1.-uVig*smoothstep(.25,1.1, dot(z*vec2(1.15,1.0),z*vec2(1.15,1.0))*2.6);
 c = neutral(c); float l = dot(c,vec3(.2126,.7152,.0722)); c = mix(vec3(l),c,uSatt); c = srgb(clamp(c,0.,1.)); c = mix(c, c*c*(3.-2.*c), .16); c *= 1.-uSchwarz; o = vec4(c,1.); }`;
export class Studio {
  constructor(canvas) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' }); r.setSize(W, H, false); r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
    const s = this.szene = new THREE.Scene(); s.background = F('#20243a'); this.kam = new THREE.PerspectiveCamera(40, W / H, .05, 60);
    const l = this.sonne = new THREE.DirectionalLight('#ffefdc', 2.45); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 5; l.shadow.bias = -.0004; l.shadow.normalBias = .02; s.add(l, l.target); this.himmel = new THREE.HemisphereLight('#dfe6ff', '#c98f6a', .75); s.add(this.himmel);
    this.gegen = new THREE.DirectionalLight('#9fc0ff', .9); s.add(this.gegen, this.gegen.target); this.licht([0, 1, 0]);
    const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(raum(), .035).texture; s.environmentIntensity = .42;
    const z = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, ...o }); this.rt = z(W, H, { samples: 4, depthBuffer: true, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType) });
    this.ao = z(W / 2, H / 2, { type: THREE.UnsignedByteType }); this.ao2 = z(W / 2, H / 2, { type: THREE.UnsignedByteType }); this.b1 = z(W / 4, H / 4); this.b2 = z(W / 4, H / 4);
    this.qs = new THREE.Scene(); this.qk = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.qs.add(this.q);
    const m = (f, u) => new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: VOLL, fragmentShader: f, uniforms: Object.fromEntries(Object.entries(u).map(([k, v]) => [k, { value: v }])), depthTest: false, depthWrite: false }), R2 = (w, h) => new THREE.Vector2(w, h);
    this.mA = m(AOF, { tT: this.rt.depthTexture, uR: R2(W / 2, H / 2), uPi: new THREE.Matrix4(), uRad: .22, uPy: 1 }); this.mW = m(WEICHF, { tA: this.ao.texture, tT: this.rt.depthTexture, uR: R2(W / 2, H / 2) }); this.mH = m(HELLF, { tA: this.rt.texture, uR: R2(W, H) }); this.mG = m(GAUSS, { tA: null, uD: R2(0, 0) });
    this.mE = m(ENDE, { tA: this.rt.texture, tO: this.ao2.texture, tB: this.b1.texture, uR: R2(W, H), uDoppel: 0, uWell: 0, uZeit: 0, uBunt: 0, uSatt: 1.03, uVig: .30, uHell: 1, uBloom: .55, uSchwarz: 0, uTon: V(1, 1, 1) }); this.u = this.mE.uniforms;
  }
  // Hauptlicht von schräg vorn auf den Punkt z, Schatten nur in diesem Umkreis (r)
  licht(z, r = 2.6, von = [-1.7, 3.6, 3.4]) { const l = this.sonne, c = l.shadow.camera; l.target.position.set(...z); l.position.set(z[0] + von[0], z[1] + von[1], z[2] + von[2]); c.left = c.bottom = -r; c.right = c.top = r; c.near = .3; c.far = 12; c.updateProjectionMatrix(); this.gegen.target.position.set(...z); this.gegen.position.set(z[0] + 2.4, z[1] + 1.6, z[2] - 2.6); }
  blick(p, z, fov = 40, roll = 0) { const k = this.kam; k.position.set(...p); k.up.set(0, 1, 0); k.lookAt(...z); k.rotateZ(roll); k.fov = fov; k.updateProjectionMatrix(); k.updateMatrixWorld(); }
  zug(m, ziel) { this.q.material = m; this.r.setRenderTarget(ziel); this.r.render(this.qs, this.qk); }
  zeichne() { const r = this.r; r.setRenderTarget(this.rt); r.render(this.szene, this.kam); this.mA.uniforms.uPi.value.copy(this.kam.projectionMatrixInverse); this.mA.uniforms.uPy.value = this.kam.projectionMatrix.elements[5]; this.zug(this.mA, this.ao); this.zug(this.mW, this.ao2); this.zug(this.mH, this.b1);
    for (const [a, b, d] of [[this.b1, this.b2, [1.6 / (W / 4), 0]], [this.b2, this.b1, [0, 1.6 / (H / 4)]]]) { this.mG.uniforms.tA.value = a.texture; this.mG.uniforms.uD.value.set(...d); this.zug(this.mG, b); } this.zug(this.mE, null); }
  aufBild(p) { const v = V(...p).project(this.kam); return [(v.x * .5 + .5) * W, (.5 - v.y * .5) * H, v.z < 1]; }
}
// Umgebung für Spiegelungen: warmer Raum mit großen weichen Lampen
function raum() { const s = new THREE.Scene(), b = (w, h, d, f, p, k = 1) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshBasicMaterial({ color: F(f).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...p); s.add(m); }; s.background = F('#8d8596'); b(14, .1, 14, '#a87a5a', [0, -3, 0], .7); b(14, .1, 14, '#f4ead8', [0, 5, 0], .9); b(4.5, .1, 3, '#fff3e0', [-2, 4.8, 3], 7); b(.1, 3.4, 2.6, '#fff0da', [-6, 1.6, 2.5], 5); b(.1, 3, 2.2, '#bcd2ff', [6, 1.4, -1], 3); b(5, 1.6, .1, '#ffe2bd', [0, 1.8, 6.5], 2.2); return s; }
// ---------- Schrift
export const FONT = 'Baloo 2'; export const schrift = (px, w = 800) => `${w} ${px}px "${FONT}"`;
export const breite = (g, t, px) => { g.font = schrift(px); return g.measureText(t).width; };
export const GELB = '#ffd43a', WEISS = '#ffffff', DUNKEL = '#1d1430', ROT = '#ff4f4f';
// fettes Wort mit dunklem Rand und weichem Schatten
export function wort(g, t, x, y, px, o = {}) { g.save(); g.translate(x, y); g.rotate(o.rot || 0); g.scale(o.s ?? 1, o.s ?? 1); g.font = schrift(px); g.textAlign = o.links ? 'left' : 'center'; g.textBaseline = 'alphabetic'; const h = px * .30; g.lineJoin = 'round'; g.shadowColor = 'rgba(15,8,30,.55)'; g.shadowBlur = px * .16; g.shadowOffsetY = px * .07; g.strokeStyle = o.rand || DUNKEL; g.lineWidth = o.dick ?? px * .20; if (g.lineWidth > 0) g.strokeText(t, 0, h); g.shadowColor = 'transparent'; if (o.dick !== 0) g.strokeText(t, 0, h); g.fillStyle = o.farbe || WEISS; g.fillText(t, 0, h); g.restore(); }
// Zeile aus Wörtern, * davor = gelb. alter(i) = Sekunden seit dem Wort (kleiner Hüpfer), sonst alles sofort
export function zeile(g, z, x, y, px, o = {}) { const w = (Array.isArray(z) ? z : z.split(' ').map(t => ({ t: t.replace('*', ''), k: t[0] === '*' }))), l = px * .26, br = w.map(q => breite(g, q.t, px)), ges = br.reduce((a, b) => a + b, 0) + l * (w.length - 1); let a = x - ges / 2; w.forEach((q, i) => { const s = o.s ? o.s(i, q) : 1; if (s > .02) wort(g, q.t, a + br[i] / 2, y, px, { farbe: q.k ? (o.akzent || GELB) : WEISS, s, ...o.wort }); a += br[i] + l; }); return ges; }
// Sprechblase: weiß, rund, Schatten. ziel = Mund (Bildpunkt)
export function blase(g, zeilen, x, y, ziel, o = {}) { const px = o.px || 78, zh = px * 1.0, s = o.s ?? 1; if (s < .02) return; const w = Math.max(...zeilen.map(z => breite(g, z, px))) + px * 1.0, h = zeilen.length * zh + px * .62, r = Math.min(h / 2, px * .72); g.save(); g.translate(x, y); g.scale(s, s); g.rotate(o.rot || 0); const zx = ziel[0] - x, zy = ziel[1] - y, L = Math.hypot(zx, zy) || 1, bx = kl(zx * .45, -w / 2 + r + 22, w / 2 - r - 22), oben = zy < 0 ? -1 : 1, seit = Math.abs(zy) < h / 2;
  const lang = Math.min(1, (o.lang || 120) / Math.max(1, Math.abs(zy) - h / 2)); const sp = [mix(bx, zx, lang * .8), oben * (h / 2 + Math.min(o.lang || 120, Math.max(30, Math.abs(zy) - h / 2)))]; const pfad = () => { g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, r); if (!seit) { g.moveTo(bx - 26, oben * (h / 2 - 4)); g.quadraticCurveTo(bx - 4, oben * (h / 2 + 18), sp[0], sp[1]); g.quadraticCurveTo(bx + 22, oben * (h / 2 + 16), bx + 30, oben * (h / 2 - 4)); } };
  g.shadowColor = 'rgba(15,8,30,.45)'; g.shadowBlur = 26; g.shadowOffsetY = 10; g.fillStyle = o.farbe || WEISS; pfad(); g.fill(); g.shadowColor = 'transparent'; pfad(); g.fill(); g.font = schrift(px); g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillStyle = o.schrift || DUNKEL; zeilen.forEach((z, i) => g.fillText(z, 0, (i - (zeilen.length - 1) / 2) * zh + px * .31)); g.restore(); }
