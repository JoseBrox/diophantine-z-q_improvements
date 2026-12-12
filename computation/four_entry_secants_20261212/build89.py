"""Generate and replay the 89-variable sextic over Z[C]."""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import chain
import json
from math import prod
from pathlib import Path

import sympy as sp

import sys
BASE = Path(__file__).resolve().parent.parent/'sextic_family94_20261212'
sys.path.insert(0,str(BASE))
from reference import abscissa, certify, reference_rows


HERE = Path(__file__).resolve().parent
PARENT_SHA = '1fefe5d750509ca70e31cad9d345b4f0c5fd53d80d5e6237e4524492569ba58b'
P = sp.Symbol('C')
FIXTURE_N = 20

x15, x16, x17, x18, x19, x20, x50, x51 = sp.symbols('x15 x16 x17 x18 x19 x20 x50 x51')
x150, x151, c, y, v = sp.symbols('x150 x151 x155 x156 x157')
A, J, F, cs, csinv, rawinv = sp.symbols('A J F cs csinv rawinv')
ordinaryS, ordinaryNorm, Y2, cover_square = sp.symbols('ordinaryS ordinaryNorm Y2 cover_square')


def parent():
    data = (BASE / 'parent-system.json').read_bytes()
    assert sha256(data).hexdigest() == PARENT_SHA
    source = json.loads(data)
    labels = source['coordinates']
    X = [None] + [sp.Symbol(n) for n in labels]
    rows = {}
    for row in source['residuals']:
        rows[row['name']] = sum(
            sp.Integer(t['coefficient']) * P ** t['parameterPower']
            * prod(X[j] for j in t['monomial']) for t in row['terms']
        )
    assert len(labels) == 129 and len(rows) == 110 and labels[0] == 'x1'
    return labels, rows


def pair(label):
    return sp.Symbol(label + 'a'), sp.Symbol(label + 'b')


def bar(x):
    return x[0], -x[1]


def mul(x, z):
    return x[0]*z[0] + 2*x[1]*z[1], x[0]*z[1] + x[1]*z[0]


def scale(k, x):
    return tuple(k * a for a in x)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def sub(x, z):
    return add(x, scale(-1, z))


def square(x):
    return mul(x, x)


def put(rows, label, value):
    for j, e in zip('ab', value):
        rows[label + '.' + j] = sp.expand(e)


D = (11, -6)
D_INV = scale(sp.Rational(1, 49), bar(D))


def substitutions(rows):
    def delete(variable, label):
        e = rows.pop(label)
        assert e.coeff(variable) != 0
        replacement = sp.cancel(-e.subs(variable, 0) / e.coeff(variable))
        assert variable not in replacement.free_symbols
        assert sp.cancel(e.subs(variable, replacement)) == 0
        for k, q in rows.items():
            if variable in q.free_symbols:
                rows[k] = sp.expand(q.xreplace({variable: replacement}))

    for variable, label in [
        (Y2, 'Y2'), (cover_square, 'joint.cover_square'),
        (ordinaryNorm, 'ordinaryNorm'), (v, 'unit.c_inverse_square'),
    ]:
        delete(variable, label)

    for k in list(rows):
        if k.startswith('ordinaryPole.') and k != 'ordinaryPole.s':
            del rows[k]
    U, V, W, p, q = sp.symbols('BB_U BB_V BB_W BB_p BB_q')
    rows['BB.prod'] = 9*(V*W - ordinaryS**2) + 7*rawinv
    rows['BB.p'] = 9*(U**2 - V**2) - 7*rawinv*p**2
    rows['BB.q'] = 9*(U**2 - W**2) - 7*rawinv*q**2

    for i in 'ntz':
        for j in 'ab':
            delete(sp.Symbol(i+'d'+j), i+'d2.'+j)
    for i in ['pT', 'pZ', 'H0P', 'H1M', 'H2P', 'mmVG0VG1']:
        label = i[:2]+'s' if i.startswith('H') else i
        for j in 'ab':
            delete(sp.Symbol(i+j), label+'.'+j)
    delete(csinv, 'csinv')
    for j in 'ab':
        rows['Psidef.'+j] = sp.expand(cs*rows['Psidef.'+j])

    for j in 'ab':
        rows.pop('gS.'+j)
    h = tuple(rows['H.'+j].xreplace(dict.fromkeys(pair('gS'), 0)) for j in 'ab')
    put(rows, 'H', add(mul(pair('ns'), h), scale(16, mul(square((x17, x18)), pair('Lt')))))

    rows['A'] = sp.expand(F*rows['A'].xreplace({A: A-1/F}))
    rows['aggregate'] = sp.expand(rows['aggregate'].xreplace({A: A-J}))
    delete(J, 'J')
    for k in ['inputerror.a', 'inputerror.b', 'joint.list0.square',
              'joint.list1.square', 'joint.gauge']:
        rows[k] = sp.expand(F*rows[k])
    rows['joint.gauge'] = sp.expand(rows['joint.gauge'] + 16*rawinv*rows['Hsel'])

    # Elimination gives the full resultant locus. The exact-contact branch is allowed.
    for j in range(2):
        delete(sp.Symbol(f'contact{j}_partial'), f'joint.list{j}.partial')
        label = f'joint.list{j}.factorized_cover'
        rows[label] = sp.expand(sp.Symbol(f'contact{j}_root') * rows[label])
    return rows


def laurent(rows):
    weights = {x19: 1, x20: 1, x50: 1, x51: 1, c: -1, y: 1}
    for label in ('E0', 'E1', 'E2', 'H', 'exsq0', 'inputerror', 'nG', 'tF', 'tG', 'zF', 'zG'):
        weights.update(dict.fromkeys(pair(label), 1))
    weights.update(dict.fromkeys(pair('VG0'), 2))
    out = {}
    for k, e in rows.items():
        if k == 'unit.c_inverse':
            assert e == c*y - 1
            out[k] = e
            continue
        terms = []
        for t in sp.Add.make_args(sp.expand(e)):
            powers = t.as_powers_dict()
            d = sum(m for w, m in powers.items() if w.is_Symbol and w not in (P, c, y))
            j = sum(weights.get(w, 0) * m for w, m in powers.items())
            terms.append((d, j, t.xreplace({c: 1, y: 1})))
        lo = max(d - 3 - j for d, j, _ in terms)
        hi = min(3 - d - j for d, j, _ in terms)
        assert lo <= hi, k
        shift = max(lo, min(0, hi))
        out[k] = sp.expand(sum(t * (y**(j+shift) if j+shift >= 0 else c**(-j-shift))
                               for _, j, t in terms))
    return out


def secants(rows):
    # The retained variables for each label are s, a=F, b=G, q=h+s+t.
    # A previous h coordinate is renamed q in this final chart.
    for i in 'ntz':
        for name in ('d1', 'sum', 'unit'):
            for j in 'ab':
                del rows[i+name+'.'+j]
    for j in 'ab':
        del rows['exsq0.'+j]
    S = x17, x18
    T = sp.symbols('x99 x100')
    p = {}
    for ind, i in enumerate('ntz'):
        s, a, b, q = [pair(i+j) for j in ('s','F','G','q')]
        dm = mul(D, add(a,b))
        Pq = add(square(sub(q,s)), dm)
        p[i] = Pq
        put(rows, i+'curve', add(mul(D, square(a)), mul(square(s), a), (-1,0)))
        put(rows, i+'secant', sub(mul(a, square(q)), mul(b, Pq)))
        error = 'E'+str(ind)
        lhs = add(scale(y, pair(error)), mul(bar(T), s))
        qt = sub(sub(mul(q, s), dm), square(s))
        bt = sub(mul(sub(b, a), q), mul(b, s))
        put(rows, error, sub(mul(bar(q), lhs), mul(S, bar(qt))))
        if i=='n':
            put(rows, error+'b', sub(mul(bar(b), lhs), mul(S, bar(bt))))

    # Rebuild the three uses of the difference abscissae, including the
    # shifted aggregate. The reference abscissa is replaced in the next step.
    rows['A'] = sp.expand(2*A*F - F*sum(p[i][0] for i in 'ntz') - 2)
    put(rows, 'zquot', sub(scale(P**2, mul(pair('Zratio'), p['z'])),
                             add(square(S), mul(D, (x15,x16)))))
    put(rows, 'Tscaled', sub(mul(pair('Tscaled'), p['t']), scale(337**2*cs,p['z'])))

    M, E, a, b = [pair(i) for i in ('H0M', 'E1', 'nF', 'tG')]
    put(rows, 'VG0', add(scale(y**2, pair('VG0')), (-y**3,0),
                          scale(-1, square(M)), scale(-2, mul(M, square(E))),
                          scale(-y,square(bar(b))), scale(-c,square(a))))
    b, a = bar(pair('nG')), pair('zF')
    yR2 = add(scale(y, square(b)), scale(2, mul(b,a)), scale(c, square(a)))
    put(rows, 'H2d', sub(yR2, add(pair('H2M'), square(pair('inputerror')))))
    return {k: sp.expand(e.as_numer_denom()[0]) for k, e in rows.items()}


def reference_chart(rows):
    for k in list(rows):
        if k.startswith(('sharedT.reference.', 'testSquare.40.')):
            del rows[k]
    rows.update(reference_rows())
    xH = abscissa()
    prev = add(square((x17, x18)), mul(D, (x15, x16)))
    for i, j in enumerate('ab'):
        e = rows['zquot.'+j] + prev[i] - xH[i]
        rows['zquot.'+j] = sp.expand(e.as_numer_denom()[0])
    for name, m, e, sign, rec, sq in [
        ('VG1', 'H1P', 'E2', 1, bar(pair('zG')), bar((x19, 2*x20))),
        ('VG2', 'H2M', 'inputerror', -1, pair('tF'), (x50, 2*x51)),
    ]:
        put(rows, name, add(scale(y**2 if name == 'VG1' else y, pair(name)), (-y**3, 0), scale(-1, square(pair(m))),
                            scale(2*sign, mul(pair(m), square(pair(e)))),
                            scale(-y, square(rec)), scale(-c, square(sq))))
    return rows


def reciprocal(rows):
    for label in ('Sshort.a', 'Sshort.b', 'Psidef.a', 'Psidef.b', 'ordinaryPole.s'):
        del rows[label]
    inv, factor = pair('Inv'), pair('Scalar')
    put(rows, 'scalar', add(factor, (-1, 0),
                            scale(-cs, add(square(pair('Tscaled')), square(pair('Zratio')))),
                            scale(-cs**2, (x50, 2*x51))))
    # The physical first factor is replaced by V0 + rawinv/V0.
    # Multiplication by 2 Re(y V0) turns the quadratic numerator into a linear
    # field argument after introducing one rational variable.
    V0, V1, V2 = [pair(k) for k in ('VG0','VG1','VG2')]
    a, b = V0
    t = sp.Symbol('correction')
    rows['correction'] = 2*a*t + a**2 - 2*b**2 - y**2*rawinv
    W = (x150, x151)
    put(rows, 'Wfinal', sub(scale(y**2, W), mul(mul(add(V0, (t, 0)), V1), V2)))
    put(rows, 'reciprocal', sub(mul(mul(inv, factor), W), scale(y, V0)))

    # Shift U,V,W by the quadratic scaled trace to cancel its square.
    U, V, W0, p, q = sp.symbols('BB_U BB_V BB_W BB_p BB_q')
    scaled_s = 2*a*rawinv + 2*y*inv[0]
    rows['BB.prod'] = 9*(V*W0 + scaled_s*(V+W0)) + 7*rawinv*(2*a)**2
    rows['BB.p'] = 9*(U-V)*(U+V+2*scaled_s) - 7*rawinv*p**2
    rows['BB.q'] = 9*(U-W0)*(U+W0+2*scaled_s) - 7*rawinv*q**2
    return {k: sp.expand(e) for k, e in rows.items()}


def build():
    labels, rows = parent()
    rows = reciprocal(reference_chart(secants(laurent(substitutions(rows)))))
    names = {str(w) for row in rows.values() for w in row.free_symbols if w != P}
    labels = [i for i in labels if i in names] + sorted(names-set(labels))
    assert len(labels) == 89 and labels[0] == 'x1' and len(rows) == 84
    assert rows['F'].coeff(sp.Symbol('x37'), 3).is_Integer
    assert rows['F'].coeff(sp.Symbol('x37'), 3) != 0
    return labels, rows


def artifacts():
    labels, rows = build()
    index = {k: i for i, k in enumerate(labels, 1)}
    records = []
    poly = defaultdict(int)
    family = defaultdict(int)
    for name, e in rows.items():
        terms = []
        for summand in sp.Add.make_args(e):
            coef, mon = summand.as_coeff_Mul()
            assert coef.is_Integer and coef
            powers = mon.as_powers_dict()
            indices = sorted(index[str(i)] for i, j in powers.items()
                             if i != P and i != 1 for _ in range(j))
            assert len(indices) <= 3
            k = int(powers.get(P, 0))
            assert k >= 0 and coef*P**k*prod(sp.Symbol(labels[i-1]) for i in indices) == summand
            terms.append((k, tuple(indices), int(coef)))
        terms.sort()
        records.append(dict(name=name, terms=[
            dict(parameterPower=k, monomial=m, coefficient=str(h)) for k, m, h in terms
        ]))
        for k, m, h in terms:
            for j, n, v0 in terms:
                family[k+j, tuple(sorted(m+n))] += h*v0
    for (k, m), v0 in family.items():
        poly[m] += v0*193**(FIXTURE_N*k)
    poly = {m: v0 for m, v0 in poly.items() if v0}
    assert max(map(len, poly)) == 6 and set(chain.from_iterable(poly)) == set(index.values())
    text = ''.join(f'{coef:+d}' + ''.join('*x'+str(i) for i in m)
                   for m, coef in sorted(poly.items())).lstrip('+') + '\n'
    census = dict(total_variables=len(labels), residuals=len(rows), fixture_exponent=FIXTURE_N,
                  monomials=len(poly), coefficient_bits=max(abs(v0).bit_length() for v0 in poly.values()),
                  bytes=len(text), sha256_expanded=sha256(text.encode('ascii')).hexdigest())
    system = dict(variables=len(labels), input=1, parameter='C=193^N',
                  coordinates=labels, residuals=records)
    return {'system.json': json.dumps(system, separators=(',', ':')) + '\n',
            'census.json': json.dumps(census, indent=2) + '\n',
            'expanded-fixture.txt': text}


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true')
    refresh = parser.parse_args().refresh
    certify()
    outputs = artifacts()
    for name, data in outputs.items():
        if refresh:
            (HERE / name).write_text(data, encoding='ascii')
        assert data == (HERE / name).read_text(encoding='ascii'), name
    print(outputs['census.json'])
