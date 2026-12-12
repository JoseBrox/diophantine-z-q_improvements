// Exact finite checks of the Laplacian / genus-sum identities over F_2.
// Abstract reciprocity-consistent graphs; no elliptic-rank computation.
function xorRows(a, b) { return a.map((v, i) => v ^ b[i]); }
function rank(A) {
  A = A.map(r => [...r]);
  let k = 0;
  for (let j = 0; j < (A[0]?.length ?? 0); j++) {
    const i = A.findIndex((r, i) => i >= k && r[j]);
    if (i < 0) continue;
    [A[i], A[k]] = [A[k], A[i]];
    for (let i = k + 1; i < A.length; i++) if (A[i][j]) A[i] = xorRows(A[i], A[k]);
    k++;
  }
  return k;
}
const nonsing = A => rank(A) === A.length;
const range = n => Array.from({length: n}, (_, i) => i);
const y = p => +(p % 4 === 3);
const z = p => +(p === 3 || p === 5);
const parity = a => a.reduce((x, v) => x ^ v, 0);
const dot = (a, b) => parity(a.map((x, i) => x & b[i]));
function lap(G, I) {
  return I.map(i => I.map(j => i === j ? parity(I.map(k => G[i][k])) : G[i][j]));
}
function check(G, R, I, J, sign) {
  const N = I.length, A = lap(G, I);
  const F = A.map((r, i) => r.concat(range(N).map(j => +(i === j) * y(R[I[i]]))));
  F.push(...A.map((r, i) => range(N).map(j => +(i === j) * z(R[I[i]]))
      .concat(r.map((v, j) => v ^ (+(i === j) * y(R[I[i]]))))));
  const classJ = I.map(i => +(i < J));
  const candidate = classJ.concat(classJ.map(v=>v ^ sign));
  if (F.some(row => dot(row, candidate))) throw Error("prescribed class");
  const yt = I.map(i => y(R[i]));
  const S = A.map((r,i) => r.map((v,j) => v ^ A[j][i]).concat(A.map(t => t[i]),0));
  S.push(...A.map((r,i) => r.concat(range(N).map(j => +(i===j)*z(R[I[i]])),yt[i])));
  S.push(range(N).map(() => 0).concat(yt,0));
  const rr = rank(S), mf = rank(F);
  if (2*N+1-rr !== 2*N-mf-1) throw Error("kernel dimension");
  const masks = range(1 << N), res = masks.map(m => I.reduce((p, i, j) => (m >> j & 1) ? p*R[i] % 8 : p, 1));
  const gamma = masks.map(m => {
    if (!m) return 0;
    const V = I.filter((_, j) => m >> j & 1), L = lap(G, V);
    if (res[m] === 3 || res[m] === 7) return +nonsing(L.slice(1).map(r => r.slice(1)));
    if (res[m] === 1) return +nonsing(L.map((r, j) => r.slice(1).concat(z(R[V[j]]))));
    return 0;
  });
  const g = [1];
  for (const m of masks.slice(1)) {
    let v = 0;
    for (let a = m; a; a = (a-1)&m) if ((a & (m&-m)) && res[a] === 1) v ^= gamma[a] & g[m^a];
    g[m] = v;
  }
  let sum = 0;
  const full = masks.length - 1;
  for (const a of masks) if (res[a] === 7 && gamma[a]) {
    const rest = full ^ a;
    for (let b = rest; b; b = (b-1)&rest) if (res[b] === 3) sum ^= gamma[b] & g[rest^b];
  }
  if (sum !== +(rr===2*N+1)) throw Error("Smith determinant vs genus sum");
  return sum;
}
let seed = 134237;
function bit() { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed >>> 31; }
let trials = 0, assignments = 0, nonsymmetric = 0, multipleSeven = 0;
for (const sign of (process.argv.includes('--both-signs') ? [0,1] : [0]))
for (const JR of [[7,1,1],[7,7,7],[7,7,7,1]])
for (const K of [[],[5,5],[3,3],[7,7],[3,7,5],[3,3,1],[7,7,1],[5,5,1],[3,7,5,1]]) {
  for (let rep = 0; rep < 20; rep++) {
    const J = JR.length, jI = range(J), kI = range(K.length).map(i => J+i), root = J+K.length;
    const bad = kI.filter(i => y(K[i-J])), R = [...JR,...K,3];
    const G = R.map(() => R.map(() => 0));
    const set = (i,j,v) => { G[i][j]=v; G[j][i]=v^(y(R[i]) & y(R[j])); };
    if (JR[1] === 1) { set(0,1,1); set(0,2,1); set(1,2,bit()); }
    else { set(0,1,1); set(1,2,1); set(2,0,1); if(J===4) set(0,3,1); }
    for (const q of jI) set(q,root,(1^sign)*y(R[q]));
    if (!nonsing(lap(G,jI).slice(1).map(r=>r.slice(1)))) throw Error("nonzero J cofactor");
    // Each J row has even cross sum. Reverse K rows have sum sign*y_p.
    for (const i of jI.slice(1)) {
      const row = kI.map((_,j) => j+1 < kI.length ? bit() : 0);
      if (row.length) row[row.length-1] = parity(row);
      kI.forEach((j,k) => set(i,j,row[k]));
    }
    for (const p of kI) set(0,p,(1^sign)*y(R[p])^parity(jI.slice(1).map(i=>G[i][p])));
    for (const p of kI) for (const q of kI) if (p<q) set(p,q,bit());
    if (!check(G,R,[...jI,root],J,sign)) throw Error("empty complement");
    let viable = false;
    for (let a = 0; a < (1<<kI.length); a++) {
      kI.forEach((p,i) => set(p,root,a>>i&1));
      if (check(G,R,range(R.length),J,sign)) viable=true;
      assignments++;
    }
    if (!viable) throw Error("no one-prime solution");
    trials++;
    if (bad.length) nonsymmetric++;
    if (JR[1]===7) multipleSeven++;
  }
}
console.log("checked",assignments,"assignments in",trials,"reciprocity graphs;",nonsymmetric,
  "graphs have 3 mod 4 complement primes and",multipleSeven,"have multiple 7 mod 8 contact primes; empty-complement comparison also passed");

if (process.argv.includes('--both-signs')) {
  const B = 135, a = 28, j = 7;
  const minus = [47,271], plus = [23,1031];
  const prime = p => p > 1 && range(Math.floor(Math.sqrt(p))-1).every(i => p%(i+2));
  if (![...minus,...plus,j].every(prime) ||
      B*B-j*a*a !== minus[0]*minus[1] ||
      B*B+j*a*a !== plus[0]*plus[1]) throw Error("shared-prime fixture");
  const leg = (q,p) => +!range(p).some(x => (x*x-q)%p===0);
  for (const [tail,r] of [[minus,0],[plus,1]]) {
    const P = [j,...tail,3], Y=P.map(y), Z=P.map(z), I=range(4);
    for (let bits=0; bits<4; bits++) {
      const s0 = bits & 1, s1 = bits >> 1;
      const G = I.map(i => I.map(k => i===k || i===3 || k===3 ? 0 : leg(P[k],P[i])));
      [r,s0,s1].forEach((v,i) => { G[i][3]=v; G[3][i]=v^(Y[i]&Y[3]); });
      const A=lap(G,I), target=[1,0,0,0], extra=[0,1,1,0];
      const b=A.map(row=>dot(row,target));
      if (A.every((row,i)=>dot(row,b)===b[i])) {
        if (A.some((row,i)=>dot(row,extra)||Z[i]*extra[i])) throw Error("extra class");
        const S=A.map((row,i)=>row.map((v,k)=>v^A[k][i]).concat(A.map(t=>t[i]),0));
        S.push(...A.map((row,i)=>row.concat(I.map(k=>+(i===k)*Z[i]),Y[i])));
        S.push(I.map(()=>0).concat(Y,0));
        if (nonsing(S)) throw Error("fixture unexpectedly has nonsingular Smith matrix");
      }
    }
  }
  console.log("verified the shared-prime certificate obstruction on the exact prepared fixture");
}
