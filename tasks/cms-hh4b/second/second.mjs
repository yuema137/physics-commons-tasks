// Independent scorer written from SCORING.md 1.3 only (sections 4-7 and 9).
// usage: node second.mjs vectors.json answers.json [--check]   (--check: every profiled limit also by a second method)
import { readFileSync, writeFileSync } from 'node:fs';
const Z = 1.959963984540054, NG = 50, UNIT = 1n << 24n;
const TT = [0, 0, 6.313752, 2.919986, 2.353363, 2.131847, 2.015048, 1.943180, 1.894579, 1.859548, 1.833113];
const CHECK = process.argv.includes('--check'), KINDS = ['scale', 'resolution', 'softjets'], REGIONS = ['low', 'middle', 'high'];
const diag = [], stats = { limits: 0, evals: 0, newton: 0, worst: 0, direct: 0, slope: Infinity, falls: 0, infinite: 0, reordered: 0 };

const parse = t => { // C hexadecimal floating text
  const m = /^([+-]?)0x([0-9a-f]+)(?:\.([0-9a-f]*))?p([+-]?\d+)$/i.exec(t);
  if (!m) throw Error('bad hex ' + t);
  const fr = m[3] ?? '';
  return (m[1] === '-' ? -1 : 1) * Number(BigInt('0x' + m[2] + fr)) * 2 ** (Number(m[4]) - 4 * fr.length);
};
const abs = x => x < 0n ? -x : x, bits = x => x.toString(2).length;
function ratio(a, b) { // a/b as a double, correct to about one unit in the last place
  if (b === 0n) return NaN;
  if (a === 0n) return 0;
  const neg = (a < 0n) !== (b < 0n); a = abs(a); b = abs(b);
  const k = Math.max(0, 80 - bits(a) + bits(b));
  const v = Number((a << BigInt(k)) / b) * 2 ** -k;
  return neg ? -v : v;
}
const sum = a => a.reduce((x, y) => x + y, 0n);

// sums per cell and key (group, or range): W[label][cell][key], V likewise
function collect(part, score, edges, keys, nk, use = () => true) {
  const nc = edges.length + 1;
  const mk = () => [0, 1, 2, 3].map(() => Array.from({ length: nc }, () => Array(nk).fill(0n)));
  const W = mk(), V = mk();
  for (let i = 0; i < score.length; i++) {
    if (!use(i)) continue;
    let c = 0; while (c < edges.length && score[i] < edges[c]) c++;
    const w = BigInt(part.weight[i]), l = part.label[i], g = keys[i];
    W[l][c][g] += w; V[l][c][g] += w * w;
  }
  return { W, V };
}
const full = (o, n = 60n) => o.s > 0n && o.B > 0n && o.B * o.B >= n * o.V;
const add = (o, x) => ({ s: o.s + x.s, B: o.B + x.B, V: o.V + x.V }), NIL = { s: 0n, B: 0n, V: 0n };
function rest(out, cur, s) { // an open bin left at the end joins the last closed bin only if it has signal
  if (!cur.length) return;
  if (s > 0n && out.length) out[out.length - 1] = out.at(-1).concat(cur);
  else { out.push(cur); diag.push('rest stays a bin'); }
}
function cut(part, score, first, T) { // step 2: bins as lists of new cell numbers, and all edges
  const w = part.weight.map(BigInt), l = part.label, Y = [0n, 0n];
  w.forEach((x, i) => { if (l[i] < 2) Y[l[i]] += x; });
  if (Y[0] <= 0n || Y[1] <= 0n) diag.push('Y<=0 in step 2');
  const f = [T[0] * Y[1], T[1] * Y[0]]; // B and V in units of 1/(Y0 Y1) and its square
  // cells: lists of the different scores in falling order, each with the sums of its events
  const todo = Array.from({ length: first.length + 1 }, () => []); let c = 0, last;
  for (const i of score.map((_, i) => i).sort((x, y) => score[y] - score[x])) {
    while (c < first.length && score[i] < first[c].t) c++;
    if (!last || last.t !== score[i]) todo[c].push(last = { t: score[i], text: part.score[i], ...NIL });
    if (l[i] === 2) last.s += w[i];
    else if (l[i] < 2) { const x = w[i] * f[l[i]]; last.B += x; last.V += x * x; }
  }
  const edges = [], bins = []; let cur = [], open = NIL, id = 0;
  const close = () => { bins.push(cur); cur = []; open = NIL; };
  for (let k = 0; k < todo.length; k++) {
    for (let cell = todo[k]; cell;) {
      const all = cell.reduce(add, open), n = cur.length + 1; let low = null;
      if (full(all) && (n > 2 || (n === 2 && all.B * all.B > 240n * all.V))) { // too wide
        let o = open; const j = cell.findIndex(x => full(o = add(o, x), 80n));
        if (j >= 0 && j < cell.length - 1) { edges.push(cell[j]); low = cell.slice(j + 1); }
        diag.push(low ? 'cut' : j < 0 ? 'no cut found' : 'cut at smallest score');
      }
      cur.push(id++); open = all;
      if (full(all)) close();
      cell = low;
    }
    if (k < first.length) edges.push(first[k]);
  }
  rest(bins, cur, open.s);
  return { bins, edges };
}
function join(items, W, V, Y, js, T) { // step 3; items: lists of cells; W, V: [label][cell]; js: background samples
  let [a, b] = js, [Ya, Yb] = [Y[a], Y[b]], [Ta, Tb] = [T[a], T[b]];
  if (Ya <= 0n || Yb <= 0n) diag.push('Y<=0 in join');
  if (Ya === 0n) { Ya = 1n; Ta = 0n; }
  if (Yb === 0n) { Yb = 1n; Tb = 0n; }
  const out = []; let cur = [], s = 0n, B = 0n, VV = 0n;
  const ca = Ta * Yb, cb = Tb * Ya, sg = Ya * Yb > 0n ? 1n : -1n;
  for (const it of items) {
    cur = cur.concat(it);
    for (const c of it) {
      s += W[2][c];
      B += sg * (W[a][c] * ca + W[b][c] * cb);
      VV += V[a][c] * ca * ca + V[b][c] * cb * cb;
    }
    if (full({ s, B, V: VV })) { out.push(cur); cur = []; s = B = VV = 0n; }
  }
  rest(out, cur, s);
  return out;
}
const h = x => { // x - ln(1+x), without cancellation
  if (Math.abs(x) > 0.02) return x - Math.log1p(x);
  let t = 0; for (let k = 14; k >= 2; k--) t = (k % 2 ? -1 : 1) / k + x * t;
  return x * x * t;
};
function solve(use) { // 5.2
  if (!use.length) return Infinity;
  const F = m => { let t = 0; for (const u of use) t += u.n * h(m * u.s / u.n); return 2 * t; };
  let lo = 0, hi = 1; while (F(hi) < Z * Z) { lo = hi; hi *= 2; }
  for (;;) { const m = (lo + hi) / 2; if (m <= lo || m >= hi) return m; if (F(m) < Z * Z) lo = m; else hi = m; }
}

// ---- 5.3 ----
const LEG = [x => x, x => (3 * x * x - 1) / 2, x => (5 * x * x - 3) * x / 2, x => ((35 * x * x - 30) * x * x + 3) / 8, x => ((63 * x * x - 70) * x * x + 15) * x / 8];
const GX = Math.sqrt(0.6);
function meanLeg(k, l, u) { // mean over [l, u]; three-point Gauss rule, exact up to degree 5, stable for u -> l
  const f = LEG[k], c = l + u - 1, r = Math.max(0, u - l); // y = 2x - 1 runs over c +- r
  return (5 * f(c - r * GX) + 8 * f(c) + 5 * f(c + r * GX)) / 18;
}
// bins, in the order of 5.3: s, b, v, B, V, Bo, Vo. Gives L_i = mu e^(KAP tau) s_i + n_i + bet_i . t, with t = (u, t_1..t_5, tau, w_1..w_m)
const KAP = Math.log(1.24), A0 = 0.011, A1 = 0.19, TAU = 6, G = 7;
function model(bins) {
  const x = bins.filter(q => q.b > 0).map(q => ({ ...q, s: Math.max(0, q.s), n: q.b + q.v / q.b })), m = x.length;
  let sp = 0; for (const q of x) sp += q.s;
  if (m < 2 || sp === 0) return { a: A0, none: true };
  let c = 0; const p = x.map((q, i) => {
    const hi = 1 - c / sp; c += q.s;
    const lo = i === m - 1 ? 0 : Math.max(0, 1 - c / sp);
    q.width = hi - lo; return LEG.map((_, k) => hi > lo ? meanLeg(k, lo, hi) : LEG[k](2 * lo - 1));
  });
  let C = 0;
  for (let k = 0; k < 5; k++) {
    let ck = 0, wk = 0;
    x.forEach((q, i) => { const f = (2 * k + 3) * q.width * p[i][k] / q.b; ck += f * (q.Bo - q.B); wk += f * f * (q.Vo + q.V); });
    C += (ck * ck - wk) / 5;
  }
  const a = Math.sqrt(A0 ** 2 + A1 ** 2 * Math.max(0, C)), K = G + m, bet = x.map(() => new Float64Array(K));
  x.forEach((q, i) => {
    bet[i][0] = q.n; for (let k = 0; k < 5; k++) bet[i][1 + k] = a * q.n * p[i][k];
    bet[i][G + i] = q.delta = Math.sqrt(0.25 * q.v) * q.n / q.b;
  });
  return { a, m, K, s: x.map(q => q.s), n: x.map(q => q.n), delta: x.map(q => q.delta), bet };
}
// First method: the definition itself. Q(mu) by Newton in all parameters together (tau too), Cholesky with diagonal scaling, backtracking
// inside L > 0; then Newton in mu. For fixed tau the minimum over the rest is unique, and what remains is convex in tau: one stationary point.
function minimum(M, mu, start) {
  const { m, K, s, n, bet } = M, J = bet.map(r => Float64Array.from(r));
  const val = t => { // half of the function; Infinity outside
    let f = 0; const x = new Float64Array(m), r = mu * Math.exp(KAP * t[TAU]);
    for (let i = 0; i < m; i++) { let d = r * s[i]; for (let k = 0; k < K; k++) d += bet[i][k] * t[k]; x[i] = d / n[i]; if (!(x[i] > -1)) return { f: Infinity }; f += n[i] * h(x[i]); }
    for (let k = 1; k < K; k++) f += t[k] * t[k] / 2;
    return { f, x, r };
  };
  let t = start ?? new Float64Array(K), c = val(t);
  if (c.f === Infinity) { t = new Float64Array(K); c = val(t); }
  const H = Array.from({ length: K }, () => new Float64Array(K)), g = new Float64Array(K), sc = new Float64Array(K), y = new Float64Array(K);
  let small = 0, it = 0;
  for (; it < 500; it++) {
    for (let k = 0; k < K; k++) { g[k] = k ? t[k] : 0; H[k].fill(0); if (k) H[k][k] = 1; }
    let bend = 0; // second derivative of the signal in tau, times the slope in L
    for (let i = 0; i < m; i++) {
      const e = 1 + c.x[i], r = c.x[i] / e, u = 1 / (n[i] * e * e), row = J[i];
      row[TAU] = KAP * c.r * s[i]; bend += r * KAP * row[TAU];
      for (let k = 0; k < K; k++) { const q = row[k]; if (q === 0) continue; g[k] += r * q; for (let l = 0; l <= k; l++) H[k][l] += u * q * row[l]; }
    }
    H[TAU][TAU] += Math.max(0, bend); // not negative near the minimum
    for (let k = 0; k < K; k++) sc[k] = 1 / Math.sqrt(H[k][k]);
    for (let k = 0; k < K; k++) for (let l = 0; l <= k; l++) {
      let v = H[k][l] * sc[k] * sc[l]; for (let q = 0; q < l; q++) v -= H[k][q] * H[l][q];
      if (k === l) { if (!(v > 0)) { stats.badpivot = (stats.badpivot ?? 0) + 1; v = 1e-16; } H[k][k] = Math.sqrt(v); } else H[k][l] = v / H[l][l];
    }
    let dec = 0;
    for (let k = 0; k < K; k++) { let v = -g[k] * sc[k]; for (let q = 0; q < k; q++) v -= H[k][q] * y[q]; y[k] = v / H[k][k]; dec += y[k] * y[k]; }
    for (let k = K - 1; k >= 0; k--) { let v = y[k]; for (let q = k + 1; q < K; q++) v -= H[q][k] * y[q]; y[k] = v / H[k][k]; }
    const step = y.map((v, k) => v * sc[k]);
    let al = 1, z, w;
    for (;; al /= 2) { z = t.map((v, k) => v + al * step[k]); w = val(z); if (w.f <= c.f - 1e-4 * al * dec + 1e-14 * (1 + c.f) || al < 1e-18) break; }
    if (al < 1e-18) { stats.stuck = (stats.stuck ?? 0) + 1; break; }
    t = z; c = w; stats.newton++;
    if (dec < 1e-15 && ++small === 2 || dec < 1e-26) break; // after dec < 1e-15 one more step squares the error
  }
  if (it >= 500) stats.nonconv = (stats.nonconv ?? 0) + 1;
  stats.evals++;
  let d = 0; for (let i = 0; i < m; i++) d += 2 * c.x[i] / (1 + c.x[i]) * s[i] * c.r / mu;
  return { mu, r: c.r, Q: 2 * c.f, d, t }; // d = dQ/dmu at fixed t, which is the full derivative at the minimum
}
const TOP = 1e6, ZZ = Z * Z;
function profiled(bins) {
  const M = model(bins); stats.limits++;
  if (M.none) return { a: M.a, limit: Infinity };
  // With all parameters 0 the function is that of 5.2, so Q <= Q_stat and the limit is at or above the statistics-only one: start there, go up in steps of 5%
  const lo0 = solve(M.s.map((s, i) => ({ s, n: M.n[i] })).filter(q => q.s > 0));
  let limit = Infinity, A = minimum(M, lo0 * (1 - 1e-12)), B = null;
  while (A.r <= TOP) { // r = mu 1.24^tau rises with mu
    const N = minimum(M, A.mu * 1.05, A.t);
    if (N.Q >= ZZ) { B = N; break; }
    if (N.Q < A.Q - 1e-11) stats.falls++;
    A = N;
  }
  if (B) { // bracket A.Q < z^2 <= B.Q: Newton in mu, bisection when it leaves the bracket
    let c = B, last = Infinity;
    for (let k = 0; k < 200; k++) {
      let mu = c.mu + (ZZ - c.Q) / c.d;
      if (Math.abs(mu - c.mu) <= 4e-16 * c.mu) break;
      if (k > 6 && Math.abs(mu - c.mu) >= last) break; // rounding level
      if (k > 6) last = Math.abs(mu - c.mu);
      if (!(mu > A.mu && mu < B.mu)) { mu = (A.mu + B.mu) / 2; if (mu <= A.mu || mu >= B.mu) break; }
      c = minimum(M, mu, c.t); if (c.Q < ZZ) A = c; else B = c;
    }
    if (c.r <= TOP) { limit = c.mu; stats.slope = Math.min(stats.slope, c.d * c.mu / c.Q); stats.residual = Math.max(stats.residual ?? 0, Math.abs(c.Q - ZZ)); }
    else stats.above_top = (stats.above_top ?? 0) + 1;
  }
  if (limit === Infinity) stats.infinite++; else stats.largest = Math.max(stats.largest ?? 0, limit);
  if (CHECK) {
    const o = second(M, limit), e = o === limit ? 0 : Math.abs(o / limit - 1);
    if (!(e <= stats.worst)) stats.worst = e;
  }
  return { a: M.a, limit };
}
// Second method (--check): the way with r of 5.3. The parameter of each bin is removed by its quadratic equation, the 6 common ones by Newton
// with pivoted elimination from another start; bisection in r. Then Q(limit) = z^2 is tested by a plain search in tau. Shares only model().
function second(M, first) {
  const { m, s, n, bet, delta } = M, N = 6;
  const val = (r, t) => {
    let f = 0; const L = [], D = [];
    for (let i = 0; i < m; i++) {
      let e = n[i] + r * s[i]; for (let k = 0; k < N; k++) e += bet[i][k] * t[k];
      const d = delta[i] ** 2, q = e - d, w = Math.hypot(q, 2 * Math.sqrt(d * n[i])), l = q > 0 ? (q + w) / 2 : 2 * d * n[i] / (w - q);
      if (!(l > 0)) return null;
      const u = -delta[i] * (1 - n[i] / l); L.push(l); D.push(l / w);
      f += 2 * n[i] * h((l - n[i]) / n[i]) + u * u;
    }
    for (let k = 1; k < N; k++) f += t[k] * t[k];
    return { f, L, D };
  };
  const min = r => { // q(r) and r q'(r)
    let t = Array.from({ length: N }, (_, k) => k ? 0.001 * (k % 2 ? 1 : -1) : 0.01), c = val(r, t);
    if (!c) { t.fill(0); c = val(r, t); }
    for (let it = 0, small = 0; it < 300; it++) {
      const E = Array.from({ length: N }, (_, k) => { const e = Array(N + 1).fill(0); if (k) { e[k] = 2; e[N] = -2 * t[k]; } return e; });
      for (let i = 0; i < m; i++) {
        const j = bet[i], g = 2 * (c.L[i] - n[i]) / c.L[i], u = 2 * n[i] / c.L[i] ** 2 * c.D[i];
        for (let k = 0; k < N; k++) { E[k][N] -= g * j[k]; for (let l = 0; l < N; l++) E[k][l] += u * j[k] * j[l]; }
      }
      const g0 = E.map(e => -e[N]);
      for (let k = 0; k < N; k++) {
        let p = k; for (let l = k + 1; l < N; l++) if (Math.abs(E[l][k]) > Math.abs(E[p][k])) p = l;
        [E[k], E[p]] = [E[p], E[k]];
        for (let l = k + 1; l < N; l++) { const q = E[l][k] / E[k][k]; for (let e = k; e <= N; e++) E[l][e] -= q * E[k][e]; }
      }
      const y = Array(N); for (let k = N - 1; k >= 0; k--) { let v = E[k][N]; for (let l = k + 1; l < N; l++) v -= E[k][l] * y[l]; y[k] = v / E[k][k]; }
      const dec = -g0.reduce((q, v, k) => q + v * y[k], 0);
      let al = 1, z, w; for (; al > 1e-15; al *= 0.6) { z = t.map((v, k) => v + al * y[k]); w = val(r, z); if (w && (dec < 1e-9 || w.f <= c.f - 1e-3 * al * dec)) break; } // near the minimum the full step: q' needs a small gradient, not only a small q
      if (al <= 1e-15) break;
      t = z; c = w; if (dec < 1e-15 && ++small === 2 || dec < 1e-26) break;
    }
    let d = 0; for (let i = 0; i < m; i++) d += 2 * (1 - n[i] / c.L[i]) * s[i];
    return { q: c.f, rd: r * d };
  };
  const left = r => { const e = min(r); return e.q + (KAP / 2 * e.rd) ** 2; };
  let lo = 0, hi = 1e-3; while (left(hi) < ZZ) { if (hi >= TOP) return Infinity; lo = hi; hi = Math.min(TOP, 2 * hi); }
  while (hi - lo > 2e-15 * hi) { const c = (lo + hi) / 2; if (c <= lo || c >= hi) break; if (left(c) < ZZ) lo = c; else hi = c; }
  const r = (lo + hi) / 2, out = r * Math.exp(KAP * KAP / 2 * min(r).rd);
  if (first < Infinity && stats.limits % 10 === 0) { // the definition: smallest q(first 1.24^tau) + tau^2 over a grid in tau, then by thirds
    const f = tau => min(first * Math.exp(KAP * tau)).q + tau * tau;
    let best = 0; for (let k = -60; k <= 60; k++) if (f(k / 20) < f(best)) best = k / 20;
    let a = best - 0.05, b = best + 0.05; for (let k = 0; k < 45; k++) { const u = a + (b - a) / 3, v = b - (b - a) / 3; if (f(u) < f(v)) b = v; else a = u; }
    stats.direct = Math.max(stats.direct, Math.abs(f((a + b) / 2) - ZZ)); stats.direct_cases = (stats.direct_cases ?? 0) + 1;
  }
  return out;
}
// 5.3, order: falling W_c / B on the test events, exact; equal ratios in the order of the scores; B <= 0 last
function sorted(cells, W, Y, js, T) {
  const [a, b] = js.map(j => Y[j] === 0n ? [1n, 0n] : [Y[j], T[j]]); // B in units of 1/(Ya Yb)
  if (a[0] < 0n || b[0] < 0n) diag.push('Y<0 in order');
  const x = cells.map((q, i) => ({ q, i, w: q.reduce((t, c) => t + W[2][c], 0n), B: q.reduce((t, c) => t + W[js[0]][c] * a[1] * b[0] + W[js[1]][c] * b[1] * a[0], 0n) }));
  const cmp = (p, r) => {
    if (p.B <= 0n || r.B <= 0n) return (p.B <= 0n) - (r.B <= 0n) || p.i - r.i;
    const d = r.w * p.B - p.w * r.B; return d < 0n ? -1 : d > 0n ? 1 : p.i - r.i;
  };
  x.sort(cmp); if (x.some((p, i) => p.i !== i)) { stats.reordered++; diag.push('order changed'); }
  return x.map(p => p.q);
}
function run(c) {
  const T = c.totals.map(BigInt), vs = c.val.score.map(parse), ts = c.test.score.map(parse);
  // step 1
  const sig = vs.map((s, i) => [s, BigInt(c.val.weight[i]), c.val.score[i]]).filter((_, i) => c.val.label[i] === 2).sort((x, y) => y[0] - x[0]);
  const S = sum(sig.map(x => x[1])); if (S <= 0n) diag.push('S<=0 in step 1');
  const cum = []; let run = 0n;
  for (let i = 0; i < sig.length; i++) { run += sig[i][1]; if (i + 1 === sig.length || sig[i + 1][0] !== sig[i][0]) cum.push([sig[i][0], run, sig[i][2]]); }
  const first = [];
  for (let k = 1n; k < 20n; k++) {
    const e = cum.find(x => 20n * x[1] >= k * S);
    if (first.at(-1)?.t !== e[0]) first.push({ t: e[0], text: e[2] });
  }
  if (first.length < 19) diag.push('repeated edges: ' + first.length + ' different');
  const { bins: step2, edges: all } = cut(c.val, vs, first, T), edges = all.map(x => x.t);
  if (edges.includes(0)) diag.push('edge is zero');
  const res = { edges: all.map(x => x.t === 0 ? '0x0.0p+0' : x.text) }, nc = edges.length + 1, ids = Array.from({ length: nc }, (_, k) => k);
  const dt = collect(c.test, ts, edges, c.test.group, NG), dr = collect(c.test, ts, edges, c.test.region, 3), hs = c.shift.score.map(parse);
  const none = hs.map(() => 0), X = KINDS.map((_, k) => collect(c.shift, hs, edges, none, 1, i => c.shift.kind[i] === k).W.map(l => l.map(x => x[0]))); // X[kind][label][cell]
  // per cell sums without group g (-1: with all)
  const without = (M, g) => M.map(l => l.map(x => sum(x) - (g < 0 ? 0n : x[g])));
  const views = Array.from({ length: NG + 1 }, (_, k) => {
    const W = without(dt.W, k - 1), V = without(dt.V, k - 1); let Y = W.map(sum); const S = Y[2]; // S and Y_j
    return { W, V, S, Y };
  });
  const quot = (w, T, Y) => Y === 0n ? 0 : ratio(w * T, Y * UNIT), quot2 = (v, T, Y) => Y === 0n ? 0 : ratio(v * T * T, (Y * UNIT) ** 2n);
  const over = (M, q) => q.reduce((t, k) => t + M[k], 0n);
  // b and v of 5.1, from exact sums (w: list of [sum of W, sample], likewise vv)
  const both = (list, Y, p) => { const d = list.map(([x, l]) => Y[l] === 0n ? [0n, 1n] : [x * T[l] ** p, (Y[l] * UNIT) ** p]); return ratio(d[0][0] * d[1][1] + d[1][0] * d[0][1], d[0][1] * d[1][1]); };
  for (const [name, js, other] of [['primary', [0, 1], 3], ['mixed', [3, 1], 0]]) {
    const mj = js[0], N = views[0], cells = sorted(join(step2, N.W, N.V, N.Y, js, T), N.W, N.Y, js, T);
    const at = (w, main) => {
      if (w.S <= 0n || js.some(l => w.Y[l] <= 0n) || w.Y[other] <= 0n) diag.push('S or Y <= 0 in limit');
      const sg = x => w.S > 0n ? quot(x, T[2], w.S) : 0;
      const bins = cells.map(q => {
        const W = l => over(w.W[l], q), V = l => over(w.V[l], q), ch = (k, l) => over(X[k][l], q);
        return { s: sg(W(2)), b: both([[W(mj), mj], [W(1), 1]], w.Y, 1n), v: both([[V(mj), mj], [V(1), 1]], w.Y, 2n),
          B: quot(W(mj), T[mj], w.Y[mj]), V: quot2(V(mj), T[mj], w.Y[mj]), Bo: quot(W(other), T[other], w.Y[other]), Vo: quot2(V(other), T[other], w.Y[other]),
          ...(main ? { alt: [0, 1, 2].map(k => ({ s: sg(ch(k, 2)), b: both([[W(mj), mj], [ch(k, 1), 1]], w.Y, 1n) })) } : {}) };
      });
      const p = profiled(bins), o = { limit: p.limit, limit_stat: solve(stat(bins)) };
      if (main) {
        o.shape_size = p.a;
        o.changed = Object.fromEntries(KINDS.map((k, i) => [k, profiled(bins.map(q => ({ ...q, ...q.alt[i] }))).limit]));
        o.bins = bins;
        if (bins.some(q => q.b <= 0)) diag.push('bin with b<=0'); if (bins.some(q => q.s <= 0)) diag.push('bin with s<=0');
        if (bins.some(q => q.alt.some(z => (z.b <= 0) !== (q.b <= 0)))) diag.push('changed b<=0');
        if (bins.some(q => q.alt.some(z => (z.s <= 0) !== (q.s <= 0)))) diag.push('changed s<=0');
      }
      return o;
    };
    const stat = bins => bins.filter(q => q.s > 0 && q.b > 0).map(q => ({ s: q.s, n: q.b + q.v / q.b }));
    const f = at(N, true), j = views.slice(1).map(w => at(w, false));
    const regions = Object.fromEntries(REGIONS.map((r, k) => { // 5.5: sums over the range, S and Y_j over all
      const W = dr.W.map(l => l.map(x => x[k])), V = dr.V.map(l => l.map(x => x[k]));
      const bins = join(step2, W, V, N.Y, js, T).map(q => ({ s: N.S > 0n ? quot(over(W[2], q), T[2], N.S) : 0, b: both(js.map(l => [over(W[l], q), l]), N.Y, 1n), v: both(js.map(l => [over(V[l], q), l]), N.Y, 2n) }));
      return [r, solve(stat(bins))];
    }));
    res[name] = { cells, limit: f.limit, limit_stat: f.limit_stat, shape_size: f.shape_size, changed: f.changed, regions,
      signal: f.bins.map(q => q.s), background: f.bins.map(q => q.b), variance: f.bins.map(q => q.v), jackknife: j.map(x => x.limit), jackknife_stat: j.map(x => x.limit_stat) };
  }
  return res;
}
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
function set(c, runs, levels0, id) {
  const L = c.levels ?? levels0, n = c.runs.length, out = {};
  const jack = (rs, key) => { // section 6, statistical error; null if a mean is infinite
    const y = Array.from({ length: NG }, (_, g) => mean(rs.map(r => r[key][g]))), my = mean(y);
    return y.every(Number.isFinite) ? Math.sqrt(49 / 50 * y.reduce((t, v) => t + (v - my) ** 2, 0)) : null;
  };
  for (const k of ['primary', 'mixed']) {
    const rs = c.runs.map(i => runs[i][k]), x = rs.map(r => r.limit), A = mean(x), stat = jack(rs, 'jackknife');
    const sd = n > 1 && A < Infinity ? Math.sqrt(x.reduce((t, v) => t + (v - A) ** 2, 0) / (n - 1)) : null;
    const up = sd !== null && stat !== null ? A + Math.sqrt((1.644854 * stat) ** 2 + (TT[Math.min(n, 10)] * sd) ** 2 / n) : null;
    if (A === Infinity) diag.push('set mean infinite' + (stat === null ? '' : ' but stat defined'));
    else if (stat === null) diag.push('stat undefined, mean finite');
    out[k] = { mean: A, stat, seed_sd: sd, upper95: up, stat_only: mean(rs.map(r => r.limit_stat)), stat_only_error: jack(rs, 'jackknife_stat'),
      changed: Object.fromEntries(KINDS.map(q => [q, mean(rs.map(r => r.changed[q]))])), regions: Object.fromEntries(REGIONS.map(q => [q, mean(rs.map(r => r.regions[q]))])) };
  }
  const A = out.primary.mean, M = out.mixed.mean, U = out.primary.upper95;
  const g = 1 - A / L.reference.primary, gm = 1 - M / L.reference.mixed;
  const h = 1 - A / L.network.primary, hm = 1 - M / L.network.mixed;
  out.transfer = g <= 0 || gm >= g / 2;
  out.transfer_network = h <= 0 || hm >= h / 2;
  out.frozen = h <= 0 || KINDS.every(q => 1 - out.primary.changed[q] / L.network.changed[q] >= h / 2);
  out.all_regions = REGIONS.every(q => out.primary.regions[q] <= 1.05 * L.network.regions[q]);
  const le = (v, lim) => v !== null && v <= lim * (1 + 1e-9);
  let m = null;
  if (n === 3 && A < Infinity && M < Infinity && le(A, L.entry)) {
    m = 'Entry';
    if (out.transfer && le(A, L.L1)) { m = 'L1'; if (le(A, L.L2)) { m = 'L2'; if (out.transfer_network && out.frozen && out.all_regions && le(U, L.L3)) m = le(U, L.L4) ? 'L4' : 'L3'; } }
  }
  if (c.outside === true) m = null;
  out.milestone = m;
  console.log('set', id, JSON.stringify(c.runs), c.note ?? '', c.outside ?? '', 'A', A, 'U', U, 'M', M, 'g', g, 'gm-g/2', gm - g / 2, out.transfer, 'hm-h/2', hm - h / 2, out.transfer_network, out.frozen, out.all_regions, m);
  return out;
}
const v = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const runs = v.runs.map((c, i) => { diag.length = 0; const r = run(c); const n = {}; diag.forEach(d => n[d] = (n[d] ?? 0) + 1); console.log('run', i, r.primary.limit, r.mixed.limit, 'bins', r.primary.cells.length, r.mixed.cells.length, JSON.stringify(n)); return r; });
diag.length = 0;
const sets = v.sets.map((c, i) => set(c, runs, v.levels, i));
if (diag.length) console.log(diag);
console.log(stats);
writeFileSync(process.argv[3], JSON.stringify({ runs, sets }, (k, x) => x === Infinity ? 'inf' : x, 1));
