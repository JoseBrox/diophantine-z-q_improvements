"""Exact split-place fixture for the first-order gate on the norm-31 carrier."""
from fractions import Fraction
from math import prod


P = 292680281041
MOD = P**4


def lift_root(root):
    """Newton lift a simple root of X^2-2 to the working modulus."""
    for _ in range(2):
        root = (root - (root * root - 2) * pow(2 * root, -1, MOD)) % MOD
    assert root * root % MOD == 2
    return root


def elliptic_values(root, indices):
    """Return (1/x,-x/y) using primitive Jacobian coordinates mod p^4."""
    d = 9 + 5 * root
    x0, y0 = (7 - 5 * root) % MOD, (24 - 20 * root) % MOD
    linear = -d * d

    def checked(x, y, z):
        x, y, z = x % MOD, y % MOD, z % MOD
        assert any(n % P for n in (x, y, z))
        assert (y * y - x**3 - linear * x * z**4) % MOD == 0
        return x, y, z

    def double(point):
        x, y, z = point
        s = 4 * x * y**2
        m = 3 * x * x + linear * z**4
        new_x = m * m - 2 * s
        return checked(new_x, m * (s - new_x) - 8 * y**4, 2 * y * z)

    def add_base(point):
        x, y, z = point
        gap = x0 * z * z - x
        rise = y0 * z**3 - y
        # This fixture never adds two points with the same finite reduction.
        # Near opposite points the usual mixed formula is primitive.
        assert gap % P or rise % P
        new_x = rise * rise - gap**3 - 2 * x * gap * gap
        return checked(new_x, rise * (x * gap * gap - new_x) - y * gap**3, gap * z)

    values = {}
    for n in set(indices):
        assert n != 0
        point = checked(x0, y0, 1)
        for bit in bin(abs(n))[3:]:
            point = double(point)
            if bit == '1':
                point = add_base(point)
        x, y, z = point
        if n < 0:
            y = -y
        values[n] = z * z * pow(x, -1, MOD) % MOD, -x * z * pow(y, -1, MOD) % MOD
    return values


def ratio(num, den):
    """Only denominators of valuations 0 and 1 occur in this fixture."""
    if den % P == 0:
        assert den % (P * P) and num % P == 0
        num, den = num // P, den // P
    return num * pow(den, -1, P * P) % (P * P)


def weight(t):
    """Independently evaluate the four-list monic weight at rational t."""
    discriminant, base = 13213266721, -101509
    roots = []
    for j in range(4):
        a, b = 1 + discriminant * j * j, 2 * j
        roots.append(-Fraction(b, b * base + a))
        for branch in (-115537, -114961, 1267439, -121711):
            left = a - branch * b
            roots.append(-Fraction(left, left * base + discriminant * b - branch * a))
    centroid = sum(roots) / 20
    assert len(set(roots)) == 20 and 0 in roots and centroid not in roots
    return prod(t - root for root in roots) / (t - centroid)**20


def modular(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def run():
    minus, plus = 292681362752, 292679199332
    first, second = minus, plus // 4  # first has the extra 2-power for 64|h.
    h = first * pow(first, -1, second)
    assert h % 64 == h % (minus // 4) == 0 and h % second == 1
    labels = (2555, 2, -3, -8)
    beta = 51 * 1**2 + 2504

    def delta(a, b, t):
        return t * t - (a + 1) * (a - 1) * t * b + (a - 1)**2 * b**2 - 1

    assert beta == labels[0] and delta(*labels[1:]) == 0
    indices = [h, h - 1] + [k * ref for k in labels for ref in (h, h - 1)]
    primary, opposite = (elliptic_values(lift_root(r), indices)
                         for r in (226279769742, 66400511299))
    assert primary[h][1] % P == opposite[h - 1][1] % P == 0
    assert primary[h - 1][1] % P and opposite[h][1] % P

    def tests(here, there):
        out = [here[h][0], there[h - 1][0]]
        recovered = []
        for k in labels:
            left = ratio(here[k * h][1], here[h][1])
            right = ratio(there[k * (h - 1)][1], there[h - 1][1])
            out.extend((here[k * h][0], there[k * (h - 1)][0], left - right))
            recovered.append(left)
        out.extend((beta - recovered[0], delta(*recovered[1:])))
        return out, recovered

    good, recovered = tests(primary, opposite)
    bad, _ = tests(opposite, primary)
    assert all((x - k) % P == 0 for x, k in zip(recovered, labels))
    assert all(x % P == 0 for x in good) and any(x % P for x in bad)

    # t=p meets the position 0 simply. R is the actual 20-position weight.
    r = modular(weight(P), P**3)
    assert r % P == 0 and r % P**2

    def inverse_product(items):
        inverse = 1
        for e in items:
            denominator = r + (1 - r) * e * e
            if e % P:
                term = r * pow(denominator, -1, P**2)
            else:
                term = (r // P) * pow(denominator // P, -1, P**2)
            inverse = inverse * term % (P**2)
        return inverse

    positive = inverse_product(good)
    negative = inverse_product(bad)
    assert positive % P == 1 and negative % P == 0
    theta = (positive + negative) % (P**2)
    pole = 7 * 16**2 * r * pow(65**2 * theta**2, -1, P**2) % (P**2)
    assert pole % P == 0 and pole % P**2
    # Changing the beta comparison by one makes both slots fail.
    good[-2] += 1
    bad[-2] += 1
    failed_terms = inverse_product(good), inverse_product(bad)
    assert all(x % P == 0 for x in failed_terms)
    assert sum(failed_terms) % (P**2) != 0  # v_p(Theta)=1, hence v_p(b)=-1.
    print("Four signed labels, both lifted elliptic slots, the 20-position weight, "
          "a depth-one native input, and a depth-minus-one failed input verified.")


if __name__ == '__main__':
    run()
