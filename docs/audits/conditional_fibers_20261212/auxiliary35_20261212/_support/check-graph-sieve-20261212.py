"""Finite checks for the graph locks and curve sieve, 12 December 2026.

Use python -B check-graph-sieve-20261212.py with SymPy 1.14.
These arithmetic identities and finite sweeps do not prove the Vojta
arguments and do not compute a defining specialization.
"""

from fractions import Fraction as F
from itertools import product
from sympy import symbols, discriminant, expand


def vq(a, q):
    if not a:
        return 10**9
    a = F(a)
    x, y = a.numerator, a.denominator
    e = 0
    while x % q == 0:
        x //= q
        e += 1
    while y % q == 0:
        y //= q
        e -= 1
    return e


class K:
    """Q(sqrt(2)) or F_q(sqrt(2)), represented in the basis (1,rho)."""
    def __init__(self, q):
        self.q = q
        self.zero = self.co(0)
        self.one = self.co(1)

    def co(self, a, b=0):
        q = self.q
        if not q:
            return F(a), F(b)
        def reduce(r):
            r = F(r)
            return r.numerator * pow(r.denominator, -1, q) % q
        return reduce(a), reduce(b)

    def plus(self, p, q):
        return self.co(p[0]+q[0], p[1]+q[1])

    def minus(self, p, q):
        return self.co(p[0]-q[0], p[1]-q[1])

    def scale(self, a, p):
        return self.co(a*p[0], a*p[1])

    def mul(self, p, q):
        return self.co(p[0]*q[0]+2*p[1]*q[1], p[0]*q[1]+p[1]*q[0])

    def div(self, p, q):
        a, b = q
        return self.mul(p, self.co(F(a, a*a-2*b*b), F(-b, a*a-2*b*b)))

    def sq(self, p):
        return self.mul(p, p)


class E:
    def __init__(self, k, isogenous):
        self.k = k
        d = k.co(3, -1)
        self.d = d
        self.D = k.sq(d)
        x, y = k.co(1, 1), k.co(0, 2)
        assert k.sq(y) == k.mul(x, k.minus(k.sq(x), self.D))
        if isogenous:
            x, y = (k.minus(x, k.div(self.D, x)),
                    k.mul(y, k.plus(k.one, k.div(self.D, k.sq(x)))))
            self.D = k.scale(-4, self.D)
            assert k.sq(y) == k.mul(x, k.minus(k.sq(x), self.D))
        self.R = x, y
        self.T = k.zero, k.zero

    def neg(self, p):
        return None if p is None else (p[0], self.k.scale(-1, p[1]))

    def slope(self, p, q):
        k = self.k
        if p == q:
            return k.div(k.minus(k.scale(3, k.sq(p[0])), self.D), k.scale(2, p[1]))
        return k.div(k.minus(q[1], p[1]), k.minus(q[0], p[0]))

    def add(self, p, q):
        if p is None:
            return q
        if q is None:
            return p
        if p == self.neg(q):
            return None
        k = self.k
        l = self.slope(p, q)
        x = k.minus(k.minus(k.sq(l), p[0]), q[0])
        return x, k.minus(k.mul(l, k.minus(p[0], x)), p[1])

    def mul(self, n, p):
        result = None
        while n:
            if n & 1:
                result = self.add(result, p)
            n //= 2
            if n:
                p = self.add(p, p)
        return result

    def orbit(self, p):
        o = [None]
        while True:
            r = self.add(o[-1], p)
            if r is None:
                return o
            o.append(r)
            assert len(o) <= self.k.q**2 + 2*self.k.q+1


def direction(q, order):
    # Work mod q^4 until the final sum approaches the origin.
    # Its reciprocal chord slope sees the exact depth. Scaled
    # abscissae and ordinates are units and permit duplication.
    k = K(q**4)
    curve = E(k, True)
    p = curve.R
    for _ in range(2, order):
        p = curve.add(p, curve.R)
    lrec = k.div(k.minus(p[0], curve.R[0]), k.minus(p[1], curve.R[1]))
    dep = min(vq(u,q) for u in lrec)
    assert 1 <= dep < 4
    field = K(q)
    scaled = field.div(field.one, field.co(*(u//q**dep for u in lrec)))
    x = field.sq(scaled)
    y = field.scale(-1, field.mul(scaled, x))
    assert field.sq(y) == field.mul(x, field.sq(x))
    w = field.div(y,x)
    dup = E(field,True)
    dup.D = field.zero
    xx, yy = dup.add((x,y),(x,y))
    assert w == field.scale(2, field.div(yy,xx))
    return dep,w


def check_prime(q):
    assert q % 8 == 3 and pow(q, 3, 7) == 1
    for d in (2, 7, -14):
        assert pow(d, (q-1)//2, q) == q-1
    k = K(q)
    orig = E(k, False)
    first = E(k, True)
    doubles = orig.orbit(orig.mul(2, orig.R))
    assert len(doubles) % 2 == 1
    assert (q-1) % (2*len(doubles)) == 0
    for x, y in doubles[1:]:
        assert k.div(x, orig.d)[0] % q
    orbit = first.orbit(first.R)
    assert (q-1) % len(orbit) == 0
    group = set(orbit) | {first.add(p, first.T) for p in orbit}
    values = set()
    for p in group - {None, first.R}:
        m = first.slope(p, first.neg(first.R))
        mate = first.add(first.R, first.neg(p))
        assert mate in group and first.slope(mate, first.neg(first.R)) == m
        assert k.plus(p[0], mate[0]) == k.minus(k.sq(m), first.R[0])
        values.add(m)
    assert len(values) < q
    dep, w = direction(q, len(orbit))
    i = next(k.co(0, a) for a in range(q) if 2*a*a % q == q-1)
    mu = k.div(k.co(1, 1), w)
    nu = k.mul(i, mu)
    assert k.sq(nu) == k.scale(-1, k.sq(mu))
    for a in (mu, nu):
        tmp = k.mul(a, w)
        assert tmp[0] and k.sq(tmp)[0]
    lambda_w = k.div(k.one, w)
    d_bad = {(2*k.mul(k.sq(mu), k.minus(k.sq(t), first.R[0]))[0]) % q
             for t in values}
    l_bad = {(-2*k.mul(lambda_w, t)[0]) % q for t in values}
    delta = min(set(range(q))-d_bad)
    kappa = min(set(range(q))-l_bad)
    print('q', q, 'orders', len(doubles), len(orbit), 'W count', len(values),
          'depth', dep, 'dir', w, 'shifts', delta, kappa)
    return len(group)


def sweep():
    positive = negative = ls = 0
    # r,s and all other valuation comparisons are integral. The bounds
    # below use the whole half-line in j in the positive branch.
    for n, b, delta in product([2, 4, 20, 200], range(-220, 1, 4), range(1, 300, 2)):
        if delta <= 2*n:
            continue
        mu = b+delta
        p = b-delta
        assert (b-delta) * 4 < 4*b-delta
        negative += 1
        dmax = (3*delta-1)//4
        for d in range(dmax+1):
            # Impose r>b+D/4 and r<=2j+d. This sets the minimum j.
            j = (4*b+delta-4*d)//8+1
            r = min(2*j, mu-2*d)+d
            assert 4*r > 4*b+delta and 4*j > 2*b-delta
            limit = min(b-n, -2*d, 2*j)
            assert j-d > p
            if 2*d < -p:
                assert limit > p
                assert min(-n, mu, -2*d) > p
                assert min(-n, -2*d) > -2*delta and mu % 2
                assert 2*min(2*r, r+b, 2*b+delta) > 4*b
                # Higher e lowers the valuation of PU, so a tie with
                # chi M^2 is the only issue and requires e=-2D.
                assert 2*p-2*b == -2*delta
            else:
                assert 2*d > -p and 2*b > -delta and 2*b > p
                assert min(-n, mu) > -2*d
                assert 2*j > p > -2*d
                assert limit == -2*d
            positive += 1
    for n, b, t, d, j, on_l in product(
            [2, 6, 200], [0, -2, -60, -900], [2, 6, 44, 500],
            range(0, 600, 13), list(range(-1400, 100, 19))+[10**8], (True, False)):
        beta = b + t*on_l
        mu = b-2*n-1-2*t*on_l
        p = 2*(b+t*(not on_l))-mu
        tv = b-t*on_l
        r = min(2*j, mu-2*d)+d
        e = min(mu, -2*d)
        assert r <= mu-d and 2*r <= 2*j+mu
        assert e < p
        assert 2*r < min(b-n, -2*d, 2*j, p, j-d)
        assert 2*r < min(mu+beta, r+tv, 2*b)
        assert r < b and mu+beta-2*b < 0
        ls += 1
    print('positive profiles', positive, 'negative profiles', negative,
          'L and S profiles', ls)


def check_sieve():
    # The binary quartic from a complementary quadratic after the split
    # square map. The two diagonal entries need not be rational.
    a,b,c,d,e,x = symbols('a b c d e x')
    quartic = a*d**2*x**4 + b*d*e*x**2 + c*e**2
    disc = discriminant(quartic, x)
    expected = discriminant(quartic.subs({d:1,e:1}), x)*(d*e)**6
    assert expand(disc-expected) == 0
    # The weighted Riemann-Hurwitz and Hodge inequalities.
    possible = set()
    for s, h in product(range(3, 100), range(2, 50)):
        unmatched = ((s+2)-4)*h + 4 - 2 - s
        assert unmatched == (s-2)*(h-1)
        if unmatched <= 2:
            possible.add((s,h))
    assert possible == {(3,2), (3,3), (4,2)}
    for r, shared in product(range(5, 90), range(90)):
        if r-4 <= min(shared, 2-shared):
            assert (r,shared) == (5,1)
    # Demonstrate the one-parameter determinant divisibility in a
    # nonlinear residue chart with two monomial columns per degree.
    from sympy import Matrix
    count = 0
    for p in (11, 13, 31):
        for n in range(1, 5):
            ncols = 2*(n+1)
            rows = []
            for t in range(ncols):
                yy = 1+t*p
                uu = yy*yy
                rows.append([uu**i*yy**j for i in range(n+1) for j in (0,1)])
            assert vq(int(Matrix(rows).det()), p) == ncols*(ncols-1)//2
            count += 1
    print('binary quartic discriminant identity, RH cases', sorted(possible),
          'determinants', count)


if __name__ == '__main__':
    total = sum(check_prime(p) for p in (11, 43, 67, 107, 163))
    print('reference subgroup elements', total)
    sweep()
    check_sieve()
