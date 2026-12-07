"""Build the integral quadratic rows and the even N=20 coefficient fixture."""
from collections import Counter
from functools import reduce
from pathlib import Path
import json, math, itertools, collections, hashlib
from fractions import Fraction
from physical import E, C, s, fieldnames, PARAM
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
bindings = {str(z): str(a)[:-1] for a, b in fieldnames for z in (a, b)}

def group(x):
    return bindings.get(str(x), str(x))

def get_terms(row):
    for t in s.Add.make_args(row):
        coef, expr = t.as_coeff_Mul()
        d = dict(expr.as_powers_dict())
        k = int(d.pop(C, 0))
        d.pop(s.S.One, None)
        coef *= PARAM ** d.pop(PARAM, 0)
        vs = tuple(sorted((str(z) for z, n in d.items() for _ in range(n))))
        assert len(vs) <= 2, (row, t, vs)
        yield (coef, k, vs)
def factorized_contacts(rows):
    # The first five positions are the modular contacts. The sixth keeps the
    # cover degree even; the leading coefficient 32**6 is a square.
    for j in range(2):
        row_prefix = f'joint.list{j}.'
        for suffix in ('abscissa', 'square', 'cube', 'square_witness', 'cover'):
            del rows[row_prefix + suffix]
        t = s.Symbol(('x2', 'x68')[j])
        t2, d, v = [s.Symbol(f'contact{j}_{name}') for name in ('square', 'root', 'partial')]
        z = s.Symbol('cover')

        def pair(a, b):
            return 1024*t2 - 32*(a+b)*t + a*b

        A, B, L = pair(-77, 23), pair(21, -75), pair(51, 77)
        for name, expression in (('square',t2-t*t),('partial', d*v - L*B),
                                ('factorized_cover', (z-j)*d - A*v)):
            terms = Counter()
            for coefficient, exponent, variables in get_terms(s.expand(expression)):
                assert not exponent
                terms[0, variables] += int(coefficient)
            rows[row_prefix + name] = terms


def ordinary_pole(rows):
    for key in ('trace_denominator','trace_ratio','pole','pole_p2','pole_q2',
                'native_first','native_middle','native_last'):
        del rows['joint.'+key]
    a,b,c,inv = s.symbols('x150 x151 x155 x156')
    norm,receiver = s.symbols('ordinaryNorm ordinaryS')
    p,z,p_root,q_root,x,u,v = s.symbols('ordinaryPole_P ordinaryPole_Z ordinaryPole_p ordinaryPole_q ordinaryPole_X ordinaryPole_U ordinaryPole_V')
    equations = {'norm': norm-a**2+2*b**2,
                 's': (receiver-1)*norm-2*inv*a,
                 'p': 9*c*p-7*p_root**2, 'q': 9*c*z-7*q_root**2,
                 'x': x-1+p*z, 'uv': 9*(u*v-receiver**2)+7*c,
                 'ratio': (x+p-z)*u-(x-p+z)*v}
    for label, expression in equations.items():
        terms = Counter()
        for coefficient, exponent, variables in get_terms(s.expand(expression)):
            assert not exponent
            terms[0,variables] += int(coefficient)
        rows['ordinaryPole.'+label] = terms

def build():
    weights = json.loads(Path(__file__).with_name('weights.json').read_text())
    orig = json.loads((ROOT / 'computation/joint_contact_pole_20261206/system.json').read_text())
    names = {int(k): 'x' + str(v) for k, v in orig['parent_coordinates'].items()}
    names.update({int(k): v for k, v in orig['new_coordinates'].items()})
    rows = {}
    for row in orig['residuals']:
        name = row['name']
        if not name.startswith(('inputSquare.', 'testSquare.40.', 'scalar.depressed.', 'sharedT.reference.', 'unit.c_', 'joint.')) or name == 'joint.aggregate':
            continue
        vals = {}
        for t in row['terms']:
            coeff = int(t['coefficient'])
            p = t['parameterPower']
            ids = tuple(sorted((names[j] for j in t['monomial'])))
            if name.startswith('scalar.depressed.') and 'x37' in ids:
                assert coeff % 49 == 0
                coeff //= 49
            vals[p, ids] = coeff
        rows[name] = vals
    factorized_contacts(rows)
    ordinary_pole(rows)
    unit = {0: (), 1: ('x155',), -1: ('x156',), -2: ('x157',)}
    polys = {}
    for n in range(-4, 3):
        polys[n] = min((unit[a] + unit[b] for a, b in itertools.product(unit, repeat=2) if a + b == n), key=len)
    helpers = {}

    def shifted(z, k):
        if not k:
            return z
        if (z, k) in helpers:
            return helpers[z, k]
        step = min(max(k, -2), 1)
        sbase = shifted(z, k - step)
        label = 'lift_' + z + ('_m' if k < 0 else '_p') + str(abs(k))
        rows[label] = {(0, (label,)): 1, (0, tuple(sorted((sbase,) + unit[step]))): -1}
        helpers[z, k] = label
        return label
    for name, expr in E.items():
        res = collections.Counter()
        rw = weights['@' + name.split('.')[0]]
        for coeff, k, vs in get_terms(expr):
            k += sum((weights[group(z)] for z in vs)) - rw
            if not vs:
                indices = polys[k]
            elif len(vs) == 1 and k in unit:
                indices = vs + unit[k]
            elif len(vs) == 2 and k:
                a, b = vs
                if (b, k) in helpers:
                    a, b = (b, a)
                indices = (shifted(a, k), b)
            else:
                indices = (shifted(vs[0], k),) + vs[1:]
            rat, pp = coeff.as_coeff_Mul()
            pe = int(pp.as_powers_dict().get(PARAM, 0))
            res[pe, tuple(sorted(indices))] += Fraction(rat)
        rows[name] = res
    used = {n for row in rows.values() for p, mon in row for n in mon}
    ordered = sorted(used, key=lambda t: (0, int(t[1:])) if t.startswith('x') and t[1:].isdigit() else (1, t))
    ren = {v: i + 1 for i, v in enumerate(ordered)}
    out = []
    for name, row in rows.items():
        common = math.lcm(*(Fraction(q).denominator for q in row.values()))
        content = reduce(math.gcd, (int(common * q) for q in row.values()), 0)
        terms = [{'parameterPower': p, 'monomial': sorted((ren[z] for z in m)), 'coefficient': str(int(common * q) // content)} for (p, m), q in row.items() if q]
        terms.sort(key=lambda t: (t['parameterPower'], t['monomial']))
        assert all((len(t['monomial']) <= 2 for t in terms))
        out.append({'name': name, 'terms': terms})
    return {'variables': len(used), 'input': 1, 'parameter': 'C=193^N, N even', 'coordinates': ordered, 'residuals': out}

def main(refresh=False):
    import importlib.util
    spec = importlib.util.spec_from_file_location('quartic_writer', HERE.parent / 'fifth_power_scalar_20261206/build.py')
    writer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(writer)
    system = build()
    poly = writer.coefficients(system['residuals'], 193 ** 20)
    out = writer.literal(poly)
    assert max(map(len, poly)) == 4 and set().union(*(set(mon) for mon in poly)) == set(range(1, system['variables'] + 1))
    report = {'total_variables': system['variables'], 'exponent': 20, 'residuals': len(system['residuals']), 'monomials': len(poly), 'coefficient_bits': max((abs(v).bit_length() for v in poly.values())), 'bytes': len(out), 'sha256_expanded': hashlib.sha256(out.encode('ascii')).hexdigest()}
    for filename, body in [('system.json', json.dumps(system, separators=(',', ':')) + '\n'), ('census.json', json.dumps(report, indent=2) + '\n'), ('expanded-fixture.txt', out)]:
        if refresh:
            (HERE / filename).write_text(body, encoding='ascii')
        else:
            assert (HERE / filename).read_text(encoding='ascii') == body
    print(json.dumps(report))
if __name__ == '__main__':
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true')
    main(parser.parse_args().refresh)
