"""Verify the explicit paired-square family, using only exact integer arithmetic."""

from fractions import Fraction
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def valuation(n, p):
    assert n != 0
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


ell, rho = 3_818_929, 609_954
places = [p for p in range(2, 38) if prime(p)]
ell_is_square = lambda n: pow(n % ell, (ell - 1) // 2, ell) == 1
assert prime(ell) and ell % 8 == 1 and rho * rho % ell == 7
assert not ell_is_square(rho)
n, k = 35_737, 3_132
a, d = n * n - 7 * k * k, 7 * k * k
h = 4 * n * n - d
H = h * h - 4 * d * n * n
C = 4 * a * n * h
extra = (2_819, 13_219, 42_013_121_621)
assert a == 1_208_467_201 and prime(a)
assert k == 2**2 * 3**3 * 29
assert H == 25_049_474_093_149_586_896 == 16 * prod(extra)
assert all(prime(p) and ell_is_square(p) for p in [*places, *extra, a])
assert (n * d**2 + C - 2 * k * rho * d**2) % ell == 0

# alpha=(r+s sqrt(ell))/2, theta=alpha².  2 theta=m_first+z_first sqrt(ell).
r, s = 1_419_427, 2_881
P = prod(places)
assert r * r - ell * s * s == -4 * P
assert gcd(r, s) == gcd(P, s * ell) == 1
m_first, z_first = (r * r + ell * s * s) // 2, r * s
assert m_first**2 - ell * z_first**2 == 4 * P**2
assert m_first == 16_856_249_277_949 and z_first == 4_089_369_187
assert all(m_first % p for p in places)
assert all(valuation(d**2 * n * (2 * P)**2, p) > valuation(C, p) for p in places)

first_depths = [20, 34, 4, 9, 4, 2, 4, 4, 4, 14, 4, 4]
expected_ratio = Fraction(
    15_638_522_382_360_889_879_731_464_290_759_844_597_222_400,
    1_189_476_080_264_345_047_531_522_213_663_213_701_574_266_220_873,
)
m, z, L = 2, 0, 2
previous = None
for j in range(1, 21):
    twice_m = m*m_first + ell*z*z_first
    twice_z = m*z_first + z*m_first
    assert twice_m % 2 == twice_z % 2 == 0
    m, z, L = twice_m // 2, twice_z // 2, L * P
    assert m*m - ell*z*z == L*L
    N = d*d*n*L*L + C*m*m
    J = d*d*k*L*L
    M, V = h*m, -2*k*n*m
    real_factor, irrational_factor = M*M + 7*V*V - d*d*ell*z*z, 2*M*V
    assert N == n*real_factor + 7*k*irrational_factor
    assert J == k*real_factor + n*irrational_factor
    assert (N - 2*rho*J) % ell == 0 and J % ell != 0
    b = 7 * Fraction(J, N)**2
    assert 0 < b < Fraction(1, 4)
    assert isqrt(b.denominator)**2 == b.denominator
    assert all(valuation(b.numerator, p)-valuation(b.denominator, p) == e+4*(j-1)
               for p, e in zip(places, first_depths))
    if previous is not None:
        assert b < previous
    previous = b
    if j == 1:
        assert Fraction(J, N) == expected_ratio
        print("First b =", b)
print("Verified exact seed, norm identities and local depths at the first 20 indices.")
