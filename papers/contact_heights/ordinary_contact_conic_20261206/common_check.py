"""Exact common-quadratic and even-copy conic certificate, using Q(sqrt(D))."""
from fractions import Fraction as Q
from math import isqrt, prod

D = 13213266721
Y0 = Q(1169, 48)
L0 = 576*Y0 - 115537
# None denotes infinity.
SECTIONS = [(0, -105), (1, -70), (2401, -42), (Q(-343, 32), -30), (None, -210)]


def square_root(x):
    x = Q(x)
    if x < 0:
        return None
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    return Q(a, b) if a*a == x.numerator and b*b == x.denominator else None


def g(y):
    return Q(210, 192**2)*(D - (576*y - 115537)**2)


def G(t):
    return Q(210, 192**2)*(D*t*t - (L0*t + 576)**2)


def parameters(v):
    return 1 + D*v*v, 2*v


def position(v, section):
    """Finite preparation coordinate t of phi_v(y) = section."""
    a, b = parameters(v)
    if section is None:
        num, den = a, -b
    else:
        u = 576*section - 115537
        num, den = a*u - b*D, a - b*u
    # Inverse Mobius image is L = num/den and t = 576/(L-L0).
    return Q(576*den, num - L0*den)


def mult(u, v):
    a, b = u
    c, e = v
    return a*c + D*b*e, a*e + b*c


def norm(u):
    a, b = u
    return a*a - D*b*b


def certify(slots):
    positions = [(position(v, s), h) for v in slots for s, h in SECTIONS]
    if len(slots) % 2:
        positions.append((position(slots[0], Q(-11659, 96)), -1))
    assert len({t for t, h in positions}) == len(positions)
    for t, h in positions:
        assert square_root(G(t)/h) not in (None, 0)

    # xi = 576/(sqrt(D)-L0), one of the two roots of G.
    xi = Q(576*L0, D-L0**2), Q(576, D-L0**2)
    z = (Q(1), Q(0))
    for t, h in positions:
        z = mult(z, (xi[0] - t, xi[1]))
    lc = g(Y0)
    assert norm(z) == prod(G(t)/lc for t, h in positions)
    n = square_root(norm(z))
    assert n is not None and n != 0
    if z[0] + n == 0:
        n = -n
    kappa = 2*(z[0] + n)
    assert kappa != 0
    root = (z[0] + n, z[1])
    assert mult(root, root) == (kappa*z[0], kappa*z[1])
    return len(positions)


def main():
    assert isqrt(D)**2 != D
    for s, h in SECTIONS:
        value = -210*9 if s is None else g(s)
        assert square_root(value/h if s is not None else Q(value, h))
    assert 185491**2 - 210*10046**2 == D
    assert 101509**2 + 210*3722**2 == D
    assert square_root(g(Y0))
    assert square_root(-g(Q(-11659, 96)))
    for k in (1, 2, 3, 4, 8):
        count = certify(range(k))
        print(f"{k} copies: {count} distinct positions and square residue at the branch pair.")


if __name__ == "__main__":
    main()
