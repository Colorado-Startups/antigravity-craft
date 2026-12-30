import * as THREE from "./vendor/three.module.min.js";

const REPO_BASE = "https://github.com/Colorado-Startups/antigravity-craft/blob/main/02_challenges/";

const PALETTE = {
  inkFloor: 0x001970,
  inkMid: 0x1e3385,
  ground: 0xf6f7fb,
  canopyGlass: 0xcbe0ff,
  redRocks: 0xfd7276,
  stateRed: 0xc3002f,
  violetDeep: 0x5636d6,
  goldDeep: 0x8a6212,
  gridLine: 0xd0d9ec,
};

const FORM_META = {
  benchtop_core: {
    label: "Benchtop Core · 180 x 180 x 120 mm · Combined Kit v1",
    clock: "Clock 1 / 2 · Buildable Today",
    horizon: false,
    camRadius: 5.8,
    camElev: 0.4,
    camAzim: 0.72,
  },
  personal_silent_craft: {
    label: "Personal Silent Craft · 1 to 2 Person Ducted VTOL",
    clock: "Clock 2 / 3 · Quiet Commuter Bridge",
    horizon: false,
    camRadius: 8.6,
    camElev: 0.34,
    camAzim: 0.88,
  },
  regional_field_craft: {
    label: "Regional Field Craft · Wingless Lifting-Body Concept",
    clock: "Clock 3 · Unproven Horizon Theory",
    horizon: true,
    camRadius: 9.8,
    camElev: 0.36,
    camAzim: 0.65,
  },
};

const SUBSYSTEMS = [
  {
    id: "ead",
    name: "EAD / Plasma Flow Control",
    tag: "CH-01",
    colorHex: "#FD7276",
    clock: "Clock 1 (MIT lab) -> Clock 2 (ducted rigs)",
    body: "Electroaerodynamic ionic-wind emitter-collector grids push neutral air molecules with zero moving parts. Produces 0.0 N thrust in vacuum and does not constitute antigravity.",
    goal: "T/P = 1 / v_i (0 N vacuum)",
    file: "CH-01_ead_thrust_density_and_efficiency.md",
  },
  {
    id: "torsion",
    name: "Torsion Null-Test Rig",
    tag: "CH-02",
    colorHex: "#8A6212",
    clock: "Clock 1 / 2 Metrology Core",
    body: "Faraday-shielded torsion balance inspired by TU Dresden SpaceDrive practices. Isolates thermal drift, Earth-field Lorentz cable forces, residual gas, and seismic noise in microNewtons.",
    goal: ">= 5x systematic floor",
    file: "CH-02_open_torsion_balance_null_metrology.md",
  },
  {
    id: "safety",
    name: "HV, Ozone & Airspace Gate",
    tag: "CH-03 / CH-07",
    colorHex: "#C3002F",
    clock: "Mandatory Safety Interlock",
    body: "Enclosed 20 to 40 kV DC interlocks, bleed resistors, active scrubbing below OSHA 0.1 ppm 8-hr TWA / NIOSH 0.1 ppm ozone ceiling, plus FAA Part 107 / Part 194 SFAR No. 120 compliance.",
    goal: "< 0.1 ppm O3, 0 faults",
    file: "CH-03_high_voltage_power_and_ozone_mitigation.md",
  },
  {
    id: "acoustics",
    name: "Silent Metamaterial Ducts",
    tag: "CH-04",
    colorHex: "#001970",
    clock: "Clock 2 / 3 Acoustic Bridge",
    body: "Tandem ducted electric propulsors paired with acoustic-metamaterial liners aim to push blade-passage noise down at commuter scale. Whisper Aero eQ120 measured 34.1 dBA at 100 ft on a 5-inch unit.",
    goal: "Sub-35 dBA goal at 100 ft",
    file: "CH-04_acoustic_metamaterial_silent_propulsion.md",
  },
  {
    id: "cryo_mhd",
    name: "YBCO Cryo & MHD Coils",
    tag: "CH-05 / CH-06",
    colorHex: "#5636D6",
    clock: "Clock 1 (77 K pinning) / Clock 3 (MHD)",
    body: "77 K YBCO/REBCO flux pinning provides electromagnetic levitation over a magnet track with unsealed LN2 O2-depletion safety. Atmospheric MHD lift and gravitational shielding remain unproven.",
    goal: "B^2 / (2 mu_0) pinning",
    file: "CH-05_superconducting_flux_pinning_and_cryo_mass.md",
  },
];

const canvas = document.getElementById("scene-canvas");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.background = new THREE.Color(PALETTE.ground);

const camera = new THREE.PerspectiveCamera(38, 16 / 9, 0.1, 100);

// Sunlit Colorado lighting with zero dark clipping.
scene.add(new THREE.HemisphereLight(0xffffff, 0xcad6f0, 1.4));
const keyLight = new THREE.DirectionalLight(0xffffff, 1.45);
keyLight.position.set(8, 12, 9);
scene.add(keyLight);
const rimLight = new THREE.DirectionalLight(0xc2d5ff, 0.85);
rimLight.position.set(-7, 6, -8);
scene.add(rimLight);

const grid = new THREE.GridHelper(18, 18, 0xb8c6e2, PALETTE.gridLine);
grid.position.y = -1.75;
scene.add(grid);

const rootGroup = new THREE.Group();
scene.add(rootGroup);

const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();

let currentForm = "benchtop_core";
let selectedSubsystem = "ead";
let explodeFactor = 0.18;
let pulsesOn = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
let animatedPulses = [];
let explodableParts = [];
let interactiveMeshes = [];

const orbit = {
  radius: FORM_META.benchtop_core.camRadius,
  azim: FORM_META.benchtop_core.camAzim,
  elev: FORM_META.benchtop_core.camElev,
  dragging: false,
  lastX: 0,
  lastY: 0,
  moved: false,
};

function updateCamera() {
  const x = orbit.radius * Math.cos(orbit.elev) * Math.sin(orbit.azim);
  const y = orbit.radius * Math.sin(orbit.elev);
  const z = orbit.radius * Math.cos(orbit.elev) * Math.cos(orbit.azim);
  camera.position.set(x, y, z);
  camera.lookAt(0, 0.05, 0);
}

function resizeRenderer() {
  const rect = canvas.parentElement.getBoundingClientRect();
  const w = Math.max(300, Math.floor(rect.width));
  const h = Math.max(380, Math.floor(rect.height));
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}

function clearGroup(group) {
  while (group.children.length > 0) {
    const child = group.children[group.children.length - 1];
    group.remove(child);
    if (child.geometry) child.geometry.dispose();
    if (child.material) {
      if (Array.isArray(child.material)) child.material.forEach((m) => m.dispose());
      else child.material.dispose();
    }
  }
  animatedPulses = [];
  explodableParts = [];
  interactiveMeshes = [];
}

function tagPart(mesh, subsystemId, explodeVec, highlightEmissive = null) {
  mesh.userData.subsystemId = subsystemId;
  mesh.userData.basePos = mesh.position.clone();
  mesh.userData.explodeVec = explodeVec.clone();
  if (mesh.material && "emissive" in mesh.material) {
    mesh.userData.baseEmissiveHex = mesh.material.emissive.getHex();
    mesh.userData.baseEmissiveIntensity = mesh.material.emissiveIntensity;
    mesh.userData.highlightEmissiveHex =
      highlightEmissive !== null ? highlightEmissive : mesh.material.emissive.getHex() || 0x3b52b5;
  }
  explodableParts.push(mesh);
  interactiveMeshes.push(mesh);
  return mesh;
}

function makeFloorMat() {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.inkFloor,
    metalness: 0.62,
    roughness: 0.3,
  });
}

function makeMidMat() {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.inkMid,
    metalness: 0.52,
    roughness: 0.35,
  });
}

function makeGlassMat(emissiveHex, strength = 0.25) {
  return new THREE.MeshPhysicalMaterial({
    color: PALETTE.canopyGlass,
    emissive: emissiveHex,
    emissiveIntensity: strength,
    roughness: 0.14,
    metalness: 0.05,
    transparent: true,
    opacity: 0.78,
    clearcoat: 1.0,
  });
}

function makeAccentMat(hex, emissiveStrength = 0.35, metal = 0.35, rough = 0.28) {
  return new THREE.MeshStandardMaterial({
    color: hex,
    emissive: hex,
    emissiveIntensity: emissiveStrength,
    metalness: metal,
    roughness: rough,
  });
}

function addLinearPulse(start, end, colorHex, speed, phase) {
  const geo = new THREE.SphereGeometry(0.056, 12, 12);
  const mat = new THREE.MeshBasicMaterial({ color: colorHex });
  const sphere = new THREE.Mesh(geo, mat);
  rootGroup.add(sphere);
  animatedPulses.push({ mode: "linear", mesh: sphere, start, end, speed, phase });
}

function addOrbitPulse(radius, y, colorHex, speed, phase) {
  const geo = new THREE.SphereGeometry(0.068, 12, 12);
  const mat = new THREE.MeshBasicMaterial({ color: colorHex });
  const sphere = new THREE.Mesh(geo, mat);
  rootGroup.add(sphere);
  animatedPulses.push({ mode: "orbit", mesh: sphere, radius, y, speed, phase });
}

function buildBenchtopCore() {
  // 180 x 180 x 120 mm open cage proportions (2.4 x 1.6 x 2.4 scene units)
  const w = 2.4;
  const h = 1.6;
  const d = 2.4;
  const postR = 0.075;

  // Base tray and upper frame ring (safety interlocked chassis)
  const basePlate = new THREE.Mesh(new THREE.BoxGeometry(w, 0.1, d), makeFloorMat());
  basePlate.position.set(0, -h / 2, 0);
  rootGroup.add(tagPart(basePlate, "safety", new THREE.Vector3(0, -0.75, 0), PALETTE.stateRed));

  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      const post = new THREE.Mesh(new THREE.BoxGeometry(postR * 2, h, postR * 2), makeFloorMat());
      post.position.set(sx * (w / 2 - postR), 0, sz * (d / 2 - postR));
      rootGroup.add(tagPart(post, "safety", new THREE.Vector3(sx * 0.45, 0, sz * 0.45), PALETTE.stateRed));
    }
    const railX = new THREE.Mesh(new THREE.BoxGeometry(w, 0.09, 0.12), makeMidMat());
    railX.position.set(0, h / 2, sx * (d / 2 - 0.06));
    rootGroup.add(tagPart(railX, "safety", new THREE.Vector3(0, 0.7, sx * 0.35), PALETTE.stateRed));

    const railZ = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.09, d), makeMidMat());
    railZ.position.set(sx * (w / 2 - 0.06), h / 2, 0);
    rootGroup.add(tagPart(railZ, "safety", new THREE.Vector3(sx * 0.35, 0.7, 0), PALETTE.stateRed));
  }

  // Multi-wire EAD emitter-collector grid in upper bay
  for (let i = -2; i <= 2; i++) {
    const z = i * 0.38;
    const emitter = new THREE.Mesh(
      new THREE.CylinderGeometry(0.018, 0.018, 1.95, 12),
      makeAccentMat(PALETTE.goldDeep, 0.25, 0.85, 0.22)
    );
    emitter.rotation.z = Math.PI / 2;
    emitter.position.set(0, 0.62, z);
    rootGroup.add(tagPart(emitter, "ead", new THREE.Vector3(0, 0.9, z * 0.18), PALETTE.redRocks));

    const collector = new THREE.Mesh(
      new THREE.BoxGeometry(1.9, 0.12, 0.08),
      makeAccentMat(PALETTE.redRocks, 0.32, 0.25, 0.28)
    );
    collector.position.set(0, 0.34, z);
    rootGroup.add(tagPart(collector, "ead", new THREE.Vector3(0, 0.55, z * 0.18), PALETTE.redRocks));

    if (i % 2 === 0) {
      addLinearPulse(new THREE.Vector3(-0.6 + i * 0.2, 0.62, z), new THREE.Vector3(-0.6 + i * 0.2, 0.05, z), PALETTE.redRocks, 0.72, (i + 2) * 0.18);
      addLinearPulse(new THREE.Vector3(0.55 - i * 0.15, 0.62, z), new THREE.Vector3(0.55 - i * 0.15, 0.05, z), PALETTE.stateRed, 0.64, (i + 2) * 0.27);
    }
  }

  // Faraday-shielded torsion balance beam & suspension fiber
  const shieldCollar = new THREE.Mesh(
    new THREE.TorusGeometry(0.95, 0.055, 14, 48),
    makeMidMat()
  );
  shieldCollar.rotation.x = Math.PI / 2;
  shieldCollar.position.set(0, -0.05, 0);
  rootGroup.add(tagPart(shieldCollar, "torsion", new THREE.Vector3(0, 0.05, 0.65), PALETTE.goldDeep));

  const fiber = new THREE.Mesh(
    new THREE.CylinderGeometry(0.015, 0.015, 0.75, 10),
    makeAccentMat(PALETTE.goldDeep, 0.2, 0.75, 0.25)
  );
  fiber.position.set(0, 0.18, 0);
  rootGroup.add(tagPart(fiber, "torsion", new THREE.Vector3(0, 0.2, 0), PALETTE.goldDeep));

  const torsionBeam = new THREE.Mesh(
    new THREE.BoxGeometry(1.75, 0.07, 0.12),
    makeAccentMat(PALETTE.goldDeep, 0.35, 0.68, 0.26)
  );
  torsionBeam.position.set(0, -0.1, 0);
  rootGroup.add(tagPart(torsionBeam, "torsion", new THREE.Vector3(0, 0.05, 0.25), PALETTE.goldDeep));

  for (const sx of [-0.82, 0.82]) {
    const mass = new THREE.Mesh(
      new THREE.CylinderGeometry(0.14, 0.14, 0.12, 24),
      makeAccentMat(PALETTE.goldDeep, 0.28, 0.72, 0.24)
    );
    mass.position.set(sx, -0.1, 0);
    rootGroup.add(tagPart(mass, "torsion", new THREE.Vector3(sx * 0.45, 0.05, 0.25), PALETTE.goldDeep));
  }

  // Modular YBCO 77 K flux-pinning cryo bay below the torsion rig
  const cryoTrack = new THREE.Mesh(
    new THREE.CylinderGeometry(0.56, 0.62, 0.2, 36),
    makeFloorMat()
  );
  cryoTrack.position.set(0, -0.64, 0);
  rootGroup.add(tagPart(cryoTrack, "cryo_mhd", new THREE.Vector3(0, -0.45, 0), PALETTE.violetDeep));

  const ybcoPuck = new THREE.Mesh(
    new THREE.CylinderGeometry(0.36, 0.36, 0.16, 36),
    makeAccentMat(PALETTE.violetDeep, 0.55, 0.35, 0.22)
  );
  ybcoPuck.position.set(0, -0.42, 0);
  rootGroup.add(tagPart(ybcoPuck, "cryo_mhd", new THREE.Vector3(0, -0.15, 0), PALETTE.violetDeep));

  // Corner HV interlock beacon
  const beacon = new THREE.Mesh(
    new THREE.SphereGeometry(0.11, 18, 18),
    makeAccentMat(PALETTE.stateRed, 0.65, 0.2, 0.2)
  );
  beacon.position.set(w / 2 - 0.18, h / 2 + 0.14, d / 2 - 0.18);
  rootGroup.add(tagPart(beacon, "safety", new THREE.Vector3(0.45, 0.9, 0.45), PALETTE.stateRed));

  addOrbitPulse(0.48, -0.5, PALETTE.violetDeep, 1.3, 0.0);
  addOrbitPulse(0.48, -0.5, PALETTE.redRocks, 1.3, Math.PI);
}

function buildPersonalSilentCraft() {
  // Central streamlined 1 to 2 person fuselage & canopy
  const chassis = new THREE.Mesh(
    new THREE.BoxGeometry(1.55, 0.55, 3.1),
    makeFloorMat()
  );
  chassis.position.set(0, 0.0, 0);
  rootGroup.add(tagPart(chassis, "safety", new THREE.Vector3(0, -0.3, 0), PALETTE.stateRed));

  const canopy = new THREE.Mesh(
    new THREE.SphereGeometry(0.76, 32, 24),
    makeGlassMat(PALETTE.violetDeep, 0.18)
  );
  canopy.scale.set(0.95, 0.72, 1.65);
  canopy.position.set(0, 0.48, 0.05);
  rootGroup.add(tagPart(canopy, "safety", new THREE.Vector3(0, 0.95, 0), PALETTE.stateRed));

  // Tandem landing skids
  for (const sx of [-0.72, 0.72]) {
    const skid = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.75, 16), makeMidMat());
    skid.rotation.x = Math.PI / 2;
    skid.position.set(sx, -0.68, 0);
    rootGroup.add(tagPart(skid, "safety", new THREE.Vector3(sx * 0.4, -0.8, 0), PALETTE.stateRed));

    for (const sz of [-0.75, 0.75]) {
      const strut = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.5, 0.12), makeMidMat());
      strut.position.set(sx * 0.9, -0.42, sz);
      rootGroup.add(tagPart(strut, "safety", new THREE.Vector3(sx * 0.35, -0.55, 0), PALETTE.stateRed));
    }
  }

  // Tandem front & rear acoustic-metamaterial ducted shrouds
  for (const sz of [-1.75, 1.75]) {
    const shroud = new THREE.Mesh(
      new THREE.TorusGeometry(1.12, 0.24, 20, 56),
      makeFloorMat()
    );
    shroud.rotation.x = Math.PI / 2;
    shroud.position.set(0, -0.05, sz);
    rootGroup.add(tagPart(shroud, "acoustics", new THREE.Vector3(0, -0.1, sz * 0.52), PALETTE.inkMid));

    const liner = new THREE.Mesh(
      new THREE.TorusGeometry(0.92, 0.09, 16, 48),
      makeAccentMat(PALETTE.violetDeep, 0.38, 0.3, 0.25)
    );
    liner.rotation.x = Math.PI / 2;
    liner.position.set(0, -0.05, sz);
    rootGroup.add(tagPart(liner, "acoustics", new THREE.Vector3(0, 0.35, sz * 0.52), PALETTE.violetDeep));

    const hub = new THREE.Mesh(
      new THREE.CylinderGeometry(0.2, 0.2, 0.22, 24),
      makeAccentMat(PALETTE.goldDeep, 0.3, 0.65, 0.25)
    );
    hub.position.set(0, -0.05, sz);
    rootGroup.add(tagPart(hub, "acoustics", new THREE.Vector3(0, 0.25, sz * 0.52), PALETTE.goldDeep));

    for (let b = 0; b < 6; b++) {
      const ang = (b / 6) * Math.PI * 2;
      const blade = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.035, 0.14), makeMidMat());
      blade.position.set(Math.cos(ang) * 0.48, -0.05, sz + Math.sin(ang) * 0.48);
      blade.rotation.y = -ang;
      rootGroup.add(tagPart(blade, "acoustics", new THREE.Vector3(0, 0.25, sz * 0.52), PALETTE.inkMid));
    }

    addLinearPulse(new THREE.Vector3(-0.4, 0.28, sz), new THREE.Vector3(-0.4, -0.85, sz), PALETTE.violetDeep, 0.85, sz > 0 ? 0.0 : 0.45);
    addLinearPulse(new THREE.Vector3(0.4, 0.28, sz), new THREE.Vector3(0.4, -0.85, sz), PALETTE.redRocks, 0.85, sz > 0 ? 0.3 : 0.75);
  }

  // Longitudinal EAD / plasma flow-control rails along both flanks
  for (const sx of [-1.08, 1.08]) {
    const rail = new THREE.Mesh(
      new THREE.BoxGeometry(0.11, 0.12, 3.6),
      makeAccentMat(PALETTE.redRocks, 0.5, 0.25, 0.26)
    );
    rail.position.set(sx, 0.2, 0);
    rootGroup.add(tagPart(rail, "ead", new THREE.Vector3(sx * 0.75, 0.35, 0), PALETTE.redRocks));

    addLinearPulse(new THREE.Vector3(sx, 0.26, 1.65), new THREE.Vector3(sx, 0.26, -1.65), PALETTE.redRocks, 0.75, sx > 0 ? 0.0 : 0.5);
  }

  // Internal removable Benchtop Core metrology payload module
  const coreBay = new THREE.Mesh(
    new THREE.BoxGeometry(0.58, 0.36, 0.58),
    makeAccentMat(PALETTE.goldDeep, 0.32, 0.58, 0.28)
  );
  coreBay.position.set(0, -0.18, 0);
  rootGroup.add(tagPart(coreBay, "torsion", new THREE.Vector3(0, -0.9, 0), PALETTE.goldDeep));
}

function buildRegionalFieldCraft() {
  // Wingless saucer / lifting-body shell (Clock 3 unproven horizon theory)
  const lowerHull = new THREE.Mesh(
    new THREE.SphereGeometry(2.6, 48, 24),
    makeFloorMat()
  );
  lowerHull.scale.set(1.0, 0.19, 1.0);
  lowerHull.position.set(0, -0.18, 0);
  rootGroup.add(tagPart(lowerHull, "acoustics", new THREE.Vector3(0, -0.45, 0), PALETTE.inkMid));

  const upperHull = new THREE.Mesh(
    new THREE.SphereGeometry(2.35, 48, 24),
    makeMidMat()
  );
  upperHull.scale.set(1.0, 0.24, 1.0);
  upperHull.position.set(0, 0.12, 0);
  rootGroup.add(tagPart(upperHull, "acoustics", new THREE.Vector3(0, 0.55, 0), PALETTE.inkMid));

  const cupola = new THREE.Mesh(
    new THREE.SphereGeometry(0.95, 36, 22),
    makeGlassMat(PALETTE.violetDeep, 0.25)
  );
  cupola.scale.set(1.0, 0.56, 1.0);
  cupola.position.set(0, 0.52, 0);
  rootGroup.add(tagPart(cupola, "safety", new THREE.Vector3(0, 1.2, 0), PALETTE.stateRed));

  // Outer plasma boundary-layer EAD collar
  const outerCollar = new THREE.Mesh(
    new THREE.TorusGeometry(2.58, 0.11, 18, 72),
    makeAccentMat(PALETTE.redRocks, 0.55, 0.2, 0.24)
  );
  outerCollar.rotation.x = Math.PI / 2;
  outerCollar.position.set(0, -0.02, 0);
  rootGroup.add(tagPart(outerCollar, "ead", new THREE.Vector3(0, 0.05, 0), PALETTE.redRocks));

  // Concentric toroidal MHD coil rings (horizon concept)
  const mhdOuter = new THREE.Mesh(
    new THREE.TorusGeometry(1.92, 0.16, 20, 64),
    makeAccentMat(PALETTE.violetDeep, 0.5, 0.35, 0.24)
  );
  mhdOuter.rotation.x = Math.PI / 2;
  mhdOuter.position.set(0, 0.36, 0);
  rootGroup.add(tagPart(mhdOuter, "cryo_mhd", new THREE.Vector3(0, 0.85, 0), PALETTE.violetDeep));

  const mhdInner = new THREE.Mesh(
    new THREE.TorusGeometry(1.22, 0.13, 18, 56),
    makeAccentMat(PALETTE.violetDeep, 0.58, 0.35, 0.22)
  );
  mhdInner.rotation.x = Math.PI / 2;
  mhdInner.position.set(0, -0.58, 0);
  rootGroup.add(tagPart(mhdInner, "cryo_mhd", new THREE.Vector3(0, -0.85, 0), PALETTE.violetDeep));

  // Central flux-pinning cryostat bay & null-telemetry module
  const cryostat = new THREE.Mesh(
    new THREE.CylinderGeometry(0.82, 0.96, 0.44, 40),
    makeAccentMat(PALETTE.goldDeep, 0.35, 0.65, 0.26)
  );
  cryostat.position.set(0, -0.68, 0);
  rootGroup.add(tagPart(cryostat, "torsion", new THREE.Vector3(0, -1.15, 0), PALETTE.goldDeep));

  addOrbitPulse(2.65, -0.02, PALETTE.redRocks, 0.9, 0.0);
  addOrbitPulse(2.65, -0.02, PALETTE.stateRed, 0.9, Math.PI * 0.66);
  addOrbitPulse(2.65, -0.02, PALETTE.redRocks, 0.9, Math.PI * 1.33);
  addOrbitPulse(1.92, 0.36, PALETTE.violetDeep, -1.2, 0.25);
  addOrbitPulse(1.92, 0.36, PALETTE.violetDeep, -1.2, Math.PI + 0.25);
}

function applyExplode() {
  for (const part of explodableParts) {
    part.position.copy(part.userData.basePos).addScaledVector(part.userData.explodeVec, explodeFactor);
  }
}

function applyHighlight() {
  for (const mesh of interactiveMeshes) {
    const isHit = mesh.userData.subsystemId === selectedSubsystem;
    if (mesh.material && "emissive" in mesh.material && "baseEmissiveHex" in mesh.userData) {
      if (isHit) {
        mesh.material.emissive.setHex(mesh.userData.highlightEmissiveHex);
        mesh.material.emissiveIntensity = Math.max(mesh.userData.baseEmissiveIntensity + 0.38, 0.58);
      } else {
        mesh.material.emissive.setHex(mesh.userData.baseEmissiveHex);
        mesh.material.emissiveIntensity = mesh.userData.baseEmissiveIntensity;
      }
    }
  }
  document.querySelectorAll(".sub-btn").forEach((btn) => {
    const selected = btn.dataset.id === selectedSubsystem;
    btn.classList.toggle("selected", selected);
    btn.setAttribute("aria-pressed", String(selected));
  });
}

function showSubsystemDetail(id) {
  selectedSubsystem = id;
  const sub = SUBSYSTEMS.find((s) => s.id === id) || SUBSYSTEMS[0];
  document.getElementById("detail-clock").textContent = sub.clock;
  document.getElementById("detail-title").textContent = sub.name;
  document.getElementById("detail-body").textContent = sub.body;
  document.getElementById("detail-goal").textContent = sub.goal;
  document.getElementById("detail-challenge").textContent = sub.tag;
  document.getElementById("detail-link").href = `${REPO_BASE}${sub.file}`;
  applyHighlight();
}

function buildForm(formKey) {
  currentForm = formKey;
  clearGroup(rootGroup);
  if (formKey === "benchtop_core") buildBenchtopCore();
  else if (formKey === "personal_silent_craft") buildPersonalSilentCraft();
  else buildRegionalFieldCraft();

  const meta = FORM_META[formKey];
  document.getElementById("form-badge").textContent = meta.label;
  const clockBadge = document.getElementById("clock-badge");
  clockBadge.textContent = meta.clock;
  clockBadge.classList.toggle("badge-horizon", meta.horizon);

  rootGroup.rotation.y = 0;
  orbit.radius = meta.camRadius;
  orbit.elev = meta.camElev;
  orbit.azim = meta.camAzim;
  updateCamera();
  applyExplode();
  applyHighlight();

  document.querySelectorAll(".tab").forEach((tab) => {
    const active = tab.dataset.form === formKey;
    tab.classList.toggle("active", active);
    tab.setAttribute("aria-selected", String(active));
  });
}

function populateSidebar() {
  const list = document.getElementById("subsystem-list");
  list.replaceChildren();
  for (const sub of SUBSYSTEMS) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "sub-btn";
    btn.dataset.id = sub.id;
    btn.setAttribute("aria-pressed", String(sub.id === selectedSubsystem));

    const left = document.createElement("span");
    left.className = "sub-label";

    const dot = document.createElement("span");
    dot.className = "dot";
    dot.style.backgroundColor = sub.colorHex;
    left.appendChild(dot);
    left.appendChild(document.createTextNode(sub.name));

    const tag = document.createElement("span");
    tag.className = "tag";
    tag.textContent = sub.tag;

    btn.appendChild(left);
    btn.appendChild(tag);
    btn.addEventListener("click", () => showSubsystemDetail(sub.id));
    list.appendChild(btn);
  }
}

document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => buildForm(tab.dataset.form));
});

const explodeRange = document.getElementById("explode-range");
const explodeValue = document.getElementById("explode-value");
explodeRange.addEventListener("input", () => {
  explodeFactor = Number(explodeRange.value) / 100;
  explodeValue.textContent = `${explodeRange.value}%`;
  applyExplode();
});

const togglePulsesBtn = document.getElementById("toggle-pulses");
function syncPulseBtn() {
  togglePulsesBtn.setAttribute("aria-pressed", String(pulsesOn));
  togglePulsesBtn.textContent = pulsesOn ? "Pulses: On" : "Pulses: Off";
}
togglePulsesBtn.addEventListener("click", () => {
  pulsesOn = !pulsesOn;
  syncPulseBtn();
});
syncPulseBtn();

const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
reducedMotionQuery.addEventListener("change", (ev) => {
  if (ev.matches) {
    pulsesOn = false;
    syncPulseBtn();
  }
});

document.getElementById("reset-camera").addEventListener("click", () => {
  const meta = FORM_META[currentForm];
  rootGroup.rotation.y = 0;
  orbit.radius = meta.camRadius;
  orbit.elev = meta.camElev;
  orbit.azim = meta.camAzim;
  updateCamera();
});

canvas.addEventListener("pointerdown", (e) => {
  orbit.dragging = true;
  orbit.moved = false;
  orbit.lastX = e.clientX;
  orbit.lastY = e.clientY;
  canvas.setPointerCapture(e.pointerId);
});

canvas.addEventListener("pointermove", (e) => {
  if (!orbit.dragging) return;
  const dx = e.clientX - orbit.lastX;
  const dy = e.clientY - orbit.lastY;
  if (Math.abs(dx) + Math.abs(dy) > 2) orbit.moved = true;
  orbit.azim -= dx * 0.008;
  orbit.elev = Math.max(-0.25, Math.min(1.25, orbit.elev + dy * 0.007));
  orbit.lastX = e.clientX;
  orbit.lastY = e.clientY;
  updateCamera();
});

canvas.addEventListener("pointercancel", () => {
  orbit.dragging = false;
});

canvas.addEventListener("pointerup", (e) => {
  orbit.dragging = false;
  if (!orbit.moved) {
    const rect = canvas.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    pointer.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hits = raycaster.intersectObjects(interactiveMeshes, false);
    if (hits.length > 0 && hits[0].object.userData.subsystemId) {
      showSubsystemDetail(hits[0].object.userData.subsystemId);
    }
  }
});

canvas.addEventListener(
  "wheel",
  (e) => {
    e.preventDefault();
    orbit.radius = Math.max(3.2, Math.min(16.0, orbit.radius + e.deltaY * 0.004));
    updateCamera();
  },
  { passive: false }
);

window.addEventListener("resize", resizeRenderer);

populateSidebar();
resizeRenderer();
buildForm("benchtop_core");
showSubsystemDetail("ead");

let lastTime = performance.now();
function animate(now) {
  requestAnimationFrame(animate);
  const dt = Math.max(0, Math.min(0.05, (now - lastTime) / 1000));
  lastTime = now;

  if (pulsesOn) {
    const tSec = now * 0.001;
    for (const p of animatedPulses) {
      p.mesh.visible = true;
      if (p.mode === "linear") {
        const u = (tSec * p.speed + p.phase) % 1.0;
        p.mesh.position.lerpVectors(p.start, p.end, u);
      } else {
        const theta = tSec * p.speed + p.phase;
        p.mesh.position.set(
          Math.cos(theta) * p.radius,
          p.y,
          Math.sin(theta) * p.radius
        );
      }
    }
    rootGroup.rotation.y += dt * 0.08;
  } else {
    for (const p of animatedPulses) {
      p.mesh.visible = false;
    }
  }
  renderer.render(scene, camera);
}
requestAnimationFrame(animate);
