import * as THREE from 'three';
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.xr.enabled = true;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(60, 1, 0.05, 100);
camera.position.set(0, 1.6, 2);
scene.add(new THREE.HemisphereLight(0xffffff, 0x334455, 2));
const cube = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.3, 0.3), new THREE.MeshStandardMaterial({ color: 0x55ccff }));
cube.position.set(0, 1.4, -1); scene.add(cube);
const floor = new THREE.Mesh(new THREE.CircleGeometry(3, 48), new THREE.MeshStandardMaterial({ color: 0x223040 }));
floor.rotation.x = -Math.PI / 2; scene.add(floor);
function fit() { renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
addEventListener('resize', fit); fit();
window.__xr = { mode: 'inline', supported: { vr: false, ar: false } };
const state = document.getElementById('xrstate');
async function detect() {
  if (!('xr' in navigator)) { state.textContent = 'WebXR not available: inline view'; return; }
  for (const [key, mode] of [['vr', 'immersive-vr'], ['ar', 'immersive-ar']]) {
    try { window.__xr.supported[key] = await navigator.xr.isSessionSupported(mode); } catch { window.__xr.supported[key] = false; }
    document.getElementById(key).hidden = !window.__xr.supported[key];
  }
  state.textContent = (window.__xr.supported.vr || window.__xr.supported.ar) ? '' : 'No immersive mode on this device: inline view';
}
async function start(mode) {
  const session = await navigator.xr.requestSession(mode, { optionalFeatures: ['local-floor', 'hand-tracking'] });
  try { renderer.xr.setReferenceSpaceType('local-floor'); await renderer.xr.setSession(session); }
  catch { renderer.xr.setReferenceSpaceType('local'); await renderer.xr.setSession(session); }
  window.__xr.mode = mode; scene.background = mode === 'immersive-ar' ? null : new THREE.Color(0x101520);
  session.addEventListener('end', () => { window.__xr.mode = 'inline'; });
}
document.getElementById('vr').onclick = () => start('immersive-vr');
document.getElementById('ar').onclick = () => start('immersive-ar');
scene.background = new THREE.Color(0x101520);
let frames = 0;
renderer.setAnimationLoop((t) => { cube.rotation.y = t / 1000; renderer.render(scene, camera); if (++frames === 3) window.__ready = true; });
detect().then(() => { window.__xr.detected = true; });
