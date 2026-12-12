'use strict';
// ============================================================================
// laut.js — dunia BAWAH AIR (set: "laut"): dasar pasir, terumbu karang, ikan, jangkar, gelembung, berkas cahaya.
// Permukaan air = langit-langit terang di y=0; perahu terlihat dari bawah. Semua murni fungsi waktu (deterministik).
// Props: karang (tumbuh / patah), jangkar (jatuh / ditarik), ikan (kawanan, bersembunyi / muncul).
// ============================================================================
const DASAR_Y = -3.2;

const LOOKS_LAUT = {
  bawah: _look({ zen: [.03, .30, .50], mid: [.06, .52, .68], hor: [.28, .78, .82], sunCol: [.9, 1, 1], sunDir: [.08, .55, -.83], keyDir: [-.25, .9, .35], keyCol: [.95, .98, .92],
    amb: [.42, .72, .82], ground: [.66, .58, .44], rimCol: [.7, 1, 1], fogCol: [.07, .47, .60], fogD: .042, waterDeep: [.04, .38, .44], rayCol: [.75, 1, .95], sat: 1.18, shore: 0, wave: 0 }),
  redup: _look({ zen: [.02, .20, .36], mid: [.04, .36, .50], hor: [.16, .52, .60], sunCol: [.7, .9, .95], sunDir: [.08, .55, -.83], keyDir: [-.25, .9, .35], keyCol: [.95, .98, .96],
    amb: [.30, .52, .62], ground: [.50, .44, .36], rimCol: [.5, .8, .9], fogCol: [.05, .32, .44], fogD: .055, waterDeep: [.03, .28, .36], rayCol: [.6, .9, .9], sat: 1.05, shore: 0, wave: 0 }),
};

const KARANG_WARNA = [[.97, .52, .36], [.96, .36, .52], [.84, .46, .86], [.98, .80, .32], [.42, .82, .70], [.52, .62, .96]];

// ---- bagian-bagian karang: array {g:'cyl'|'sph'|'disc', p, r, s, tint}; dipakai statis (Batch) maupun dinamis (Node)
function bagianKarang(tipe, R, wi) {
  const c = KARANG_WARNA[wi % KARANG_WARNA.length], tip = mixc(c, [1, 1, 1], .35), dark = mixc(c, [.2, .1, .3], .25), pol = mixc(c, [1, 1, .85], .6), out = [];
  const P = (g, p, r, s, tint) => out.push({ g, p, r, s, tint });
  const dirOf = (t, az) => [-Math.sin(t) * Math.cos(az), Math.cos(t), Math.sin(t) * Math.sin(az)];
  if (tipe === 'cabang') {   // pohon bercabang tiga tingkat + polip di sepanjang cabang + dasar menempel
    P('disc', [0, 0, 0], [0, 0, 0], [.2, 1, .2], dark); P('cyl', [0, 0, 0], [0, 0, 0], [.1, .34, .1], dark);
    const n = 8 + Math.floor(R() * 4);
    for (let k = 0; k < n; k++) {
      const az = k / n * 6.283 + R() * .6, t = .4 + R() * .5, L = .5 + R() * .28, d1 = dirOf(t, az), b0 = [0, .3 + R() * .06, 0];
      P('cyl', b0, [0, az, t], [.058, L, .058], c);
      const tp = [b0[0] + d1[0] * L, b0[1] + d1[1] * L, b0[2] + d1[2] * L];
      for (let q = 1; q <= 3; q++) { const f = q / 4, bp = [b0[0] + d1[0] * L * f, b0[1] + d1[1] * L * f, b0[2] + d1[2] * L * f], sg = q % 2 ? 1 : -1, t2 = t + sg * (.6 + R() * .3), az2 = az + sg * (.5 + R() * .4), L2 = .2 + R() * .16, d2 = dirOf(t2, az2);
        P('cyl', bp, [0, az2, t2], [.04, L2, .04], c);
        const e2 = [bp[0] + d2[0] * L2, bp[1] + d2[1] * L2, bp[2] + d2[2] * L2];
        const t3 = t2 + sg * .5, az3 = az2 - sg * .6, L3 = .1 + R() * .08, d3 = dirOf(t3, az3); P('cyl', e2, [0, az3, t3], [.028, L3, .028], tip);
        P('sph', [e2[0] + d3[0] * L3, e2[1] + d3[1] * L3, e2[2] + d3[2] * L3], [0, 0, 0], [.04, .04, .04], pol);
        P('sph', [bp[0] + d1[0] * .02, bp[1], bp[2] + d1[2] * .02], [0, 0, 0], [.03, .03, .03], pol); }
      P('sph', tp, [0, 0, 0], [.065, .065, .065], tip);
    }
  } else if (tipe === 'otak') {   // karang otak: kubah beralur + lobus samping
    P('sph', [0, .08, 0], [0, 0, 0], [.36, .27, .36], c);
    for (let ring = 0; ring < 3; ring++) { const k = 8 + ring * 3, ph = .35 - ring * .09; for (let q = 0; q < k; q++) { const a = q / k * 6.283 + ring, rr = .26 - ring * .08 + R() * .03; P('sph', [Math.cos(a) * rr, .2 + ring * .06 + R() * .02, Math.sin(a) * rr], [0, 0, 0], [.1 - ring * .018, .05, .1 - ring * .018], ring % 2 ? tip : pol); } }
    for (let k = 0; k < 5; k++) { const a = k / 5 * 6.283 + R(); P('sph', [Math.cos(a) * .34, .05, Math.sin(a) * .34], [0, 0, 0], [.17, .13, .17], k % 2 ? c : dark); }
    P('sph', [0, .34, 0], [0, 0, 0], [.12, .07, .12], dark);
  } else if (tipe === 'meja') {   // karang meja bertingkat dengan rusuk radial + polip di tepi
    P('cyl', [0, 0, 0], [0, 0, 0], [.08, .36, .08], dark); P('cyl', [.1, 0, .05], [0, 0, .25], [.05, .3, .05], dark);
    P('disc', [0, .34, 0], [0, 0, 0], [.52, 1, .52], c); P('disc', [0, .40, 0], [0, 0, 0], [.36, 1, .36], tip); P('disc', [0, .45, 0], [0, 0, 0], [.2, 1, .2], pol);
    for (let k = 0; k < 10; k++) { const a = k / 10 * 6.283; P('cyl', [Math.cos(a) * .22, .43, Math.sin(a) * .22], [0, -a, PI / 2], [.014, .3, .014], dark); P('sph', [Math.cos(a) * .5, .36, Math.sin(a) * .5], [0, 0, 0], [.035, .03, .035], pol); }
  } else if (tipe === 'kipas') {   // kipas laut: rangka dengan jaring silang
    P('cyl', [0, 0, 0], [0, 0, 0], [.055, .26, .055], dark);
    for (let k = -3; k <= 3; k++) { P('cyl', [k * .075, .26, 0], [0, 0, -k * .17], [.014, .52 - Math.abs(k) * .03, .018], tip); P('sph', [k * .075 + Math.sin(k * .17) * -.5 * .52 * 0 - k * .09, .26 + Math.cos(k * .17) * (.52 - Math.abs(k) * .03), 0], [0, 0, 0], [.025, .025, .025], pol); }
    for (let q = 1; q <= 4; q++) P('cyl', [0, .26 + q * .1, 0], [0, 0, PI / 2], [.008, .12 + q * .09, .01], c);
    P('sph', [0, .5, 0], [0, 0, 0], [.34, .3, .02], c);
  } else if (tipe === 'jamur') {   // karang jamur: cakram bergerigi radial
    P('disc', [0, .05, 0], [0, 0, 0], [.34, 1, .34], c); P('disc', [0, .09, 0], [0, 0, 0], [.26, 1, .26], tip); P('sph', [0, .1, 0], [0, 0, 0], [.07, .04, .07], dark);
    for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283; P('cyl', [Math.cos(a) * .15, .11, Math.sin(a) * .15], [0, -a, PI / 2], [.012, .2, .012], k % 2 ? dark : pol); }
  } else if (tipe === 'anemon') {   // anemon laut: batang + tentakel berujung terang
    P('cyl', [0, 0, 0], [0, 0, 0], [.1, .12, .1], dark);
    for (let k = 0; k < 18; k++) { const az = R() * 6.283, t = .15 + R() * .7, L = .26 + R() * .12, d = dirOf(t, az); P('cyl', [0, .1, 0], [0, az, t], [.016, L, .016], c); P('sph', [d[0] * L, .1 + d[1] * L, d[2] * L], [0, 0, 0], [.028, .028, .028], k % 3 ? tip : [1, .75, .95]); }
  } else if (tipe === 'rumput') {   // rumput laut: bilah-bilah tipis condong
    for (let k = 0; k < 14; k++) { const az = R() * 6.283, t = .05 + R() * .3, L = .4 + R() * .5, rr = R() * .12; P('cyl', [Math.cos(az) * rr, 0, Math.sin(az) * rr], [0, az, t], [.012, L, .006], k % 2 ? [.25, .62, .3] : [.36, .75, .38]); }
  } else if (tipe === 'bintang') {   // bintang laut
    const col = k0 => k0 ? [.98, .55, .22] : [.95, .35, .3];
    for (let k = 0; k < 5; k++) { const a = k / 5 * 6.283 + R(); P('cyl', [Math.cos(a) * .12, .03, Math.sin(a) * .12], [0, -a, PI / 2], [.04, .27, .018], col(wi % 2)); P('sph', [Math.cos(a) * .25, .03, Math.sin(a) * .25], [0, 0, 0], [.03, .018, .03], [1, .9, .7]); }
    P('sph', [0, .035, 0], [0, 0, 0], [.1, .035, .1], col(wi % 2));
  } else if (tipe === 'bulu') {   // bulu babi (landak laut)
    P('sph', [0, .1, 0], [0, 0, 0], [.1, .09, .1], [.18, .12, .28]);
    for (let k = 0; k < 26; k++) { const az = R() * 6.283, t = R() * 2.2 + .1, d = dirOf(t, az); P('cyl', [d[0] * .08, .1 + d[1] * .08, d[2] * .08], [0, az, t], [.009, .2, .009], [.25, .17, .38]); }
  } else if (tipe === 'kerang') {   // kerang raksasa: dua belahan bergerigi terbuka
    P('sph', [0, .1, 0], [0, 0, 0], [.34, .1, .24], mixc(c, [.8, .85, .7], .5)); P('sph', [0, .21, -.05], [0, 0, 0], [.3, .05, .2], [.2, .75, .7]);
    for (let k = -3; k <= 3; k++) P('cyl', [k * .09, .18, .14], [0, 0, 0], [.02, .06, .02], [.86, .88, .8]);
  } else {   // 'tabung' — organ pipa: kumpulan tabung dengan bibir
    for (let k = 0; k < 9; k++) { const a = k / 9 * 6.283, rr = .08 + R() * .16, h = .28 + R() * .4; P('cyl', [Math.cos(a) * rr, 0, Math.sin(a) * rr], [0, 0, 0], [.065 + R() * .02, h, .065], k % 2 ? c : tip); P('sph', [Math.cos(a) * rr, h, Math.sin(a) * rr], [0, 0, 0], [.058, .03, .058], dark); P('sph', [Math.cos(a) * rr, h * .5, Math.sin(a) * rr + .06], [0, 0, 0], [.025, .025, .025], pol); }
  }
  return out;
}
const TIPE_KARANG = ['cabang', 'otak', 'meja', 'kipas', 'tabung'], TIPE_EKSTRA = ['jamur', 'anemon', 'rumput', 'bintang', 'bulu', 'kerang'];
function _unit(g) { return g === 'cyl' ? cylinder(.6, 1, 1, 7) : g === 'sph' ? sphere(1, 10, 7) : cylinder(1, 1, .08, 16); }
function _kunci(g) { return 'lk_' + g; }

// ---- dunia
function buildLaut(gx) {
  const B = new Batch(gx), R = rng(20261211), rr = (a, b) => a + (b - a) * R(), look = LOOKS_LAUT.bawah, nodes = [];
  // dasar pasir bergelombang
  const NXg = 48, NZg = 40, X0 = -34, X1 = 34, Z0 = -40, Z1 = 9, hY = (x, z) => DASAR_Y + Math.sin(x * .55 + z * .31) * .07 + Math.sin(x * 1.7 - z * 1.1) * .025 + Math.max(0, Math.sin(x * .13 - 1) * .45) * clamp((-z - 6) / 20);
  const g = new Geo();
  for (let j = 0; j <= NZg; j++) for (let i = 0; i <= NXg; i++) {
    const x = lerp(X0, X1, i / NXg), z = lerp(Z0, Z1, j / NZg), y = hY(x, z), e = .08, dx = hY(x + e, z) - hY(x - e, z), dz = hY(x, z + e) - hY(x, z - e), nn = V.norm([-dx, 2 * e, -dz]);
    const rip = Math.sin(x * 5.3 + Math.sin(z * .8) * 2) * .5 + .5, c = mixc([.52, .47, .36], [.40, .37, .30], rip * .6 + clamp(-z / 40) * .3);
    g.vert([x, y, z], nn, c);
  }
  for (let j = 0; j < NZg; j++) for (let i = 0; i < NXg; i++) { const a = j * (NXg + 1) + i, b = a + 1, c = a + NXg + 1, d = c + 1; g.tri(a, c, d, false); g.tri(a, d, b, false); }
  const sea = new Node(gx.mesh(g)); sea.tint = [1, 1, 1]; sea.cull = false; sea.world = M.id(); sea.uvEmis = false; nodes.push(sea);
  // permukaan air dilihat dari bawah: langit-langit terang bergelombang
  { const s = new Geo(), n = [0, -1, 0], y = 0, v = (x, z) => s.vert([x, y, z], n, [.62, .92, .94]); const a = v(-120, 30), b = v(120, 30), c = v(120, -160), d = v(-120, -160); s.tri(a, b, c, false); s.tri(a, c, d, false); s.tri(a, c, b, false); s.tri(a, d, c, false);
    const cl = new Node(gx.mesh(s)); cl.emis = .95; cl.cull = false; cl.noShadow = true; cl.world = M.id(); cl.uvEmis = false; nodes.push(cl); }
  // terumbu latar: koloni tersebar (kecuali area aksi di sekitar x 0, z 0)
  const batu = (x, z, r) => B.prim('solid', sphere(1, 9, 6), M.mul(M.T(x, hY(x, z) + r * .2, z), M.S(r, r * .7, r * .9)), [.46, .5, .52], 0);
  for (let k = 0; k < 150; k++) {
    const x = rr(-14, 14), z = rr(-22, 4); if (Math.abs(x) < 1.7 && z > -1.8 && z < 2.2) continue;
    const tipe = R() < .7 ? TIPE_KARANG[Math.floor(R() * 5)] : TIPE_EKSTRA[Math.floor(R() * 6)], wi = Math.floor(R() * KARANG_WARNA.length), sc = rr(.8, 1.7) * (1 + Math.max(0, -z) * .02), ry = R() * 6.28, parts = bagianKarang(tipe, R, wi), y0 = hY(x, z) - .03;
    for (const p of parts) { const m = M.mul(M.T(x, y0, z), M.mul(M.RY(ry), M.mul(M.trs(p.p.map(v => v * sc), p.r, [1, 1, 1]), M.S(p.s[0] * sc, p.s[1] * sc, p.s[2] * sc)))); B.prim('solid', _unit(p.g), m, p.tint, 0); }
    if (k % 6 === 0) batu(x + rr(-.6, .6), z + rr(-.4, .4), rr(.3, .6));
  }
  for (let k = 0; k < 14; k++) batu(rr(-12, 12), rr(-20, 3), rr(.3, .8));
  const statics = B.nodes().concat(nodes);
  return { look, looks: LOOKS_LAUT, statics, water: [], shadowCenter: [0, DASAR_Y, -2], shadowR: 9, levY: DASAR_Y, name: 'laut', ambient: makeAmbienLaut(gx) };
}

// ---- unsur dinamis: gelembung naik, plankton melayang, perahu di permukaan, kawanan ikan jauh
function makeAmbienLaut(gx) {
  const nodes = [], m = (k, fn) => gx.cached(k, fn), mk = (mesh, p) => Object.assign(new Node(mesh), p);
  const bub = [...Array(26)].map((_, i) => { const n = mk(m('lb', () => sphere(1, 8, 6)), { tint: [.85, 1, 1], emis: .8, noShadow: true, alpha: .55 }); nodes.push(n); return { n, i }; });
  const plk = [...Array(46)].map((_, i) => { const n = mk(m('lp', () => sphere(1, 5, 4)), { tint: [1, 1, .9], emis: .9, noShadow: true, alpha: .5 }); nodes.push(n); return { n, i }; });
  const hull = makePerahu(gx, { warna: '#d44b3a', warna2: '#f3ecdc', sisi: 1 }); hull.s = [1.5, 1.5, 1.5]; nodes.push(hull);
  const far = [...Array(14)].map((_, i) => { const root = new Node(), body = root.add(mk(m('lfb', () => sphere(1, 8, 6)), { tint: [.9, .75, .3], outline: .004 })); body.s = [.12, .06, .035];
    const tail = root.add(mk(m('lft', () => cylinder(0, .6, 1, 5)), { tint: [.95, .6, .2] })); tail.r = [0, 0, -PI / 2]; tail.s = [.06, .09, .02]; tail.p = [-.11, 0, 0]; nodes.push(root); return { root, i, tail }; });
  return { nodes, update(gt, W) {
    bub.forEach(({ n, i }) => { const T = 7 + (i % 5), u = ((gt / T + i * .137) % 1), sz = .035 + (i % 4) * .015; n.p = [-3.5 + (i * 7.31 % 7) + Math.sin(gt * .9 + i) * .15, DASAR_Y + 1.2 + u * 3.0, -1.5 + (i * 3.7 % 9) - 5]; n.s = [sz, sz, sz]; n.alpha = .5 * Math.sin(PI * u); });
    plk.forEach(({ n, i }) => { const sz = .012 + (i % 3) * .005; n.p = [-5 + (i * 3.1 % 10) + Math.sin(gt * .2 + i) * .5, DASAR_Y + .4 + (i * 1.7 % 3), -6 + (i * 2.3 % 8) + Math.cos(gt * .17 + i) * .4]; n.s = [sz, sz, sz]; n.alpha = .4 + .3 * Math.sin(gt + i); });
    hull.p = [-.6, .06 + Math.sin(gt * 1.1) * .03, -2.2]; hull.r = [0, .2, Math.sin(gt * .9) * .04];
    far.forEach(({ root, i, tail }) => { const a = gt * (.25 + (i % 3) * .05) + i * .9, R0 = 4 + (i % 5) * .9; root.p = [Math.sin(a) * R0 + 1, DASAR_Y + 1.3 + (i % 4) * .5 + Math.sin(a * 2) * .2, -9 + Math.cos(a) * 2.4 - (i % 3)]; root.r = [0, -a + PI, Math.sin(gt * 7 + i) * .1]; tail.r = [0, Math.sin(gt * 11 + i) * .6, -PI / 2]; });
  } };
}

// ---- props -----------------------------------------------------------------
class KarangProp {
  constructor(gx, spec, i) {
    this.spec = spec; this.node = new Node(); this.extra = []; const R = rng(300 + (spec.benih || 1)), tipe = spec.tipe || 'cabang', parts = bagianKarang(tipe, R, spec.warna ?? 0);
    this.parts = parts.map(p => { const n = new Node(gx.cached(_kunci(p.g), () => _unit(p.g))); n.tint = p.tint; n.outline = .004; this.node.add(n); return { n, p }; });
    this.frag = [...Array(7)].map((_, k) => { const n = new Node(gx.cached(_kunci('cyl'), () => _unit('cyl'))); n.tint = KARANG_WARNA[(spec.warna ?? 0) % 6]; n.outline = .003; this.extra.push(n); return { n, a: R() * 6.28, d: .35 + R() * .6, l: .12 + R() * .16 }; });
  }
  update(t, ts, W) {
    const s = this.spec, u = clamp(ts / W.dur), sc0 = s.skala || 1, tg = s.tumbuh ? lerp(s.tumbuh[0], s.tumbuh[1], ease(u)) : 1, pt = s.patah ? clamp((u - s.patah[0]) / Math.max(.02, s.patah[1] - s.patah[0])) : 0, sc = sc0 * tg;
    const x = W.wx(s.x ?? .5), z = s.z ?? 0, y = (s.y ?? DASAR_Y) - .03;
    this.node.p = [x, y, z]; this.node.r = [0, s.rot || 0, 0]; this.node.s = [sc, sc, sc];
    this.parts.forEach(({ n, p }) => { const top = clamp(p.p[1] / .6), br = pt * (.4 + .6 * top); n.p = [p.p[0] * (1 + br * .2), p.p[1] * (1 - br * .55), p.p[2]]; n.r = [p.r[0] + br * (p.p[0] > 0 ? 1 : -1) * 1.1, p.r[1], p.r[2] + br * 1.2 * (p.p[2] > 0 ? 1 : -1)]; n.s = [p.s[0], p.s[1] * (1 - br * .5), p.s[2]]; });
    this.frag.forEach(f => { f.n.visible = pt > .15; const k = clamp((pt - .15) / .5); f.n.p = [x + Math.cos(f.a) * f.d * sc0 * k, y + .02 + (1 - k) * .5, z + Math.sin(f.a) * f.d * sc0 * k]; f.n.r = [PI / 2 + f.a, f.a, 1.2]; f.n.s = [.035 * sc0, f.l * sc0, .035 * sc0]; });
  }
}
class JangkarProp {
  constructor(gx, spec, i) {
    this.spec = spec; this.node = new Node(); this.extra = []; const m = (k, fn) => gx.cached(k, fn), mk = (mesh, p) => this.node.add(Object.assign(new Node(mesh), p)), iron = [.30, .33, .40];
    mk(m('jk_s', () => cylinder(.7, 1, 1, 8)), { tint: iron, outline: .006 }).s = [.045, 1.0, .045];
    const st = mk(m('jk_s', () => cylinder(.7, 1, 1, 8)), { tint: iron, outline: .006 }); st.s = [.04, .7, .04]; st.r = [0, 0, PI / 2]; st.p = [-.35, .85, 0];
    const ring = mk(m('jk_r', () => sphere(1, 10, 6)), { tint: iron, outline: .005 }); ring.s = [.09, .09, .02]; ring.p = [0, 1.05, 0];
    for (const sg of [-1, 1]) { const arm = mk(m('jk_s', () => cylinder(.7, 1, 1, 8)), { tint: iron, outline: .006 }); arm.s = [.04, .55, .04]; arm.r = [0, 0, sg * 1.05]; arm.p = [0, .02, 0];
      const fl = mk(m('jk_f', () => sphere(1, 8, 5)), { tint: iron, outline: .006 }); fl.s = [.12, .06, .04]; fl.p = [sg * -.47, .45, 0]; fl.r = [0, 0, sg * -.5]; }
    this.rope = Object.assign(new Node(m('jk_s', () => cylinder(.7, 1, 1, 8))), { tint: [.72, .6, .38], outline: .004 }); this.extra.push(this.rope);
  }
  update(t, ts, W) {
    const s = this.spec, u = clamp(ts / W.dur), J = s.jalur || [[0, 0, DASAR_Y, 0], [1, 0, DASAR_Y, 0]]; let i = 0; while (i < J.length - 2 && u > J[i + 1][0]) i++;
    const A = J[i], Bq = J[Math.min(i + 1, J.length - 1)], k = Bq[0] === A[0] ? 1 : ease(clamp((u - A[0]) / (Bq[0] - A[0])));
    const x = W.wx(lerp(A[1], Bq[1], k)), y = lerp(A[2], Bq[2], k), z = lerp(A[3], Bq[3], k), sw = Math.sin(ts * 1.6) * .08 * (1 - (k > .98 && A[2] === Bq[2] ? 1 : 0)), sc = s.skala || 1;
    this.node.p = [x, y, z]; this.node.r = [0, s.rot || 0, sw]; this.node.s = [sc, sc, sc];
    const top = y + 1.05 * sc, len = Math.max(.01, 0.1 - top); this.rope.p = [x, top, z]; this.rope.s = [.014, len, .014]; this.rope.visible = len > .02;
  }
}
class IkanProp {
  constructor(gx, spec, i) {
    this.spec = spec; this.node = new Node(); this.extra = []; const R = rng(500 + (spec.benih || 1)), pal = spec.warna || [[1, .72, .2], [.98, .5, .2], [.3, .75, .95], [.95, .9, .35]], m = (k, fn) => gx.cached(k, fn);
    this.f = [...Array(spec.n || 12)].map((_, k) => { const col = pal[k % pal.length], root = new Node(), body = root.add(Object.assign(new Node(m('ik_b', () => sphere(1, 10, 7))), { tint: col, outline: .004 })); body.s = [.12, .062, .035];
      const tail = root.add(Object.assign(new Node(m('ik_t', () => cylinder(0, .6, 1, 5))), { tint: mixc(col, [1, 1, 1], .2) })); tail.r = [0, 0, -PI / 2]; tail.s = [.06, .09, .02]; tail.p = [-.1, 0, 0];
      const fin = root.add(Object.assign(new Node(m('ik_t', () => cylinder(0, .6, 1, 5))), { tint: col })); fin.s = [.03, .05, .015]; fin.p = [0, .05, 0];
      const eye = root.add(Object.assign(new Node(m('ik_e', () => sphere(1, 6, 5))), { tint: [1, 1, 1], emis: .3 })); eye.s = [.014, .014, .014]; eye.p = [.07, .015, .028]; this.extra.push(root); return { root, tail, a: R() * 6.28, rf: .5 + R() * .9, dy: (R() - .5) * 1.2, sp: .7 + R() * .6, ph: R() * 6.28 }; });
  }
  update(t, ts, W) {
    const s = this.spec, u = clamp(ts / W.dur), c = [W.wx(s.x ?? .5), s.y ?? (DASAR_Y + 1.1), s.z ?? 0], r = s.r ?? 1.3, h = s.sembunyi ? ease(clamp((u - s.sembunyi[0]) / Math.max(.02, s.sembunyi[1] - s.sembunyi[0]))) : 0, mc = s.muncul ? ease(clamp((u - s.muncul[0]) / Math.max(.02, s.muncul[1] - s.muncul[0]))) : 0, hv = clamp(h - mc), ski = s.skala || 1.3;
    const home = s.rumah || [c[0], DASAR_Y + .35, c[2]];
    this.f.forEach(q => { const a = ts * .55 * q.sp + q.a, ex = Math.cos(a) * r * q.rf, ez = Math.sin(a) * r * q.rf * .7, ey = Math.sin(a * 1.7 + q.ph) * .15 + q.dy * .35;
      const px = lerp(c[0] + ex, home[0] + Math.sin(q.a * 3) * .25, hv), py = lerp(c[1] + ey, home[1] + Math.abs(Math.sin(q.a * 2)) * .3, hv), pz = lerp(c[2] + ez, home[2] + Math.cos(q.a * 3) * .2, hv);
      q.root.p = [px, py, pz]; q.root.r = [0, -a + PI + (hv > .01 ? 0 : 0), Math.sin(ts * 5 + q.ph) * .08]; q.tail.r = [0, Math.sin(ts * 12 * q.sp + q.ph) * .6, -PI / 2]; const k2 = ski * (1 - hv * .75); q.root.s = [k2, k2, k2]; });
  }
}

// cipratan air saat terjun: cincin riak + tetesan balistik. spec: {x, z, mulai (0..1), skala}
class CipratanProp {
  constructor(gx, spec, i) {
    this.spec = spec; this.extra = []; this.node = new Node(); const R = rng(900 + i), mk = (mesh, o) => Object.assign(new Node(mesh), o);
    this.rings = [0, 1, 2].map(() => { const r = makeRipple(gx); this.extra.push(r); return r; });
    this.d = [...Array(26)].map(() => { const n = mk(gx.cached('csp_d', () => sphere(1, 6, 5)), { tint: [.85, .97, 1], emis: .5, noShadow: true }); this.extra.push(n);
      const a = R() * 2 * PI, v = .6 + R() * 1.1; return { n, vx: Math.cos(a) * v * .55, vz: Math.sin(a) * v * .55, vy: 1.8 + R() * 2.2, r: .018 + R() * .03 }; });
  }
  update(t, ts, W) {
    const s = this.spec, u = clamp(ts / W.dur), k0 = (u - (s.mulai ?? .5)) * W.dur, sc = s.skala || 1, x = W.wx(s.x ?? .5), z = s.z ?? 0, wy = W.waterY;
    this.rings.forEach((r, j) => { const kk = (k0 - j * .16) / 1.1; if (kk > 0 && kk < 1) { r.visible = true; r.alpha = (1 - kk) * .8; const q = (.12 + kk * .8) * sc; r.p = [x, wy + .015, z]; r.s = [q, 1, q]; } else r.visible = false; });
    this.d.forEach(q => { const tt = k0; if (tt > 0 && tt < 1.0) { const y = q.vy * tt - 4.9 * tt * tt; if (y < -.02) { q.n.visible = false; return; } q.n.visible = true; q.n.p = [x + q.vx * tt * sc, wy + y * sc * .6, z + q.vz * tt * sc]; const r = q.r * sc; q.n.s = [r, r, r]; } else q.n.visible = false; });
  }
}
