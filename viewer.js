// Turnable 3D view. One skinned body is shared by every exercise; each exercise file brings its motion and equipment.
import * as T from 'three';
import { OrbitControls } from './vendor/addons/controls/OrbitControls.js';
import { GLTFLoader } from './vendor/addons/loaders/GLTFLoader.js';

const SKIN = new T.Color(0x8d9499), RED = new T.Color(0xc62f27);

export async function createViewer(canvas) {
  const loader = new GLTFLoader(), base = new URL('.', import.meta.url).href;
  const [bodyFile, groups] = await Promise.all([loader.loadAsync(base + '3d/body.glb'), fetch(base + '3d/muscles.json').then(r => r.json())]);
  const renderer = new T.WebGLRenderer({ canvas, antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
  renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  const scene = new T.Scene(); scene.background = new T.Color(0xe9eae7);
  scene.add(new T.HemisphereLight(0xffffff, 0xb9bcb8, 1.5));
  const key = new T.DirectionalLight(0xffffff, 2.6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 6; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.012;
  Object.assign(key.shadow.camera, { left: -1.8, right: 1.8, top: 2.4, bottom: -1.6, near: .5, far: 9 });
  const rim = new T.DirectionalLight(0xffffff, 1.3); scene.add(key, key.target, rim, rim.target);
  const floor = new T.Mesh(new T.CircleGeometry(12, 48), new T.ShadowMaterial({ opacity: .22 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const camera = new T.PerspectiveCamera(30, 1.6, .05, 40), controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true; controls.minDistance = 1; controls.maxDistance = 8; controls.maxPolarAngle = Math.PI * .53;

  const root = new T.Group(); root.add(bodyFile.scene); scene.add(root);
  let mesh; bodyFile.scene.traverse(o => { if (o.isSkinnedMesh) mesh = o });
  mesh.frustumCulled = false; mesh.castShadow = mesh.receiveShadow = true;
  const geo = mesh.geometry, info = geo.getAttribute('color_1') ?? geo.getAttribute('color'), n = info.count;
  const muscle = new Int16Array(n), mask = new Float32Array(n), crease = new Float32Array(n);
  for (let i = 0; i < n; i++) { muscle[i] = Math.round(info.getX(i) * 255); mask[i] = info.getY(i); crease[i] = info.getZ(i) }
  const color = new T.BufferAttribute(new Float32Array(n * 3), 3); geo.setAttribute('color', color);
  mesh.material = new T.MeshStandardMaterial({ vertexColors: true, roughness: .55, metalness: 0 });
  function paint(x) {
    const level = groups.map(g => x.primary_muscles.includes(g) ? 1 : x.secondary_muscles.includes(g) ? .4 : 0), c = new T.Color();
    for (let i = 0; i < n; i++) { c.copy(SKIN).lerp(RED, (level[muscle[i]] ?? 0) * mask[i]).multiplyScalar(.64 + .36 * crease[i]); color.setXYZ(i, c.r, c.g, c.b) }
    color.needsUpdate = true;
  }

  let mixer, equipment, length = 1, time = 0, last = 0, raf = 0;
  const api = { playing: true, speed: 1, seek(p) { time = p * length }, stop() { cancelAnimationFrame(raf); raf = 0 }, load };
  function dispose(o) { o.traverse(m => { if (m.isMesh) { m.geometry.dispose(); m.material.dispose() } }) }
  async function load(x, model, keep, current) {
    const file = await loader.loadAsync(base + model);
    if (!current()) return;
    if (mixer) { mixer.stopAllAction(); mixer.uncacheRoot(root) }
    if (equipment) { root.remove(equipment); dispose(equipment) }
    // bones that do not move have no track, so start from this file's own pose
    const rig = file.scene.getObjectByName(bodyFile.scene.children[0].name);
    rig.traverse(b => { const o = bodyFile.scene.getObjectByName(b.name); if (o && o !== mesh) { o.position.copy(b.position); o.quaternion.copy(b.quaternion); o.scale.copy(b.scale) } });
    rig.removeFromParent(); equipment = file.scene;
    equipment.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true }); root.add(equipment);
    mixer = new T.AnimationMixer(root); length = Math.max(...file.animations.map(a => a.duration));
    for (const a of file.animations) { a.duration = length; mixer.clipAction(a).play() }
    if (!keep) {
      time = 0; paint(x);
      const { position: p, target: t, lens } = x.camera;
      camera.fov = 2 * Math.atan(10.125 / lens) * 180 / Math.PI * 1.06; camera.position.set(...p); controls.target.set(...t); controls.update();
      const d = camera.position.clone().sub(controls.target).setY(0).normalize(), s = new T.Vector3(0, 1, 0).cross(d);
      key.target.position.set(...t); key.position.set(...t).addScaledVector(s, 2.6).addScaledVector(d, 1.3).add(new T.Vector3(0, 3, 0));
      rim.target.position.set(...t); rim.position.set(...t).addScaledVector(s, -2.2).addScaledVector(d, -2).add(new T.Vector3(0, 1.6, 0));
    }
    if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame) }
  }
  function frame(now) {
    raf = requestAnimationFrame(frame);
    const w = canvas.clientWidth, h = canvas.clientHeight, r = renderer.getPixelRatio();
    if (w && h && (canvas.width !== Math.floor(w * r) || canvas.height !== Math.floor(h * r))) { renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix() }
    const dt = Math.min(.1, (now - last) / 1000); last = now;
    if (api.playing) time = (time + dt * api.speed) % length;
    mixer.setTime(Math.min(time, length - 1e-4));
    dispatchEvent(new CustomEvent('rep', { detail: time / length }));
    controls.update(); renderer.render(scene, camera);
  }
  return api;
}
