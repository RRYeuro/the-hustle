// block.js — Three.js r0.160 night-time hood comic book street block
// Export: buildBlock(THREE, scene) -> { colliders, doors, lamps, update }

export function buildBlock(THREE, scene) {
  const root = new THREE.Group();
  root.name = "HoodComicBlock";
  scene.add(root);

  const colliders = [];
  const doors = [];
  const lamps = [];

  // Dimensions (1 unit = 1m, Y up, sidewalk y = 0, street y = -0.14)
  const BLOCK_LEN = 60;
  const HALF_LEN = BLOCK_LEN / 2; // -30..30
  const STREET_W = 9;
  const WALK_W = 5;
  const STREET_Y = -0.14;
  const WALK_Y = 0;
  const DOOR_W = 1.1;
  const DOOR_H = 2.4;

  const addCollider = (minX, maxX, minZ, maxZ) => {
    colliders.push({
      minX: Number(minX.toFixed(3)),
      maxX: Number(maxX.toFixed(3)),
      minZ: Number(minZ.toFixed(3)),
      maxZ: Number(maxZ.toFixed(3)),
    });
  };

  // ---------------------------------------------------------------------------
  // 1. PROCEDURAL CANVAS TEXTURES (zero external files)
  // ---------------------------------------------------------------------------
  const makeCanvas = (w, h, drawFn) => {
    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    const ctx = c.getContext("2d");
    drawFn(ctx, w, h);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    return tex;
  };

  // Quantized 3-step toon gradient ramp
  const toonRamp = (() => {
    const c = document.createElement("canvas");
    c.width = 3;
    c.height = 1;
    const ctx = c.getContext("2d");
    ctx.fillStyle = "#5c5478";
    ctx.fillRect(0, 0, 1, 1);
    ctx.fillStyle = "#b5afd4";
    ctx.fillRect(1, 0, 1, 1);
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(2, 0, 1, 1);
    const t = new THREE.CanvasTexture(c);
    t.minFilter = THREE.NearestFilter;
    t.magFilter = THREE.NearestFilter;
    t.generateMipmaps = false;
    return t;
  })();

  const makeToon = (opts = {}) =>
    new THREE.MeshToonMaterial({
      gradientMap: toonRamp,
      ...opts,
    });

  // Asphalt with cracks & double yellow center line
  const streetTex = makeCanvas(512, 256, (ctx, w, h) => {
    ctx.fillStyle = "#222030";
    ctx.fillRect(0, 0, w, h);
    // Comic grain / speckles
    for (let i = 0; i < 1600; i++) {
      const x = (i * 73) % w;
      const y = (i * 137) % h;
      ctx.fillStyle = i % 2 ? "#2d2a40" : "#181624";
      ctx.fillRect(x, y, 2, 2);
    }
    // Cracks
    ctx.strokeStyle = "#110f1b";
    ctx.lineWidth = 2;
    for (let c = 0; c < 14; c++) {
      let x = (c * 41) % w;
      let y = (c * 29) % h;
      ctx.beginPath();
      ctx.moveTo(x, y);
      for (let s = 0; s < 5; s++) {
        x += ((c + s) % 3 - 1) * 18;
        y += ((s * 7) % 5 - 2) * 10;
        ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
    // Center dashed lines
    ctx.fillStyle = "#e8b931";
    for (let x = 16; x < w; x += 64) {
      ctx.fillRect(x, h * 0.47, 34, 5);
      ctx.fillRect(x, h * 0.54, 34, 5);
    }
  });
  streetTex.repeat.set(6, 1);

  // Sidewalk slabs + cracks
  const walkTex = makeCanvas(256, 256, (ctx, w, h) => {
    ctx.fillStyle = "#48445e";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = "#242136";
    ctx.lineWidth = 4;
    for (let i = 0; i <= 4; i++) {
      const p = (i * w) / 4;
      ctx.beginPath();
      ctx.moveTo(p, 0);
      ctx.lineTo(p, h);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(0, p);
      ctx.lineTo(w, p);
      ctx.stroke();
    }
    // Comic crack
    ctx.strokeStyle = "#1a1728";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(40, 120);
    ctx.lineTo(75, 136);
    ctx.lineTo(95, 165);
    ctx.stroke();
  });
  walkTex.repeat.set(18, 2);

  // Brick texture
  const makeBrickTex = (baseHex, mortarHex) =>
    makeCanvas(256, 256, (ctx, w, h) => {
      ctx.fillStyle = mortarHex;
      ctx.fillRect(0, 0, w, h);
      const rows = 16;
      const cols = 8;
      const bh = h / rows;
      const bw = w / cols;
      for (let r = 0; r < rows; r++) {
        const offset = (r % 2) * (bw * 0.5);
        for (let c = -1; c <= cols; c++) {
          const shade = ((r * 13 + c * 7) % 5) * 6 - 12;
          ctx.fillStyle = shadeColor(baseHex, shade);
          ctx.fillRect(c * bw + offset + 1.5, r * bh + 1.5, bw - 3, bh - 3);
        }
      }
      // Inked outline accents
      ctx.strokeStyle = "#141022";
      ctx.lineWidth = 2;
      ctx.strokeRect(1, 1, w - 2, h - 2);
    });

  function shadeColor(hex, amt) {
    const n = parseInt(hex.replace("#", ""), 16);
    const r = Math.min(255, Math.max(0, ((n >> 16) & 255) + amt));
    const g = Math.min(255, Math.max(0, ((n >> 8) & 255) + amt));
    const b = Math.min(255, Math.max(0, (n & 255) + amt));
    return `rgb(${r},${g},${b})`;
  }

  // Warm shop window texture
  const windowTex = makeCanvas(128, 128, (ctx, w, h) => {
    const grad = ctx.createLinearGradient(0, 0, 0, h);
    grad.addColorStop(0, "#ffd27d");
    grad.addColorStop(0.65, "#f09d38");
    grad.addColorStop(1, "#7a3b1e");
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, w, h);
    // Comic glare bars
    ctx.fillStyle = "rgba(255,250,230,0.45)";
    ctx.beginPath();
    ctx.moveTo(18, 0);
    ctx.lineTo(44, 0);
    ctx.lineTo(14, h);
    ctx.lineTo(-10, h);
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = "#1a1426";
    ctx.lineWidth = 8;
    ctx.strokeRect(0, 0, w, h);
  });

  // Boarded wood planks texture
  const boardTex = makeCanvas(128, 128, (ctx, w, h) => {
    ctx.fillStyle = "#5c432c";
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#241914";
    for (let y = 0; y < h; y += 26) {
      ctx.fillRect(0, y, w, 4);
    }
  });

  // Chain link alpha texture
  const fenceTex = makeCanvas(128, 128, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = "#b8bfd6";
    ctx.lineWidth = 3;
    const step = 16;
    for (let i = -h; i < w + h; i += step) {
      ctx.beginPath();
      ctx.moveTo(i, 0);
      ctx.lineTo(i + h, h);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(i + h, 0);
      ctx.lineTo(i, h);
      ctx.stroke();
    }
  });

  // Storefront sign generator (made-up names only)
  const makeSignTex = (title, bg, fg, accent) =>
    makeCanvas(512, 128, (ctx, w, h) => {
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = accent;
      ctx.lineWidth = 8;
      ctx.strokeRect(8, 8, w - 16, h - 16);
      ctx.fillStyle = fg;
      ctx.font = "900 54px Impact, Arial Black, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(title, w / 2, h / 2 + 2);
    });

  // ---------------------------------------------------------------------------
  // 2. SHARED MATERIALS (reused across meshes)
  // ---------------------------------------------------------------------------
  const matStreet = makeToon({ map: streetTex, color: 0x9aa4d6 });
  const matWalk = makeToon({ map: walkTex, color: 0x9a92c4 });
  const matCurb = makeToon({ color: 0x5c5875 });
  const matBrickRed = makeToon({ map: makeBrickTex("#7d2e35", "#2a1d2e") });
  const matBrickBrown = makeToon({ map: makeBrickTex("#633b33", "#241926") });
  const matStuccoTeal = makeToon({ color: 0x2f5d6b });
  const matStuccoGold = makeToon({ color: 0x8f6b32 });
  const matStuccoSlate = makeToon({ color: 0x3b4163 });
  const matBoard = makeToon({ map: boardTex });
  const matRoof = makeToon({ color: 0x242136 });
  const matDoor = makeToon({ color: 0x2c3e50 });
  const matMetalDark = makeToon({ color: 0x1c1b29 });
  const matMetalLight = makeToon({ color: 0x8b95b5 });
  const matHydrantRed = makeToon({ color: 0xc92a38 });
  const matNeonPink = new THREE.MeshBasicMaterial({ color: 0xff4da6 });
  const matNeonCyan = new THREE.MeshBasicMaterial({ color: 0x38f2ff });
  const matWindowWarm = new THREE.MeshBasicMaterial({ map: windowTex });
  const matWindowOff = makeToon({ color: 0x1e2238 });
  const matPuddle = new THREE.MeshBasicMaterial({
    color: 0x4b5fa8,
    transparent: true,
    opacity: 0.45,
  });
  const matFence = new THREE.MeshBasicMaterial({
    map: fenceTex,
    transparent: true,
    side: THREE.DoubleSide,
    depthWrite: false,
  });
  const matWire = new THREE.MeshBasicMaterial({ color: 0x1a1829 });
  const matRim = new THREE.MeshBasicMaterial({ color: 0xd9532f });
  const matBackboard = makeToon({ color: 0xe6e8f2 });

  // ---------------------------------------------------------------------------
  // 3. LIGHTING (no shadow lights, max 4 point lights)
  // ---------------------------------------------------------------------------
  const hemi = new THREE.HemisphereLight(0x7661c9, 0x1b132b, 1.05);
  root.add(hemi);

  const moonLight = new THREE.DirectionalLight(0x9ab4ff, 1.1);
  moonLight.position.set(-22, 34, 18);
  root.add(moonLight);

  const pointLights = [];
  const addPointLight = (hex, intensity, distance, x, y, z) => {
    if (pointLights.length >= 4) return null;
    const pl = new THREE.PointLight(hex, intensity, distance, 1.5);
    pl.position.set(x, y, z);
    root.add(pl);
    pointLights.push({ light: pl, base: intensity, phase: pointLights.length * 1.7 });
    return pl;
  };

  addPointLight(0xffb55a, 3.2, 18, -24, 3.4, -7.2); // Corner Bodega glow
  addPointLight(0xff4da6, 2.6, 16, -13.5, 3.2, -7.2); // Clip Joint neon
  addPointLight(0xffb55a, 3.0, 18, 25, 3.4, -7.2); // Crispy Coop glow
  addPointLight(0x38f2ff, 2.4, 16, 6, 4.2, -12.5); // Alley glow

  // ---------------------------------------------------------------------------
  // 4. ROAD, SIDEWALKS, CURBS & PUDDLES
  // ---------------------------------------------------------------------------
  const roadGeo = new THREE.PlaneGeometry(BLOCK_LEN, STREET_W);
  const road = new THREE.Mesh(roadGeo, matStreet);
  road.rotation.x = -Math.PI / 2;
  road.position.set(0, STREET_Y, 0);
  root.add(road);

  const walkGeo = new THREE.PlaneGeometry(BLOCK_LEN, WALK_W);
  const walkN = new THREE.Mesh(walkGeo, matWalk);
  walkN.rotation.x = -Math.PI / 2;
  walkN.position.set(0, WALK_Y, -(STREET_W / 2 + WALK_W / 2));
  root.add(walkN);

  const walkS = new THREE.Mesh(walkGeo, matWalk);
  walkS.rotation.x = -Math.PI / 2;
  walkS.position.set(0, WALK_Y, STREET_W / 2 + WALK_W / 2);
  root.add(walkS);

  const curbGeo = new THREE.BoxGeometry(BLOCK_LEN, 0.16, 0.25);
  const curbN = new THREE.Mesh(curbGeo, matCurb);
  curbN.position.set(0, -0.06, -STREET_W / 2);
  root.add(curbN);
  const curbS = new THREE.Mesh(curbGeo, matCurb);
  curbS.position.set(0, -0.06, STREET_W / 2);
  root.add(curbS);

  // Puddles (instanced)
  const puddleData = [
    [-19, STREET_Y + 0.015, -1.8, 2.4, 1.1],
    [-4, STREET_Y + 0.015, 2.1, 3.0, 1.3],
    [12, STREET_Y + 0.015, -0.8, 2.2, 1.0],
    [22, STREET_Y + 0.015, 1.4, 2.6, 1.2],
    [6, WALK_Y + 0.015, -12.5, 2.0, 1.5],
  ];
  const puddleInst = new THREE.InstancedMesh(
    new THREE.CircleGeometry(1, 14),
    matPuddle,
    puddleData.length
  );
  const dummy = new THREE.Object3D();
  puddleData.forEach(([x, y, z, sx, sz], i) => {
    dummy.position.set(x, y, z);
    dummy.rotation.set(-Math.PI / 2, 0, i * 0.6);
    dummy.scale.set(sx, sz, 1);
    dummy.updateMatrix();
    puddleInst.setMatrixAt(i, dummy.matrix);
  });
  root.add(puddleInst);

  // ---------------------------------------------------------------------------
  // 5. MODULAR BUILDING BUILDER
  // ---------------------------------------------------------------------------
  const buildingSummary = [];
  const flickeringSigns = [];

  function buildStorefront({
    name,
    xStart,
    xEnd,
    depth = 7.5,
    height = 5.4,
    side = "N", // "N" faces +Z, "S" faces -Z
    wallMat,
    awningColor,
    signText,
    signBg,
    signFg,
    signAccent,
    neonMat = null,
    boarded = false,
    steps = false,
  }) {
    const width = xEnd - xStart;
    const cx = (xStart + xEnd) / 2;
    const dir = side === "N" ? 1 : -1;
    const frontZ = side === "N" ? -9.5 : 9.5;
    const backZ = frontZ - dir * depth;
    const cz = (frontZ + backZ) / 2;

    const g = new THREE.Group();
    g.name = name;

    // Main body
    const body = new THREE.Mesh(new THREE.BoxGeometry(width, height, depth), wallMat);
    body.position.set(cx, height / 2, cz);
    g.add(body);

    // Roof parapet
    const roof = new THREE.Mesh(new THREE.BoxGeometry(width + 0.3, 0.4, depth + 0.3), matRoof);
    roof.position.set(cx, height + 0.2, cz);
    g.add(roof);

    // Door
    const doorX = cx;
    const doorZ = frontZ + dir * 0.04;
    const door = new THREE.Mesh(
      new THREE.BoxGeometry(DOOR_W, DOOR_H, 0.14),
      boarded ? matBoard : matDoor
    );
    door.position.set(doorX, DOOR_H / 2, doorZ);
    g.add(door);

    doors.push({ name, x: Number(doorX.toFixed(2)), z: Number(frontZ.toFixed(2)) });

    // Windows (warm or boarded)
    const winOffsets = [-width * 0.3, width * 0.3];
    for (const off of winOffsets) {
      if (Math.abs(off) < DOOR_W * 0.9) continue;
      const win = new THREE.Mesh(
        new THREE.BoxGeometry(1.7, 1.4, 0.12),
        boarded ? matBoard : matWindowWarm
      );
      win.position.set(cx + off, 2.0, doorZ);
      g.add(win);
    }

    // Upper floor windows
    if (height >= 6.8) {
      const cols = Math.max(2, Math.floor(width / 4.2));
      for (let i = 0; i < cols; i++) {
        const wx = xStart + ((i + 0.5) * width) / cols;
        const wMesh = new THREE.Mesh(
          new THREE.BoxGeometry(1.3, 1.5, 0.12),
          boarded ? matWindowOff : i % 2 === 0 ? matWindowWarm : matWindowOff
        );
        wMesh.position.set(wx, height - 1.7, doorZ);
        g.add(wMesh);
      }
    }

    // Awning
    if (!steps) {
      const awning = new THREE.Mesh(
        new THREE.BoxGeometry(width - 0.6, 0.22, 1.25),
        makeToon({ color: awningColor })
      );
      awning.position.set(cx, 3.15, frontZ + dir * 0.55);
      awning.rotation.x = dir * 0.25;
      g.add(awning);
    }

    // Front steps (for apartments & house)
    if (steps) {
      for (let s = 0; s < 3; s++) {
        const step = new THREE.Mesh(
          new THREE.BoxGeometry(2.6, 0.18, 0.45),
          matCurb
        );
        step.position.set(doorX, 0.09 + s * 0.18, frontZ + dir * (0.9 - s * 0.35));
        g.add(step);
      }
    }

    // Storefront sign
    if (signText) {
      const sTex = makeSignTex(signText, signBg, signFg, signAccent);
      const signMat = new THREE.MeshBasicMaterial({ map: sTex });
      const sign = new THREE.Mesh(new THREE.BoxGeometry(Math.min(width - 1.2, 6.2), 1.15, 0.22), signMat);
      sign.position.set(cx, Math.min(height - 0.8, 4.35), frontZ + dir * 0.22);
      g.add(sign);
      if (neonMat) {
        const neonBar = new THREE.Mesh(new THREE.BoxGeometry(Math.min(width - 1.4, 6.0), 0.12, 0.12), neonMat);
        neonBar.position.set(cx, Math.min(height - 0.15, 5.0), frontZ + dir * 0.3);
        g.add(neonBar);
        flickeringSigns.push({ mesh: neonBar, phase: xStart * 0.37 });
      }
    }

    root.add(g);

    const minZ = Math.min(frontZ, backZ);
    const maxZ = Math.max(frontZ, backZ);
    addCollider(xStart, xEnd, minZ, maxZ);

    buildingSummary.push({
      name,
      x: Number(cx.toFixed(2)),
      z: Number(cz.toFixed(2)),
      door: { x: Number(doorX.toFixed(2)), z: Number(frontZ.toFixed(2)) },
    });
  }

  // North side buildings (60m total: -30..30, alley at 2..10)
  buildStorefront({
    name: "Corner Store",
    xStart: -30,
    xEnd: -18,
    height: 6.2,
    side: "N",
    wallMat: matStuccoTeal,
    awningColor: 0xc92a38,
    signText: "CORNER BODEGA",
    signBg: "#1a1628",
    signFg: "#ffd27d",
    signAccent: "#ff4da6",
    neonMat: matNeonPink,
  });

  buildStorefront({
    name: "Barbershop",
    xStart: -18,
    xEnd: -9,
    height: 5.2,
    side: "N",
    wallMat: matBrickBrown,
    awningColor: 0x264b8c,
    signText: "CLIP JOINT",
    signBg: "#14182b",
    signFg: "#38f2ff",
    signAccent: "#e63946",
    neonMat: matNeonCyan,
  });

  buildStorefront({
    name: "Laundromat",
    xStart: -9,
    xEnd: 2,
    height: 5.6,
    side: "N",
    wallMat: matStuccoGold,
    awningColor: 0x2d8a78,
    signText: "SUDS & SPIN",
    signBg: "#182436",
    signFg: "#ffffff",
    signAccent: "#38f2ff",
  });

  // Alley (x: 2..10, z: -17..-9.5) — dumpster, basketball hoop, chain link fence
  {
    const alleyGroup = new THREE.Group();
    alleyGroup.name = "Alley";

    // Back wall of alley
    const backWall = new THREE.Mesh(new THREE.BoxGeometry(8, 4.4, 0.4), matBrickRed);
    backWall.position.set(6, 2.2, -16.8);
    alleyGroup.add(backWall);
    addCollider(2, 10, -17.0, -16.6);

    // Dumpster
    const dumpster = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.45, 1.3), matStuccoTeal);
    dumpster.position.set(4.1, 0.725, -13.5);
    alleyGroup.add(dumpster);
    addCollider(3.0, 5.2, -14.15, -12.85);

    // Basketball hoop
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 3.3, 8), matMetalDark);
    pole.position.set(8.8, 1.65, -15.6);
    alleyGroup.add(pole);
    addCollider(8.5, 9.1, -15.9, -15.3);

    const board = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.0, 0.08), matBackboard);
    board.position.set(8.8, 3.15, -15.1);
    alleyGroup.add(board);

    const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.03, 8, 16), matRim);
    rim.rotation.x = Math.PI / 2;
    rim.position.set(8.8, 2.9, -14.65);
    alleyGroup.add(rim);

    // Chain link fence along alley edge
    const fence = new THREE.Mesh(new THREE.PlaneGeometry(7.2, 2.1), matFence);
    fence.position.set(6, 1.05, -9.65);
    alleyGroup.add(fence);
    addCollider(2.4, 9.6, -9.8, -9.5);

    root.add(alleyGroup);
  }

  buildStorefront({
    name: "Pawn Shop",
    xStart: 10,
    xEnd: 20,
    height: 6.8,
    side: "N",
    wallMat: matBrickRed,
    awningColor: 0x8f6b32,
    signText: "GOLD RUSH PAWN",
    signBg: "#24171d",
    signFg: "#ffd27d",
    signAccent: "#ffd27d",
  });

  buildStorefront({
    name: "Chicken Spot",
    xStart: 20,
    xEnd: 30,
    height: 5.5,
    side: "N",
    wallMat: matStuccoSlate,
    awningColor: 0xd93829,
    signText: "CRISPY COOP",
    signBg: "#2b1216",
    signFg: "#fff099",
    signAccent: "#ff4da6",
    neonMat: matNeonPink,
  });

  // South side buildings (60m total: -30..30)
  buildStorefront({
    name: "Brick Apartment A",
    xStart: -30,
    xEnd: -10,
    height: 10.5,
    side: "S",
    wallMat: matBrickRed,
    awningColor: 0x3b4163,
    signText: "MAPLE COURT",
    signBg: "#1f1b30",
    signFg: "#d8d2f0",
    signAccent: "#7661c9",
    steps: true,
  });

  buildStorefront({
    name: "Boarded Up House",
    xStart: -10,
    xEnd: 6,
    height: 6.0,
    side: "S",
    wallMat: matBrickBrown,
    awningColor: 0x4a3c31,
    boarded: true,
    steps: true,
  });

  buildStorefront({
    name: "Brick Apartment B",
    xStart: 6,
    xEnd: 30,
    height: 12.2,
    side: "S",
    wallMat: matBrickBrown,
    awningColor: 0x2f5d6b,
    signText: "IRONWOOD FLATS",
    signBg: "#1a182b",
    signFg: "#ffd27d",
    signAccent: "#38f2ff",
    steps: true,
  });

  // ---------------------------------------------------------------------------
  // 6. PROPS (lamps, hydrants, trash cans, bus bench, power poles & wires)
  // ---------------------------------------------------------------------------
  // Street lamps
  const lampPositions = [
    [-24, 4.8, -5.1],
    [-8, 4.8, -5.1],
    [12, 4.8, -5.1],
    [26, 4.8, -5.1],
    [-16, 4.8, 5.1],
    [4, 4.8, 5.1],
    [20, 4.8, 5.1],
  ];
  const lampBulbMat = new THREE.MeshBasicMaterial({ color: 0xffe49e });
  const lampPostGeo = new THREE.CylinderGeometry(0.1, 0.14, 4.8, 8);
  const lampBulbGeo = new THREE.SphereGeometry(0.24, 8, 8);
  const lampPosts = new THREE.InstancedMesh(lampPostGeo, matMetalDark, lampPositions.length);
  const lampBulbs = new THREE.InstancedMesh(lampBulbGeo, lampBulbMat, lampPositions.length);

  lampPositions.forEach(([x, y, z], i) => {
    dummy.position.set(x, y / 2, z);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    lampPosts.setMatrixAt(i, dummy.matrix);

    dummy.position.set(x, y, z);
    dummy.updateMatrix();
    lampBulbs.setMatrixAt(i, dummy.matrix);

    lamps.push({ x, y, z });
    addCollider(x - 0.25, x + 0.25, z - 0.25, z + 0.25);
  });
  root.add(lampPosts, lampBulbs);

  // Fire hydrants
  const hydrantCoords = [
    [-18.6, -5.0],
    [19.4, -5.0],
    [-10.6, 5.0],
  ];
  const hydrantInst = new THREE.InstancedMesh(
    new THREE.CylinderGeometry(0.16, 0.2, 0.72, 8),
    matHydrantRed,
    hydrantCoords.length
  );
  hydrantCoords.forEach(([x, z], i) => {
    dummy.position.set(x, 0.36, z);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    hydrantInst.setMatrixAt(i, dummy.matrix);
    addCollider(x - 0.25, x + 0.25, z - 0.25, z + 0.25);
  });
  root.add(hydrantInst);

  // Trash cans
  const trashCoords = [
    [-21.5, -5.2],
    [-11.5, -5.2],
    [22.5, -5.2],
    [-14.5, 5.2],
    [14.5, 5.2],
  ];
  const trashInst = new THREE.InstancedMesh(
    new THREE.CylinderGeometry(0.32, 0.26, 0.95, 10),
    matMetalDark,
    trashCoords.length
  );
  trashCoords.forEach(([x, z], i) => {
    dummy.position.set(x, 0.475, z);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    trashInst.setMatrixAt(i, dummy.matrix);
    addCollider(x - 0.38, x + 0.38, z - 0.38, z + 0.38);
  });
  root.add(trashInst);

  // Bus stop bench (South sidewalk)
  {
    const bx = -12;
    const bz = 5.5;
    const seat = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.1, 0.55), matMetalLight);
    seat.position.set(bx, 0.48, bz);
    const back = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.55, 0.08), matMetalLight);
    back.position.set(bx, 0.76, bz + 0.24);
    root.add(seat, back);
    addCollider(bx - 1.1, bx + 1.1, bz - 0.35, bz + 0.35);
  }

  // Power poles + wires
  const poleXs = [-26, -6, 14, 28];
  const poleZ = -5.6;
  const poleInst = new THREE.InstancedMesh(
    new THREE.CylinderGeometry(0.14, 0.2, 8.6, 8),
    matMetalDark,
    poleXs.length
  );
  poleXs.forEach((px, i) => {
    dummy.position.set(px, 4.3, poleZ);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    poleInst.setMatrixAt(i, dummy.matrix);
    addCollider(px - 0.25, px + 0.25, poleZ - 0.25, poleZ + 0.25);

    if (i < poleXs.length - 1) {
      const nextX = poleXs[i + 1];
      for (let w = -1; w <= 1; w++) {
        const curve = new THREE.CatmullRomCurve3([
          new THREE.Vector3(px, 8.1, poleZ + w * 0.35),
          new THREE.Vector3((px + nextX) / 2, 7.35, poleZ + w * 0.35),
          new THREE.Vector3(nextX, 8.1, poleZ + w * 0.35),
        ]);
        const wireGeo = new THREE.TubeGeometry(curve, 10, 0.025, 4, false);
        root.add(new THREE.Mesh(wireGeo, matWire));
      }
    }
  });
  root.add(poleInst);

  // ---------------------------------------------------------------------------
  // 7. UPDATE(DT) — small sign & lamp flicker only
  // ---------------------------------------------------------------------------
  let elapsed = 0;
  function update(dt) {
    elapsed += dt;

    for (let i = 0; i < flickeringSigns.length; i++) {
      const s = flickeringSigns[i];
      const wave = Math.sin(elapsed * 19 + s.phase) * Math.sin(elapsed * 7.3 + s.phase);
      s.mesh.visible = wave > -0.82;
    }

    for (let i = 0; i < pointLights.length; i++) {
      const p = pointLights[i];
      const jitter = Math.sin(elapsed * 13 + p.phase) * 0.12 + Math.cos(elapsed * 29 + p.phase) * 0.06;
      p.light.intensity = Math.max(0.4, p.base + jitter);
    }
  }

  // Expose building list for summary output
  buildBlock._buildings = buildingSummary;

  return { colliders, doors, lamps, update };
}