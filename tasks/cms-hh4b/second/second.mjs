// Independent scorer written from SCORING.md 1.2.2 only (sections 4-7 and 9).
// usage: node second.mjs vectors.json answers.json
import { readFileSync, writeFileSync } from 'node:fs';
const Z = 1.959963984540054, NG = 50, UNIT = 1n << 24n;
const TT = [0, 0, 6.313752, 2.919986, 2.353363, 2.131847, 2.015048, 1.943180, 1.894579, 1.859548, 1.833113];
const diag = [];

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

// sums per cell and group: W[label][cell][group], V likewise
function collect(part, score, edges) {
  const nc = edges.length + 1;
  const mk = () => [0, 1, 2, 3].map(() => Array.from({ length: nc }, () => Array(NG).fill(0n)));
  const W = mk(), V = mk();
  for (let i = 0; i < score.length; i++) {
    let c = 0; while (c < edges.length && score[i] < edges[c]) c++;
    const w = BigInt(part.weight[i]), l = part.label[i], g = part.group ? part.group[i] : 0;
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
function join(items, d, js, T) { // step 3; items: lists of cells; js: background samples
  const cw = l => d.W[l].map(sum), W = {}, V = {}, Y = {};
  for (const l of [2, ...js]) { W[l] = cw(l); V[l] = d.V[l].map(sum); Y[l] = sum(W[l]); }
  const [a, b] = js; 
  if (Y[a] <= 0n || Y[b] <= 0n) diag.push('Y<=0 in join');
  const out = []; let cur = [], s = 0n, B = 0n, VV = 0n;
  const ca = T[a] * Y[b], cb = T[b] * Y[a], sg = Y[a] * Y[b] > 0n ? 1n : -1n;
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
function solve(use) {
  if (!use.length) return Infinity;
  const h = x => { // x - ln(1+x)
    if (x > 0.02) return x - Math.log1p(x);
    let t = 0; for (let k = 14; k >= 2; k--) t = (k % 2 ? -1 : 1) / k + x * t;
    return x * x * t;
  };
  const F = m => { let t = 0; for (const u of use) t += u.bp * h(m * u.s / u.bp); return 2 * t; };
  let lo = 0, hi = 1; while (F(hi) < Z * Z) { lo = hi; hi *= 2; }
  for (;;) { const m = (lo + hi) / 2; if (m <= lo || m >= hi) return m; if (F(m) < Z * Z) lo = m; else hi = m; }
}
function limits(bins, js, T, omit) {
  const { S, Y } = omit; const [a, b] = js;
  if (S <= 0n || Y[a] <= 0n || Y[b] <= 0n) diag.push('S or Y <= 0 in limit');
  const out = { signal: [], background: [], variance: [] }, use = [];
  const T0 = T; T = [...T0]; // Y_j = 0: the sample gives no background
  for (const l of js) if (Y[l] === 0n) { Y[l] = 1n; T[l] = 0n; }
  const D = Y[a] * Y[b] * UNIT;
  for (const q of bins) {
    const s = S > 0n ? ratio(q.s * T[2], S * UNIT) : 0;
    const bg = ratio(q.W[a] * T[a] * Y[b] + q.W[b] * T[b] * Y[a], D);
    const v = ratio(q.V[a] * (T[a] * Y[b]) ** 2n + q.V[b] * (T[b] * Y[a]) ** 2n, D * D);
    out.signal.push(s); out.background.push(bg); out.variance.push(v);
    if (s > 0 && bg > 0) use.push({ s, bp: bg + v / bg });
    else diag.push('bin left out');
  }
  out.limit = solve(use);
  let t = 0; for (const u of use) t += u.s * u.s / (u.bp + (0.05 * u.bp) ** 2);
  out.limit_flat5 = use.length ? Z / Math.sqrt(t) : Infinity;
  return out;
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
  const dt = collect(c.test, ts, edges);
  const res = { edges: all.map(x => x.t === 0 ? '0x0.0p+0' : x.text) };
  for (const [name, js] of [['primary', [0, 1]], ['mixed', [3, 1]]]) {
    const cells = join(step2, dt, js, T);
    const at = omit => { // sums with one group left out (-1: none)
      const take = x => { let t = 0n; for (let g = 0; g < NG; g++) if (g !== omit) t += x[g]; return t; };
      const per = (M, l, q) => q.reduce((t, k) => t + take(M[l][k]), 0n);
      const bins = cells.map(q => ({ s: per(dt.W, 2, q), W: Object.fromEntries(js.map(l => [l, per(dt.W, l, q)])), V: Object.fromEntries(js.map(l => [l, per(dt.V, l, q)])) }));
      return limits(bins, js, T, { S: sum(bins.map(q => q.s)), Y: Object.fromEntries(js.map(l => [l, sum(bins.map(q => q.W[l]))])) });
    };
    const f = at(-1);
    res[name] = { cells, limit: f.limit, limit_flat5: f.limit_flat5, signal: f.signal, background: f.background, variance: f.variance, jackknife: Array.from({ length: NG }, (_, g) => at(g).limit) };
  }
  return res;
}
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
function set(c, runs, levels0, id) {
  const L = c.levels ?? levels0, n = c.runs.length, out = {};
  for (const k of ['primary', 'mixed']) {
    const rs = c.runs.map(i => runs[i][k]), x = rs.map(r => r.limit), A = mean(x);
    const y = Array.from({ length: NG }, (_, g) => mean(rs.map(r => r.jackknife[g]))), my = mean(y);
    const stat = Math.sqrt(49 / 50 * y.reduce((t, v) => t + (v - my) ** 2, 0));
    const sd = n > 1 ? Math.sqrt(x.reduce((t, v) => t + (v - A) ** 2, 0) / (n - 1)) : null;
    const up = n > 1 ? A + Math.sqrt((1.644854 * stat) ** 2 + (TT[Math.min(n, 10)] * sd) ** 2 / n) : null;
    if (![A, stat, sd ?? 0, up ?? 0].every(Number.isFinite)) diag.push('set not finite');
    out[k] = A === Infinity ? { mean: A, stat: null, seed_sd: null, upper95: null } : { mean: A, stat, seed_sd: sd, upper95: up };
  }
  const A = out.primary.mean, M = out.mixed.mean, U = out.primary.upper95;
  const g = 1 - A / L.reference.primary, gm = 1 - M / L.reference.mixed;
  const h = 1 - A / L.network.primary, hm = 1 - M / L.network.mixed;
  out.transfer = g <= 0 || gm >= g / 2;
  out.transfer_network = h <= 0 || hm >= h / 2;
  const le = (v, lim) => v !== null && v <= lim * (1 + 1e-9);
  let m = null;
  if (n === 3 && le(A, L.entry)) {
    m = 'Entry';
    if (out.transfer && le(A, L.L1)) { m = 'L1'; if (le(A, L.L2)) { m = 'L2'; if (out.transfer_network && le(U, L.L3)) m = le(U, L.L4) ? 'L4' : 'L3'; } }
  }
  if (c.outside === true) m = null;
  out.milestone = m;
  console.log('set', id, JSON.stringify(c.runs), c.note ?? '', c.outside ?? '', 'A', A, 'U', U, 'M', M, 'g', g, 'gm-g/2', gm - g / 2, out.transfer, 'hm-h/2', hm - h / 2, out.transfer_network, m);
  return out;
}
const v = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const runs = v.runs.map((c, i) => { diag.length = 0; const r = run(c); const n = {}; diag.forEach(d => n[d] = (n[d] ?? 0) + 1); console.log('run', i, r.primary.limit, r.mixed.limit, 'bins', r.primary.cells.length, r.mixed.cells.length, JSON.stringify(n)); return r; });
diag.length = 0;
const sets = v.sets.map((c, i) => set(c, runs, v.levels, i));
if (diag.length) console.log(diag);
writeFileSync(process.argv[3], JSON.stringify({ runs, sets }, (k, x) => x === Infinity ? 'inf' : x, 1));
