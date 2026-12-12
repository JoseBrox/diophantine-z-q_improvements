"""Finite translation and trace checks for the nine-line source."""
from sympy import isprime


def check(q):
    assert isprime(q) and q % 8 == 3 and q % 7 == 1
    assert pow(7, (q-1)//2, q) == pow(2, (q-1)//2, q) == q-1
    zero = (0, 0)
    d = (3, q-1)

    def add(a, b):
        return ((a[0]+b[0]) % q, (a[1]+b[1]) % q)

    def neg(a):
        return (-a[0] % q, -a[1] % q)

    def mul(a, b):
        return ((a[0]*b[0]+2*a[1]*b[1]) % q, (a[0]*b[1]+a[1]*b[0]) % q)

    def div(a, b):
        z = pow(b[0]*b[0]-2*b[1]*b[1], -1, q)
        return mul(a, (b[0]*z, -b[1]*z))

    D = mul(d, d)
    step = (1, 1), (0, 2)
    T = zero, zero

    def plus(P, Q):
        if P is None or Q is None:
            return P if Q is None else Q
        (x, y), (v, w) = P, Q
        if x != v:
            m = div(add(w, neg(y)), add(v, neg(x)))
        elif y == neg(w):
            return None
        else:
            assert y == w
            m = div(add(mul((3, 0), mul(x, x)), neg(D)), add(y, y))
        X = add(mul(m, m), neg(add(x, v)))
        return X, add(mul(m, add(x, neg(X))), neg(y))

    point = None
    subgroup = set()
    for _ in range(q-1):
        for torsion in [None, T, (d, zero), (neg(d), zero)]:
            subgroup.add(plus(point, torsion))
        point = plus(point, step)
    assert point is None and len(subgroup) <= 2*(q-1)
    slopes = set()
    for P in subgroup - {None, T}:
        x, y = P
        assert mul(y, y) == mul(x, add(mul(x, x), neg(D)))
        Q = plus(T, (x, neg(y)))
        assert Q != P and div(y, x) == div(Q[1], Q[0])
        slopes.add(div(y, x))
    assert len(slopes) <= q-2
    # One representative for every projective trace functional.
    for l in [(1, i) for i in range(q)] + [(0, 1)]:
        residues = {2*mul(l, s)[0] % q for s in slopes}
        assert set(range(1, q)) - residues
    print(q, len(subgroup), len(slopes), q+1, 'PASS')


if __name__ == '__main__':
    for prime in [43, 211, 379, 547, 883, 1051]:
        check(prime)
