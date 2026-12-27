// Profilbild mit Patryk. Bild 1080 x 1920, das Quadrat aus der Mitte wird ausgeschnitten (marke/patryk/bau.js). TikTok schneidet rund, Gesicht bleibt in der Mitte.
import { THREE, Studio, W, H, PI, V } from '../../stil/knete.js'; import { bartek } from '../../stil/familie.js'; import * as K from '../../stil/kueche.js';
const D = new Studio(document.getElementById('c')), S = D.szene, BA = bartek(), wn = K.weissnase(BA); S.add(BA.g);
// Strahlen hinter dem Kopf
const c = Object.assign(document.createElement('canvas'), { width: 1024, height: 1024 }), g = c.getContext('2d'), q = g.createRadialGradient(512, 512, 40, 512, 512, 560); q.addColorStop(0, '#7df0e4'); q.addColorStop(.55, '#22c3cf'); q.addColorStop(1, '#0c86b8'); g.fillStyle = q; g.fillRect(0, 0, 1024, 1024);
g.fillStyle = 'rgba(255,255,255,.17)'; for (let i = 0; i < 14; i++) { const a = i / 14 * PI * 2 + .1, w = PI / 14; g.beginPath(); g.moveTo(512, 512); g.lineTo(512 + 900 * Math.cos(a), 512 + 900 * Math.sin(a)); g.lineTo(512 + 900 * Math.cos(a + w), 512 + 900 * Math.sin(a + w)); g.fill(); }
const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const bg = new THREE.Mesh(new THREE.PlaneGeometry(5.4, 5.4), new THREE.MeshBasicMaterial({ map: t })); S.add(bg);
window.profil = (nase, o = {}) => {
  wn.visible = !!nase; BA.hin([0, 0, 0], 0).ruhe({ rx: -.02, kx: .02, ky: -.10, kz: .10, l: [-.44, .06, .10], r: [.44, .06, .10] }).mimik({ pup: 1, iris: .95, rot: .85, auf: 1.28, hoch: .75, gross: .14, zahn: 1, laune: 1, breit: 1.22, unten: .02, blick: [0, .02] }); BA.g.updateMatrixWorld(true);
  const k = BA.kopfpunkt(0, 0, 0), y = k.y ?? k[1]; bg.position.set(0, y - .02, -1.5); D.blick([.06, y + .10, 2.62], [.02, y + (o.y ?? .03), 0], o.f ?? 45, 0); D.licht([0, y, 0], 1.8, [-1.5, 2.6, 3.4]); D.u.uVig.value = 0; D.u.uHell.value = 1.07; D.zeichne(); return D.r.domElement.toDataURL('image/png');
}; window.bereit = 1;
