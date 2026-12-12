#!/usr/bin/env python3
"""Independent exact replay of the conditional sextic in 30 variables."""

from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import gcd
from random import Random

from sympy import Poly, Rational as R, expand, symbols

from pathlib import Path
import sys
from math import prod
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'balanced_quartic41_20261212'))
from independent41 import D, a0, add, b, inverse, multiply, norm, scale, trace
FIXTURES = ((29, 1, 2901, 2), (197, 3, 19702, 3), (421, 5, 42101, 4))
X = symbols('X')
def parameters(fixture):
    q, c, base, f = fixture
    lam = R(q*q, 500000), R(q*q, 1000000)
    alpha, beta = R(2*f, 1+f*f), R(1-f*f, 1+f*f)
    assert alpha*alpha+beta*beta == 1
    return q, c, base, f, lam, alpha, beta


def eval_mod(terms, assignment, p):
    return sum(c*prod(pow(x, e, p) for x, e in zip(assignment, m, strict=True) if e)
               for m, c in terms.items()) % p


Br = symbols('Br0 Br1')
Vr = symbols('Vr0 Vr1')
F, DF, Ac, Tc, u, Pr, Rstar, B0, B1, L, Up, Vp, Wp, pp, qp = RATIONAL = symbols(
    'F DF Ac Tc u Pr Rstar B0 B1 L Up Vp Wp pp qp')
FIELDS = tuple(symbols(f'{n}0 {n}1') for n in ('s', 't', 'h', 'w', 'z'))
COORDINATES = (X, *Br, *Vr, *(v for pair in FIELDS for v in pair), *RATIONAL)


def system(q, c, base, lam, alpha, beta):
    s, t, h, w, z = FIELDS
    d = add(a0, scale(-1, multiply(b, b)))
    cubic = add(multiply(a0, Vr), multiply(multiply(Br, Br), Vr),
                scale(-1, multiply(multiply(Br, Vr), add(Vr, scale(-2, b)))), multiply(d, Br))
    C0, C1 = add(s, h, scale(-1, Vr), b)
    J = trace(add(h, s, t, scale(-1, Br)))
    p = add(h, s, t)
    r = scale(-1, add(h, t, multiply(D, w)))
    SminusT = add(s, scale(-1, t))
    secant = add(multiply(D, multiply(add(h, p), w)), scale(-1, multiply(SminusT, h)), multiply(t, t))
    reciprocal = add(scale(X, z), scale(-1, multiply(w, add(SminusT, scale(-1, multiply(D, w))))))
    scale_row = add(multiply(multiply(h, p), z), (-X**3, 0))
    N = alpha*(DF-2)+2*beta*F
    contacts = [Tc-j*N-j*j*DF for j in (2, 3, 4)]
    return (
        *cubic, *secant, *reciprocal, *scale_row,
        F-base-R(1, q)-c*X**2-trace(multiply(lam, multiply(r, r))),
        DF-1-F**2, DF*Tc-Ac*(Ac-N), DF*u-5*q*prod(contacts),
        Pr*norm(Br)-1, Rstar*norm(Vr)-norm(Br)-u*Pr,
        u*u*B0-Rstar*Rstar-u*C0*C0,
        u*(1+u)*B1-u*(J*J+2*DF*DF)-C1*C1,
        u*L-B0*B0-u*B1*B1, Vp*Wp-1+7*u*L**2, Up**2-Vp**2-7*u*pp**2, Up**2-Wp**2-7*u*qp**2,
    )


def check_reference_elimination():
    A = symbols('A0 A1')
    S = symbols('S0 S1')
    E = symbols('E0 E1')
    subs = dict(zip(Vr, add(A, S, b), strict=True))
    row = system(29, 1, 2901, (R(1), R(2)), R(4, 5), R(3, 5))[:2]
    left = tuple(v.xreplace(subs) for v in row)
    Delt = add(a0, scale(-1, multiply(b, b)))
    AB_minus_a = add(multiply(A, Br), scale(-1, a0))
    V = add(A, S, b)
    E_from_v = add(V, scale(-1, add(A, Br, scale(2, b))))
    right = add(multiply(Br, add(Delt, scale(-1, multiply(E_from_v, V)))),
                scale(-1, multiply(AB_minus_a, V)))
    assert all(expand(v) == 0 for v in add(left, scale(-1, right)))


def compile_system(fixture):
    q, c, base, _, lam, alpha, beta = parameters(fixture)
    row_terms = []
    convolution = defaultdict(int)
    polynomial_expansion = 0
    for expression in system(q, c, base, lam, alpha, beta):
        polynomial = Poly(expression, *COORDINATES).clear_denoms(convert=True)[1]
        terms = polynomial.as_dict()
        assert terms and polynomial.total_degree() <= 3
        row_terms.append(terms)
        polynomial_expansion += polynomial*polynomial
        for (m1, c1), (m2, c2) in product(terms.items(), repeat=2):
            convolution[tuple(a+b for a, b in zip(m1, m2, strict=True))] += c1*c2
    convolution = {m: int(c) for m, c in convolution.items() if c}
    assert convolution == polynomial_expansion.as_dict()
    assert len(COORDINATES) == 30 and len({i for m in convolution for i, e in enumerate(m) if e}) == 30
    assert len(row_terms) == 20 and polynomial_expansion.total_degree() == 6
    assert convolution[(6,)+(0,)*29] == gcd(*convolution.values()) == 1
    return row_terms, convolution


def zero_fixture(fixture):
    _, c, _, f, lam, alpha, beta = parameters(fixture)
    q = 35
    d = 1+f*f
    base = f-R(1, q)-trace(lam)
    B, V = (-2, -1), (4, -R(5, 2))
    assert alpha*(d-2)+2*beta*f == 0
    uv = R(-5*q*d*d*4*9*16)
    root = 840*d
    assert uv < -1 and 7*uv == -root*root
    p_r = R(1, norm(B))
    rstar = (norm(B)+uv*p_r)/norm(V)
    cases = 0
    for p_s in ((R(2), R(1)), (R(5, 7), R(3, 5)), (R(-3), R(0)), (R(1), R(0))):
        h = inverse(p_s)
        s, t = add(p_s, (1, 0)), scale(-1, add(h, (1, 0)))
        c0, c1 = add(s, h, scale(-1, V), b)
        j = trace(add(p_s, scale(-1, B)))
        b0 = (rstar*rstar+uv*c0*c0)/(uv*uv)
        b1 = (j*j+c1*c1/uv+2*d*d)/(1+uv)
        ell = b0*b0/uv+b1*b1
        e = 7*uv*ell*ell
        fields = tuple(v for pair in (B, V, s, t, h, (0, 0), (0, 0)) for v in pair)
        rational = (f, d, 0, 0, uv, p_r, rstar, b0, b1, ell, 0, 1, 1-e, R(1, root), R(1-e, root))
        substitution = dict(zip(COORDINATES, (0, *fields, *rational), strict=True))
        assert all(row.xreplace(substitution) == 0 for row in system(q, c, base, lam, alpha, beta))
        cases += 1
    return cases


def report(fixture):
    q = fixture[0]
    row_terms, expansion = compile_system(fixture)
    rng = Random(q)
    for p, _ in product((2, 3, 7, q, 1009), range(5)):
        test = tuple(rng.randrange(p) for _ in COORDINATES)
        assert eval_mod(expansion, test, p) == sum(eval_mod(row, test, p)**2 for row in row_terms) % p
    payload = json.dumps(sorted(expansion.items()), separators=(',', ':')).encode()
    return dict(q=q, variables=30, rows=20, degree=6, content=1, terms=len(expansion),
                sha256_terms=sha256(payload).hexdigest(), modular_checks=25, adjusted_zero_lifts=zero_fixture(fixture))


if __name__ == '__main__':
    check_reference_elimination()
    checks = dict(status='PASS', fixtures=[report(f) for f in FIXTURES])
    receipts = (here / 'sextic30_receipt.jsonl').read_text().splitlines()
    for row, receipt in zip(checks['fixtures'], receipts[1:], strict=True):
        assert row['sha256_terms'] == json.loads(receipt)['digest']
    assert checks == json.loads((here / 'independent_sextic30.json').read_text())
    print(json.dumps(checks, indent=2))
