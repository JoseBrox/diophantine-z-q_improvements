"""Finite checks for the eight-line translated comparison."""
from fractions import Fraction as F
from itertools import product
from math import prod


def local():
    for w, n in product(range(-100, 101), range(-1, 202, 2)):
        assert 2+n != 2*w
        assert 1+n+w-min(2+n, 2*w) >= (1+n)//2
    for a, b in product(range(-100, 0), repeat=2):
        assert a+b < -1 and min(a, b)-(a+b) >= 1
    for h in range(1, 101):
        assert min(-1, h-4) >= -3
    for b in range(-100, 101):
        vf = min(0, 1+2*b)
        assert -8*vf >= 0
    for d, e in product(range(-50, 51), repeat=2):
        if d+e == 1:
            assert abs(d) != abs(e) and max(abs(d), abs(e)) > 0
        if d+e > 1 and abs(d) == abs(e):
            assert d > 0 and e > 0
    loss = F(1, 97)
    xcost = F(52, 100)
    assert (1+3*loss) / 2 < xcost
    assert 2*F(98, 100) - 3*xcost - 2*loss == F(184, 485)
    print("Inert bound, ordinary ties and margin 184/485 checked")


def terminal():
    tested = 0
    q = 29
    for X, M, Q in product(range(1, 4), range(1, 4), (7, 31)):
        P = F(5, q)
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
                    l = Q**2
                    n = l + P**2*h*u + P*Q*e**2
                else:
                    ph, pu, mh, mu = k, k+1, k+3, k-4 or 1
                    ch, cu = h*ph**2, u*pu**2
                    ih, iu = sh*ph*mh, su*pu*mu
                    b = ph*pu*mh*mu
                    a = X*iu*ph*mh-ih*pu*mu
                    l = Q**2*b**2
                    n = l + P**2*ch*cu*(mh*mu)**2 + P*Q*a**2
                val = 1+c**2*h*u+c*(X*su-sh)**2
                assert val == n/l
                vals.append((n, l, val))
            values.append(vals)
        num, den, W = zip(*(tuple(a*b for a, b in zip(values[0][i], values[1][1-i]))
                            for i in range(2)))
        A = [b-a for a, b in zip(num, den)]
        J = prod(A)+q**2*c*prod(den)
        K = Q*J+q*P*(A[0]*den[1]+A[1]*den[0])
        AW = [1-s for s in W]
        t = 1+q*c*sum(AW)/(q**2*c+prod(AW))
        assert K == Q*J*t
        for v, w in product((F(0), F(-2, 3), F(9)), repeat=2):
            left = (K**2-7*P*Q*M**8*J**2)*prod(Q**2-49*P**2*x**4 for x in (v, w))
            right = (Q**3*J)**2*(t**2-7*c*M**8)*prod(1-49*c**2*x**4 for x in (v, w))
            assert left == right
            tested += 1
    print(f"Terminal: {tested} cleared identities including both zero parameters")


def weights():
    def oneslot(a, h, u, v):
        first_den = 16*v
        first_num = max(first_den, 2*h+2*u, 8*v+2*max(v+u, h))
        b = 2*(a+h+u)
        err = max(v+2*(a+u)+2*h, 2*h+2*(a+u))
        second_den = 16*v+2*b
        second_num = max(second_den, 2*h+2*(a+u)+b, 8*v+2*err)
        d1 = max(2*h+2*u, 8*v+2*max(v+u, h))
        d2 = max(2*h+2*(a+u)+b, 8*v+2*err)
        return (first_num, first_den, second_num, second_den, d1, d2)

    def root(ds, v):
        s = [oneslot(*ds[i::2], v) for i in (0, 1)]
        num = [max(s[i][4]+s[1-i][3], s[i][0]+s[1-i][5]) for i in range(2)]
        den = [s[i][1]+s[1-i][3] for i in range(2)]
        j = max(sum(num), 7*8*v+4*sum(ds))
        tr = max(num[i]+den[1-i] for i in range(2))
        k = max(8*v+j, tr)
        return max(k, 8*v+j) + max(16*v, 4*v)

    box = list(product((0, 2), (0, 2), *((0, 1),)*4))
    assert root([0]*6, 0) == 0
    assert len(box) == 64
    assert max(root(t, 1) for t in box) == 112
    assert max(root(t, 1)-2*sum(t) for t in box) == 96
    weight = max(96+16, 112, 1+29)
    degree = 1+weight*4**3*2
    assert degree == 14337
    print(f"Weights: {len(box)} corners, root 112, separator 112, degree {degree}")


if __name__ == "__main__":
    local()
    terminal()
    weights()
