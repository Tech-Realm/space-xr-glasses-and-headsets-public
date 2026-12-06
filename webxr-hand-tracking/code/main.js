import * as THREE from 'three';
const JOINTS = ['wrist','thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip','index-finger-metacarpal','index-finger-phalanx-proximal','index-finger-phalanx-intermediate','index-finger-phalanx-distal','index-finger-tip','middle-finger-metacarpal','middle-finger-phalanx-proximal','middle-finger-phalanx-intermediate','middle-finger-phalanx-distal','middle-finger-tip','ring-finger-metacarpal','ring-finger-phalanx-proximal','ring-finger-phalanx-intermediate','ring-finger-phalanx-distal','ring-finger-tip','pinky-finger-metacarpal','pinky-finger-phalanx-proximal','pinky-finger-phalanx-intermediate','pinky-finger-phalanx-distal','pinky-finger-tip'];
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.xr.enabled = true;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x0f1319);
const camera = new THREE.PerspectiveCamera(60, 1, 0.01, 50); camera.position.set(0, 1.3, 0); camera.lookAt(0, 1.3, -0.5);
scene.add(new THREE.HemisphereLight(0xffffff, 0x223344, 2));
function fit() { renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
addEventListener('resize', fit); fit();
const geo = new THREE.SphereGeometry(0.008, 12, 8), mat = new THREE.MeshStandardMaterial({ color: 0xffc89a });
const spheres = JOINTS.map(() => { const m = new THREE.Mesh(geo, mat); scene.add(m); return m; });
let pinching = false;
export function updateHand(positions) {          // positions: 25 x [x,y,z] in metres
  positions.forEach((p, i) => spheres[i].position.set(p[0], p[1], p[2]));
  const d = spheres[4].position.distanceTo(spheres[9].position);
  if (!pinching && d < 0.02) { pinching = true; dispatchEvent(new CustomEvent('pinchstart')); }
  else if (pinching && d > 0.035) { pinching = false; dispatchEvent(new CustomEvent('pinchend')); }
  window.__hand = { joints: positions.length, pinching };
}
const sim = await (await fetch('hand.json')).json();
let frames = 0;
renderer.setAnimationLoop((t, frame) => {
  const xrHand = renderer.xr.isPresenting && frame ? renderer.xr.getHand(0) : null;
  if (xrHand && Object.keys(xrHand.joints).length === 25) updateHand(JOINTS.map((j) => xrHand.joints[j].position.toArray()));
  else updateHand(sim.joints.map(([x, y, z]) => [x, y + Math.sin(t / 600) * 0.01, z]));
  renderer.render(scene, camera); if (++frames === 3) window.__ready = true;
});
