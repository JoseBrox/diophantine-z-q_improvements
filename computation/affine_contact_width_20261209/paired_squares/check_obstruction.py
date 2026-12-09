"""Independent exact checks for the tangent-form obstruction at b=112/1521."""
from collections import defaultdict
from itertools import product


def valuation(n, p):
    if n == 0:
        return float('inf')
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def residues(prime, modulus):
    roots = defaultdict(list)
    for r in range(modulus):
        roots[r*r % modulus].append(r)
    counts = {}
    for t in ((1,) if prime == 2 else (1, 0)):
        count = 0
        for y in range(modulus):
            for x, z in product(roots[(7*y*y-9863*t*t) % modulus],
                                roots[(y*y-336*t*t) % modulus]):
                if t == 0 and not (x or y or z):
                    continue
                fp, fm = 5*y-2*z+84*t, 5*y-2*z-84*t
                gp, gm = 39*y-4*x+1409*t, 39*y-4*x-1409*t
                assert (fp*fm-(2*y-5*z)**2) % modulus == 0
                assert (7*gp*gm-(39*x-28*y)**2) % modulus == 0
                f = min((fp, fm), key=lambda n: valuation(n, prime))
                g = min((gp, gm), key=lambda n: valuation(n, prime))
                assert f % modulus and g % modulus
                if prime == 2:
                    assert (valuation(f, 2)+valuation(g, 2)) % 2 == 1
                else:
                    assert pow(f*g % 37, 18, 37) == 1
                count += 1
        counts[t] = count
    return counts


# The identities follow by differences of squares using the diagonal quadrics.
assert 25-4 == 21 and 84**2 == 21*336
assert 39**2-7*4**2 == 1409 and 7*1409 == 9863
assert [pow(n % 37, 18, 37) for n in (-1, 3, 7, 1409, 2)] == [1, 1, 1, 1, 36]
assert 7*39**2 == 7*1521 and 28**2 == 7*112
assert 9863 == 7*(1521-112) and 336 == 3*112
for p, m in [(2, 64), (37, 37)]:
    print(f'p={p}, modulus={m}, residue triples grouped by normalized t', residues(p, m))
