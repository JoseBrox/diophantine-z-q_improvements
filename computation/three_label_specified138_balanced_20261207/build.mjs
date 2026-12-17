// Standalone exact builder for the 319-bit 138-variable specified quartic.
// Uses only the Node.js standard library and builds directly from
// ../three_label_specified141_20261207/system.json.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';

const here = path.dirname(fileURLToPath(import.meta.url));

const PARAMS = {
  N: 8,
  kappa: 1,
  A: 9,
  B: 15,
  mgap: 7,
  alpha: 15,
  beta: 20,
  rho: 17,
  tau: -3,
  sigma: 9
};

const gcd = (a, b) => {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
};

function expandTable(table, N = 0) {
  const p = new Map();
  const C = 193n ** BigInt(N);
  for (const row of table.residuals) {
    const q = new Map();
    for (const t of row.terms) {
      const k = t.monomial.join(',');
      const v = BigInt(t.coefficient) * (C ** BigInt(t.parameterPower || 0));
      q.set(k, (q.get(k) || 0n) + v);
    }
    for (const [a, v] of q) {
      for (const [d, w] of q) {
        const key = [
          ...a.split(',').filter(Boolean).map(Number),
          ...d.split(',').filter(Boolean).map(Number)
        ].sort((x, y) => x - y).join(',');
        p.set(key, (p.get(key) || 0n) + v * w);
      }
    }
  }
  return new Map([...p].filter(x => x[1] !== 0n));
}

function serialize(poly) {
  const rows = [...poly].map(([k, v]) => [k === '' ? [] : k.split(',').map(Number), v]);
  rows.sort(([a], [b]) => {
    for (let i = 0; i < Math.min(a.length, b.length); i++) {
      if (a[i] !== b[i]) return a[i] - b[i];
    }
    return a.length - b.length;
  });
  return rows.map(([m, c], i) => {
    const factors = [];
    let j = 0;
    while (j < m.length) {
      let k = j + 1;
      while (k < m.length && m[k] === m[j]) k++;
      factors.push('x' + m[j] + (k - j === 1 ? '' : '^' + (k - j)));
      j = k;
    }
    const a = c < 0n ? -c : c;
    if (a !== 1n || !factors.length) factors.unshift(String(a));
    return (c < 0n ? '-' : i ? '+' : '') + factors.join('*');
  }).join('');
}

function toLinearTower138(old141) {
  if (old141.variables !== 141 || old141.residuals.length !== 119) {
    throw new Error('Unexpected parent dimensions');
  }
  const del = new Set(['outer_shift_inv', 'cover_square', 'slope_correction']);
  const ren = {
    inner_weight: 'inner_inv_weight',
    inner_root: 'inner_scaled_root',
    correction: 'linear_correction',
    outer_inv_weight: 'outer_linear_inv'
  };
  const coordinates = old141.coordinates.filter(v => !del.has(v)).map(v => ren[v] || v);
  const idx = new Map(coordinates.map((v, i) => [v, i + 1]));
  const z = 'cover';
  const M = 'inner_inv_weight';
  const Z = 'outer_cover';
  const v = 'inner_scaled_root';
  const S = 'linear_correction';
  const Q = 'outer_linear_inv';
  const c = 'x155';
  const removed = new Set(['tower.outer_shift_inv', 'joint.cover_square', 'tower.slope_correction']);
  const replacements = new Map([
    ['tower.inner', [[16, [z, M]], [-25, [M]], [-16, [z, z]], [16, [z]]]],
    ['tower.inner_root', [[1, [M, Z]], [-1, [v, v]]]],
    ['tower.correction', [[16, [S]], [-25, []], [-16, [Z, z]], [16, [z]], [9, [Z]]]],
    ['tower.outer_inv_weight', [[16, [Z, Q]], [-25, [Q]], [-16, [Z, Z]], [16, [Z]]]],
    ['tower.common_weight', [[1, [c, Q]], [-1, [S, S]]]]
  ]);
  const cmp = (a, b) => {
    if (a.parameterPower !== b.parameterPower) return a.parameterPower - b.parameterPower;
    for (let i = 0; i < Math.min(a.monomial.length, b.monomial.length); i++) {
      if (a.monomial[i] !== b.monomial[i]) return a.monomial[i] - b.monomial[i];
    }
    return a.monomial.length - b.monomial.length;
  };
  const residuals = old141.residuals.filter(row => !removed.has(row.name)).map(row => {
    const terms = replacements.has(row.name)
      ? replacements.get(row.name).map(([val, names]) => ({
          parameterPower: 0,
          monomial: names.map(n => idx.get(n)).sort((a, b) => a - b),
          coefficient: String(val)
        }))
      : row.terms.map(t => ({
          ...t,
          monomial: t.monomial.map(i => {
            const nm = old141.coordinates[i - 1];
            if (del.has(nm)) throw new Error('Unreplaced deleted coordinate ' + nm);
            return idx.get(ren[nm] || nm);
          }).sort((a, b) => a - b)
        }));
    terms.sort(cmp);
    if (terms.some(t => t.monomial.length > 2 || t.monomial.some(i => !i))) {
      throw new Error('Invalid degree or index in ' + row.name);
    }
    return { name: row.name, terms };
  });
  if (coordinates.length !== 138 || residuals.length !== 116 || coordinates[0] !== 'x1') {
    throw new Error('Unexpected 138-variable dimensions');
  }
  return { variables: 138, input: 1, coordinates, residuals };
}

function specializeBalanced(base, cfg) {
  const { N, kappa, A, B, mgap, alpha, beta, rho, tau, sigma } = cfg;
  if ((3 * N) / 2 + 1 + A + B !== 37) throw new Error('Expected L_* exponent 37');
  if (4 * (N + 1 + A) - alpha <= 0) throw new Error('f^2 register not 193-integral on canonical witnesses');
  const p = 193n;
  const ep = Math.floor((2 * N + kappa) / 2);
  const eu = kappa;
  const idx = new Map(base.coordinates.map((v, i) => [v, i + 1]));
  const i_x50 = idx.get('x50');
  const i_x51 = idx.get('x51');
  const i_Zra = idx.get('Zratioa');
  const i_Zrb = idx.get('Zratiob');
  const i_Zea = idx.get('Zerrora');
  const i_Zeb = idx.get('Zerrorb');
  const i_ScWa = idx.get('ScWa');
  const i_ScWb = idx.get('ScWb');
  const i_ScN = idx.get('ScNorm');
  const i_ScS = idx.get('ScS');
  const i_rinv = idx.get('rinv');
  const i_R = idx.get('x86');
  const i_spp = idx.get('scalarPole_p');
  const i_spq = idx.get('scalarPole_q');
  const i_spU = idx.get('scalarPole_U');
  const i_spV = idx.get('scalarPole_V');

  const rows = base.residuals.map(row => {
    const rterms = [];
    if (row.name.startsWith('inputerror.')) {
      const k = 45441143n * (p ** BigInt(mgap));
      for (const term of row.terms) {
        let c = BigInt(term.coefficient);
        if (c === 17540281198n) c = 2n * k;
        else if (c === -17540281198n) c = -2n * k;
        else if (c === -8770288055n) c = -147456n - k;
        let e = 0;
        for (const v of term.monomial) if (v === i_rinv) e += rho;
        rterms.push({ monomial: term.monomial, c, e });
      }
    } else if (row.name.startsWith('VG2.')) {
      // Uses the rescaled f(H)^2 register directly; 193 is in Gamma_ord and
      // v_193(193^(-15) f(H)^2) >= 57 > 0 on canonical integer preparations.
      for (const term of row.terms) {
        rterms.push({ monomial: term.monomial, c: BigInt(term.coefficient), e: 0 });
      }
    } else if (row.name.startsWith('eqquot.')) {
      for (const term of row.terms) {
        const c = BigInt(term.coefficient);
        const e = term.monomial.includes(i_rinv) ? (N + 2 - 2 * mgap + rho) : tau;
        rterms.push({ monomial: term.monomial, c, e });
      }
    } else if (row.name.startsWith('zquot.')) {
      for (const term of row.terms) {
        const c = BigInt(term.coefficient);
        const e = (term.monomial.includes(i_Zra) || term.monomial.includes(i_Zrb)) ? beta : 0;
        rterms.push({ monomial: term.monomial, c, e });
      }
    } else if (row.name.startsWith('ScW.')) {
      for (const term of row.terms) {
        const c = BigInt(term.coefficient);
        const m = term.monomial;
        let e;
        if (m.includes(i_ScWa) || m.includes(i_ScWb)) e = sigma;
        else if (m.includes(i_rinv)) e = rho + alpha - 4 * A;
        else if (m.includes(i_Zra) || m.includes(i_Zrb)) e = 2 * N + 2 * beta - 4 * B;
        else if (m.includes(i_Zea) || m.includes(i_Zeb)) e = 2 * N + 2 * tau;
        else e = 2 * N + kappa;
        rterms.push({ monomial: m, c, e });
      }
    } else {
      for (const term of row.terms) {
        const c = BigInt(term.coefficient);
        let e = N * (term.parameterPower || 0);
        for (const v of term.monomial) {
          if (v === i_x50 || v === i_x51) e += alpha;
          else if (v === i_rinv) e += rho;
          else if (v === i_ScWa || v === i_ScWb) e += sigma;
          else if (v === i_ScN) e += 2 * sigma;
          else if (v === i_R || v === i_ScS) e += kappa;
          else if (v === i_spp || v === i_spq) e += ep;
          else if (v === i_spU || v === i_spV) e += eu;
        }
        rterms.push({ monomial: term.monomial, c, e });
      }
    }
    const emin = Math.min(...rterms.map(t => t.e));
    const finalTerms = rterms.map(t => ({
      parameterPower: 0,
      monomial: t.monomial,
      coeffBig: t.c * (p ** BigInt(t.e - emin))
    }));
    const g = finalTerms.reduce((acc, t) => gcd(acc, t.coeffBig), 0n);
    return {
      name: row.name,
      terms: finalTerms.map(t => ({
        parameterPower: 0,
        monomial: t.monomial,
        coefficient: String(t.coeffBig / g)
      }))
    };
  });

  const paramDesc =
    `C=193^${N}; R scale ${kappa}; gamma tag ${mgap}; f amplification ${A}; Z amplification ${B}; ` +
    `register shifts alpha=${alpha}, beta=${beta}, rho=${rho}, tau=${tau}, sigma=${sigma}`;
  return {
    variables: base.variables,
    input: base.input,
    parameter: paramDesc,
    coordinates: base.coordinates,
    residuals: rows
  };
}

function computeStats(table, poly, body) {
  const support = new Set();
  let degree = 0;
  let bits = 0;
  let polyGcd = 0n;
  for (const [k, v] of poly) {
    const m = k.split(',').filter(Boolean).map(Number);
    m.forEach(i => support.add(i));
    degree = Math.max(degree, m.length);
    const av = v < 0n ? -v : v;
    bits = Math.max(bits, av.toString(2).length);
    polyGcd = gcd(polyGcd, av);
  }
  if (degree !== 4 || support.size !== table.variables || poly.get('1,1,1,1') !== 1n || polyGcd !== 1n) {
    throw new Error('Degree, support, or primitive content check failed');
  }
  return {
    total_variables: table.variables,
    residuals: table.residuals.length,
    exponent: PARAMS.N,
    degree,
    monomials: poly.size,
    coefficient_bits: bits,
    bytes: body.length,
    content: 1,
    full_support: true
  };
}

const parentPath = path.join(here, '../three_label_specified141_20261207/system.json');
const parentTxtPath = path.join(here, '../three_label_specified141_20261207/expanded-specified.txt');
const parent = JSON.parse(fs.readFileSync(parentPath, 'utf8'));
if (serialize(expandTable(parent, 84)) !== fs.readFileSync(parentTxtPath, 'utf8')) {
  throw new Error('Parent 141-variable expansion mismatch');
}

const table = specializeBalanced(toLinearTower138(parent), PARAMS);
const poly = expandTable(table, 0);
const body = serialize(poly);
const stats = computeStats(table, poly, body);
const receipt = {
  ...stats,
  parameters: PARAMS,
  sha256_expanded: createHash('sha256').update(body, 'ascii').digest('hex')
};

const files = {
  'system.json': JSON.stringify(table) + '\n',
  'expanded-specified.txt': body,
  'census.json': JSON.stringify(receipt, null, 2) + '\n'
};

const refresh = process.argv.includes('--refresh');
for (const [name, content] of Object.entries(files)) {
  const target = path.join(here, name);
  if (refresh) {
    fs.writeFileSync(target, content, 'ascii');
  } else if (fs.readFileSync(target, 'ascii') !== content) {
    throw new Error('Verification mismatch on ' + name);
  }
}
console.log(JSON.stringify(receipt));
