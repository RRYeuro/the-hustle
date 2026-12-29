// block.js — Three.js r0.160 night-time hood comic book street block (v2)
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
  const makeCanvas = (w, h, drawFn, repeatX = 1, repeatY = 1) => {
    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    const ctx = c.getContext("2d");
    drawFn(ctx, w, h);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.repeat.set(repeatX, repeatY);
    return tex;
  };

  // Quantized 3-step toon gradient ramp
  const toonRamp = (() => {
    const c = document.createElement("canvas");
    c.width = 3;
    c.height = 1;
    const ctx = c.getContext("2d");
    ctx.fillStyle = "#625885";
    ctx.fillRect(0, 0, 1, 1);
    ctx.fillStyle = "#c0b9de";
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

  function shadeColor(hex, amt) {
    const n = parseInt(hex.replace("#", ""), 16);
    const r = Math.min(255, Math.max(0, ((n >> 16) & 255) + amt));
    const g = Math.min(255, Math.max(0, ((n >> 8) & 255) + amt));
    const b = Math.min(255, Math.max(0, (n & 255) + amt));
    return `rgb(${r},${g},${b})`;
  }

  // Asphalt (lighter night comic slate with cracks & dashed yellow center)
  const streetTex = makeCanvas(
    512,
    256,
    (ctx, w, h) => {
      ctx.fillStyle = "#35334a";
      ctx.fillRect(0, 0, w, h);
      for (let i = 0; i < 2000; i++) {
        const x = (i * 73) % w;
        const y = (i * 137) % h;
        ctx.fillStyle = i % 2 ? "#423f5c" : "#28263b";
        ctx.fillRect(x, y, 2, 2);
      }
      ctx.strokeStyle = "#191727";
      ctx.lineWidth = 2;
      for (let c = 0; c < 18; c++) {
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
      ctx.fillStyle = "#f2c63b";
      for (let x = 16; x < w; x += 64) {
        ctx.fillRect(x, h * 0.47, 34, 6);
        ctx.fillRect(x, h * 0.54, 34, 6);
      }
    },
    6,
    1
  );

  // Sidewalk slabs (lighter)
  const walkTex = makeCanvas(
    256,
    256,
    (ctx, w, h) => {
      ctx.fillStyle = "#6c6887";
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = "#34304d";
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
      ctx.strokeStyle = "#26223a";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(35, 110);
      ctx.lineTo(72, 134);
      ctx.lineTo(104, 172);
      ctx.stroke();
    },
    18,
    2
  );

  // Brick texture scaled to ~0.2m wide per brick in tile space
  const makeBrickTileTex = (baseHex, mortarHex) =>
    makeCanvas(256, 256, (ctx, w, h) => {
      ctx.fillStyle = mortarHex;
      ctx.fillRect(0, 0, w, h);
      const rows = 24;
      const cols = 10;
      const bh = h / rows;
      const bw = w / cols;
      for (let r = 0; r < rows; r++) {
        const offset = (r % 2) * (bw * 0.5);
        for (let c = -1; c <= cols; c++) {
          const shade = ((r * 13 + c * 7) % 5) * 6 - 12;
          ctx.fillStyle = shadeColor(baseHex, shade);
          ctx.fillRect(c * bw + offset + 1, r * bh + 1, bw - 2, bh - 2);
        }
      }
    });

  // Helper to clone a brick material with repeat computed from real wall dimensions
  // Tile represents ~2.0m x 2.0m (10 bricks * 0.2m = 2m)
  function makeScaledBrickMat(baseHex, mortarHex, widthM, heightM, tint = 0xffffff) {
    const tex = makeBrickTileTex(baseHex, mortarHex);
    tex.repeat.set(Math.max(1, widthM / 2.0), Math.max(1, heightM / 2.0));
    return makeToon({ map: tex, color: tint });
  }

  // Striped awning canvas texture + front flap
  const makeAwningTex = (c1, c2) =>
    makeCanvas(256, 128, (ctx, w, h) => {
      const stripes = 8;
      const sw = w / stripes;
      for (let i = 0; i < stripes; i++) {
        ctx.fillStyle = i % 2 === 0 ? c1 : c2;
        ctx.fillRect(i * sw, 0, sw + 1, h);
      }
      ctx.fillStyle = "#171324";
      ctx.fillRect(0, 0, w, 6);
      ctx.fillRect(0, h - 6, w, 6);
    });

  // Interior storefront window textures (3m x 2m proportions)
  const makeInteriorWindowTex = (type) =>
    makeCanvas(384, 256, (ctx, w, h) => {
      const bg = ctx.createLinearGradient(0, 0, 0, h);
      bg.addColorStop(0, "#ffe19c");
      bg.addColorStop(0.7, "#e59a38");
      bg.addColorStop(1, "#5c2b1a");
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, w, h);

      if (type === "bodega") {
        // Shelves of snacks, drinks, counter
        for (let row = 0; row < 3; row++) {
          const y = 34 + row * 48;
          ctx.fillStyle = "#3a251d";
          ctx.fillRect(16, y + 26, w - 32, 7);
          for (let x = 24; x < w - 32; x += 28) {
            ctx.fillStyle = ["#e63946", "#38b6ff", "#ffd166", "#2ec4b6"][(x + row) % 4];
            ctx.fillRect(x, y + 4, 20, 22);
          }
        }
        ctx.fillStyle = "#4d3326";
        ctx.fillRect(0, h - 42, w, 42);
      } else if (type === "barber") {
        // Mirrors & barber chairs
        for (let i = 0; i < 3; i++) {
          const cx = 68 + i * 124;
          ctx.fillStyle = "#d9f2ff";
          ctx.fillRect(cx - 28, 22, 56, 78);
          ctx.strokeStyle = "#221e33";
          ctx.lineWidth = 4;
          ctx.strokeRect(cx - 28, 22, 56, 78);
          // Chair
          ctx.fillStyle = "#b82534";
          ctx.fillRect(cx - 20, 128, 40, 58);
          ctx.fillStyle = "#1d1d29";
          ctx.fillRect(cx - 26, 186, 52, 22);
        }
      } else if (type === "laundry") {
        // Row of washers
        for (let i = 0; i < 5; i++) {
          const x = 18 + i * 70;
          ctx.fillStyle = "#d5dce8";
          ctx.fillRect(x, 86, 58, 118);
          ctx.fillStyle = "#2a3147";
          ctx.beginPath();
          ctx.arc(x + 29, 142, 20, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillStyle = "#9be7ff";
          ctx.beginPath();
          ctx.arc(x + 29, 142, 13, 0, Math.PI * 2);
          ctx.fill();
        }
      } else if (type === "pawn") {
        // Guitars on wall, TVs & display cases
        for (let i = 0; i < 3; i++) {
          const gx = 54 + i * 116;
          ctx.fillStyle = "#9e471b";
          ctx.fillRect(gx, 24, 14, 78);
          ctx.beginPath();
          ctx.ellipse(gx + 7, 108, 22, 28, 0, 0, Math.PI * 2);
          ctx.fill();
        }
        // TVs
        ctx.fillStyle = "#181a24";
        ctx.fillRect(24, 146, 86, 56);
        ctx.fillStyle = "#48d1ff";
        ctx.fillRect(30, 152, 74, 42);
        ctx.fillStyle = "#ffd166";
        ctx.fillRect(142, 152, 180, 48);
      } else if (type === "chicken") {
        // Menu board & counter
        ctx.fillStyle = "#211924";
        ctx.fillRect(26, 20, w - 52, 76);
        ctx.fillStyle = "#ffdf6b";
        for (let r = 0; r < 3; r++) {
          ctx.fillRect(46, 36 + r * 18, w - 120, 7);
        }
        ctx.fillStyle = "#d93829";
        ctx.fillRect(0, h - 54, w, 54);
      } else {
        // Generic lit apartment window
        ctx.fillStyle = "#242238";
        ctx.fillRect(0, 0, w, h);
        ctx.fillStyle = "#ffd37a";
        ctx.fillRect(18, 18, w - 36, h - 36);
      }

      // Comic glass sheen + dark frame
      ctx.fillStyle = "rgba(255,252,235,0.25)";
      ctx.beginPath();
      ctx.moveTo(30, 0);
      ctx.lineTo(82, 0);
      ctx.lineTo(24, h);
      ctx.lineTo(-28, h);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#191326";
      ctx.lineWidth = 10;
      ctx.strokeRect(0, 0, w, h);
    });

  // Boarded wood planks
  const boardTex = makeCanvas(128, 128, (ctx, w, h) => {
    ctx.fillStyle = "#664930";
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#241714";
    for (let y = 0; y < h; y += 26) ctx.fillRect(0, y, w, 5);
  });

  // Chain link alpha texture
  const fenceTex = makeCanvas(128, 128, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = "#c8d0e8";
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

  // Uneven puddle texture with neon/warm reflection
  const makePuddleTex = (glowHex) =>
    makeCanvas(128, 128, (ctx, w, h) => {
      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#1b2138";
      ctx.beginPath();
      const pts = 12;
      for (let i = 0; i < pts; i++) {
        const a = (i / pts) * Math.PI * 2;
        const r = 34 + ((i * 19) % 18);
        const x = w / 2 + Math.cos(a) * r;
        const y = h / 2 + Math.sin(a) * (r * 0.72);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = glowHex;
      ctx.globalAlpha = 0.55;
      ctx.beginPath();
      ctx.ellipse(w * 0.56, h * 0.48, 22, 10, -0.25, 0, Math.PI * 2);
      ctx.fill();
      ctx.globalAlpha = 1;
    });

  // Warm lamp pool radial texture (no real light)
  const lampPoolTex = makeCanvas(128, 128, (ctx, w, h) => {
    const g = ctx.createRadialGradient(w / 2, h / 2, 4, w / 2, h / 2, w / 2);
    g.addColorStop(0, "rgba(255, 214, 130, 0.46)");
    g.addColorStop(0.55, "rgba(255, 182, 92, 0.2)");
    g.addColorStop(1, "rgba(255, 182, 92, 0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  });

  // Barber pole texture
  const barberPoleTex = makeCanvas(64, 128, (ctx, w, h) => {
    ctx.fillStyle = "#f4f6ff";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = "#d92b3a";
    ctx.lineWidth = 10;
    for (let y = -64; y < h + 64; y += 28) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y + 28);
      ctx.stroke();
    }
    ctx.strokeStyle = "#2457b8";
    ctx.lineWidth = 6;
    for (let y = -52; y < h + 64; y += 28) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y + 28);
      ctx.stroke();
    }
  });
  barberPoleTex.repeat.set(1, 2);

  // Storefront sign generator (made-up names only)
  const makeSignTex = (title, bg, fg, accent) =>
    makeCanvas(512, 128, (ctx, w, h) => {
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = accent;
      ctx.lineWidth = 8;
      ctx.strokeRect(8, 8, w - 16, h - 16);
      ctx.fillStyle = fg;
      ctx.font = "900 52px Impact, Arial Black, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(title, w / 2, h / 2 + 2);
    });

  // ---------------------------------------------------------------------------
  // 2. SHARED MATERIALS
  // ---------------------------------------------------------------------------
  const matStreet = makeToon({ map: streetTex, color: 0xc2c8eb });
  const matWalk = makeToon({ map: walkTex, color: 0xd0cbf0 });
  const matCurb = makeToon({ color: 0x767294 });
  const matTrim = makeToon({ color: 0x2c2842 });
  const matBoard = makeToon({ map: boardTex });
  const matRoof = makeToon({ color: 0x2d2945 });
  const matDoor = makeToon({ color: 0x34495e });
  const matHandle = makeToon({ color: 0xe6c15c });
  const matMetalDark = makeToon({ color: 0x232233 });
  const matMetalLight = makeToon({ color: 0x9aa4c4 });
  const matHydrantRed = makeToon({ color: 0xd92b3a });
  const matNeonPink = new THREE.MeshBasicMaterial({ color: 0xff4da6 });
  const matNeonCyan = new THREE.MeshBasicMaterial({ color: 0x38f2ff });
  const matNeonGold = new THREE.MeshBasicMaterial({ color: 0xffcf56 });
  const matWindowOff = makeToon({ color: 0x232842 });
  const matFence = new THREE.MeshBasicMaterial({
    map: fenceTex,
    transparent: true,
    side: THREE.DoubleSide,
    depthWrite: false,
  });
  const matWire = new THREE.MeshBasicMaterial({ color: 0x1e1b30 });
  const matRim = new THREE.MeshBasicMaterial({ color: 0xe05832 });
  const matBackboard = makeToon({ color: 0xe8ebf5 });
  const matLampPool = new THREE.MeshBasicMaterial({
    map: lampPoolTex,
    transparent: true,
    depthWrite: false,
  });
  const matPuddlePink = new THREE.MeshBasicMaterial({
    map: makePuddleTex("#ff5db1"),
    transparent: true,
    opacity: 0.72,
    depthWrite: false,
  });
  const matPuddleGold = new THREE.MeshBasicMaterial({
    map: makePuddleTex("#ffd15c"),
    transparent: true,
    opacity: 0.72,
    depthWrite: false,
  });

  const windowMats = {
    bodega: new THREE.MeshBasicMaterial({ map: makeInteriorWindowTex("bodega") }),
    barber: new THREE.MeshBasicMaterial({ map: makeInteriorWindowTex("barber") }),
    laundry: new THREE.MeshBasicMaterial({ map: makeInteriorWindowTex("laundry") }),
    pawn: new THREE.MeshBasicMaterial({ map: makeInteriorWindowTex("pawn") }),
    chicken: new THREE.MeshBasicMaterial({ map: makeInteriorWindowTex("chicken") }),
    apt: new THREE.MeshBasicMaterial({ map: makeInteriorWindowTex("apt") }),
  };

  // ---------------------------------------------------------------------------
  // 3. LIGHTING (no shadow lights, max 4 point lights)
  // ---------------------------------------------------------------------------
  const hemi = new THREE.HemisphereLight(0x8e7ae0, 0x2c2042, 1.25);
  root.add(hemi);

  const moonLight = new THREE.DirectionalLight(0xb2c8ff, 1.2);
  moonLight.position.set(-22, 34, 18);
  root.add(moonLight);

  const pointLights = [];
  const addPointLight = (hex, intensity, distance, x, y, z) => {
    if (pointLights.length >= 4) return null;
    const pl = new THREE.PointLight(hex, intensity, distance, 1.4);
    pl.position.set(x, y, z);
    root.add(pl);
    pointLights.push({ light: pl, base: intensity, phase: pointLights.length * 1.7 });
    return pl;
  };

  addPointLight(0xffbe66, 3.4, 18, -24, 3.4, -7.2); // Corner Bodega
  addPointLight(0xff4da6, 2.8, 16, -13.5, 3.2, -7.2); // Clip Joint
  addPointLight(0xffbe66, 3.2, 18, 25, 3.4, -7.2); // Crispy Coop
  addPointLight(0x38f2ff, 2.6, 16, 6, 4.2, -12.5); // Alley

  // ---------------------------------------------------------------------------
  // 4. ROAD, SIDEWALKS, CURBS & PUDDLES
  // ---------------------------------------------------------------------------
  const road = new THREE.Mesh(new THREE.PlaneGeometry(BLOCK_LEN, STREET_W), matStreet);
  road.rotation.x = -Math.PI / 2;
  road.position.set(0, STREET_Y, 0);
  root.add(road);

  const walkN = new THREE.Mesh(new THREE.PlaneGeometry(BLOCK_LEN, WALK_W), matWalk);
  walkN.rotation.x = -Math.PI / 2;
  walkN.position.set(0, WALK_Y, -(STREET_W / 2 + WALK_W / 2));
  root.add(walkN);

  const walkS = new THREE.Mesh(new THREE.PlaneGeometry(BLOCK_LEN, WALK_W), matWalk);
  walkS.rotation.x = -Math.PI / 2;
  walkS.position.set(0, WALK_Y, STREET_W / 2 + WALK_W / 2);
  root.add(walkS);

  const curbGeo = new THREE.BoxGeometry(BLOCK_LEN, 0.16, 0.25);
  const curbN = new THREE.Mesh(curbGeo, matCurb);
  curbN.position.set(0, -0.06, -STREET_W / 2);
  const curbS = new THREE.Mesh(curbGeo, matCurb);
  curbS.position.set(0, -0.06, STREET_W / 2);
  root.add(curbN, curbS);

  // Smaller, uneven puddles with pink/yellow reflection
  const puddleData = [
    [-19.5, STREET_Y + 0.012, -1.6, 1.35, 0.65, true],
    [-4.2, STREET_Y + 0.012, 1.9, 1.65, 0.72, false],
    [11.8, STREET_Y + 0.012, -0.9, 1.25, 0.58, false],
    [22.4, STREET_Y + 0.012, 1.5, 1.45, 0.66, true],
    [5.8, WALK_Y + 0.012, -12.6, 1.15, 0.75, true],
  ];
  const dummy = new THREE.Object3D();
  const puddleGeo = new THREE.PlaneGeometry(1, 1);
  puddleData.forEach(([x, y, z, sx, sz, pink], i) => {
    const m = new THREE.Mesh(puddleGeo, pink ? matPuddlePink : matPuddleGold);
    m.rotation.x = -Math.PI / 2;
    m.rotation.z = i * 0.7;
    m.scale.set(sx, sz, 1);
    m.position.set(x, y, z);
    root.add(m);
  });

  // ---------------------------------------------------------------------------
  // 5. SHARED DETAIL HELPERS (windows, doors, AC, vents, pipes, fire escape)
  // ---------------------------------------------------------------------------
  function addFramedWindow(parent, x, y, z, w, h, dir, mat) {
    const frameT = 0.12;
    const depth = 0.18;
    const glass = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat);
    glass.position.set(x, y, z + dir * 0.04);
    if (dir < 0) glass.rotation.y = Math.PI;
    parent.add(glass);

    const top = new THREE.Mesh(new THREE.BoxGeometry(w + frameT * 2, frameT, depth), matTrim);
    top.position.set(x, y + h / 2 + frameT / 2, z + dir * 0.06);
    const bot = new THREE.Mesh(new THREE.BoxGeometry(w + frameT * 2, 0.18, depth + 0.12), matCurb);
    bot.position.set(x, y - h / 2 - 0.08, z + dir * 0.1);
    const left = new THREE.Mesh(new THREE.BoxGeometry(frameT, h, depth), matTrim);
    left.position.set(x - w / 2 - frameT / 2, y, z + dir * 0.06);
    const right = new THREE.Mesh(new THREE.BoxGeometry(frameT, h, depth), matTrim);
    right.position.set(x + w / 2 + frameT / 2, y, z + dir * 0.06);
    parent.add(top, bot, left, right);
  }

  function addRecessedDoor(parent, x, z, dir, boarded) {
    const recess = new THREE.Mesh(new THREE.BoxGeometry(DOOR_W + 0.24, DOOR_H + 0.16, 0.24), matTrim);
    recess.position.set(x, DOOR_H / 2, z - dir * 0.06);
    const leaf = new THREE.Mesh(
      new THREE.BoxGeometry(DOOR_W, DOOR_H, 0.12),
      boarded ? matBoard : matDoor
    );
    leaf.position.set(x, DOOR_H / 2, z - dir * 0.04);
    parent.add(recess, leaf);
    if (!boarded) {
      const glass = new THREE.Mesh(
        new THREE.PlaneGeometry(DOOR_W * 0.56, DOOR_H * 0.45),
        windowMats.apt
      );
      glass.position.set(x, DOOR_H * 0.62, z + dir * 0.03);
      if (dir < 0) glass.rotation.y = Math.PI;
      const handle = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.34, 0.12), matHandle);
      handle.position.set(x + dir * 0.36, DOOR_H * 0.46, z + dir * 0.08);
      parent.add(glass, handle);
    }
  }

  function addRoofExtras(parent, xStart, xEnd, backZ, height, seed) {
    const cx = (xStart + xEnd) / 2;
    // Roof AC unit
    const ac = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.9, 1.1), matMetalLight);
    ac.position.set(cx + ((seed % 3) - 1) * 2.2, height + 0.85, backZ + 1.4);
    // Vent
    const vent = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.38, 0.7, 8), matMetalDark);
    vent.position.set(xStart + 1.8, height + 0.75, backZ + 2.4);
    parent.add(ac, vent);
  }

  function addDrainPipe(parent, x, frontZ, height, dir) {
    const pipe = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, height, 6), matMetalDark);
    pipe.position.set(x, height / 2, frontZ + dir * 0.12);
    parent.add(pipe);
  }

  function addFireEscape(parent, xStart, xEnd, frontZ, height, dir) {
    const span = Math.min(5.2, xEnd - xStart - 2.4);
    const cx = (xStart + xEnd) / 2;
    const levels = [3.6, 6.8, 9.8].filter((y) => y < height - 0.6);
    for (let i = 0; i < levels.length; i++) {
      const y = levels[i];
      const deck = new THREE.Mesh(new THREE.BoxGeometry(span, 0.14, 1.1), matMetalDark);
      deck.position.set(cx, y, frontZ + dir * 0.58);
      const rail = new THREE.Mesh(new THREE.BoxGeometry(span, 0.85, 0.08), matMetalDark);
      rail.position.set(cx, y + 0.45, frontZ + dir * 1.1);
      const ladder = new THREE.Mesh(new THREE.BoxGeometry(0.45, 3.2, 0.08), matMetalDark);
      ladder.position.set(cx + span * 0.36, y - 1.3, frontZ + dir * 1.0);
      ladder.rotation.x = dir * 0.2;
      parent.add(deck, rail, ladder);
    }
  }

  // ---------------------------------------------------------------------------
  // 6. MODULAR BUILDING BUILDER
  // ---------------------------------------------------------------------------
  const buildingSummary = [];
  const flickeringSigns = [];
  let barberPoleRotor = null;

  function buildStorefront({
    name,
    xStart,
    xEnd,
    depth = 7.5,
    height = 5.4,
    side = "N",
    brickHex = "#7d2e35",
    mortarHex = "#24192b",
    wallTint = 0xffffff,
    awningColors = [0xc92a38, 0xf2ece1],
    signText,
    signBg,
    signFg,
    signAccent,
    neonMat = null,
    windowType = "bodega",
    boarded = false,
    steps = false,
    fireEscape = false,
    roofShape = "parapet", // parapet | pitched | stepped | mansard
    barberPole = false,
  }) {
    const width = xEnd - xStart;
    const cx = (xStart + xEnd) / 2;
    const dir = side === "N" ? 1 : -1;
    const frontZ = side === "N" ? -9.5 : 9.5;
    const backZ = frontZ - dir * depth;
    const cz = (frontZ + backZ) / 2;

    const g = new THREE.Group();
    g.name = name;

    const wallMat = makeScaledBrickMat(brickHex, mortarHex, width, height, wallTint);

    // Main body
    const body = new THREE.Mesh(new THREE.BoxGeometry(width, height, depth), wallMat);
    body.position.set(cx, height / 2, cz);
    g.add(body);

    // Distinct roof silhouette per building type
    if (roofShape === "pitched") {
      const roof = new THREE.Mesh(
        new THREE.ConeGeometry(Math.max(width, depth) * 0.64, 1.9, 4),
        matRoof
      );
      roof.rotation.y = Math.PI / 4;
      roof.position.set(cx, height + 0.95, cz);
      g.add(roof);
    } else if (roofShape === "stepped") {
      const cap1 = new THREE.Mesh(new THREE.BoxGeometry(width + 0.3, 0.35, depth + 0.3), matTrim);
      cap1.position.set(cx, height + 0.18, cz);
      const cap2 = new THREE.Mesh(new THREE.BoxGeometry(width * 0.68, 1.35, depth * 0.72), wallMat);
      cap2.position.set(cx, height + 0.95, cz);
      g.add(cap1, cap2);
    } else if (roofShape === "mansard") {
      const mansard = new THREE.Mesh(new THREE.CylinderGeometry(width * 0.42, width * 0.52, 1.5, 4), matRoof);
      mansard.rotation.y = Math.PI / 4;
      mansard.scale.set(1.15, 1, depth / width);
      mansard.position.set(cx, height + 0.75, cz);
      g.add(mansard);
    } else {
      const trim = new THREE.Mesh(new THREE.BoxGeometry(width + 0.35, 0.38, depth + 0.35), matTrim);
      trim.position.set(cx, height + 0.19, cz);
      g.add(trim);
    }

    // Brick pillars at ends & mid-span
    for (const px of [xStart + 0.25, cx, xEnd - 0.25]) {
      const pil = new THREE.Mesh(new THREE.BoxGeometry(0.45, height, 0.45), matTrim);
      pil.position.set(px, height / 2, frontZ + dir * 0.15);
      g.add(pil);
    }

    // Recessed door
    const doorX = cx;
    addRecessedDoor(g, doorX, frontZ, dir, boarded);
    doors.push({ name, x: Number(doorX.toFixed(2)), z: Number(frontZ.toFixed(2)) });

    // Big 3m x 2m storefront windows on commercial facades
    if (!steps) {
      for (const off of [-width * 0.31, width * 0.31]) {
        const wx = cx + off;
        if (Math.abs(wx - doorX) < 1.8) continue;
        const ww = Math.min(3.0, width * 0.26);
        addFramedWindow(g, wx, 1.65, frontZ, ww, 2.0, dir, boarded ? matBoard : windowMats[windowType]);
      }

      // Striped awning + front flap
      const awnTex = makeAwningTex(awningColors[0], awningColors[1]);
      const awnMat = makeToon({ map: awnTex, side: THREE.DoubleSide });
      const aw = width - 0.8;
      const slope = new THREE.Mesh(new THREE.BoxGeometry(aw, 0.12, 1.25), awnMat);
      slope.position.set(cx, 3.1, frontZ + dir * 0.58);
      slope.rotation.x = dir * 0.24;
      const flap = new THREE.Mesh(new THREE.BoxGeometry(aw, 0.32, 0.1), awnMat);
      flap.position.set(cx, 2.82, frontZ + dir * 1.18);
      g.add(slope, flap);
    } else {
      // Apartment / house windows + front steps
      for (let row = 0; row < Math.floor((height - 1.5) / 3.1); row++) {
        const wy = 2.0 + row * 3.1;
        for (const off of [-width * 0.28, width * 0.28]) {
          addFramedWindow(
            g,
            cx + off,
            wy,
            frontZ,
            1.6,
            1.5,
            dir,
            boarded ? matBoard : row === 0 ? windowMats.apt : (row + Math.floor(cx)) % 2 === 0 ? windowMats.apt : matWindowOff
          );
        }
      }
      for (let s = 0; s < 3; s++) {
        const step = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.18, 0.45), matCurb);
        step.position.set(doorX, 0.09 + s * 0.18, frontZ + dir * (0.9 - s * 0.35));
        g.add(step);
      }
    }

    // Drain pipes & roof gear
    addDrainPipe(g, xStart + 0.35, frontZ, height, dir);
    addDrainPipe(g, xEnd - 0.35, frontZ, height, dir);
    addRoofExtras(g, xStart, xEnd, backZ, height, Math.abs(Math.round(cx)));
    if (fireEscape) addFireEscape(g, xStart, xEnd, frontZ, height, dir);

    // Barber pole
    if (barberPole) {
      const poleGroup = new THREE.Group();
      poleGroup.position.set(doorX + 0.95, 2.0, frontZ + dir * 0.35);
      const capT = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.14, 10), matMetalLight);
      capT.position.y = 0.55;
      const capB = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.14, 10), matMetalLight);
      capB.position.y = -0.55;
      const rotor = new THREE.Mesh(
        new THREE.CylinderGeometry(0.13, 0.13, 0.98, 12),
        new THREE.MeshBasicMaterial({ map: barberPoleTex })
      );
      poleGroup.add(capT, capB, rotor);
      g.add(poleGroup);
      barberPoleRotor = rotor;
    }

    // Sign & neon
    if (signText) {
      const sTex = makeSignTex(signText, signBg, signFg, signAccent);
      const sign = new THREE.Mesh(
        new THREE.BoxGeometry(Math.min(width - 1.2, 6.4), 1.15, 0.24),
        new THREE.MeshBasicMaterial({ map: sTex })
      );
      sign.position.set(cx, Math.min(height - 0.85, 4.35), frontZ + dir * 0.24);
      g.add(sign);
      if (neonMat) {
        const neonBar = new THREE.Mesh(
          new THREE.BoxGeometry(Math.min(width - 1.4, 6.2), 0.13, 0.13),
          neonMat
        );
        neonBar.position.set(cx, Math.min(height - 0.18, 5.02), frontZ + dir * 0.32);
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
    brickHex: "#2d6b78",
    awningColors: [0xc92a38, 0xf5efe6],
    signText: "CORNER BODEGA",
    signBg: "#1a1628",
    signFg: "#ffd27d",
    signAccent: "#ff4da6",
    neonMat: matNeonPink,
    windowType: "bodega",
    roofShape: "parapet",
  });

  buildStorefront({
    name: "Barbershop",
    xStart: -18,
    xEnd: -9,
    height: 5.2,
    side: "N",
    brickHex: "#5b4885",
    awningColors: [0x2457b8, 0xf2f4ff],
    signText: "CLIP JOINT",
    signBg: "#14182b",
    signFg: "#38f2ff",
    signAccent: "#e63946",
    neonMat: matNeonCyan,
    windowType: "barber",
    roofShape: "pitched",
    barberPole: true,
  });

  buildStorefront({
    name: "Laundromat",
    xStart: -9,
    xEnd: 2,
    height: 5.6,
    side: "N",
    brickHex: "#2d8a78",
    awningColors: [0x38d2c2, 0x162230],
    signText: "SUDS & SPIN",
    signBg: "#182436",
    signFg: "#ffffff",
    signAccent: "#38f2ff",
    windowType: "laundry",
    roofShape: "mansard",
  });

  // Alley (x: 2..10, z: -17..-9.5) — ground, dumpster with lids/wheels, basketball hoop, 1.5m gap in fence
  {
    const alleyGroup = new THREE.Group();
    alleyGroup.name = "Alley";

    const alleyFloor = new THREE.Mesh(new THREE.PlaneGeometry(8, 7.6), matWalk);
    alleyFloor.rotation.x = -Math.PI / 2;
    alleyFloor.position.set(6, WALK_Y + 0.005, -13.25);
    alleyGroup.add(alleyFloor);

    const backWall = new THREE.Mesh(
      new THREE.BoxGeometry(8, 4.4, 0.4),
      makeScaledBrickMat("#7d2e35", "#24192b", 8, 4.4)
    );
    backWall.position.set(6, 2.2, -16.8);
    alleyGroup.add(backWall);
    addCollider(2, 10, -17.0, -16.6);

    // Dumpster with lids & wheels
    const dGroup = new THREE.Group();
    dGroup.position.set(4.1, 0, -13.5);
    const dBody = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.22, 1.26), makeToon({ color: 0x2f7d6b }));
    dBody.position.y = 0.78;
    const lidL = new THREE.Mesh(new THREE.BoxGeometry(1.06, 0.12, 1.32), matMetalDark);
    lidL.position.set(-0.55, 1.44, 0);
    lidL.rotation.z = 0.14;
    const lidR = new THREE.Mesh(new THREE.BoxGeometry(1.06, 0.12, 1.32), matMetalDark);
    lidR.position.set(0.55, 1.42, 0);
    dGroup.add(dBody, lidL, lidR);
    for (const wx of [-0.85, 0.85]) {
      for (const wz of [-0.45, 0.45]) {
        const wheel = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.12, 8), matMetalDark);
        wheel.rotation.z = Math.PI / 2;
        wheel.position.set(wx, 0.14, wz);
        dGroup.add(wheel);
      }
    }
    alleyGroup.add(dGroup);
    addCollider(3.0, 5.2, -14.15, -12.85);

    // Basketball hoop
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 3.3, 8), matMetalDark);
    pole.position.set(8.8, 1.65, -15.6);
    const board = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.0, 0.08), matBackboard);
    board.position.set(8.8, 3.15, -15.1);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.03, 8, 16), matRim);
    rim.rotation.x = Math.PI / 2;
    rim.position.set(8.8, 2.9, -14.65);
    alleyGroup.add(pole, board, rim);
    addCollider(8.5, 9.1, -15.9, -15.3);

    // Chain link fence with 1.5m opening (x: 2.4..5.25 and 6.75..9.6)
    const leftFence = new THREE.Mesh(new THREE.PlaneGeometry(2.85, 2.1), matFence);
    leftFence.position.set(3.825, 1.05, -9.65);
    const rightFence = new THREE.Mesh(new THREE.PlaneGeometry(2.85, 2.1), matFence);
    rightFence.position.set(8.175, 1.05, -9.65);
    alleyGroup.add(leftFence, rightFence);
    addCollider(2.4, 5.25, -9.8, -9.5);
    addCollider(6.75, 9.6, -9.8, -9.5);

    root.add(alleyGroup);
  }

  buildStorefront({
    name: "Pawn Shop",
    xStart: 10,
    xEnd: 20,
    height: 6.8,
    side: "N",
    brickHex: "#9e7728",
    awningColors: [0xd4a22a, 0x1e1826],
    signText: "GOLD RUSH PAWN",
    signBg: "#24171d",
    signFg: "#ffd27d",
    signAccent: "#ffd27d",
    neonMat: matNeonGold,
    windowType: "pawn",
    roofShape: "stepped",
  });

  buildStorefront({
    name: "Chicken Spot",
    xStart: 20,
    xEnd: 30,
    height: 5.5,
    side: "N",
    brickHex: "#c4382b",
    awningColors: [0xe63929, 0xfff099],
    signText: "CRISPY COOP",
    signBg: "#2b1216",
    signFg: "#fff099",
    signAccent: "#ff4da6",
    neonMat: matNeonPink,
    windowType: "chicken",
    roofShape: "pitched",
  });

  // South side buildings (60m total: -30..30)
  buildStorefront({
    name: "Brick Apartment A",
    xStart: -30,
    xEnd: -10,
    height: 10.5,
    side: "S",
    brickHex: "#8a323a",
    awningColors: [0x3b4163, 0xd8d2f0],
    signText: "MAPLE COURT",
    signBg: "#1f1b30",
    signFg: "#d8d2f0",
    signAccent: "#7661c9",
    steps: true,
    fireEscape: true,
    roofShape: "parapet",
  });

  buildStorefront({
    name: "Boarded Up House",
    xStart: -10,
    xEnd: 6,
    height: 6.0,
    side: "S",
    brickHex: "#69453c",
    awningColors: [0x4a3c31, 0x2b231d],
    boarded: true,
    steps: true,
    roofShape: "pitched",
  });

  buildStorefront({
    name: "Brick Apartment B",
    xStart: 6,
    xEnd: 30,
    height: 12.2,
    side: "S",
    brickHex: "#6e433a",
    awningColors: [0x2f5d6b, 0xffd27d],
    signText: "IRONWOOD FLATS",
    signBg: "#1a182b",
    signFg: "#ffd27d",
    signAccent: "#38f2ff",
    steps: true,
    fireEscape: true,
    roofShape: "stepped",
  });

  // ---------------------------------------------------------------------------
  // 7. STREET END SILHOUETTE BUILDINGS (dark shapes with lit windows)
  // ---------------------------------------------------------------------------
  {
    const endMat = makeToon({ color: 0x1a182b });
    const litMat = new THREE.MeshBasicMaterial({ color: 0xffc66b });
    const endSpecs = [
      [-37, -14, 10, 14, 14],
      [-37, 14, 10, 16, 14],
      [37, -14, 10, 15, 14],
      [37, 14, 10, 13, 14],
    ];
    for (const [ex, ez, w, h, d] of endSpecs) {
      const block = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), endMat);
      block.position.set(ex, h / 2, ez);
      root.add(block);
      const faceX = ex < 0 ? ex + w / 2 + 0.05 : ex - w / 2 - 0.05;
      for (let ry = 2.4; ry < h - 1.5; ry += 2.8) {
        for (let rz = ez - 4; rz <= ez + 4; rz += 2.6) {
          if ((Math.round(ry + rz) & 1) === 0) {
            const win = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.3), litMat);
            win.rotation.y = ex < 0 ? Math.PI / 2 : -Math.PI / 2;
            win.position.set(faceX, ry, rz);
            root.add(win);
          }
        }
      }
    }
  }

  // ---------------------------------------------------------------------------
  // 8. PROPS (lamps with arm/head + warm ground pools, hydrants, trash, bench, poles)
  // ---------------------------------------------------------------------------
  const lampPositions = [
    [-24, 4.8, -5.1, 1],
    [-8, 4.8, -5.1, 1],
    [12, 4.8, -5.1, 1],
    [26, 4.8, -5.1, 1],
    [-16, 4.8, 5.1, -1],
    [4, 4.8, 5.1, -1],
    [20, 4.8, 5.1, -1],
  ];
  const lampBulbMat = new THREE.MeshBasicMaterial({ color: 0xffe49e });
  const lampPoolGeo = new THREE.PlaneGeometry(7.2, 5.2);

  lampPositions.forEach(([x, y, z, dir]) => {
    const lg = new THREE.Group();
    const post = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.14, y, 8), matMetalDark);
    post.position.set(x, y / 2, z);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 1.35), matMetalDark);
    arm.position.set(x, y + 0.12, z + dir * 0.62);
    arm.rotation.x = dir * 0.25;
    const head = new THREE.Mesh(new THREE.BoxGeometry(0.45, 0.18, 0.68), matMetalDark);
    head.position.set(x, y + 0.24, z + dir * 1.15);
    const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.18, 8, 8), lampBulbMat);
    bulb.position.set(x, y + 0.14, z + dir * 1.15);
    lg.add(post, arm, head, bulb);

    // Warm non-light pool on ground (sidewalk + street edge)
    const pool = new THREE.Mesh(lampPoolGeo, matLampPool);
    pool.rotation.x = -Math.PI / 2;
    pool.position.set(x, STREET_Y + 0.16, z + dir * 1.3);
    lg.add(pool);

    root.add(lg);
    lamps.push({ x, y, z });
    addCollider(x - 0.25, x + 0.25, z - 0.25, z + 0.25);
  });

  // Fire hydrants with cap & side nozzles
  const hydrantCoords = [
    [-18.6, -5.0],
    [19.4, -5.0],
    [-10.6, 5.0],
  ];
  hydrantCoords.forEach(([x, z]) => {
    const hg = new THREE.Group();
    hg.position.set(x, 0, z);
    const body = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.19, 0.64, 8), matHydrantRed);
    body.position.y = 0.32;
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.12, 8), matMetalLight);
    cap.position.y = 0.68;
    const n1 = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.38, 6), matMetalLight);
    n1.rotation.z = Math.PI / 2;
    n1.position.y = 0.48;
    hg.add(body, cap, n1);
    root.add(hg);
    addCollider(x - 0.25, x + 0.25, z - 0.25, z + 0.25);
  });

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

  // Bus stop bench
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
        root.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 10, 0.025, 4, false), matWire));
      }
    }
  });
  root.add(poleInst);

  // ---------------------------------------------------------------------------
  // 9. UPDATE(DT) — small sign, lamp flicker & barber pole spin
  // ---------------------------------------------------------------------------
  let elapsed = 0;
  function update(dt) {
    elapsed += dt;

    if (barberPoleRotor) {
      barberPoleRotor.rotation.y += dt * 3.2;
    }

    for (let i = 0; i < flickeringSigns.length; i++) {
      const s = flickeringSigns[i];
      const wave = Math.sin(elapsed * 19 + s.phase) * Math.sin(elapsed * 7.3 + s.phase);
      s.mesh.visible = wave > -0.82;
    }

    for (let i = 0; i < pointLights.length; i++) {
      const p = pointLights[i];
      const jitter = Math.sin(elapsed * 13 + p.phase) * 0.12 + Math.cos(elapsed * 29 + p.phase) * 0.06;
      p.light.intensity = Math.max(0.5, p.base + jitter);
    }
  }

  buildBlock._buildings = buildingSummary;
  return { colliders, doors, lamps, update };
}