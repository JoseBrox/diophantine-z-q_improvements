"""Finite arithmetic checks for the eight-line degree estimate."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def det(u, v, w):
    return sum(u[i] * (v[(i + 1) % 3] * w[(i + 2) % 3]
                       - v[(i + 2) % 3] * w[(i + 1) % 3]) for i in range(3))


def plane():
    forms = [(1, 0, 0)] + [(-i*i, -i, 1) for i in range(1, 9)]
    triples = [det(*t) for t in combinations(forms, 3)]
    assert len(triples) == 84 and all(triples)
    q = 29
    assert q % 8 == 5 and pow(2, (q-1)//2, q) == q-1
    # Inert residue ring F_q[rho], rho^2 = 2.
    def square(u, v):
        return ((u*u + 2*v*v) % q, 2*u*v % q)

    def norm(u, v):
        return (u*u - 2*v*v) % q

    def missing(a, b):
        u, v = square(*square(a, b))
        return pow(norm(u+44, v-24), (q-1)//2, q) == q-1

    no_image = sum(missing(a, b) for a, b in product(range(q), repeat=2))
    assert no_image > 0
    assert all((s**4+4*(3-rho)**2) % 23 for rho in (-5, 5) for s in range(23))
    for f, z in product(range(-10, 11), repeat=2):
        a = F(3, 5)
        coords = (f, f*a+q, z)
        lhs = prod(sum(t*b for t, b in zip(row, coords)) for row in forms)
        rhs = f*prod(z-(i*a+i*i)*f-i*q for i in range(1, 9))
        assert lhs == rhs
    eps = F(1, 100)
    mass = 2*(6-eps)-9-2
    xweight = (1 + 3*eps/(1-3*eps))/2
    assert xweight < F(52, 100)
    assert 2*mass - 3*F(52, 100) == F(2, 5)
    print(f"Plane: {len(triples)} transverse triples checked, {no_image} missing slopes at q={q}")


def local():
    tested = ties = passing = 0
    for n, b, d, e in product(range(-21, 22, 2), range(-12, 13),
                               range(-24, 25), range(-24, 25)):
        if n*b > 0:
            continue
        tested += 1
        val_j = 2*(n+d+e-b)
        if val_j == 0:
            ties += 1
            r, s = abs(d), abs(e)-b
            assert r != s and max(r, s)*2 > abs(n)
            assert d if r > s else e
        if n == -1 and val_j > 0:
            # Positive error is possible only if both terms are integral,
            # or if their poles have identical depths.
            r, s = abs(d), abs(e)-b
            if max(r, s) > 0 and r != s:
                continue
            assert d > 0 and e > 0
            passing += 1
    for b in range(-100, 101):
        vf = min(0, 1+2*b)
        n = -1-8*vf
        assert n % 2 and n*b <= 0 and n+8*vf == -1
    print(f"Local: {tested} cases, {ties} ties dominated, {passing} possible passing cases")


def add(p, r):
    # y^2 = x^3 - 25x, distinct abscissas or doubling.
    x, y = p
    a, b = r
    slope = (3*x*x-25)/(2*y) if p == r else (y-b)/(x-a)
    u = slope**2-x-a
    return (u, slope*(x-u)-y)


def difference(p, r, k):
    x, y = p
    u, v = r
    f, s = 1/x, y/x
    l, g = v/u*k, k*k/u
    plus, minus = k*s+l, k*s-l
    c = 50*f*g + f*l*l + g*s*s - 2*k*k
    i = -s*l*plus - 50*(g*s+k*f*l)
    xp, yp = add(p, (u, -v))
    assert c/plus**2 == 1/xp
    assert i/(plus*minus) == yp/xp
    assert (2*25*g+l*l)**2 == l**4+100*k**4
    return plus, minus, c, i


def chart():
    p = (F(25, 4), F(75, 8))
    points = [p]
    for _ in range(8):
        points.append(add(points[-1], p))
    tested = 0
    for a, b in combinations(points, 2):
        for k in (F(1), F(-7, 3), 1/(b[1]/b[0]-11)):
            difference(a, b, k)
            difference(b, a, k)
            tested += 2
    print(f"Chart: {tested} exact scaled differences")


def terminal():
    tested = 0
    for X, M, Q in product(range(1, 4), range(1, 4), (7, 31)):
        P = F(5, 29)
        c = P/Q
        values = []
        for j in (1, 2):
            vals = []
            for slot in (1, 2):
                k = slot + j
                h, u = F(1, k), F(2, k+1)
                sh, su = F(k+2), F(k+1, 2)
                if j == 1:
                    e = X*su-sh
                    l = Q**2*X**2
                    n = l + P**2*h*u + P*Q*X**2*e**2
                else:
                    ph, pu, mh, mu = k, k+1, k+3, k-4 or 1
                    ch, cu = h*ph**2, u*pu**2
                    ih, iu = sh*ph*mh, su*pu*mu
                    b = ph*pu*mh*mu
                    a = X*iu*ph*mh-ih*pu*mu
                    l = Q**2*X**2*b**2
                    n = l + P**2*ch*cu*(mh*mu)**2 + P*Q*X**2*a**2
                val = 1+c**2*h*u/X**2+c*(X*su-sh)**2
                assert val == n/l
                vals.append((n, l, val))
            values.append(vals)
        num, den, W = zip(*(tuple(a*b for a, b in zip(values[0][i], values[1][1-i]))
                            for i in range(2)))
        J = prod(num)+prod(den)
        K = Q*J+P*(num[0]*den[1]+num[1]*den[0])
        t = 1+c*sum(W)/(1+prod(W))
        assert K == Q*J*t
        for v, w in product((F(0), F(-2, 3), F(9)), repeat=2):
            left = (K**2-7*P*Q*M**8*J**2)*prod(Q**2-49*P**2*x**4 for x in (v, w))
            right = (Q**3*J)**2*(t**2-7*c*M**8)*prod(1-49*c**2*x**4 for x in (v, w))
            assert left == right
            e = 7*c*M**8/t**2
            bb = (Q**3*J*t)**2*(1-e)*prod(1-e**2*(t*x/M**4)**4 for x in (v, w))
            assert left == bb
            tested += 1
    print(f"Terminal: {tested} cleared identities including both zero parameters")


def weights():
    def oneslot(a, h, u, v):
        first_den = 18*v
        first_num = max(first_den, 2*h+2*u, 10*v+2*max(v+u, h))
        b = 2*(a+h+u)
        err = max(v+2*(a+u)+2*h, 2*h+2*(a+u))
        second_den = 18*v+2*b
        second_num = max(second_den, 2*h+2*(a+u)+b, 10*v+2*err)
        return (first_num, first_den, second_num, second_den)

    def root(ds, v):
        s = [oneslot(*ds[i::2], v) for i in (0, 1)]
        num = [s[i][0]+s[1-i][2] for i in range(2)]
        den = [s[i][1]+s[1-i][3] for i in range(2)]
        j = max(sum(num), sum(den))
        tr = max(num[i]+den[1-i] for i in range(2))
        k = max(8*v+j, tr)
        return max(k, 8*v+j) + max(16*v, 4*v)

    box = list(product((0, 2), (0, 2), *((0, 1),)*4))
    assert root([0]*6, 0) == 0
    assert len(box) == 64
    assert max(root(t, 1) for t in box) == 128
    assert max(root(t, 1)-2*sum(t) for t in box) == 112
    weight = max(112+16, 128, 1+29)
    degree = 1+weight*4**3*2
    assert degree == 16385
    print(f"Weights: {len(box)} corners, root 128, separator 128, degree {degree}")


if __name__ == "__main__":
    plane()
    local()
    chart()
    terminal()
    weights()
